"""Synchronisation de l'installation avec l'arborescence prévue (manifest.json).

Le manifeste liste, pour la version courante, chaque fichier livré avec son empreinte SHA-256. Au démarrage :
- un fichier présent dans un dossier géré mais absent du manifeste (déplacé, renommé, supprimé d'une version à l'autre) est mis en
  QUARANTAINE dans `<données>/_quarantine/<date>/` (jamais supprimé d'un coup, conservé 30 jours) ;
- un fichier du manifeste manquant ou différent est restauré depuis l'archive « patch » publiée pour cette version, après contrôle
  de son empreinte, l'ancienne copie allant elle aussi en quarantaine.
Les fichiers de configuration et de données (base, réglages, plugins installés, clés, journaux, environnement Python) ne sont jamais touchés.
"""
import fnmatch
import hashlib
import io
import json
import os
import shutil
import time
import zipfile

MANIFEST = 'manifest.json'
MANAGED_DIRS = ('modules', 'interface', 'bundled_plugins', 'languages')
MANAGED_ROOT_FILES = ('main.py', 'check_deps.py', 'update_guard.py')
PROTECTED_DIRS = {'venv', 'python', '_internal', 'plugins', 'uploads', 'logs', '__pycache__', '.git', 'node_modules', '_quarantine', '_diag_backup'}
PROTECTED_DIR_GLOBS = ('stellio-data*',)
PROTECTED_FILE_GLOBS = ('*.db', '*.sqlite', '*.sqlite3', '*.log', '*.key', '*.pem', '*.pyc', '*.pyo', '*.bak', '*.tmp', '.host.json',
                        'settings*.json', 'module_check_ok.json', 'config*.json', '*.lock')
MAX_STALE = 300
QUARANTINE_DAYS = 30


def _sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def _rel(path, base):
    return os.path.relpath(path, base).replace(os.sep, '/')


def is_protected(rel):
    parts = rel.split('/')
    for p in parts[:-1]:
        if p in PROTECTED_DIRS or any(fnmatch.fnmatch(p, g) for g in PROTECTED_DIR_GLOBS):
            return True
    name = parts[-1]
    return any(fnmatch.fnmatch(name, g) for g in PROTECTED_FILE_GLOBS)


def iter_managed(base):
    """Chemins relatifs (avec /) de tous les fichiers situés dans les dossiers gérés, et des fichiers racine gérés."""
    for name in MANAGED_ROOT_FILES:
        if os.path.isfile(os.path.join(base, name)):
            yield name
    for top in MANAGED_DIRS:
        root = os.path.join(base, top)
        for cur, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in PROTECTED_DIRS and not any(fnmatch.fnmatch(d, g) for g in PROTECTED_DIR_GLOBS)]
            for f in files:
                yield _rel(os.path.join(cur, f), base)


def build_manifest(base, version):
    files = {}
    for rel in iter_managed(base):
        if is_protected(rel):
            continue
        files[rel] = _sha256(os.path.join(base, *rel.split('/')))
    return {'version': version, 'algo': 'sha256', 'files': dict(sorted(files.items()))}


def load_manifest(base):
    try:
        with open(os.path.join(base, MANIFEST), 'r', encoding='utf-8') as f:
            m = json.load(f)
        if isinstance(m, dict) and isinstance(m.get('files'), dict) and m.get('version'):
            return m
    except (OSError, ValueError):
        pass
    return None


def _cached_sha(path, cache):
    st = os.stat(path)
    key = [st.st_size, st.st_mtime_ns]
    hit = cache.get(path)
    if hit and hit[:2] == key:
        return hit[2]
    digest = _sha256(path)
    cache[path] = key + [digest]
    return digest


def scan(base, manifest, cache=None):
    """Compare l'installation au manifeste : {'stale': [...], 'missing': [...], 'modified': [...]}.
    `cache` (dict chemin -> [taille, date, empreinte]) évite de relire les fichiers inchangés."""
    cache = {} if cache is None else cache
    want = manifest['files']
    stale, missing, modified = [], [], []
    seen = set()
    for rel in iter_managed(base):
        if is_protected(rel):
            continue
        seen.add(rel)
        if rel not in want:
            stale.append(rel)
    for rel, digest in want.items():
        path = os.path.join(base, *rel.split('/'))
        if rel not in seen and not os.path.isfile(path):
            missing.append(rel)
        elif os.path.isfile(path):
            try:
                if _cached_sha(path, cache) != digest:
                    modified.append(rel)
            except OSError:
                modified.append(rel)
    return {'stale': sorted(stale), 'missing': sorted(missing), 'modified': sorted(modified)}


def quarantine(base, data_dir, rels, stamp=None):
    """Déplace les fichiers dans `<données>/_quarantine/<date>/` en gardant leur chemin ; retourne la liste de ceux déplacés."""
    stamp = stamp or time.strftime('%Y%m%d-%H%M%S')
    moved = []
    for rel in rels:
        src = os.path.join(base, *rel.split('/'))
        dst = os.path.join(data_dir, '_quarantine', stamp, *rel.split('/'))
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.move(src, dst)
            moved.append(rel)
        except OSError:
            continue
    return moved


def prune_empty_dirs(base):
    for top in MANAGED_DIRS:
        root = os.path.join(base, top)
        for cur, dirs, files in os.walk(root, topdown=False):
            if cur == root or os.path.basename(cur) in PROTECTED_DIRS:
                continue
            try:
                if not os.listdir(cur):
                    os.rmdir(cur)
            except OSError:
                pass


def purge_old_quarantine(data_dir, days=QUARANTINE_DAYS):
    root = os.path.join(data_dir, '_quarantine')
    if not os.path.isdir(root):
        return
    limit = time.time() - days * 86400
    for name in os.listdir(root):
        p = os.path.join(root, name)
        try:
            if os.path.getmtime(p) < limit:
                shutil.rmtree(p, ignore_errors=True)
        except OSError:
            pass


def repair_from_zip(base, data_dir, manifest, rels, zip_bytes, stamp=None):
    """Restaure `rels` depuis une archive patch : chaque fichier n'est copié que si son empreinte correspond au manifeste."""
    stamp = stamp or time.strftime('%Y%m%d-%H%M%S')
    want = manifest['files']
    fixed = []
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as z:
        names = {n.replace('\\', '/'): n for n in z.namelist() if not n.endswith('/')}
        for rel in rels:
            member = names.get(rel) or next((names[n] for n in names if n.endswith('/' + rel)), None)
            if not member:
                continue
            data = z.read(member)
            if hashlib.sha256(data).hexdigest() != want[rel]:
                continue
            dst = os.path.join(base, *rel.split('/'))
            if os.path.isfile(dst):
                quarantine(base, data_dir, [rel], stamp)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            tmp = dst + '.sync.tmp'
            with open(tmp, 'wb') as f:
                f.write(data)
            os.replace(tmp, dst)
            fixed.append(rel)
    return fixed


def report(base, manifest, cache=None):
    """Rapport détaillé fichier par fichier : liste de {'path','status','target'} triée.
    Statuts : ok, modified, missing, stale (à supprimer), moved (à déplacer : copie intacte présente ailleurs que prévu)."""
    cache = {} if cache is None else cache
    want = manifest['files']
    by_hash = {}
    for rel, digest in want.items():
        by_hash.setdefault(digest, []).append(rel)
    rows = []
    present = set()
    for rel in iter_managed(base):
        if is_protected(rel):
            continue
        present.add(rel)
        path = os.path.join(base, *rel.split('/'))
        try:
            digest = _cached_sha(path, cache)
        except OSError:
            digest = None
        if rel in want:
            rows.append({'path': rel, 'status': 'ok' if digest == want[rel] else 'modified', 'target': None})
            continue
        target = next((t for t in by_hash.get(digest, []) if not os.path.isfile(os.path.join(base, *t.split('/')))), None)
        rows.append({'path': rel, 'status': 'moved' if target else 'stale', 'target': target})
    moving_to = {r['target'] for r in rows if r['status'] == 'moved'}
    for rel in want:
        if rel not in present and rel not in moving_to and not os.path.isfile(os.path.join(base, *rel.split('/'))):
            rows.append({'path': rel, 'status': 'missing', 'target': None})
    order = {'moved': 0, 'stale': 1, 'modified': 2, 'missing': 3, 'ok': 4}
    rows.sort(key=lambda r: (order[r['status']], r['path']))
    return rows


def summarize(rows):
    out = {k: 0 for k in ('ok', 'modified', 'missing', 'stale', 'moved')}
    for r in rows:
        out[r['status']] += 1
    out['total'] = len(rows)
    out['defects'] = out['modified'] + out['missing'] + out['stale'] + out['moved']
    return out


def relocate(base, rows):
    """Déplace localement les fichiers intacts qui ne sont pas à leur place prévue ; retourne [(source, cible)]."""
    done = []
    for r in rows:
        if r['status'] != 'moved' or not r.get('target'):
            continue
        src = os.path.join(base, *r['path'].split('/'))
        dst = os.path.join(base, *r['target'].split('/'))
        if os.path.exists(dst):
            continue
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.move(src, dst)
            done.append((r['path'], r['target']))
        except OSError:
            continue
    return done


def repair_all(base, data_dir, manifest, fetch_zip, log=print):
    """Répare tous les défauts du rapport : déplace, met en quarantaine les fichiers en trop, restaure les fichiers manquants ou modifiés.
    Ne touche jamais aux dossiers/fichiers protégés (configuration, données). Retourne un dict de comptes et la liste des échecs."""
    stamp = time.strftime('%Y%m%d-%H%M%S')
    rows = report(base, manifest)
    moved = relocate(base, rows)
    for src, dst in moved:
        log(f"[SYNC] déplacé : {src} -> {dst}")
    stale = [r['path'] for r in rows if r['status'] == 'stale' or (r['status'] == 'moved' and r['path'] not in {m[0] for m in moved})]
    removed = quarantine(base, data_dir, stale, stamp)
    if removed:
        prune_empty_dirs(base)
        log(f"[SYNC] {len(removed)} fichier(s) en trop mis en quarantaine")
    todo = sorted(r['path'] for r in rows if r['status'] in ('modified', 'missing'))
    fixed = []
    if todo:
        try:
            data = fetch_zip()
        except Exception as e:
            log(f"[SYNC] archive de la version inaccessible : {e}")
            data = None
        if data:
            fixed = repair_from_zip(base, data_dir, manifest, todo, data, stamp)
    failed = [p for p in stale if p not in removed] + [p for p in todo if p not in fixed]
    return {'moved': len(moved), 'removed': len(removed), 'restored': len(fixed), 'failed': failed}


def _is_dev_tree(base):
    return os.path.exists(os.path.join(base, '.git')) or os.environ.get('STELLIO_NO_FILE_SYNC', '').strip().lower() in ('1', 'true', 'yes')


def sync_stale(base, data_dir, version, log=print):
    """Étape rapide et locale (avant le chargement des modules) : met en quarantaine les fichiers hors manifeste.
    Retourne {'stale': [...moved], 'missing': [...], 'modified': [...]} (missing/modified : à réparer ensuite) ou None si rien n'est fait."""
    if _is_dev_tree(base):
        return None
    manifest = load_manifest(base)
    if not manifest or str(manifest.get('version')) != str(version):
        return None
    cache_path = os.path.join(data_dir, 'install_sync_cache.json')
    cache = {}
    try:
        with open(cache_path, 'r', encoding='utf-8') as f:
            cache = json.load(f)
        if not isinstance(cache, dict):
            cache = {}
    except (OSError, ValueError):
        cache = {}
    res = scan(base, manifest, cache)
    try:
        os.makedirs(data_dir, exist_ok=True)
        with open(cache_path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(cache, f)
        os.replace(cache_path + '.tmp', cache_path)
    except OSError:
        pass
    total = max(1, len(manifest['files']))
    if len(res['stale']) > MAX_STALE or len(res['stale']) > total // 2:
        log(f"[SYNC] {len(res['stale'])} fichier(s) hors manifeste : trop pour être sûr, aucune suppression.")
        res['stale'] = []
        res['blocked'] = True
    rows = report(base, manifest, cache)
    relocated = relocate(base, rows)
    if relocated:
        log(f"[SYNC] {len(relocated)} fichier(s) remis à leur place : " + ', '.join(f"{a} -> {b}" for a, b in relocated[:8]))
        gone = {a for a, _ in relocated}
        res = scan(base, manifest, cache)
        res['stale'] = [p for p in res['stale'] if p not in gone]
    moved = quarantine(base, data_dir, res['stale'])
    if moved:
        prune_empty_dirs(base)
        log(f"[SYNC] {len(moved)} ancien(s) fichier(s) mis en quarantaine ({os.path.join(data_dir, '_quarantine')}) : " + ', '.join(moved[:12]) + (' …' if len(moved) > 12 else ''))
    purge_old_quarantine(data_dir)
    res['stale'] = moved
    res['manifest'] = manifest
    return res


def sync_repair(base, data_dir, res, fetch_zip, log=print):
    """Étape réseau (en arrière-plan) : restaure les fichiers manquants ou modifiés avec l'archive patch de la version courante."""
    todo = sorted(set(res.get('missing', [])) | set(res.get('modified', [])))
    if not todo:
        return []
    try:
        data = fetch_zip()
    except Exception as e:
        log(f"[SYNC] {len(todo)} fichier(s) à restaurer mais l'archive de la version est inaccessible : {e}")
        return []
    if not data:
        return []
    fixed = repair_from_zip(base, data_dir, res['manifest'], todo, data)
    log(f"[SYNC] {len(fixed)}/{len(todo)} fichier(s) restauré(s) depuis l'archive de la version")
    return fixed
