"""Génère manifest.json : version courante + empreinte SHA-256 de chaque fichier géré (voir modules/install_sync.py).

Usage : python tools/gen_manifest.py          écrit manifest.json
        python tools/gen_manifest.py --check  échoue si manifest.json n'est plus à jour
À relancer après toute modification des dossiers modules/, interface/, bundled_plugins/, languages/ ou des fichiers racine gérés.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import install_sync  # noqa: E402


def current_version():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    return re.search(r'^CURRENT_VERSION = "([^"]+)"', src, re.M).group(1)


def render(manifest):
    return json.dumps(manifest, ensure_ascii=False, indent=1, sort_keys=False) + '\n'


def main():
    manifest = install_sync.build_manifest(ROOT, current_version())
    text = render(manifest)
    path = os.path.join(ROOT, install_sync.MANIFEST)
    if '--check' in sys.argv:
        try:
            ok = open(path, encoding='utf-8').read() == text
        except OSError:
            ok = False
        print('manifest.json à jour' if ok else 'manifest.json PÉRIMÉ : lancez python tools/gen_manifest.py')
        return 0 if ok else 1
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(f"manifest.json : {len(manifest['files'])} fichiers (version {manifest['version']})")
    return 0


if __name__ == '__main__':
    sys.exit(main())
