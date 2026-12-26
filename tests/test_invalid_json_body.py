"""v1.4.8 (audit D-01) : un corps JSON absent, nul, de mauvais type ou mal formé ne doit jamais provoquer d'erreur 500."""
import os
import re
import subprocess
import sys
import pytest

from conftest import boot_main
from test_api_behavior import USER, _csrf, _url

CHILD = bool(os.environ.get('STELLIO_JSON_CHILD'))
only_child = pytest.mark.skipif(not CHILD, reason="exécuté dans un processus propre par test_dans_un_processus_propre")

SKIP_WORDS = ('quit', 'restart', 'shutdown', 'update/install', 'update/download', 'backup/restore', 'factory',
              'native', 'wipe', 'purge', 'reset-all', 'logout', 'open-folder', 'open_folder', 'reveal', 'launch', 'exit')
BODIES = (
    ('null', 'application/json'),
    ('[]', 'application/json'),
    ('"texte"', 'application/json'),
    ('12', 'application/json'),
    ('{"path":123,"file_path":[],"id":["a"],"name":null,"username":5,"password":[]}', 'application/json'),
    ('{"incomplet":', 'application/json'),
    ('', 'application/json'),
    ('x=1', 'application/x-www-form-urlencoded'),
)


def _write_routes(app):
    for r in app.url_map.iter_rules():
        if not r.rule.startswith('/api/'):
            continue
        if any(w in r.rule for w in SKIP_WORDS):
            continue
        for m in sorted(r.methods & {'POST', 'PUT', 'PATCH', 'DELETE'}):
            yield m, r.rule


@pytest.fixture(scope='module')
def stellio_app():
    app = boot_main()['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    return app


@pytest.fixture(scope='module')
def logged(stellio_app):
    c = stellio_app.test_client()
    r = c.post('/api/auth/register', json=USER)
    if r.status_code == 409:
        r = c.post('/api/auth/login', json={'username': USER['username'], 'password': USER['password']})
    assert r.status_code == 200, r.get_data()
    return c


@only_child
def test_aucune_route_n_repond_500_sur_corps_invalide(stellio_app, logged):
    fails = {}
    anon = stellio_app.test_client()
    for method, rule in _write_routes(stellio_app):
        for client in (logged, anon):
            hdr = _csrf(client)
            for body, ctype in BODIES:
                try:
                    r = client.open(_url(rule), method=method, data=body, headers=dict(hdr, **{'Content-Type': ctype}))
                except Exception as e:
                    fails.setdefault((method, rule), set()).add(f'exception {type(e).__name__}')
                    continue
                if r.status_code == 500:
                    fails.setdefault((method, rule), set()).add(f'{r.status_code} <{body[:16]}>')
    assert not fails, '\n'.join(f'{m} {u} : {sorted(v)[:2]}' for (m, u), v in sorted(fails.items()))


@only_child
@pytest.mark.parametrize('route', ['/api/auth/login', '/api/auth/reset-with-recovery', '/api/auth/register'])
@pytest.mark.parametrize('body', ['null', '[]', '"x"', '7', '{"incomplet":'])
def test_routes_publiques_repondent_400(stellio_app, route, body):
    c = stellio_app.test_client()
    r = c.post(route, data=body, headers=dict(_csrf(c), **{'Content-Type': 'application/json'}))
    assert r.status_code == 400, (route, body, r.status_code)


@only_child
def test_type_de_champ_impossible_repond_400(stellio_app, logged):
    r = logged.post('/api/files/delete', json={'path': 123}, headers=_csrf(logged))
    assert r.status_code == 400
    r = logged.post('/api/journal/undo', json={'id': [1]}, headers=_csrf(logged))
    assert r.status_code == 400


@only_child
def test_corps_valide_toujours_accepte(stellio_app, logged):
    r = logged.post('/api/files/delete', json={'path': ''}, headers=_csrf(logged))
    assert r.status_code == 400
    assert 'Champ' not in r.get_data(as_text=True)


def test_dans_un_processus_propre():
    """Les tests dynamiques tournent dans un processus séparé : d'autres tests modifient l'état global des modules (schémas, dossiers de données)."""
    env = dict(os.environ, STELLIO_JSON_CHILD='1')
    r = subprocess.run([sys.executable, '-m', 'pytest', os.path.abspath(__file__), '-q', '-p', 'no:cacheprovider', '-k', 'not processus_propre'],
                       env=env, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, (r.stdout or '')[-3000:]
