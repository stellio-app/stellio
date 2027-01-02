"""Génère manifest.json : version courante + empreinte SHA-256 de chaque fichier géré (voir modules/install_sync.py).

Usage : python tools/gen_manifest.py          écrit manifest.json
        python tools/gen_manifest.py --check  échoue si manifest.json n'est plus à jour
À relancer après toute modification des dossiers modules/, interface/, bundled_plugins/, languages/ ou des fichiers racine gérés.
"""
import fnmatch
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import install_sync  # noqa: E402


TREE_MANIFEST = 'tree-manifest.json'
TREE_SKIP_DIRS = {'.git', 'apk', 'venv', 'python', '_internal', 'plugins', 'uploads', 'logs', 'node_modules', '__pycache__',
                  '.pytest_cache', '.ruff_cache', '.mypy_cache', '_tmp_plugins_host_test', '_quarantine', 'test_nettoyage', 'test'}
TREE_SKIP_DIR_GLOBS = ('stellio-data*',)
TREE_SKIP_FILE_GLOBS = ('*.pyc', '*.pyo', '*.db', '*.log', '.DS_Store', TREE_MANIFEST, 'stellio_manager.bat', 'signer-et-publier.bat', '*.sig')


def build_tree(base, version):
    """Empreinte SHA-256 de tous les fichiers de l'arborescence livrée (utilisée par nettoyer_test.py)."""
    files = {}
    for cur, dirs, names in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in TREE_SKIP_DIRS and not any(fnmatch.fnmatch(d, g) for g in TREE_SKIP_DIR_GLOBS))
        for name in names:
            if any(fnmatch.fnmatch(name, g) for g in TREE_SKIP_FILE_GLOBS):
                continue
            path = os.path.join(cur, name)
            h = hashlib.sha256()
            with open(path, 'rb') as f:
                for chunk in iter(lambda: f.read(1 << 20), b''):
                    h.update(chunk)
            files[os.path.relpath(path, base).replace(os.sep, '/')] = h.hexdigest()
    return {'version': version, 'algo': 'sha256', 'files': dict(sorted(files.items()))}


def current_version():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    return re.search(r'^CURRENT_VERSION = "([^"]+)"', src, re.M).group(1)


def render(manifest):
    return json.dumps(manifest, ensure_ascii=False, indent=1, sort_keys=False) + '\n'


def main():
    version = current_version()
    manifest = install_sync.build_manifest(ROOT, version)
    text = render(manifest)
    path = os.path.join(ROOT, install_sync.MANIFEST)
    tree_path = os.path.join(ROOT, TREE_MANIFEST)
    if '--check' in sys.argv:
        try:
            ok = open(path, encoding='utf-8').read() == text
            ok = ok and open(tree_path, encoding='utf-8').read() == render(build_tree(ROOT, version))
        except OSError:
            ok = False
        print('manifest.json et tree-manifest.json à jour' if ok else 'manifest.json / tree-manifest.json PÉRIMÉ : lancez python tools/gen_manifest.py')
        return 0 if ok else 1
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    tree = build_tree(ROOT, version)
    with open(tree_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(render(tree))
    print(f"manifest.json : {len(manifest['files'])} fichiers (version {manifest['version']}) ; tree-manifest.json : {len(tree['files'])} fichiers")
    return 0


if __name__ == '__main__':
    sys.exit(main())
