import sys

import pytest


class _NS:
    def __init__(self, g):
        self.__dict__['_g'] = g

    def __getattr__(self, k):
        return self._g[k]

    def __setattr__(self, k, v):
        self._g[k] = v


def _m(app):
    return _NS(app.view_functions['api_login'].__globals__)

Q = {'security_question_key': 'custom', 'security_question_custom': 'Question ?', 'security_answer': 'reponse'}


def test_register_refuses_short_passwords(stellio_app):
    c = stellio_app.test_client()
    r = c.post('/api/auth/register', json=dict(Q, username='court', password='123456789'))
    assert r.status_code == 400 and '10' in r.get_json()['error']


def test_login_is_limited_per_ip_across_usernames(stellio_app):
    main = _m(stellio_app)
    c = stellio_app.test_client()
    main._login_attempts.clear()
    codes = [c.post('/api/auth/login', json={'username': f'inconnu{i}', 'password': 'whatever12'}).status_code for i in range(main.LOGIN_IP_MAX_ATTEMPTS + 2)]
    assert codes[:main.LOGIN_IP_MAX_ATTEMPTS] == [401] * main.LOGIN_IP_MAX_ATTEMPTS
    assert codes[-1] == 429
    main._login_attempts.clear()


def test_session_cookie_becomes_secure_behind_https_proxy(stellio_app):
    main = _m(stellio_app)
    main._login_attempts.clear()
    c = stellio_app.test_client()
    r = c.post('/api/auth/register', json=dict(Q, username='httpsuser', password='motdepasse123'),
               headers={'X-Forwarded-Proto': 'https'})
    assert r.status_code == 200, r.get_data()
    cookies = [h for h in r.headers.getlist('Set-Cookie') if h.startswith('session=')]
    assert cookies and 'Secure' in cookies[0]
    c2 = stellio_app.test_client()
    r2 = c2.post('/api/auth/login', json={'username': 'httpsuser', 'password': 'motdepasse123'})
    assert r2.status_code == 200, r2.get_data()
    cookies2 = [h for h in r2.headers.getlist('Set-Cookie') if h.startswith('session=')]
    assert cookies2 and 'Secure' not in cookies2[0]


def test_zip_with_too_many_files_is_refused(stellio_app, tmp_path, monkeypatch):
    import io, zipfile
    main = _m(stellio_app)
    monkeypatch.setitem(main._g, 'ARCHIVE_MAX_FILES', 3)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for i in range(5):
            z.writestr(f'f{i}.txt', 'x')
    with zipfile.ZipFile(buf) as z:
        with pytest.raises(main.UnsafeArchiveError):
            main.safe_extract_zip(z, str(tmp_path))
    assert not list(tmp_path.iterdir())
