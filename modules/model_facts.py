"""Stellio — faits sur chaque modèle (1.4.5).

Pour chaque modèle 3D de la bibliothèque (STL, OBJ, 3MF, PLY, OFF de moins de 60 Mo), un index construit en tâche de fond (job_manager) retient :
dimensions (mm), nombre de triangles, nombre de couleurs, temps d'impression estimé (même formule que l'analyse du fichier), slicer d'origine d'un
3MF (Bambu Studio, OrcaSlicer, PrusaSlicer, Cura…) et problèmes de maillage (non étanche, normales inversées, triangles dégénérés).
Ces faits alimentent les filtres de la bibliothèque, les règles d'auto-organisation et l'avertissement « ce slicer perdrait les couleurs ».
Table `model_facts` (une ligne par fichier, invalidée si la date ou la taille change). Rien n'est écrit dans les fichiers.
"""
import os
import re
import time
import zipfile

_REQUIRED = (
    '_is_path_within_sources',
    'app',
    'app_logger',
    'get_db',
    'jsonify',
    'login_required',
    'request',
    'session',
)
_OPTIONAL = ('_read_cache_json_safe', '_resolve_3mf_plate_mesh')
_OVERRIDABLE = ('os', 'time')

_MAIN = {}
_is_path_within_sources = None
app = None
app_logger = None
get_db = None
jsonify = None
login_required = None
request = None
session = None
_read_cache_json_safe = None
_resolve_3mf_plate_mesh = None

MESH_EXT = ('.stl', '.obj', '.3mf', '.ply', '.off')
MAX_BYTES = 60 * 1024 * 1024
MAX_INDEX = 20000
FLOW_MM3_S = 10.0
SLICER_NAMES = ('bambustudio', 'orcaslicer', 'snapmakerorca', 'sovolslicer', 'prusaslicer', 'superslicer', 'cura')
PAINT_FAMILY = ('bambustudio', 'orcaslicer', 'snapmakerorca', 'sovolslicer')
ISSUE_CODES = ('not_watertight', 'inverted', 'degenerate')


def _ensure(conn):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS model_facts (user_id INTEGER NOT NULL, path TEXT NOT NULL, mtime REAL, size INTEGER,
            dx REAL, dy REAL, dz REAL, tris INTEGER, n_colors INTEGER, est_seconds INTEGER, slicer TEXT, issues TEXT, ms INTEGER, at REAL,
            PRIMARY KEY (user_id, path));
        CREATE TABLE IF NOT EXISTS model_facts_skip (user_id INTEGER NOT NULL, path TEXT NOT NULL, mtime REAL, size INTEGER, reason TEXT,
            PRIMARY KEY (user_id, path));
    """)


def _norm(p):
    return str(p or '').replace('\\', '/')


def slicer_from_text(app_name, names=()):
    """Identifiant du slicer d'origine d'après la balise « Application » et les fichiers du 3MF ; '' si inconnu."""
    a = re.sub(r'[^a-z0-9]', '', str(app_name or '').lower())
    for key, sid in (('snapmakerorca', 'snapmakerorca'), ('sovol', 'sovolslicer'), ('bambustudio', 'bambustudio'), ('orcaslicer', 'orcaslicer'),
                     ('superslicer', 'superslicer'), ('prusaslicer', 'prusaslicer'), ('slic3r', 'prusaslicer'), ('cura', 'cura')):
        if key in a:
            return sid
    low = {n.lower() for n in names}
    if 'metadata/slic3r_pe.config' in low:
        return 'prusaslicer'
    if 'metadata/project_settings.config' in low:
        return 'bambustudio' if any(n.startswith('metadata/plate_') for n in low) else 'orcaslicer'
    if any('cura' in n for n in low):
        return 'cura'
    return ''


def slicer_of_3mf(path):
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            head = b''
            if '3D/3dmodel.model' in names:
                with z.open('3D/3dmodel.model') as f:
                    head = f.read(262144)
        m = re.search(rb'<metadata[^>]*name="Application"[^>]*>([^<]*)<', head)
        return slicer_from_text(m.group(1).decode('utf-8', 'ignore') if m else '', names)
    except Exception:
        return ''


def _count_colors(path, mesh):
    import numpy as np
    rgb = None
    if path.lower().endswith('.3mf') and _resolve_3mf_plate_mesh is not None:
        try:
            m = _resolve_3mf_plate_mesh(path, None, True, None)
            rgb = m.metadata.get('stellio_face_rgb') if m is not None and hasattr(m, 'metadata') else None
        except Exception:
            rgb = None
    if rgb is None:
        try:
            vis = mesh.visual
            if getattr(vis, 'kind', None) in ('face', 'vertex'):
                rgb = (vis.face_colors if vis.kind == 'face' else vis.vertex_colors)[:, :3]
        except Exception:
            rgb = None
    if rgb is None or not len(rgb):
        return 1
    q = (np.asarray(rgb, dtype=np.int64)[:, :3] >> 3)
    key = q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]
    _u, counts = np.unique(key, return_counts=True)
    return int(max(1, (counts >= max(1, 0.01 * len(key))).sum()))


def compute_file(path):
    import numpy as np
    import trimesh
    if os.path.splitext(path)[1].lower() not in MESH_EXT or os.path.getsize(path) > MAX_BYTES:
        raise ValueError('Fichier non indexable.')
    m = trimesh.load(path, force='mesh')
    if m is None or len(m.faces) == 0:
        raise ValueError('Maillage vide.')
    dims = m.bounds[1] - m.bounds[0]
    vol = abs(float(m.volume)) if m.is_volume or m.volume else 0.0
    tris = int(len(m.faces))
    secs = int(vol / FLOW_MM3_S * (1 + tris / 100000)) if vol > 0 else 0
    issues = []
    if not m.is_watertight:
        issues.append('not_watertight')
    elif float(m.volume) < 0:
        issues.append('inverted')
    try:
        if int((m.area_faces < 1e-9).sum()):
            issues.append('degenerate')
    except Exception:
        pass
    return {'dx': round(float(dims[0]), 2), 'dy': round(float(dims[1]), 2), 'dz': round(float(dims[2]), 2), 'tris': tris,
            'n_colors': _count_colors(path, m), 'est_seconds': secs,
            'slicer': slicer_of_3mf(path) if path.lower().endswith('.3mf') else '', 'issues': ','.join(issues)}


def library_files(uid):
    data = _read_cache_json_safe() if _read_cache_json_safe else None
    out = []
    for f in (data or {}).get('files', []):
        p = f.get('path') or ''
        if os.path.splitext(p)[1].lower() in MESH_EXT and _is_path_within_sources(p, uid):
            out.append({'path': p, 'mtime': f.get('mtime') or 0, 'size': f.get('size') or 0})
    return out[:MAX_INDEX]


def build_index(ctx, uid):
    """Tâche de fond : calcule les faits des modèles nouveaux ou modifiés. Retourne un résumé."""
    files = library_files(uid)
    conn = get_db()
    done = skipped = failed = 0
    try:
        _ensure(conn)
        known = {r['path']: (r['mtime'], r['size']) for r in conn.execute("SELECT path, mtime, size FROM model_facts WHERE user_id = ?", (uid,)).fetchall()}
        skip = {r['path']: (r['mtime'], r['size']) for r in conn.execute("SELECT path, mtime, size FROM model_facts_skip WHERE user_id = ?", (uid,)).fetchall()}
        for i, f in enumerate(files):
            ctx.progress(i, len(files), os.path.basename(f['path']))
            key = _norm(f['path'])
            if known.get(key) == (f['mtime'], f['size']) or skip.get(key) == (f['mtime'], f['size']):
                skipped += 1
                continue
            t0 = time.time()
            try:
                d = compute_file(f['path'])
            except Exception as e:
                failed += 1
                conn.execute("INSERT OR REPLACE INTO model_facts_skip (user_id, path, mtime, size, reason) VALUES (?,?,?,?,?)",
                             (uid, key, f['mtime'], f['size'], str(e)[:200]))
                conn.commit()
                continue
            conn.execute("DELETE FROM model_facts_skip WHERE user_id = ? AND path = ?", (uid, key))
            conn.execute("INSERT OR REPLACE INTO model_facts (user_id, path, mtime, size, dx, dy, dz, tris, n_colors, est_seconds, slicer, issues, ms, at) "
                         "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                         (uid, key, f['mtime'], f['size'], d['dx'], d['dy'], d['dz'], d['tris'], d['n_colors'], d['est_seconds'], d['slicer'], d['issues'],
                          int((time.time() - t0) * 1000), time.time()))
            conn.commit()
            done += 1
        live = {_norm(f['path']) for f in files}
        for p in list(known):
            if p not in live:
                conn.execute("DELETE FROM model_facts WHERE user_id = ? AND path = ?", (uid, p))
        for p in list(skip):
            if p not in live:
                conn.execute("DELETE FROM model_facts_skip WHERE user_id = ? AND path = ?", (uid, p))
        conn.commit()
    finally:
        conn.close()
    _CACHE.pop(uid, None)
    return {'indexed': done, 'unchanged': skipped, 'failed': failed, 'total': len(files)}


_CACHE = {}


def facts_map(uid, ttl=15.0):
    """{chemin normalisé: faits} de l'utilisateur (cache de quelques secondes)."""
    hit = _CACHE.get(uid)
    if hit and time.time() - hit[0] < ttl:
        return hit[1]
    conn = get_db()
    try:
        _ensure(conn)
        rows = conn.execute("SELECT path, dx, dy, dz, tris, n_colors, est_seconds, slicer, issues FROM model_facts WHERE user_id = ?", (uid,)).fetchall()
    finally:
        conn.close()
    out = {r['path']: {'dim_x': r['dx'], 'dim_y': r['dy'], 'dim_z': r['dz'], 'tris': r['tris'], 'n_colors': r['n_colors'],
                       'est_min': round((r['est_seconds'] or 0) / 60.0, 1), 'slicer_origin': r['slicer'] or '',
                       'mesh_issues': [x for x in (r['issues'] or '').split(',') if x]} for r in rows}
    _CACHE[uid] = (time.time(), out)
    return out


def attach_facts(files, uid):
    """Ajoute dim_x/y/z, tris, n_colors, est_min, slicer_origin et mesh_issues aux fichiers de la liste (sans erreur si l'index manque)."""
    try:
        fm = facts_map(uid)
    except Exception as e:
        if app_logger:
            app_logger.info(f"[Faits] index illisible : {e}")
        return files
    if not fm:
        return files
    for f in files:
        d = fm.get(_norm(f.get('path')))
        if d:
            f.update(d)
    return files


def slicer_warnings(origin, colors, target, ext=''):
    """Avertissements si on ouvre un modèle dans `target` : ['colors_lost', 'settings_lost']."""
    out = []
    if ext.lower() == '.3mf':
        multi = (colors or 1) > 1
        if multi and target not in PAINT_FAMILY and origin in PAINT_FAMILY:
            out.append('colors_lost')
        elif multi and target == 'cura':
            out.append('colors_lost')
        if origin and origin != target and not (origin in PAINT_FAMILY and target in PAINT_FAMILY):
            out.append('settings_lost')
    return out


def _no_viewer():
    if session.get('role') == 'viewer':
        return jsonify({'error': 'Réservé au compte propriétaire.', 'code': 'viewer_forbidden'}), 403
    return None


def status(conn, uid, total):
    _ensure(conn)
    r = conn.execute("SELECT COUNT(*) AS n, COALESCE(AVG(ms),0) AS avg_ms FROM model_facts WHERE user_id = ?", (uid,)).fetchone()
    skipped = conn.execute("SELECT COUNT(*) FROM model_facts_skip WHERE user_id = ?", (uid,)).fetchone()[0]
    left = max(0, total - r['n'] - skipped)
    return {'indexed': r['n'], 'total': total, 'missing': left, 'skipped': skipped, 'avg_ms_per_model': round(r['avg_ms']),
            'estimated_seconds_left': round(left * r['avg_ms'] / 1000) if r['avg_ms'] else None}


def api_facts_status():
    r = _no_viewer()
    if r:
        return r
    uid = session['user_id']
    conn = get_db()
    try:
        return jsonify(status(conn, uid, len(library_files(uid))))
    finally:
        conn.close()


def api_facts_build():
    r = _no_viewer()
    if r:
        return r
    uid = session['user_id']
    try:
        from modules import job_manager
        job = job_manager.submit('Faits des modèles', build_index, owner=uid, kind='model_facts', args=(uid,))
        return jsonify({'job_id': job.id}), 202
    except ImportError:
        return jsonify({'error': 'Gestionnaire de tâches indisponible.'}), 503


def api_facts_slicer_check():
    uid = session['user_id']
    path = (request.args.get('path') or '').strip()
    target = re.sub(r'[^a-z0-9]', '', (request.args.get('slicer') or '').lower())
    if not path or not _is_path_within_sources(path, uid):
        return jsonify({'error': 'Fichier introuvable.'}), 404
    d = facts_map(uid).get(_norm(path)) or {}
    origin = d.get('slicer_origin') or (slicer_of_3mf(path) if path.lower().endswith('.3mf') else '')
    colors = d.get('n_colors', 1)
    return jsonify({'origin': origin, 'n_colors': colors, 'target': target,
                    'warnings': slicer_warnings(origin, colors, target, os.path.splitext(path)[1])})


_ROUTES = (
    ('/api/facts/status', ['GET'], 'api_facts_status', ('login_required', )),
    ('/api/facts/build', ['POST'], 'api_facts_build', ('login_required', )),
    ('/api/facts/slicer-check', ['GET'], 'api_facts_slicer_check', ('login_required', )),
)


def init(ns, routes=True):
    """Reçoit les services de main.py (dict des globals) et enregistre les routes Flask."""
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"{__name__}.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL + _OVERRIDABLE:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = eval(d, g)(view)
            g['app'].add_url_rule(rule, endpoint=fname, view_func=view, methods=methods)
    return {}
