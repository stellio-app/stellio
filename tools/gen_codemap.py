"""Génère docs/CODEMAP.md (carte du code avec numéros de ligne exacts) à partir des sources.
À relancer avant chaque release : python tools/gen_codemap.py   (--check : échoue si docs/CODEMAP.md n'est plus à jour)."""
import ast
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'CODEMAP.md')


def read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8', errors='replace') as f:
        return f.read()


def nlines(rel):
    return read(rel).count('\n') + 1


def py_index(rel):
    src = read(rel)
    tree = ast.parse(src)
    out = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.append((node.lineno, 'def ' + node.name))
        elif isinstance(node, ast.ClassDef):
            out.append((node.lineno, 'class ' + node.name))
    return out, ast.get_docstring(tree) or ''


def routes_main():
    src = read('main.py')
    tree = ast.parse(src)
    rows = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for d in node.decorator_list:
                if isinstance(d, ast.Call) and getattr(d.func, 'attr', '') == 'route' and d.args and isinstance(d.args[0], ast.Constant):
                    methods = 'GET'
                    for kw in d.keywords:
                        if kw.arg == 'methods':
                            try:
                                methods = ','.join(ast.literal_eval(kw.value))
                            except Exception:
                                methods = '?'
                    rows.append((node.lineno, methods, d.args[0].value, node.name))
    return sorted(rows)


ROUTE_TUPLE = re.compile(r"""\(\s*['"](/[^'"]*)['"]\s*,\s*\[([^\]]*)\]""")


def module_routes(rel):
    found = []
    for m in ROUTE_TUPLE.finditer(read(rel)):
        found.append((m.group(1), re.sub(r"['\"\s]", '', m.group(2))))
    return found


def js_top_functions(rel):
    out = []
    for i, line in enumerate(read(rel).split('\n'), 1):
        m = re.match(r'^(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(', line)
        if m:
            out.append((i, m.group(1)))
            continue
        m = re.match(r'^window\.([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:function|\()', line)
        if m:
            out.append((i, 'window.' + m.group(1)))
    return out


def html_ids(rel):
    out = []
    for i, line in enumerate(read(rel).split('\n'), 1):
        for m in re.finditer(r'\bid="((?:page|modal)-[\w-]+)"', line):
            out.append((i, m.group(1)))
    return out


def first_line(doc):
    return (doc.strip().split('\n')[0] if doc else '').strip()


def version():
    m = re.search(r'^CURRENT_VERSION\s*=\s*"([^"]+)"', read('main.py'), re.M)
    return m.group(1) if m else '?'


def build():
    v = version()
    L = []
    w = L.append
    w(f'# CODEMAP — Stellio v{v}')
    w('')
    w('Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. '
      'L\'ancienne carte rédigée à la main (jusqu\'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.')
    w('')
    w('## 1. Vue d\'ensemble')
    w('')
    w('| Élément | Fichier | Lignes |')
    w('|---|---|---|')
    for label, rel in (('Serveur Flask (routes, base SQLite, services)', 'main.py'), ('Interface (une seule page)', 'interface/index.html'), ('Logique de l\'interface', 'interface/script.js'), ('Styles', 'interface/style.css')):
        w(f'| {label} | `{rel}` | {nlines(rel)} |')
    w('')
    w(f'- Version : `CURRENT_VERSION = "{v}"` (`main.py` l.{[i for i, l in enumerate(read("main.py").split(chr(10)), 1) if l.startswith("CURRENT_VERSION =")][0]}).')
    w('- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l\'id `modal-*`.')
    w('- Toutes les chaînes de l\'interface passent par l\'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).')
    w('')
    w('## 2. `main.py` — routes')
    w('')
    w('| Ligne | Méthodes | Chemin | Fonction |')
    w('|---|---|---|---|')
    for ln, me, path, fn in routes_main():
        w(f'| {ln} | {me} | `{path}` | `{fn}` |')
    w('')
    w('## 3. `main.py` — fonctions et classes de premier niveau')
    w('')
    idx, doc = py_index('main.py')
    w('```')
    for ln, name in idx:
        w(f'{ln:>6}  {name}')
    w('```')
    w('')
    w('## 4. `modules/` — modules Python séparés de `main.py`')
    w('')
    w('Chaque module expose `init(globals())`, appelé par `main.py` une fois ses services définis (voir `modules/__init__.py`).')
    w('')
    w('| Module | Lignes | Rôle | Routes déclarées |')
    w('|---|---|---|---|')
    for p in sorted(glob.glob(os.path.join(ROOT, 'modules', '*.py'))):
        rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
        if rel.endswith('__init__.py'):
            continue
        _, d = py_index(rel)
        rs = module_routes(rel)
        shown = ', '.join(f'`{r[0]}`' for r in rs[:4]) + (f' … (+{len(rs) - 4})' if len(rs) > 4 else '')
        w(f'| `{rel}` | {nlines(rel)} | {first_line(d)} | {shown or "—"} |')
    w('')
    w('## 5. `bundled_plugins/` — plugins intégrés')
    w('')
    w('| Dossier | Identifiant | Version | Nom | Fichiers Python |')
    w('|---|---|---|---|---|')
    for p in sorted(glob.glob(os.path.join(ROOT, 'bundled_plugins', '*', 'plugin.json'))):
        d = json.load(open(p, encoding='utf-8'))
        folder = os.path.basename(os.path.dirname(p))
        pys = sorted(os.path.basename(x) for x in glob.glob(os.path.join(os.path.dirname(p), '*.py')))
        name = d.get('name')
        if isinstance(name, dict):
            name = name.get('fr') or name.get('en') or ''
        w(f'| `bundled_plugins/{folder}/` | `{d.get("id", "")}` | {d.get("version", "")} | {name or ""} | {", ".join(f"`{x}`" for x in pys) or "—"} |')
    w('')
    w('## 6. `interface/` — fichiers du navigateur')
    w('')
    w('| Fichier | Lignes |')
    w('|---|---|')
    for p in sorted(glob.glob(os.path.join(ROOT, 'interface', '*'))):
        if os.path.isfile(p) and p.rsplit('.', 1)[-1] in ('js', 'css', 'html'):
            rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
            w(f'| `{rel}` | {nlines(rel)} |')
    w('')
    w('### Pages et fenêtres de `interface/index.html`')
    w('')
    w('```')
    for ln, i in html_ids('interface/index.html'):
        w(f'{ln:>6}  {i}')
    w('```')
    w('')
    w('### Fonctions de premier niveau de `interface/script.js`')
    w('')
    w('```')
    for ln, name in js_top_functions('interface/script.js'):
        w(f'{ln:>6}  {name}')
    w('```')
    w('')
    for rel in ('interface/management.js', 'interface/suite.js', 'interface/v113.js', 'interface/paged.js', 'interface/planning.js', 'interface/trace.js', 'interface/filament_tags.js'):
        if os.path.exists(os.path.join(ROOT, rel)):
            fns = js_top_functions(rel)
            w(f'### `{rel}` ({len(fns)} fonctions de premier niveau)')
            w('')
            w('```')
            for ln, name in fns:
                w(f'{ln:>6}  {name}')
            w('```')
            w('')
    w('## 7. Langues')
    w('')
    w('| Langue | Clés |')
    w('|---|---|')
    for p in sorted(glob.glob(os.path.join(ROOT, 'languages', '*.json'))):
        if os.path.basename(p)[:-5] not in ('fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh'):
            continue
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        if isinstance(d, dict):
            w(f'| `{os.path.basename(p)}` | {len(d)} |')
    w('')
    w('## 8. Autres dossiers')
    w('')
    notes = [('tests/', 'tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`)'), ('tools/', 'outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc)'),
             ('sdk/', 'SDK Python et JavaScript de l\'API publique'), ('browser-extension/', 'extension « Envoyer vers Stellio » (Chrome, Edge, Firefox)'), ('relay/', 'relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes'),
             ('apk-src/', 'application Android compagnon (Java)'), ('packaging/', 'lanceur et fichiers de construction des installateurs'), ('docs/', 'documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README)'),
             ('.github/', 'workflows de construction, de signature et de publication')]
    w('| Dossier | Contenu | Fichiers |')
    w('|---|---|---|')
    for d, desc in notes:
        n = sum(len([f for f in fs if not f.endswith('.pyc')]) for r, _, fs in os.walk(os.path.join(ROOT, d)) if '__pycache__' not in r) if os.path.isdir(os.path.join(ROOT, d)) else 0
        w(f'| `{d}` | {desc} | {n} |')
    w('')
    tests = sorted(glob.glob(os.path.join(ROOT, 'tests', 'test_*.py')))
    w(f'Tests : {len(tests)} fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).')
    w('')
    return '\n'.join(L)


def main():
    text = build()
    if '--check' in sys.argv:
        old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
        if old != text:
            print('docs/CODEMAP.md n\'est plus à jour : python tools/gen_codemap.py')
            return 1
        return 0
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(f'docs/CODEMAP.md écrit ({len(text.splitlines())} lignes)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
