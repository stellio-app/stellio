"""Stellio 1.2.5 : performances, serveur MCP, notes Markdown, règles ET/OU/NON, pagination, proposer un plugin."""
import gzip
import importlib.util
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tests'))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _mcp():
    spec = importlib.util.spec_from_file_location('stellio_mcp', os.path.join(ROOT, 'tools', 'stellio_mcp.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


# ── MCP ──
def test_mcp_read_only_by_default(monkeypatch):
    m = _mcp()
    monkeypatch.delenv('STELLIO_MCP_WRITE', raising=False)
    names = [t['name'] for t in m.tool_list()]
    assert 'stellio_search_files' in names and 'stellio_create_task' not in names
    monkeypatch.setenv('STELLIO_MCP_WRITE', '1')
    assert 'stellio_create_task' in [t['name'] for t in m.tool_list()]


def test_mcp_initialize_and_unknown(monkeypatch):
    m = _mcp()
    r = m.handle({'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {}})
    assert r['result']['serverInfo']['name'] == 'stellio' and 'tools' in r['result']['capabilities']
    assert m.handle({'jsonrpc': '2.0', 'method': 'notifications/initialized'}) is None
    assert m.handle({'jsonrpc': '2.0', 'id': 2, 'method': 'nope'})['error']['code'] == -32601
    monkeypatch.delenv('STELLIO_MCP_WRITE', raising=False)
    r = m.handle({'jsonrpc': '2.0', 'id': 3, 'method': 'tools/call', 'params': {'name': 'stellio_create_task', 'arguments': {}}})
    assert r['error']['code'] == -32602


def test_mcp_build_request(monkeypatch):
    m = _mcp()
    monkeypatch.setenv('STELLIO_URL', 'http://x:5000/')
    spec = next(t for t in m.TOOLS if t[0] == 'stellio_search_files')
    meth, url, body = m.build_request(spec, {'q': 'a b', 'limit': 5, 'type': ''})
    assert meth == 'GET' and url.startswith('http://x:5000/api/v1/') and 'q=a+b' in url and 'type=' not in url and body is None
    spec = next(t for t in m.TOOLS if t[0] == 'stellio_get_task')
    assert m.build_request(spec, {'id': '7'})[1].endswith('/7')
    with pytest.raises(ValueError):
        m.build_request(spec, {})


def test_mcp_against_fake_server(monkeypatch):
    seen = {}

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            seen['auth'] = self.headers.get('Authorization')
            seen['path'] = self.path
            b = json.dumps({'ok': True}).encode()
            self.send_response(200)
            self.send_header('Content-Length', str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def log_message(self, *a):
            pass
    srv = HTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        m = _mcp()
        monkeypatch.setenv('STELLIO_URL', 'http://127.0.0.1:%d' % srv.server_port)
        monkeypatch.setenv('STELLIO_TOKEN', 'stl_abc')
        r = m.handle({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call', 'params': {'name': 'stellio_me', 'arguments': {}}})
        assert r['result']['isError'] is False and seen['auth'] == 'Bearer stl_abc'
        monkeypatch.delenv('STELLIO_TOKEN')
        r = m.handle({'jsonrpc': '2.0', 'id': 2, 'method': 'tools/call', 'params': {'name': 'stellio_me', 'arguments': {}}})
        assert r['result']['isError'] is True
    finally:
        srv.shutdown()


# ── règles ET / OU / NON ──
def test_rules_and_or_not():
    from modules import auto_organize as ao
    f = {'name': 'vase.stl', 'type': 'stl', 'size': 5 * 1024 * 1024, 'path': '/a/vase.stl'}
    rule = {'field': 'name', 'op': 'contains', 'value': 'vase'}
    assert ao.rule_matches(rule, f)
    assert not ao.rule_matches(dict(rule, negate=True), f)
    r = dict(rule, extra=[{'field': 'name', 'op': 'contains', 'value': 'zzz'}])
    assert not ao.rule_matches(r, f)
    assert ao.rule_matches(dict(r, logic='or'), f)
    assert ao.rule_matches(dict(r, extra=[{'field': 'name', 'op': 'contains', 'value': 'zzz', 'not': True}]), f)


def test_validate_rule_extra_limits():
    from modules import auto_organize as ao
    base = {'name': 'r', 'field': 'name', 'op': 'contains', 'value': 'a', 'action': 'tag', 'target': 't'}
    ok, err = ao.validate_rule(dict(base, extra=[{'field': 'name', 'op': 'contains', 'value': 'b'}], logic='or', negate=True))
    assert err is None and ok['logic'] == 'or' and ok['negate'] and len(ok['extra']) == 1
    _r, err = ao.validate_rule(dict(base, extra=[{'field': 'name', 'op': 'contains', 'value': 'b'}] * (ao.MAX_EXTRA + 1)))
    assert err
    _r, err = ao.validate_rule(dict(base, extra=[{'field': 'bogus', 'op': 'x', 'value': 'b'}]))
    assert err


# ── application réelle ──
@pytest.fixture(scope='module')
def real():
    from conftest import boot_main
    ns = boot_main()
    ns['app'].config['PROPAGATE_EXCEPTIONS'] = False
    return ns


def test_real_static_gzip_and_pragmas(real):
    c = real['app'].test_client()
    r = c.get('/script.js', headers={'Accept-Encoding': 'gzip'})
    if r.status_code == 200 and r.headers.get('Content-Encoding') == 'gzip':
        raw = gzip.decompress(r.data)
        assert len(raw) > len(r.data)
        r2 = c.get('/script.js', headers={'Accept-Encoding': 'gzip', 'If-None-Match': r.headers.get('ETag', '')})
        assert r2.status_code in (200, 304)
    conn = real['get_db']()
    try:
        assert conn.execute('PRAGMA synchronous').fetchone()[0] == 1
        idx = {x[1] for x in conn.execute("PRAGMA index_list('print_history')").fetchall()}
        assert 'idx_print_history_user_path' in idx
        assert conn.execute("SELECT name FROM sqlite_master WHERE name='model_notes'").fetchone()
    finally:
        conn.close()


def test_real_routes_require_login(real):
    c = real['app'].test_client()
    for method in ('get', 'put'):
        r = getattr(c, method)('/api/model-notes')
        assert r.status_code in (401, 302, 403)


def test_real_pagination_param_validation(real):
    c = real['app'].test_client()
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = 'admin'
    r = c.get('/api/files?limit=abc')
    assert r.status_code == 400
    r = c.get('/api/files?limit=2&offset=0')
    if r.status_code == 200:
        d = r.get_json()
        assert set(d) >= {'files', 'total', 'offset', 'limit'}


# ── sources ──
def test_version_and_changelog():
    assert 'CURRENT_VERSION = "1.2.5"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[0]['version'] == '1.2.5' and set(d[0]['items']) == set(LANGS)
        assert len({len(v) for v in d[0]['items'].values()}) == 1
    assert "versionName '1.2.5'" in _read('apk-src/app/build.gradle')


def test_i18n_keys_everywhere():
    sets = []
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', l + '.json'), encoding='utf-8'))
        ks = {k for k in d if k.startswith(('suite.prop_', 'suite.part_notes', 'suite.org_not', 'suite.org_logic', 'suite.org_and', 'suite.org_or', 'suite.org_if2', 'suite.org_none2'))}
        assert len(ks) >= 25, l
        sets.append(ks)
    assert all(s == sets[0] for s in sets)


def test_proposal_form_wired():
    s = _read('interface/suite.js')
    assert 'stellio-app/stellio-plugins' in s and 'su-pp-go' in s and 'propSubmit' in s


def test_markdown_renderer_is_escaped():
    s = _read('interface/suite.js')
    assert 'mdToHtml' in s and "javascript:" not in s.split('mdToHtml', 1)[1][:1500].lower().replace('https?', '')


def test_no_whl_in_root_and_ignored():
    assert not [f for f in os.listdir(ROOT) if f.endswith('.whl')]
    assert '/*.whl' in _read('.gitignore')


def test_polling_pauses_when_hidden():
    assert 'document.hidden' in _read('interface/script.js')
