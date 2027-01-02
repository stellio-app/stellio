"""1.5.2 — modèles et historique communs aux plugins : routes /api/plugin-projects/<id>, stockage hors bibliothèque, garde de sortie de l'interface."""
import importlib.util, logging, os, re
import pytest
flask = pytest.importorskip('flask')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _client(tmp_path, role='owner', uid=1):
    spec = importlib.util.spec_from_file_location('plugins_pp', os.path.join(ROOT, 'modules', 'plugins.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    app = flask.Flask(__name__)
    app.secret_key = 'x'

    @app.before_request
    def _u():
        flask.session['user_id'] = uid
        flask.session['role'] = role
    ns = dict(DATA_DIR=str(tmp_path), app=app, app_logger=logging.getLogger('t'), get_db=lambda: None, jsonify=flask.jsonify, login_required=lambda f: f, request=flask.request, session=flask.session)
    m.init(ns)
    return app.test_client(), m


def test_enregistrer_recharger_supprimer(tmp_path):
    c, _ = _client(tmp_path)
    r = c.post('/api/plugin-projects/keychain/save', json={'kind': 'saved', 'name': 'Mon modèle', 'summary': 'résumé', 'state': {'dom': {'a': '1'}, 'x': {}}})
    assert r.status_code == 200
    pid = r.get_json()['id']
    lst = c.get('/api/plugin-projects/keychain').get_json()
    assert [m['id'] for m in lst['saved']] == [pid] and lst['history'] == []
    assert c.post('/api/plugin-projects/keychain/load', json={'kind': 'saved', 'id': pid}).get_json()['state']['dom']['a'] == '1'
    r2 = c.post('/api/plugin-projects/keychain/save', json={'kind': 'saved', 'name': 'Renommé', 'id': pid, 'state': {'dom': {'a': '2'}}}).get_json()
    assert r2['id'] == pid and len(c.get('/api/plugin-projects/keychain').get_json()['saved']) == 1
    assert c.post('/api/plugin-projects/keychain/delete', json={'kind': 'saved', 'id': pid}).status_code == 200
    assert c.get('/api/plugin-projects/keychain').get_json()['saved'] == []


def test_historique_plafonne_a_30(tmp_path):
    c, m = _client(tmp_path)
    for i in range(m.PROJ_HISTORY_MAX + 5):
        assert c.post('/api/plugin-projects/svg-print/save', json={'kind': 'history', 'name': f'h{i}', 'state': {'i': i}}).status_code == 200
    assert len(c.get('/api/plugin-projects/svg-print').get_json()['history']) == m.PROJ_HISTORY_MAX
    assert c.post('/api/plugin-projects/svg-print/delete', json={'kind': 'history', 'all': True}).status_code == 200
    assert c.get('/api/plugin-projects/svg-print').get_json()['history'] == []


def test_stockage_hors_bibliotheque_et_par_utilisateur(tmp_path):
    c1, _ = _client(tmp_path, uid=1)
    c2, _ = _client(tmp_path, uid=2)
    pid = c1.post('/api/plugin-projects/keychain/save', json={'kind': 'saved', 'name': 'A', 'state': {'k': 1}}).get_json()['id']
    assert os.path.isfile(tmp_path / 'plugin-projects' / 'keychain' / '1' / 'saved' / f'{pid}.json')
    assert c2.get('/api/plugin-projects/keychain').get_json()['saved'] == []
    assert c2.post('/api/plugin-projects/keychain/load', json={'kind': 'saved', 'id': pid}).status_code == 404


def test_entrees_invalides_et_lecteur_refuse(tmp_path):
    c, _ = _client(tmp_path)
    assert c.post('/api/plugin-projects/keychain/save', json={'kind': 'saved', 'state': 'pas un objet'}).status_code == 400
    assert c.post('/api/plugin-projects/keychain/save', data='pas du json', content_type='application/json').status_code == 400
    assert c.post('/api/plugin-projects/keychain/load', json={'kind': 'saved', 'id': '../../etc/passwd'}).status_code == 400
    assert c.post('/api/plugin-projects/keychain/delete', json={'kind': 'saved', 'id': '../x'}).status_code == 400
    assert c.get('/api/plugin-projects/..%2Fetc').status_code in (400, 404)
    assert c.get('/api/plugin-projects/BAD_ID').status_code == 400
    v, _ = _client(tmp_path, role='viewer')
    assert v.get('/api/plugin-projects/keychain').status_code == 403
    assert v.post('/api/plugin-projects/keychain/save', json={'kind': 'saved', 'state': {}}).status_code == 403


def test_interface_garde_de_sortie_et_portee_du_plugin():
    js = open(os.path.join(ROOT, 'interface', 'suite.js'), encoding='utf-8').read()
    assert 'stellio.collect' in js and 'stellio.collected' in js and 'pvLeaveGuard' in js and 'beforeunload' in js
    assert re.search(r"path === '/api/plugin-projects/' \+ pl\.id", js)
    assert "path.startsWith('/api/plugin-projects/') && !projOwn" in js
