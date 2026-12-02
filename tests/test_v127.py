"""Stellio 1.2.7 : serveur MCP de bout en bout (stdio), explications des refus, Markdown (parenthèses, imbrication)."""
import json
import os
import shutil
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP = os.path.join(ROOT, 'tools', 'stellio_mcp.py')
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


class _Fake(BaseHTTPRequestHandler):
    seen = []

    def _send(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        _Fake.seen.append(('GET', self.path, self.headers.get('Authorization')))
        if self.headers.get('Authorization') != 'Bearer stl_ok':
            return self._send(401, {'error': 'jeton invalide'})
        self._send(200, {'files': [{'name': 'vase.stl'}], 'path': self.path})

    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        self.rfile.read(n)
        _Fake.seen.append(('POST', self.path, self.headers.get('Authorization')))
        self._send(403, {'error': 'Jeton en lecture seule.'})

    def log_message(self, *a):
        pass


@pytest.fixture()
def fake():
    _Fake.seen = []
    srv = HTTPServer(('127.0.0.1', 0), _Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield 'http://127.0.0.1:%d' % srv.server_port
    srv.shutdown()


def _session(url, token, write, lines):
    env = dict(os.environ, STELLIO_URL=url, STELLIO_TOKEN=token)
    env.pop('STELLIO_MCP_WRITE', None)
    if write:
        env['STELLIO_MCP_WRITE'] = '1'
    p = subprocess.run([sys.executable, MCP], input='\n'.join(lines) + '\n', capture_output=True, text=True, timeout=30, env=env)
    return p.returncode, [json.loads(x) for x in p.stdout.splitlines() if x.strip()], p.stderr


def _rpc(i, method, params=None):
    return json.dumps({'jsonrpc': '2.0', 'id': i, 'method': method, 'params': params or {}})


def test_stdio_full_dialogue_read_only(fake):
    code, out, _err = _session(fake, 'stl_ok', False, [
        _rpc(1, 'initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 't', 'version': '0'}}),
        json.dumps({'jsonrpc': '2.0', 'method': 'notifications/initialized'}),
        _rpc(2, 'tools/list'),
        _rpc(3, 'tools/call', {'name': 'stellio_search_files', 'arguments': {'q': 'vase', 'limit': 3}}),
        _rpc(4, 'tools/call', {'name': 'stellio_create_task', 'arguments': {'title': 'x'}}),
        'pas du json',
        _rpc(5, 'ping'),
    ])
    assert code == 0
    by = {r.get('id'): r for r in out}
    assert by[1]['result']['serverInfo']['name'] == 'stellio'
    names = [t['name'] for t in by[2]['result']['tools']]
    assert 'stellio_search_files' in names and 'stellio_create_task' not in names
    assert by[3]['result']['isError'] is False and 'vase.stl' in by[3]['result']['content'][0]['text']
    assert by[4]['error']['code'] == -32602                      # outil d'écriture inconnu tant que l'écriture n'est pas activée
    assert any(r.get('error', {}).get('code') == -32700 for r in out)   # ligne invalide : réponse d'erreur, le serveur continue
    assert 5 in by                                                # ... et répond encore ensuite
    assert 'q=vase' in _Fake.seen[0][1] and _Fake.seen[0][2] == 'Bearer stl_ok'


def test_stdio_refused_write_is_explained(fake):
    code, out, _ = _session(fake, 'stl_ok', True, [
        _rpc(1, 'tools/call', {'name': 'stellio_create_task', 'arguments': {'title': 'Imprimer'}})])
    r = out[0]['result']
    assert r['isError'] is True and 'lecture seule' in r['content'][0]['text'] and 'write' in r['content'][0]['text']


def test_stdio_bad_token_is_explained(fake):
    _c, out, _ = _session(fake, 'stl_mauvais', False, [_rpc(1, 'tools/call', {'name': 'stellio_me', 'arguments': {}})])
    t = out[0]['result']['content'][0]['text']
    assert out[0]['result']['isError'] is True and 'STELLIO_TOKEN' in t


def test_hint_unit():
    import importlib.util
    spec = importlib.util.spec_from_file_location('m127', MCP)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert 'portée' in m._hint(403, '{"code":"forbidden_scope"}') or 'ressource' in m._hint(403, '{"code":"forbidden_scope"}')
    assert 'lecture seule' in m._hint(403, '{}') and m._hint(500, '') == ''


NODE = shutil.which('node')


@pytest.mark.skipif(not NODE, reason='node absent')
def test_markdown_renderer_cases(tmp_path):
    s = _read('interface/suite.js')
    i = s.index('const mdToHtml')
    j = s.index('\n};', i) + 3
    js = ('const esc=(s)=>String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/\'/g,"&#39;");\n'
          + s[i:j] + '\nconst T=JSON.parse(process.argv[2]);console.log(JSON.stringify(T.map(mdToHtml)));')
    f = tmp_path / 'md.js'
    f.write_text(js, encoding='utf-8')
    cases = ['[cube](https://fr.wikipedia.org/wiki/Cube_(forme))', '**a *b* c**', '***x***', 'snake_case_name', '[a](https://x.y/a_b_c)',
             '[x](javascript:alert(1))', '<img src=x onerror=alert(1)>', '`a*b*c`', '[x](http://a.b"onmouseover="alert(1))']
    out = json.loads(subprocess.run([NODE, str(f), json.dumps(cases)], capture_output=True, text=True, timeout=30).stdout)
    assert 'href="https://fr.wikipedia.org/wiki/Cube_(forme)"' in out[0]
    assert out[1] == '<p><strong>a <em>b</em> c</strong></p>' and out[2] == '<p><strong><em>x</em></strong></p>'
    assert out[3] == '<p>snake_case_name</p>' and 'href="https://x.y/a_b_c"' in out[4]
    assert '<a' not in out[5] and '<img' not in out[6] and out[7] == '<p><code>a*b*c</code></p>'
    assert '"onmouseover' not in out[8] and '<a href="http://a.b&quot;' in out[8]


def test_docs_and_version():
    assert 'CURRENT_VERSION = "1.2.7"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[0]['version'] == '1.2.7' and set(d[0]['items']) == set(LANGS) and len({len(v) for v in d[0]['items'].values()}) == 1
    assert "versionName '1.2.7'" in _read('apk-src/app/build.gradle')
    assert 'jeton en lecture seule' in _read('docs/api.md').lower() and "SERVER_VERSION = '1.2.7'" in _read('tools/stellio_mcp.py')
