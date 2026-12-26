"""Modules séparés de main.py (share_link, order_tracking, …) : branchement et services requis.
Les modules sont générés par tools/split_module.py ; chacun expose _REQUIRED, _ROUTES et init(globals())."""
import ast, importlib.util, os, re
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _discover():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    return sorted(set(re.findall(r'^(?:globals\(\)\.update\()?(\w+)\.init\(globals\(\)\)', src, re.M)))


def _hosted():
    """Modules des plugins intégrés (bundled_plugins/<id>/plugin.json → host.modules) : initialisés par plugin_host.init(globals())."""
    import json
    out = []
    base = os.path.join(ROOT, 'bundled_plugins')
    for pid in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        mf = os.path.join(base, pid, 'plugin.json')
        if os.path.isfile(mf):
            out += json.load(open(mf, encoding='utf-8'))['host']['modules']
    return sorted(out)


HOSTED = _hosted()
MODULES = sorted(set(_discover()) | set(HOSTED))


def _load(name):
    from conftest import mod_path
    spec = importlib.util.spec_from_file_location(name + '_under_test', mod_path(name))
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except ImportError as e:
        pytest.skip(f'{name} : dépendance manquante ({e})')
    return mod


def test_discovery_finds_every_split_module():
    assert {'print_session', 'share_link', 'order_tracking'} <= set(MODULES)


def test_modules_package_lists_every_module_file():
    """modules/__init__.py (ALL) = fichiers du dossier = modules branchés dans main.py."""
    files = sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, 'modules')) if f.endswith('.py') and f != '__init__.py' and not f.startswith('_'))
    spec = importlib.util.spec_from_file_location('modules_pkg_under_test', os.path.join(ROOT, 'modules', '__init__.py'))
    pkg = importlib.util.module_from_spec(spec); spec.loader.exec_module(pkg)
    helpers = sorted(f for f in files if not re.search(r'^def init\(', open(os.path.join(ROOT, 'modules', f + '.py'), encoding='utf-8').read(), re.M))
    for h in helpers:
        others = [open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()]
        others += [open(os.path.join(ROOT, 'modules', f + '.py'), encoding='utf-8').read() for f in files if f != h]
        assert any(re.search(r'(from modules import|from modules\.|import modules\.|^\s*from)\s*%s\b|from modules import[^\n]*\b%s\b|modules\.%s\b' % (h, h, h), src, re.M) for src in others), f"module utilitaire jamais importé : {h}"
    assert sorted(pkg.ALL) == files == sorted((set(MODULES) - set(HOSTED)) | set(helpers))


@pytest.mark.parametrize('name', MODULES)
def test_init_registers_every_route(name):
    flask = pytest.importorskip('flask')
    mod = _load(name)
    with pytest.raises(RuntimeError):
        mod.init({}, routes=False)
    app = flask.Flask('t')
    ns = {n: (lambda *a, **k: None) for n in mod._REQUIRED}
    ns['DATA_DIR'] = '/tmp'
    ns['_effective_cpu_count'] = lambda: 4
    ns.update(app=app, login_required=lambda f: f)
    mod.init(dict(ns, DATA_DIR='/tmp'))
    rules = {r.rule for r in app.url_map.iter_rules()}
    for rule, methods, fname, decos in mod._ROUTES:
        assert rule in rules, (name, rule)


@pytest.mark.parametrize('name', MODULES)
def test_main_provides_every_service_before_init(name, main_src):
    tree = ast.parse(main_src)
    key = 'plugin_host' if name in HOSTED else name
    call = next(n.lineno for n in tree.body if isinstance(n, ast.Expr) and f'{key}.init' in ast.get_source_segment(main_src, n))
    defined = set()

    def walk(nodes):
        for n in nodes:
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                defined.add(n.name)
            elif isinstance(n, ast.Assign):
                defined.update(t.id for t in n.targets if isinstance(t, ast.Name))
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                defined.update((a.asname or a.name).split('.')[0] for a in n.names)
            elif isinstance(n, (ast.Try, ast.If, ast.With, ast.For, ast.While)):
                for fld in ('body', 'orelse', 'finalbody'):
                    walk(getattr(n, fld, []))
                for h in getattr(n, 'handlers', []):
                    walk(h.body)

    walk([n for n in tree.body if n.lineno < call])
    if name in HOSTED:
        import conftest
        for h in HOSTED:
            for n in ast.parse(open(conftest.mod_path(h), encoding='utf-8').read()).body:
                if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == '_EXPORTS' for t in n.targets):
                    defined.update(e.value for e in n.value.elts)
    assert not [x for x in _load(name)._REQUIRED if x not in defined]


@pytest.mark.parametrize('name', MODULES)
def test_module_defines_no_route_decorator_left(name):
    """Les routes passent par _ROUTES : aucun @app.route ne doit rester dans le module (il n'y a pas d'app à l'import)."""
    assert '@app.route' not in open(__import__('conftest').mod_path(name), encoding='utf-8').read()
