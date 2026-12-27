"""Vérifie et nettoie l'intégralité du dossier test de Stellio d'après tree-manifest.json.

Chaque fichier du dossier est comparé à la liste de la version livrée :
- fichiers en trop (anciens modules, anciens plugins fournis, sauvegardes, fichiers isolés) : mis de côté
  dans un dossier horodaté hors du dossier test, rien n'est supprimé définitivement ;
- caches Python (__pycache__) et dossiers d'outils (.pytest_cache, .ruff_cache...) : supprimés ou mis de côté ;
- fichiers manquants ou différents de la version : seulement signalés, à recopier depuis le dépôt.
Les dossiers venv, python, plugins, uploads, logs, apk et stellio-data* ne sont jamais touchés.
"""
import fnmatch
import hashlib
import json
import os
import shutil
import sys
import time

SKIP_DIRS = {'.git', 'apk', 'venv', 'python', '_internal', 'plugins', 'uploads', 'logs', 'node_modules', '__pycache__',
             '.pytest_cache', '.ruff_cache', '.mypy_cache', '_tmp_plugins_host_test', '_quarantine', 'test_nettoyage'}
SKIP_DIR_GLOBS = ('stellio-data*',)
SKIP_FILE_GLOBS = ('*.pyc', '*.pyo', '*.db', '*.log', '.DS_Store', 'tree-manifest.json')
JUNK_ROOT_DIRS = ('.pytest_cache', '.ruff_cache', '.mypy_cache', '_tmp_plugins_host_test')
UNTOUCHED = ('venv', 'python', '_internal', 'plugins', 'uploads', 'logs', 'node_modules', '.git', 'apk')
MANAGED_DIRS = ('modules', 'interface', 'bundled_plugins', 'languages')
MANAGED_ROOT = ('main.py', 'check_deps.py', 'update_guard.py', 'manifest.json')
SHOW = 40


def say(text=''):
    print(text, flush=True)


def skipped_dir(name):
    return name in SKIP_DIRS or any(fnmatch.fnmatch(name, g) for g in SKIP_DIR_GLOBS)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def rel_of(path, base):
    return os.path.relpath(path, base).replace(os.sep, '/')


def read_json(path):
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError):
        return None
    if isinstance(data, dict) and isinstance(data.get('files'), dict):
        return data
    return None


def main_version(base):
    try:
        with open(os.path.join(base, 'main.py'), encoding='utf-8') as fh:
            for line in fh:
                if line.startswith('CURRENT_VERSION = '):
                    return line.split('=', 1)[1].strip().strip('"\'')
    except OSError:
        pass
    return ''


def collect(base):
    actual = {}
    pycache = []
    for cur, dirs, names in os.walk(base):
        for d in list(dirs):
            if d == '__pycache__' and rel_of(cur, base).split('/')[0] not in UNTOUCHED:
                pycache.append(os.path.join(cur, d))
        dirs[:] = [d for d in dirs if not skipped_dir(d)]
        for name in names:
            if any(fnmatch.fnmatch(name, g) for g in SKIP_FILE_GLOBS):
                continue
            actual[rel_of(os.path.join(cur, name), base)] = os.path.join(cur, name)
    return actual, pycache


def is_essential(rel):
    return rel in MANAGED_ROOT or rel.split('/')[0] in MANAGED_DIRS


def show(title, items, limit=SHOW):
    say('%s : %d' % (title, len(items)))
    for rel in items[:limit]:
        say('   - ' + rel)
    if len(items) > limit:
        say('   ... et %d autres' % (len(items) - limit))


def move_to(base, dest_root, rel):
    src = os.path.join(base, *rel.split('/'))
    dst = os.path.join(dest_root, *rel.split('/'))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.move(src, dst)


def prune_empty(base):
    for cur, dirs, names in os.walk(base, topdown=False):
        if cur == base:
            continue
        top = rel_of(cur, base).split('/')[0]
        if skipped_dir(top) or top in UNTOUCHED:
            continue
        try:
            if not os.listdir(cur):
                os.rmdir(cur)
        except OSError:
            pass


def main(argv):
    if len(argv) < 3:
        say('Usage : nettoyer_test.py <dossier test> <dossier de mise de côté>')
        return 2
    base = os.path.abspath(argv[1])
    spare = os.path.abspath(argv[2])
    if not os.path.isfile(os.path.join(base, 'main.py')):
        say('[X] main.py introuvable dans : ' + base)
        return 1
    tree = read_json(os.path.join(base, 'tree-manifest.json'))
    if not tree:
        say('[X] tree-manifest.json absent ou illisible dans le dossier test : impossible de verifier tout le dossier.')
        say('    Recopie tree-manifest.json (et manifest.json) depuis le depot de la meme version, puis relance.')
        return 1
    version = main_version(base)
    say('Version de main.py : %s | version de tree-manifest.json : %s' % (version or '?', tree.get('version')))
    if version and str(tree.get('version')) != version:
        say('[!] main.py et tree-manifest.json ne sont pas de la meme version : recopie-les depuis le meme depot.')
    say('Analyse de tout le dossier (empreintes de chaque fichier)...')
    want = tree['files']
    actual, pycache = collect(base)
    stale = sorted(r for r in actual if r not in want)
    missing = sorted(r for r in want if r not in actual)
    modified = []
    for rel, path in actual.items():
        if rel in want:
            try:
                if sha256(path) != want[rel]:
                    modified.append(rel)
            except OSError:
                modified.append(rel)
    modified.sort()
    junk_dirs = [d for d in JUNK_ROOT_DIRS if os.path.isdir(os.path.join(base, d))]
    ok_count = len(actual) - len(stale) - len(modified)
    say()
    say('Fichiers conformes a la version : %d sur %d attendus' % (ok_count, len(want)))
    say()
    show('Fichiers en trop (absents de la version, a mettre de cote)', stale)
    show('Dossiers d\'outils / de test inutiles', [d + '/' for d in junk_dirs])
    say('Caches Python (__pycache__) a supprimer : %d' % len(pycache))
    say()
    ess_missing = [r for r in missing if is_essential(r)]
    other_missing = [r for r in missing if not is_essential(r)]
    if ess_missing:
        show('[!] Fichiers ESSENTIELS manquants (a recopier depuis le depot)', ess_missing)
    if other_missing:
        show('[i] Autres fichiers de la version absents du dossier (docs, tests, outils : sans effet sur le fonctionnement)', other_missing, 10)
    if modified:
        show('[!] Fichiers DIFFERENTS de la version (ancienne copie ? a recopier depuis le depot)', modified)
    problems = bool(ess_missing or modified)
    if not (stale or junk_dirs or pycache):
        say('Rien a nettoyer : le dossier ne contient aucun fichier en trop.')
        say('Etat : ' + ('ATTENTION, des fichiers sont manquants ou differents (voir plus haut).' if problems else 'dossier conforme a la version.'))
        return 3 if problems else 0
    say('Les fichiers en trop seront deplaces dans :')
    say('   ' + spare)
    say('(rien n\'est efface definitivement, tu peux supprimer ce dossier ensuite ; les __pycache__ sont supprimes.)')
    say('Jamais touches : venv, python, plugins, uploads, logs, apk, stellio-data*.')
    say()
    try:
        answer = input('Lancer le nettoyage ? (O/N) : ').strip().lower()
    except EOFError:
        answer = 'n'
    if answer not in ('o', 'oui', 'y', 'yes'):
        say('Annule : rien n\'a ete modifie.')
        return 0
    dest_root = os.path.join(spare, time.strftime('%Y%m%d-%H%M%S'))
    moved = 0
    for rel in stale + junk_dirs:
        try:
            move_to(base, dest_root, rel)
            moved += 1
        except OSError as exc:
            say('   [!] non deplace : %s (%s)' % (rel, exc))
    removed = 0
    for p in pycache:
        shutil.rmtree(p, ignore_errors=True)
        removed += 1
    prune_empty(base)
    say()
    say('Termine : %d element(s) mis de cote, %d cache(s) __pycache__ supprime(s).' % (moved, removed))
    if moved:
        say('Mis de cote dans : ' + dest_root)
    if problems:
        say('[!] Pense a recopier les fichiers manquants/differents signales plus haut.')
        return 3
    say('Le dossier test est maintenant conforme a la version %s.' % tree.get('version'))
    return 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except (AttributeError, OSError):
        pass
    sys.exit(main(sys.argv))
