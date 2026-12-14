import os
import sqlite3

import pytest

import main

H = {'X-CSRF-Token': 't'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture
def env(tmp_path, monkeypatch):
    db = tmp_path / 'u.db'
    c = sqlite3.connect(db)
    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, "
              "recovery_code_hash TEXT, role TEXT DEFAULT 'user', owner_id INTEGER, must_change_password INTEGER DEFAULT 0, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
    c.executemany("INSERT INTO users (id, username, password_hash, role) VALUES (?,?,?,?)",
                  [(1, 'proprio', 'x', 'user'), (2, 'autre', 'x', 'user'), (3, 'invite', 'x', 'viewer')])
    c.commit()
    c.close()

    def _db():
        k = sqlite3.connect(db)
        k.row_factory = sqlite3.Row
        return k

    monkeypatch.setattr(main, 'get_db', _db)
    from modules import plugin_host
    calls = []
    monkeypatch.setattr(plugin_host, 'set_enabled', lambda pid, v, data_dir=None: calls.append((pid, v)) or {'enabled': v})
    monkeypatch.setattr(plugin_host, 'is_enabled', lambda pid, data_dir=None: True)
    return db, calls


def client(uid, role='user'):
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = uid
        s['role'] = role
        s['username'] = 'u%d' % uid
        s['csrf_token'] = 't'
        if role == 'viewer':
            s['viewer_id'] = uid
    return c


def test_non_proprietaire_refuse(env):
    _db, calls = env
    assert client(2).get('/api/auth/accounts').status_code == 403
    r = client(2).post('/api/auth/accounts', json={'username': 'x', 'password': 'unmotdepasse-long'}, headers=H)
    assert r.status_code == 403 and r.get_json()['code'] == 'owner_only'
    assert calls == []


def test_invite_refuse(env):
    assert client(3, 'viewer').post('/api/auth/accounts', json={'username': 'x', 'password': 'unmotdepasse-long'}, headers=H).status_code == 403


def test_creation_active_le_plugin_administration(env):
    db, calls = env
    r = client(1).post('/api/auth/accounts', json={'username': 'Nouveau', 'password': 'unmotdepasse-long'}, headers=H)
    assert r.status_code == 201
    d = r.get_json()
    assert d['administration_enabled'] is True and len(d['recovery_code']) >= 8
    assert calls == [('administration', True)]
    row = sqlite3.connect(db).execute("SELECT role, owner_id, password_hash FROM users WHERE username='Nouveau'").fetchone()
    assert row[0] == 'user' and row[1] is None and row[2] != 'unmotdepasse-long'


def test_validation(env):
    _db, calls = env
    c = client(1)
    assert c.post('/api/auth/accounts', json={'username': 'a', 'password': 'court'}, headers=H).status_code == 400
    assert c.post('/api/auth/accounts', json={'username': '', 'password': 'unmotdepasse-long'}, headers=H).status_code == 400
    assert c.post('/api/auth/accounts', json={'username': 'autre', 'password': 'unmotdepasse-long'}, headers=H).status_code == 409
    assert calls == []


def test_liste_marque_le_proprietaire_et_exclut_les_invites(env):
    r = client(1).get('/api/auth/accounts')
    d = r.get_json()
    assert r.status_code == 200 and d['is_owner'] is True
    assert [(a['username'], a['owner']) for a in d['accounts']] == [('proprio', True), ('autre', False)]


def test_creation_survit_a_un_echec_d_activation(env, monkeypatch):
    from modules import plugin_host

    def boom(*a, **k):
        raise PermissionError('x')

    monkeypatch.setattr(plugin_host, 'set_enabled', boom)
    r = client(1).post('/api/auth/accounts', json={'username': 'Tolerant', 'password': 'unmotdepasse-long'}, headers=H)
    assert r.status_code == 201 and r.get_json()['administration_enabled'] is False


def test_interface_cablee():
    html = open(os.path.join(ROOT, 'interface', 'index.html'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert 'id="accounts-settings-section"' in html and 'onclick="createAccount()"' in html
    assert 'async function loadAccounts()' in js and 'loadGuests(); loadAccounts();' in js


def test_premiere_connexion_impose_nouveau_mot_de_passe_et_nouveau_code(env, monkeypatch):
    db, _calls = env
    monkeypatch.setattr(main.login_log, 'log_event', lambda *a, **k: None)
    main._login_attempts.clear()
    created = client(1).post('/api/auth/accounts', json={'username': 'Marie', 'password': 'provisoire-123'}, headers=H).get_json()
    assert sqlite3.connect(db).execute("SELECT must_change_password FROM users WHERE username='Marie'").fetchone()[0] == 1

    c = main.app.test_client()
    r = c.post('/api/auth/login', json={'username': 'Marie', 'password': 'provisoire-123'})
    assert r.status_code == 200 and r.get_json()['user']['must_change_password'] is True
    assert c.get('/api/auth/me').get_json()['user']['must_change_password'] is True
    blocked = c.get('/api/sources')
    assert blocked.status_code == 403 and blocked.get_json()['code'] == 'password_change_required'
    with c.session_transaction() as s:
        s['csrf_token'] = 't'
    assert c.post('/api/auth/first-login', json={'new_password': 'court'}, headers=H).status_code == 400
    assert c.post('/api/auth/first-login', json={'new_password': 'provisoire-123'}, headers=H).get_json()['code'] == 'same_password'
    ok = c.post('/api/auth/first-login', json={'new_password': 'mon-vrai-mot-de-passe'}, headers=H)
    assert ok.status_code == 200
    code = ok.get_json()['recovery_code']
    assert code and code != created['recovery_code']
    row = sqlite3.connect(db).execute("SELECT password_hash, recovery_code_hash, must_change_password FROM users WHERE username='Marie'").fetchone()
    assert row[2] == 0 and main.verify_pw_strong('mon-vrai-mot-de-passe', row[0]) and not main.verify_pw_strong('provisoire-123', row[0])
    assert row[1] == main.hash_pw(code) and row[1] != main.hash_pw(created['recovery_code'])
    assert 'must_change_password' not in c.get('/api/auth/me').get_json()['user']
    assert c.post('/api/auth/first-login', json={'new_password': 'encore-un-autre-mdp'}, headers=H).status_code == 400
    again = main.app.test_client().post('/api/auth/login', json={'username': 'Marie', 'password': 'mon-vrai-mot-de-passe'})
    assert again.status_code == 200 and 'must_change_password' not in again.get_json()['user']
    assert main.app.test_client().post('/api/auth/login', json={'username': 'Marie', 'password': 'provisoire-123'}).status_code == 401


def test_proprietaire_jamais_bloque(env):
    c = client(1)
    assert c.get('/api/auth/me').get_json()['user']['username'] == 'u1'
    assert c.post('/api/auth/first-login', json={'new_password': 'whatever-long-pwd'}, headers=H).status_code == 400
