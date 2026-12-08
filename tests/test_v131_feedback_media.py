"""Demandes avec captures d'écran et vidéos : dépôt dans le relais, validation, envoi (relais simulé)."""
import io
import os
import subprocess
import shutil
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG = b'\x89PNG\r\n\x1a\n' + b'\x00' * 24
MP4 = b'\x00\x00\x00\x18ftypisom' + b'\x00' * 24
MID = 'a' * 32


class Resp:
    def __init__(self, status, body):
        self.status_code, self._b, self.text = status, body, str(body)
        self.headers = {}

    def json(self):
        return self._b


class FakeRequests:
    def __init__(self, media=True):
        self.media, self.posts = media, []

    def get(self, url, **kw):
        if url.rstrip('/').endswith('workers.dev') or url.endswith('/'):
            return Resp(200, {'ok': True, 'media': self.media, 'max_image': 8 * 1024 * 1024, 'max_video': 40 * 1024 * 1024, 'max_files': 5})
        return Resp(404, {})

    def post(self, url, **kw):
        self.posts.append((url, kw))
        if url.endswith('/media'):
            return Resp(201, {'id': MID, 'url': f'https://relay.test/m/{MID}', 'kind': 'image', 'name': 'a.png', 'size': len(kw['data'])})
        return Resp(201, {'number': 41, 'url': 'https://github.com/o/r/issues/41', 'manage_token': 't' * 64})


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    ns = boot_main()
    ns['app'].config['PROPAGATE_EXCEPTIONS'] = False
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
    return ns, c, {'X-CSRF-Token': ck.value if ck else ''}


@pytest.fixture()
def fake(monkeypatch):
    from modules import feedback as F
    f = FakeRequests()
    monkeypatch.setattr(F, 'requests', f)
    monkeypatch.setitem(F._media_caps_cache, 'caps', None)
    monkeypatch.setattr(F, '_feedback_last_submit', 0.0)
    return f


def _up(c, H, data, name='a.png'):
    return c.post('/api/feedback/media', data={'file': (io.BytesIO(data), name)}, content_type='multipart/form-data', headers=H)


def test_sniff_media():
    from modules.feedback import sniff_media
    assert sniff_media(PNG) == ('image', 'image/png') and sniff_media(MP4) == ('video', 'video/mp4')
    assert sniff_media(b'\xff\xd8\xff\xe0' + b'0' * 12)[0] == 'image' and sniff_media(b'\x1a\x45\xdf\xa3' + b'0' * 12) == ('video', 'video/webm')
    assert sniff_media(b'RIFF\x00\x00\x00\x00WEBPVP8 ') == ('image', 'image/webp')
    assert sniff_media(b'<svg xmlns="http://www.w3.org/2000/svg"></svg>') is None and sniff_media(b'<html><script>') is None and sniff_media(b'abc') is None


def test_config_announces_media_only_when_relay_supports_it(srv, fake):
    ns, c, H = srv
    j = c.get('/api/feedback/config?refresh=1').get_json()
    assert j['media_enabled'] is True and j['media_limits'] == {'image': 8 * 1024 * 1024, 'video': 40 * 1024 * 1024, 'files': 5}
    fake.media = False
    assert c.get('/api/feedback/config?refresh=1').get_json()['media_enabled'] is False


def test_upload_validation_and_forwarding(srv, fake):
    ns, c, H = srv
    assert ns['app'].test_client().post('/api/feedback/media').status_code == 401
    r = _up(c, H, PNG, 'Ma capture é.png')
    j = r.get_json()
    assert r.status_code == 201 and j['id'] == MID and j['url'].endswith('/m/' + MID)
    url, kw = fake.posts[-1]
    assert url.endswith('/media') and kw['data'] == PNG and kw['headers']['X-Media-Name'] == 'Ma%20capture%20%C3%A9.png'
    assert _up(c, H, MP4, 'clip.mp4').status_code == 201
    n = len(fake.posts)
    assert _up(c, H, b'<svg xmlns="http://www.w3.org/2000/svg"><script>1</script></svg>', 'x.png').status_code == 415      # le nom ne compte pas
    assert _up(c, H, PNG + b'0' * (8 * 1024 * 1024)).status_code == 413
    assert c.post('/api/feedback/media', data={}, content_type='multipart/form-data', headers=H).status_code == 400
    assert len(fake.posts) == n                                                                                             # rien n'est parti vers le relais
    fake.media = False
    from modules import feedback as F
    F._media_caps_cache['caps'] = None                                                                                      # capacités relues
    assert _up(c, H, PNG).status_code == 503                                                                                # relais sans pièces jointes


def test_submit_forwards_media_ids_and_rejects_bad_ones(srv, fake):
    ns, c, H = srv
    from modules import feedback as F
    base = {'type': 'bug', 'title': 'Un titre correct', 'description': 'Une description suffisante', 'consent': True}
    r = c.post('/api/feedback/submit', json={**base, 'media': [{'id': MID}]}, headers=H)
    assert r.status_code == 201, r.get_json()
    assert fake.posts[-1][0].endswith('/issue') and fake.posts[-1][1]['json']['media'] == [{'id': MID}]
    F._feedback_last_submit = 0.0
    assert c.post('/api/feedback/submit', json={**base, 'media': [{'id': '../x'}]}, headers=H).status_code == 400
    assert c.post('/api/feedback/submit', json={**base, 'media': [{'id': MID}] * 6}, headers=H).status_code == 400
    assert c.post('/api/feedback/submit', json={**base, 'media': 'oups'}, headers=H).status_code == 400
    fake.media = False
    F._media_caps_cache['caps'] = None
    assert c.post('/api/feedback/submit', json={**base, 'media': [{'id': MID}]}, headers=H).status_code == 503
    F._feedback_last_submit = 0.0
    r = c.post('/api/feedback/submit', json=base, headers=H)                                                                # sans pièce jointe : comme avant
    assert r.status_code == 201 and 'media' not in fake.posts[-1][1]['json']


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_media_with_fake_r2():
    r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'relay_media_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay media OK' in r.stdout, r.stderr[-800:]


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_media_in_github_release_without_r2():
    r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'relay_release_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay release OK' in r.stdout, r.stderr[-800:]


def test_server_accepts_release_media_ids():
    import modules.feedback as F
    assert F._MEDIA_ID.match('gh-123456') and F._MEDIA_ID.match('a' * 32)
    assert not F._MEDIA_ID.match('gh-') and not F._MEDIA_ID.match('gh-12/../x') and not F._MEDIA_ID.match('../x')


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_with_github_app_authentication():
    r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'relay_app_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay app OK' in r.stdout, r.stderr[-800:]


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_media_go_to_dedicated_media_repo():
    r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'relay_mediarepo_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay mediarepo OK' in r.stdout, r.stderr[-800:]


@pytest.mark.skipif(not shutil.which('node'), reason='Node absent')
def test_relay_worker_cleans_media_when_issue_deleted():
    r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'relay_cleanup_check.mjs')], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and 'relay cleanup OK' in r.stdout, r.stderr[-800:]
