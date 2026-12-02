"""Stellio 1.2.4 : fédération minimale, outil de création de plugins, exemple comptable."""
import importlib.util
import json
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import federation as fed  # noqa: E402


def _load_tool():
    spec = importlib.util.spec_from_file_location('plugin_new', os.path.join(ROOT, 'tools', 'plugin_new.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ── fédération : fonctions pures ──
def test_sign_and_verify_roundtrip():
    priv, pub = fed.new_keypair()
    doc = fed.sign_payload({'version': 1, 'items': []}, priv, pub)
    payload, key = fed.verify_feed(doc)
    assert key == pub and payload['items'] == []


def test_tampered_feed_rejected():
    priv, pub = fed.new_keypair()
    doc = fed.sign_payload({'version': 1, 'items': []}, priv, pub)
    doc['payload']['items'].append({'id': 'x'})
    with pytest.raises(ValueError, match='signature'):
        fed.verify_feed(doc)


def test_changed_key_rejected():
    p1, k1 = fed.new_keypair()
    p2, k2 = fed.new_keypair()
    doc = fed.sign_payload({'version': 1, 'items': []}, p2, k2)
    with pytest.raises(ValueError, match='clé'):
        fed.verify_feed(doc, pinned_pubkey=k1)


def test_feed_has_no_paths_and_no_unshared():
    files = [{'path': '/home/u/secret/a.stl', 'type': 'stl', 'size': 5, 'mtime': 1, 'has_thumb': True},
             {'path': '/home/u/private/b.stl', 'type': 'stl'}]
    f = fed.build_feed(files, ['/home/u/secret/a.stl'], 'Atelier', '1.2.4', share_thumbs=False)
    assert len(f['items']) == 1 and f['items'][0]['name'] == 'a.stl'
    blob = json.dumps(f)
    assert '/home/u' not in blob and 'secret' not in blob and 'thumb' not in f['items'][0]
    g = fed.build_feed(files, ['/home/u/secret/a.stl'], 'Atelier', '1.2.4', share_thumbs=True)
    assert g['items'][0]['thumb'].startswith('/api/federation/thumb/')


@pytest.mark.parametrize('url', ['ftp://x.org/a', 'http://example.org/a', 'https://user:pw@example.org/', 'https://', 'javascript:alert(1)'])
def test_url_scheme_rules(url):
    with pytest.raises(ValueError):
        fed.check_public_url(url, resolver=lambda h, p: [(0, 0, 0, '', ('93.184.216.34', 0))])


@pytest.mark.parametrize('ip', ['127.0.0.1', '10.0.0.5', '192.168.1.2', '169.254.169.254', '::1', '0.0.0.0', 'fd00::1'])
def test_private_addresses_refused(ip):
    with pytest.raises(ValueError, match='privée'):
        fed.check_public_url('https://evil.example/', resolver=lambda h, p: [(0, 0, 0, '', (ip, 0))])


def test_public_address_and_lan_opt_in():
    ok = lambda h, p: [(0, 0, 0, '', ('93.184.216.34', 0))]
    assert fed.check_public_url('https://example.org/x', resolver=ok).startswith('https://')
    lan = lambda h, p: [(0, 0, 0, '', ('192.168.1.2', 0))]
    assert fed.check_public_url('http://nas.local/x', allow_private=True, resolver=lan)


def test_one_private_record_among_public_refused():
    mixed = lambda h, p: [(0, 0, 0, '', ('93.184.216.34', 0)), (0, 0, 0, '', ('10.0.0.1', 0))]
    with pytest.raises(ValueError):
        fed.check_public_url('https://rebind.example/', resolver=mixed)


# ── fédération : routes (Flask isolé) ──
@pytest.fixture
def client(tmp_path, monkeypatch):
    from flask import Flask, jsonify, request, session, send_file
    app = Flask('t')
    app.secret_key = 'k'
    files = [{'path': '/lib/a.stl', 'type': 'stl', 'size': 1, 'mtime': 2, 'has_thumb': False}]
    ns = dict(app=app, app_logger=None, jsonify=jsonify, request=request, session=session, send_file=send_file,
              login_required=lambda f: f, DATA_DIR=str(tmp_path), _read_cache_json_safe=lambda: {'files': files}, CURRENT_VERSION='1.2.4')
    fed.init(ns)
    c = app.test_client()
    return c


def _login(c, role='admin'):
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = role


def test_feed_hidden_when_disabled(client):
    assert client.get('/api/federation/feed').status_code == 404


def test_admin_only_settings(client):
    assert client.get('/api/federation/settings').status_code == 403
    _login(client, 'viewer')
    assert client.post('/api/federation/settings', json={'enabled': True}).status_code == 403


def test_enable_share_and_feed_verifies(client):
    _login(client)
    r = client.post('/api/federation/settings', json={'enabled': True, 'name': 'Atelier', 'shared': ['/lib/a.stl']})
    assert r.get_json()['enabled'] and r.get_json()['pubkey']
    client.get('/')  # no-op
    with client.session_transaction() as s:
        s.clear()
    doc = client.get('/api/federation/feed').get_json()
    payload, _ = fed.verify_feed(doc)
    assert payload['instance'] == 'Atelier' and [i['name'] for i in payload['items']] == ['a.stl']


def test_unshare_removes_item_on_next_fetch(client):
    _login(client)
    client.post('/api/federation/settings', json={'enabled': True, 'shared': ['/lib/a.stl']})
    client.post('/api/federation/settings', json={'shared': []})
    doc = client.get('/api/federation/feed').get_json()
    assert doc['payload']['items'] == []


def test_follow_rejects_local_address(client):
    _login(client)
    r = client.post('/api/federation/follow', json={'url': 'https://127.0.0.1/'})
    assert r.status_code == 400
    r = client.post('/api/federation/follow', json={'url': 'http://169.254.169.254/latest'})
    assert r.status_code == 400


def test_remote_requires_followed_instance(client):
    _login(client)
    assert client.get('/api/federation/remote?url=https://example.org').status_code == 404
    assert client.get('/api/federation/remote-thumb?u=https://example.org&i=abc').status_code == 404


# ── outil de création de plugins ──
def test_scaffold_events_and_pack(tmp_path):
    t = _load_tool()
    out = tmp_path / 'p'
    t.main(['new', 'mon-plugin', '--out', str(out)])
    for rel in ('plugin.json', 'main.py', 'README.md', 'LICENSE', '.gitignore', '.github/workflows/release.yml'):
        assert (out / rel).exists(), rel
    m = json.loads((out / 'plugin.json').read_text(encoding='utf-8'))
    assert t.check_manifest(m) == []
    compile((out / 'main.py').read_text(encoding='utf-8'), 'main.py', 'exec')
    z = tmp_path / 'p.zip'
    t.main(['pack', str(out), '--out', str(z)])
    import zipfile
    names = zipfile.ZipFile(z).namelist()
    assert 'plugin.json' in names and not any(n.startswith('.github') for n in names)


def test_scaffold_page_kind_manifest_valid(tmp_path):
    t = _load_tool()
    t.main(['new', 'ma-page', '--kind', 'page', '--out', str(tmp_path / 'x')])
    m = json.loads((tmp_path / 'x' / 'plugin.json').read_text(encoding='utf-8'))
    assert m['ui']['entry'] == 'page.html' and t.check_manifest(m) == []


def test_scaffold_rejects_bad_id_and_non_empty(tmp_path):
    t = _load_tool()
    with pytest.raises(SystemExit):
        t.main(['new', 'Bad ID', '--out', str(tmp_path / 'y')])
    (tmp_path / 'z').mkdir()
    (tmp_path / 'z' / 'f').write_text('x')
    with pytest.raises(SystemExit):
        t.main(['new', 'ok-id', '--out', str(tmp_path / 'z')])


def test_check_manifest_catches_errors():
    t = _load_tool()
    errs = t.check_manifest({'id': 'X', 'api': 2, 'name': '', 'version': 'x', 'events': ['nope'], 'permissions': ['root'], 'host': {}})
    assert len(errs) >= 6


def test_example_manifest_matches_real_validator():
    from modules import plugins
    m = json.load(open(os.path.join(ROOT, 'sdk/examples/accounting-export/plugin.json'), encoding='utf-8'))
    t = _load_tool()
    assert t.check_manifest(m) == []
    assert hasattr(plugins, 'validate_manifest')


def test_accounting_example_writes_csv(tmp_path):
    env = dict(os.environ, STELLIO_PLUGIN_DATA=str(tmp_path), STELLIO_PLUGIN_CONFIG='{"hourly_rate": 2, "separator": ","}')
    ev = {'event': 'print.finished', 'data': {'printer': {'name': 'P1'}, 'file': 'x.gcode', 'duration_s': 5400}}
    subprocess.run([sys.executable, os.path.join(ROOT, 'sdk/examples/accounting-export/main.py')], input=json.dumps(ev), text=True, env=env, check=True, capture_output=True)
    rows = (tmp_path / 'prints.csv').read_text(encoding='utf-8-sig').splitlines()
    assert rows[0].startswith('date,evenement') and rows[1].endswith('P1,x.gcode,90.0,3.0,EUR')


# ── intégration : langues, docs, changelog, page ──
LANGS = ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja')


def test_federation_keys_in_all_languages():
    base = None
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', l + '.json'), encoding='utf-8'))
        keys = {k for k in d if k.startswith('fed.')} | ({'suite.federation_title'} & set(d))
        assert len(keys) >= 20, l
        base = base or keys
        assert keys == base, l


def test_changelog_1_2_4_has_8_languages():
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[3]['version'] == '1.2.4' and set(d[3]['items']) == set(LANGS)
        assert all(len(v) == 4 for v in d[3]['items'].values())


def test_wiki_documents_publishing_and_federation():
    for l in LANGS:
        s = open(os.path.join(ROOT, 'docs/wiki/src', l + '.md'), encoding='utf-8').read()
        assert 'plugin_new.py new' in s and '/api/federation/feed' in s and 'STELLIO_FEDERATION_ALLOW_PRIVATE' in s, l


def test_page_and_link_exist():
    assert os.path.exists(os.path.join(ROOT, 'interface/federation.html'))
    assert 'federation.html' in open(os.path.join(ROOT, 'interface/suite.js'), encoding='utf-8').read()


def test_routes_registered_in_main():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    assert 'federation.init(globals())' in src and 'CURRENT_VERSION = "1.2.7"' in src


def test_official_key_built_in_and_fresh_asset(monkeypatch):
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', raising=False)
    from modules import plugin_security, plugins
    assert plugin_security.KEY_RE.match(plugin_security.OFFICIAL_PUBLIC_KEYS[0])
    assert plugin_security.OFFICIAL_PUBLIC_KEYS[0] in plugin_security.trusted_keys()
    monkeypatch.setenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', '1')
    assert plugin_security.trusted_keys() == []
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY')
    u = 'https://github.com/stellio-app/stellio-plugins/releases/download/a-1.0.0/a-1.0.0.zip'
    assert plugins._fresh_asset(u).startswith(u + '?t=')
    assert plugins._fresh_asset('https://example.org/a.zip') == 'https://example.org/a.zip'
    assert plugins._fresh_asset(u + '?x=1') == u + '?x=1'
