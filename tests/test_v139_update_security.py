import io
import os
import sqlite3
import tarfile
import zipfile

import pytest

import main

H = {'X-CSRF-Token': 't'}


@pytest.fixture
def env(tmp_path, monkeypatch):
    db = tmp_path / 'u.db'
    c = sqlite3.connect(db)
    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)")
    c.executemany("INSERT INTO users (id, username, role) VALUES (?,?,?)", [(1, 'proprio', 'user'), (2, 'autre', 'user'), (3, 'invite', 'viewer')])
    c.commit()
    c.close()

    def _db():
        k = sqlite3.connect(db)
        k.row_factory = sqlite3.Row
        return k

    monkeypatch.setattr(main, 'get_db', _db)
    monkeypatch.setattr(main, 'DATA_DIR', str(tmp_path))
    monkeypatch.setattr(main, 'IS_SERVER_EDITION', True)
    calls = {'install': [], 'download': []}
    monkeypatch.setattr(main, 'install_update', lambda p: calls['install'].append(p))
    return tmp_path, calls


def client(uid, role='user'):
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = uid
        s['role'] = role
        s['csrf_token'] = 't'
        if role == 'viewer':
            s['viewer_id'] = uid
    return c


def fake_update(monkeypatch, tmp_path, calls, url='https://github.com/stellio-app/stellio/releases/download/v9/p.zip', sha='abc'):
    monkeypatch.setattr(main, 'check_for_updates', lambda force=False: {'download_url': url, 'expected_sha256': sha})

    def dl(u, progress_callback=None, expected_sha256=None):
        calls['download'].append((u, expected_sha256))
        p = os.path.join(main._update_private_dir(), 'Stellio-Update-1.zip')
        open(p, 'wb').write(b'PK-contenu')
        return p

    monkeypatch.setattr(main, 'download_update', dl)


def test_compte_non_proprietaire_refuse_sur_serveur(env, monkeypatch):
    tmp_path, calls = env
    fake_update(monkeypatch, tmp_path, calls)
    r = client(2).post('/api/update/download', json={}, headers=H)
    assert r.status_code == 403 and r.get_json()['code'] == 'update_owner_only'
    r = client(2).post('/api/update/install', json={'installer_path': '/tmp/x.zip'}, headers=H)
    assert r.status_code == 403
    assert calls['download'] == [] and calls['install'] == []


def test_invite_refuse(env, monkeypatch):
    tmp_path, calls = env
    fake_update(monkeypatch, tmp_path, calls)
    assert client(3, 'viewer').post('/api/update/download', json={}, headers=H).status_code == 403


def test_url_du_client_ignoree(env, monkeypatch):
    tmp_path, calls = env
    fake_update(monkeypatch, tmp_path, calls)
    r = client(1).post('/api/update/download', json={'download_url': 'http://169.254.169.254/evil.zip'}, headers=H)
    assert r.status_code == 200 and r.get_json()['checksum_verified'] is True
    assert calls['download'] == [('https://github.com/stellio-app/stellio/releases/download/v9/p.zip', 'abc')]


def test_hote_non_autorise_refuse(env, monkeypatch):
    tmp_path, calls = env
    fake_update(monkeypatch, tmp_path, calls, url='https://evil.example/p.zip')
    r = client(1).post('/api/update/download', json={}, headers=H)
    assert r.status_code == 400 and calls['download'] == []


def test_pas_de_mise_a_jour_404(env, monkeypatch):
    monkeypatch.setattr(main, 'check_for_updates', lambda force=False: None)
    assert client(1).post('/api/update/download', json={}, headers=H).status_code == 404


def test_installation_chemin_libre_refuse(env, monkeypatch):
    tmp_path, calls = env
    libre = tmp_path / 'autre.zip'
    libre.write_bytes(b'PK')
    r = client(1).post('/api/update/install', json={'installer_path': str(libre)}, headers=H)
    assert r.status_code == 404 and r.get_json()['code'] == 'installer_unknown'
    assert calls['install'] == []


def test_installation_apres_telechargement_ok_puis_fichier_modifie_refuse(env, monkeypatch):
    tmp_path, calls = env
    fake_update(monkeypatch, tmp_path, calls)
    c = client(1)
    path = c.post('/api/update/download', json={}, headers=H).get_json()['installer_path']
    assert client(2).post('/api/update/install', json={'installer_path': path}, headers=H).status_code == 403
    open(path, 'ab').write(b'piege')
    r = c.post('/api/update/install', json={'installer_path': path}, headers=H)
    assert r.status_code == 409 and r.get_json()['code'] == 'installer_modified'
    path = c.post('/api/update/download', json={}, headers=H).get_json()['installer_path']
    r = c.post('/api/update/install', json={'installer_path': path}, headers=H)
    assert r.status_code == 200
    import time
    time.sleep(1.5)
    assert calls['install'] == [os.path.realpath(path)]


def test_installation_hors_dossier_prive_refusee_meme_si_enregistree(env, monkeypatch):
    tmp_path, calls = env
    hors = tmp_path / 'hors.zip'
    hors.write_bytes(b'PK')
    real = os.path.realpath(hors)
    import time
    main._update_downloads[real] = {'sha256': main._update_file_sha256(real), 'user_id': 1, 'ts': time.time()}
    assert client(1).post('/api/update/install', json={'installer_path': str(hors)}, headers=H).status_code == 404


def test_desktop_tout_compte_non_invite_peut_mettre_a_jour(env, monkeypatch):
    tmp_path, calls = env
    monkeypatch.setattr(main, 'IS_SERVER_EDITION', False)
    fake_update(monkeypatch, tmp_path, calls)
    assert client(2).post('/api/update/download', json={}, headers=H).status_code == 200


def test_inscription_fermee_sur_serveur_apres_premier_compte(env, monkeypatch):
    monkeypatch.delenv('STELLIO_ALLOW_REGISTRATION', raising=False)
    body = {'username': 'x', 'password': 'unmotdepasse-long', 'security_question_key': 'custom', 'security_answer': 'a'}
    r = main.app.test_client().post('/api/auth/register', json=body)
    assert r.status_code == 403 and r.get_json()['code'] == 'registration_closed'
    monkeypatch.setenv('STELLIO_ALLOW_REGISTRATION', '1')
    r = main.app.test_client().post('/api/auth/register', json={})
    assert r.status_code == 400


def test_mot_de_passe_dix_caracteres(env, monkeypatch):
    monkeypatch.setattr(main, 'IS_SERVER_EDITION', False)
    body = {'username': 'x', 'password': '123456789', 'security_question_key': 'custom', 'security_answer': 'a'}
    r = main.app.test_client().post('/api/auth/register', json=body)
    assert r.status_code == 400 and '10' in r.get_json()['error']


def test_zip_ratio_suspect_refuse(tmp_path):
    z = zipfile.ZipFile(io.BytesIO(), 'w')
    info = zipfile.ZipInfo('bombe.bin')
    info.file_size = 2 * 1024 ** 3
    info.compress_size = 1000
    with pytest.raises(main.UnsafeArchiveError):
        main._assert_member_sizes([(info.filename, info.file_size, info.compress_size)])
    main._assert_member_sizes([('ok.stl', 50 * 1024 ** 2, 1000)])
    main._assert_member_sizes([('gros.3mf', 3 * 1024 ** 3, 1024 ** 3)])


def test_fichier_trop_gros_refuse():
    with pytest.raises(main.UnsafeArchiveError):
        main._assert_member_sizes([('x', main.ARCHIVE_MAX_FILE_BYTES + 1, 0)])


def test_tar_fifo_refuse(tmp_path):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w') as t:
        ti = tarfile.TarInfo('pipe')
        ti.type = tarfile.FIFOTYPE
        t.addfile(ti)
    buf.seek(0)
    with tarfile.open(fileobj=buf) as t, pytest.raises(main.UnsafeArchiveError):
        main.safe_extract_tar(t, str(tmp_path / 'out'))
