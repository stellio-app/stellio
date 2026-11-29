#!/usr/bin/env python3
"""Stellio — créer et empaqueter un plugin tiers (1.2.4). Bibliothèque standard seulement.

  python tools/plugin_new.py new  <id> [--kind events|page] [--name "Mon plugin"] [--author "Moi"] [--out dossier]
        crée un dépôt de plugin prêt à publier : plugin.json, main.py (ou page .html), README, LICENSE MIT,
        workflow GitHub qui fabrique l'archive à chaque release et affiche l'entrée à copier dans le catalogue.
  python tools/plugin_new.py pack <dossier> [--out archive.zip]
        contrôle le manifeste, fabrique l'archive .zip (2 Mo / 100 fichiers max) et affiche son sha256 + l'entrée de catalogue.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import zipfile

ID_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{1,39}$')
EVENTS = ('print.finished', 'print.failed', 'order.late', 'printer.overload')
PERMS = {'events', 'api:read', 'api:write', 'network', 'ui'}
MAX_ZIP, MAX_FILES = 2 * 1024 * 1024, 100
SKIP_DIRS = {'.git', '.github', '__pycache__', 'data', 'node_modules', '.venv'}

MAIN_EVENTS = '''"""{name} : reçoit l'évènement (JSON) sur l'entrée standard."""
import json, os, sys

payload = json.loads(sys.stdin.read() or "{{}}")
event, data = payload.get("event", ""), payload.get("data", {{}})
config = json.loads(os.environ.get("STELLIO_PLUGIN_CONFIG") or "{{}}")     # réglages saisis par l'utilisateur
folder = os.environ.get("STELLIO_PLUGIN_DATA") or "data"                    # seul dossier où le plugin peut écrire

print(f"{{event}}: {{(data.get('printer') or {{}}).get('name', '-')}} {{data.get('file', '')}}")
'''
PAGE_HTML = '''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name}</title>
<style>:root{{color-scheme:light dark}} body{{font:14px system-ui;margin:0;padding:16px}}</style></head>
<body><h2>{name}</h2><pre id="out">…</pre>
<script>
// Le pont `window.stellio` est fourni par Stellio dans le cadre isolé (lecture seule avec la permission api:read).
window.addEventListener('stellio-ready', async () => {{
  try {{ document.getElementById('out').textContent = JSON.stringify(await window.stellio.api('/api/ping', 'json'), null, 2); }}
  catch (e) {{ document.getElementById('out').textContent = String(e); }}
}});
</script></body></html>
'''
README = '''# {name}

Plugin pour [Stellio](https://github.com/stellio-app/stellio).

## Développement
1. `python tools/plugin_new.py pack .` (depuis le dépôt Stellio) fabrique `{id}-<version>.zip` et affiche l'entrée de catalogue.
2. Installer l'archive dans Stellio : **Plugins › Catalogue › Installer une archive**, puis accepter les permissions.

## Publication
1. Changer `version` dans `plugin.json`, créer un tag `v<version>` : le workflow GitHub joint l'archive à la release.
2. Proposer l'entrée affichée par le workflow dans le catalogue (`stellio-app/stellio-plugins`, voir son README).

Licence : MIT.
'''
LICENSE = '''MIT License

Copyright (c) {year} {author}

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
'''
WORKFLOW = '''name: Release du plugin
on:
  push:
    tags: ["v*"]
permissions:
  contents: write
jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Fabriquer l'archive
        id: pack
        run: |
          ID=$(python3 -c "import json;print(json.load(open('plugin.json'))['id'])")
          VER=$(python3 -c "import json;print(json.load(open('plugin.json'))['version'])")
          [ "v$VER" = "${GITHUB_REF_NAME}" ] || { echo "Le tag ${GITHUB_REF_NAME} ne correspond pas à la version $VER de plugin.json"; exit 1; }
          zip -r "$ID-$VER.zip" . -x ".git/*" ".github/*" "__pycache__/*" "data/*" "*.zip"
          SHA=$(sha256sum "$ID-$VER.zip" | cut -d' ' -f1)
          echo "zip=$ID-$VER.zip" >> "$GITHUB_OUTPUT"
          echo "### Entrée à proposer au catalogue" >> "$GITHUB_STEP_SUMMARY"
          echo '```json' >> "$GITHUB_STEP_SUMMARY"
          echo "{ \\"id\\": \\"$ID\\", \\"version\\": \\"$VER\\", \\"url\\": \\"https://github.com/${GITHUB_REPOSITORY}/releases/download/${GITHUB_REF_NAME}/$ID-$VER.zip\\", \\"sha256\\": \\"$SHA\\" }" >> "$GITHUB_STEP_SUMMARY"
          echo '```' >> "$GITHUB_STEP_SUMMARY"
      - uses: softprops/action-gh-release@v2
        with:
          files: ${{ steps.pack.outputs.zip }}
'''


def check_manifest(m):
    """Liste d'erreurs (vide si le manifeste est valable)."""
    err = []
    if not ID_RE.match(str(m.get('id') or '')):
        err.append("id invalide (minuscules, chiffres, - et _, 2 à 40 caractères)")
    if m.get('api') != 1:
        err.append('"api" doit valoir 1')
    if not str(m.get('name') or '').strip():
        err.append('"name" manquant')
    if not re.match(r'^\d+(\.\d+){0,3}([-+][\w.]+)?$', str(m.get('version') or '')):
        err.append('"version" invalide (ex. 1.0.0)')
    for e in m.get('events') or []:
        if e not in EVENTS:
            err.append(f'évènement inconnu : {e}')
    for p in m.get('permissions') or []:
        if p not in PERMS:
            err.append(f'permission inconnue : {p}')
    if 'host' in m:
        err.append('"host" est réservé aux plugins signés par l\'éditeur')
    if m.get('ui') is None and not (m.get('entry') or 'main.py').endswith('.py'):
        err.append('"entry" doit être un fichier .py')
    if m.get('ui') is not None and not str((m.get('ui') or {}).get('entry') or '').endswith('.html'):
        err.append('"ui.entry" doit être un fichier .html')
    return err


def cmd_new(a):
    pid = a.id.strip().lower()
    if not ID_RE.match(pid):
        sys.exit('Identifiant invalide : minuscules, chiffres, - et _, 2 à 40 caractères.')
    out = os.path.abspath(a.out or pid)
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f'Le dossier {out} existe déjà et n\'est pas vide.')
    name = a.name or pid.replace('-', ' ').replace('_', ' ').title()
    manifest = {'id': pid, 'name': name, 'version': '0.1.0', 'api': 1,
                'description': {'fr': 'Décrivez votre plugin.', 'en': 'Describe your plugin.'}, 'author': a.author}
    if a.kind == 'page':
        manifest.update({'permissions': ['ui', 'api:read'], 'ui': {'title': name[:40], 'icon': 'fa-puzzle-piece', 'entry': 'page.html'}})
        files = {'page.html': PAGE_HTML.format(name=name)}
    else:
        manifest.update({'entry': 'main.py', 'events': ['print.finished', 'print.failed'], 'permissions': ['events']})
        files = {'main.py': MAIN_EVENTS.format(name=name)}
    import datetime
    files.update({'plugin.json': json.dumps(manifest, ensure_ascii=False, indent=2) + '\n',
                  'README.md': README.format(name=name, id=pid),
                  'LICENSE': LICENSE.format(year=datetime.date.today().year, author=a.author),
                  '.gitignore': '__pycache__/\ndata/\n*.zip\n',
                  '.github/workflows/release.yml': WORKFLOW})
    for rel, content in files.items():
        p = os.path.join(out, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)
    print(f'Plugin « {name} » créé dans {out}')
    print(f'Étape suivante : python tools/plugin_new.py pack "{out}"')


def cmd_pack(a):
    src = os.path.abspath(a.dir)
    try:
        m = json.load(open(os.path.join(src, 'plugin.json'), encoding='utf-8'))
    except Exception as e:
        sys.exit(f'plugin.json illisible : {e}')
    errs = check_manifest(m)
    if errs:
        sys.exit('Manifeste invalide :\n  - ' + '\n  - '.join(errs))
    out = os.path.abspath(a.out or f"{m['id']}-{m['version']}.zip")
    names = []
    for root, dirs, fs in os.walk(src):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(fs):
            full = os.path.join(root, f)
            if f.endswith('.zip') or full == out:
                continue
            names.append((full, os.path.relpath(full, src).replace(os.sep, '/')))
    if len(names) > MAX_FILES:
        sys.exit(f'Trop de fichiers ({len(names)} > {MAX_FILES}).')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for full, rel in names:
            z.write(full, rel)
    size = os.path.getsize(out)
    if size > MAX_ZIP:
        os.remove(out)
        sys.exit(f'Archive trop lourde ({size} octets > {MAX_ZIP}).')
    sha = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    print(f'Archive : {out} ({size} octets, {len(names)} fichiers)\nsha256  : {sha}\n')
    print('Entrée à proposer au catalogue (remplacez l\'url par celle de votre release) :')
    print(json.dumps({'id': m['id'], 'name': m['name'], 'version': m['version'], 'author': m.get('author', ''),
                      'description': m.get('description') if isinstance(m.get('description'), dict) else {'en': str(m.get('description') or '')},
                      'url': f"https://github.com/<vous>/<depot>/releases/download/v{m['version']}/{os.path.basename(out)}",
                      'sha256': sha, 'permissions': m.get('permissions', [])}, ensure_ascii=False, indent=2))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('new'); n.add_argument('id'); n.add_argument('--kind', choices=('events', 'page'), default='events')
    n.add_argument('--name'); n.add_argument('--author', default='Votre nom'); n.add_argument('--out')
    p = sub.add_parser('pack'); p.add_argument('dir'); p.add_argument('--out')
    a = ap.parse_args(argv)
    (cmd_new if a.cmd == 'new' else cmd_pack)(a)


if __name__ == '__main__':
    main()
