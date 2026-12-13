import os
import shutil
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MARK = '<!-- stellio-author -->'


class _Resp:
    def __init__(self, status, body):
        self.status_code, self._b, self.text, self.headers = status, body, str(body), {}

    def json(self):
        return self._b


class _Gh:
    def __init__(self, comment=True):
        self.comment, self.posts, self.sent = comment, [], []

    def get(self, url, **kw):
        if url.rstrip('/').endswith('workers.dev') or url.endswith('/'):
            return _Resp(200, {'ok': True, 'media': False, 'code': True, 'comment': self.comment})
        if url.endswith('/comments?per_page=50'):
            return _Resp(200, [
                {'user': {'login': 'stellio-app'}, 'author_association': 'OWNER', 'body': 'Bonjour, pouvez-vous préciser ?', 'created_at': '2026-12-13T09:00:00Z'},
                {'user': {'login': 'stellio-app'}, 'author_association': 'OWNER', 'body': MARK + "\n**Réponse de l'auteur de la demande** (envoyée depuis Stellio) :\n\nVoici les détails\navec deux lignes", 'created_at': '2026-12-13T09:30:00Z'}])
        if '/issues/' in url:
            return _Resp(200, {'state': 'open', 'body': 'Description\n---\n_Envoyé depuis Stellio_', 'comments': 2, 'labels': []})
        return _Resp(404, {})

    def post(self, url, **kw):
        self.posts.append((url, kw))
        if url.endswith('/issue/comment'):
            return _Resp(201, {'ok': True})
        return _Resp(201, {'number': 61, 'url': 'https://github.com/o/r/issues/61', 'manage_token': 't' * 64})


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


def _seed(F, number=61):
    entry = {'number': number, 'title': 'Un titre', 'type': 'bug', 'url': 'https://github.com/o/r/issues/61', 'manage_token': 't' * 64,
             'created_at': '2026-12-13T08:00:00Z', 'updated_at': '2026-12-13T08:00:00Z', 'state': 'open', 'labels': [], 'comments': 1,
             'seen_status': 'sent', 'seen_comments': 0, 'checked_at': time.time()}
    F._MAIN['_feedback_save']([entry])
    return entry


def test_server_reply_flow(monkeypatch):
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    from modules import feedback as F
    ns = boot_main()
    ns['app'].config['PROPAGATE_EXCEPTIONS'] = False
    c, H = _client(ns)
    gh = _Gh()
    monkeypatch.setattr(F, 'requests', gh)
    monkeypatch.setitem(F._media_caps_cache, 'caps', None)
    _seed(F)
    assert c.get('/api/feedback/config?refresh=1').get_json()['reply_enabled'] is True
    d = c.get('/api/feedback/request/61').get_json()
    assert d['request']['can_reply'] is True
    assert d['comments'][0]['is_team'] is True and d['comments'][0]['from_you'] is False
    assert d['comments'][1]['from_you'] is True and d['comments'][1]['is_team'] is False
    assert d['comments'][1]['body'] == 'Voici les détails\navec deux lignes'
    assert c.post('/api/feedback/reply', json={'number': 61, 'body': '  '}, headers=H).status_code == 400
    assert c.post('/api/feedback/reply', json={'number': 61, 'body': 'x' * 4001}, headers=H).status_code == 400
    assert c.post('/api/feedback/reply', json={'number': 999, 'body': 'ok'}, headers=H).status_code == 404
    assert ns['app'].test_client().post('/api/feedback/reply', json={'number': 61, 'body': 'ok'}).status_code in (401, 403)
    r = c.post('/api/feedback/reply', json={'number': 61, 'body': 'Ma réponse'}, headers=H)
    assert r.status_code == 201, r.get_json()
    url, kw = gh.posts[-1]
    assert url.endswith('/issue/comment') and kw['json'] == {'number': 61, 'manage_token': 't' * 64, 'body': 'Ma réponse'}
    entry = F._MAIN['_feedback_load']()[0]
    assert entry['comments'] == 3 and entry['seen_comments'] == 3
    gh.comment = False
    F._media_caps_cache['caps'] = None
    assert c.post('/api/feedback/reply', json={'number': 61, 'body': 'Ma réponse'}, headers=H).status_code == 503
    assert c.get('/api/feedback/config?refresh=1').get_json()['reply_enabled'] is False


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_posts_author_comment():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    r = subprocess.run(['node', os.path.join(root, 'tests', 'relay_reply_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay reply OK' in r.stdout, r.stderr[-800:]


def test_reply_box_in_browser(monkeypatch):
    import _ui_env
    env = _ui_env.start(5)
    from modules import feedback as F
    gh = _Gh()
    monkeypatch.setattr(F, 'requests', gh)
    monkeypatch.setitem(F._media_caps_cache, 'caps', None)
    _seed(F)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); openFeedbackModal('list'); }")
        time.sleep(1.5)
        pg.evaluate("() => openFeedbackDetail(61)")
        time.sleep(1.5)
        assert pg.locator('#fb-reply-text').is_visible()
        assert pg.locator('.fb-reply.you .fb-you-badge').count() == 1
        assert pg.locator('.fb-reply.team').count() == 1
        pg.click('#fb-reply-send')
        time.sleep(0.3)
        assert not pg.locator('#fb-reply-error').evaluate("e => e.classList.contains('hidden')")
        pg.fill('#fb-reply-text', 'Voici ma réponse')
        pg.click('#fb-reply-send')
        time.sleep(2)
        sent = [p for p in gh.posts if p[0].endswith('/issue/comment')]
        assert sent and sent[-1][1]['json']['body'] == 'Voici ma réponse'
        assert pg.locator('#fb-reply-text').input_value() == ''
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
