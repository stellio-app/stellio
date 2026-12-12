import os
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CODE = "@decorateur\ndef corrige():\n\tx = '''```'''  \n\n    return x   \nfin"


class _Resp:
    def __init__(self, status, body):
        self.status_code, self._b, self.text, self.headers = status, body, str(body), {}

    def json(self):
        return self._b


class _Relay:
    def __init__(self, code=True):
        self.code, self.posts = code, []

    def get(self, url, **kw):
        return _Resp(200, {'ok': True, 'media': False, 'code': self.code, 'max_code_total': 30000, 'max_code_blocks': 3})

    def post(self, url, **kw):
        self.posts.append((url, kw))
        return _Resp(201, {'number': 51, 'url': 'https://github.com/o/r/issues/51', 'manage_token': 't' * 64})


def _client(ns):
    conn = ns['get_db']()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    conn.close()
    c = ns['app'].test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = row['id'], 'admin', 'admin'
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    return c, {'X-CSRF-Token': ck.value if ck else ''}


def test_server_forwards_code_unchanged_and_validates(monkeypatch):
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    from modules import feedback as F
    ns = boot_main()
    ns['app'].config['PROPAGATE_EXCEPTIONS'] = False
    c, H = _client(ns)
    relay = _Relay()
    monkeypatch.setattr(F, 'requests', relay)
    monkeypatch.setitem(F._media_caps_cache, 'caps', None)
    monkeypatch.setattr(F, '_feedback_last_submit', 0.0)
    cfg = c.get('/api/feedback/config?refresh=1').get_json()
    assert cfg['code_enabled'] is True and cfg['code_limits'] == {'total': 30000, 'blocks': 3}
    base = {'type': 'bug', 'title': 'Un titre correct', 'description': 'Une description suffisante', 'consent': True}
    r = c.post('/api/feedback/submit', json={**base, 'code': [{'name': 'fix.py', 'lang': 'python', 'content': CODE}]}, headers=H)
    assert r.status_code == 201, r.get_json()
    sent = relay.posts[-1][1]['json']['code']
    assert sent == [{'name': 'fix.py', 'lang': 'python', 'content': CODE}]
    for bad in ([{'content': ''}], [{'content': 'x', 'lang': 'a b'}], 'oups', [{'content': 'a'}] * 4, [None]):
        F._feedback_last_submit = 0.0
        assert c.post('/api/feedback/submit', json={**base, 'code': bad}, headers=H).status_code == 400, bad
    F._feedback_last_submit = 0.0
    assert c.post('/api/feedback/submit', json={**base, 'code': [{'content': 'x' * 30001}]}, headers=H).get_json()['error'] == 'code_too_large'
    relay.code = False
    F._media_caps_cache['caps'] = None
    F._feedback_last_submit = 0.0
    assert c.post('/api/feedback/submit', json={**base, 'code': [{'content': 'x'}]}, headers=H).status_code == 503
    assert c.get('/api/feedback/config?refresh=1').get_json()['code_enabled'] is False


def test_relay_worker_renders_code_verbatim():
    import shutil
    import subprocess
    if not shutil.which('node'):
        pytest.skip('Node absent')
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    r = subprocess.run(['node', os.path.join(root, 'tests', 'relay_code_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay code OK' in r.stdout, r.stderr[-800:]


def test_code_dialog_view_and_send_in_browser(monkeypatch):
    import _ui_env
    env = _ui_env.start(5)
    from modules import feedback as F
    relay = _Relay()
    monkeypatch.setattr(F, 'requests', relay)
    monkeypatch.setitem(F._media_caps_cache, 'caps', None)
    monkeypatch.setattr(F, '_feedback_last_submit', 0.0)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); openFeedbackModal('new'); }")
        time.sleep(1.5)
        assert pg.locator('#feedback-code-field').is_visible()
        pg.fill('#feedback-title', 'Un titre correct')
        pg.fill('#feedback-desc', 'Une description suffisante')
        pg.check('#feedback-consent')
        pg.click('#feedback-code-add')
        pg.fill('#fb-code-name', 'fix.py')
        pg.select_option('#fb-code-lang', 'python')
        pg.fill('#fb-code-text', CODE)
        pg.click('#modal-feedback-code .btn-primary')
        time.sleep(0.4)
        assert pg.locator('#feedback-code-list .fb-code-item').count() == 1
        pg.click('#feedback-code-list .fb-code-item button:has(.fa-eye)')
        time.sleep(0.3)
        assert pg.evaluate("() => document.getElementById('fb-code-view-pre').textContent") == CODE
        assert pg.evaluate("() => document.getElementById('fb-code-view-pre').isContentEditable") is False
        pg.evaluate("() => closeModal('modal-feedback-code-view')")
        pg.click('#feedback-submit-btn')
        time.sleep(2)
        sent = [p for p in relay.posts if p[0].endswith('/issue')]
        assert sent and sent[-1][1]['json']['code'] == [{'name': 'fix.py', 'lang': 'python', 'content': CODE}]
        assert pg.locator('#feedback-code-list .fb-code-item').count() == 0
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
