import hashlib
import os
import sqlite3

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

import main
from modules import plugin_security

H = {'X-CSRF-Token': 't'}


@pytest.fixture
def data(tmp_path, monkeypatch):
    d = tmp_path / 'data'
    (d / 'imports').mkdir(parents=True)
    (d / 'flask_secret.key').write_text('secret')
    (d / 'stellio.db').write_bytes(b'SQLite')
    monkeypatch.setattr(main, 'DATA_DIR', str(d))
    return d


def test_dossier_de_donnees_et_fichiers_secrets_proteges(data, tmp_path):
    assert main._is_sensitive_local_path(str(data / 'flask_secret.key'))
    assert main._is_sensitive_local_path(str(data / 'stellio.db'))
    assert main._is_sensitive_local_path(str(data / 'plugins' / 'x' / 'a.py'))
    assert main._is_sensitive_local_path('/etc/passwd')
    assert main._is_sensitive_local_path(str(tmp_path / '.ssh' / 'id_rsa'))
    assert main._is_sensitive_local_path(str(tmp_path / 'm' / 'cle.pem'))
    assert not main._is_sensitive_local_path(str(data / 'imports' / 'a.stl'))
    assert not main._is_sensitive_local_path(str(tmp_path / 'modeles' / 'a.stl'))


def test_source_racine_donnees_ou_parent_refusee(data, tmp_path):
    assert main._source_root_forbidden('/')
    assert main._source_root_forbidden('/etc')
    assert main._source_root_forbidden(str(data))
    assert main._source_root_forbidden(str(tmp_path))
    assert main._source_root_forbidden(str(data / 'plugins'))
    assert main._source_root_forbidden('')
    assert main._source_root_forbidden('a\0b')
    modeles = tmp_path.parent / (tmp_path.name + '_modeles')
    modeles.mkdir()
    assert main._source_root_forbidden(str(modeles)) is None
    assert main._source_root_forbidden(str(data / 'imports')) is None
    assert main._source_root_forbidden('//nas/partage') is None


def test_lecture_fichier_secret_refusee_meme_dans_une_source(data, monkeypatch):
    monkeypatch.setattr(main, '_is_path_within_sources', main._is_path_within_sources)
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = 'user'
        s['csrf_token'] = 't'
    monkeypatch.setattr(main, 'get_db', lambda: _conn_sources(str(data)))
    r = c.get('/api/file/data', query_string={'path': str(data / 'flask_secret.key')})
    assert r.status_code == 403
    r = c.get('/api/file/data', query_string={'path': str(data / 'stellio.db')})
    assert r.status_code == 403


def _conn_sources(path):
    k = sqlite3.connect(':memory:')
    k.row_factory = sqlite3.Row
    k.execute("CREATE TABLE sources (id INTEGER PRIMARY KEY, user_id INTEGER, name TEXT, type TEXT, path TEXT, config TEXT)")
    k.execute("INSERT INTO sources (user_id, name, type, path, config) VALUES (1, 'x', 'folder', ?, '{}')", (path,))
    k.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)")
    k.execute("INSERT INTO users VALUES (1, 'u', 'user')")
    return k


def test_ajout_source_donnees_refuse_par_api(data, monkeypatch, tmp_path):
    monkeypatch.setattr(main, '_do_background_scan', lambda *a, **k: None)
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = 'user'
        s['csrf_token'] = 't'
    r = c.post('/api/sources', json={'type': 'folder', 'path': str(data), 'name': 'x'}, headers=H)
    assert r.status_code == 403 and r.get_json()['code'] == 'source_forbidden'
    r = c.post('/api/sources', json={'type': 'folder', 'path': '/', 'name': 'x'}, headers=H)
    assert r.status_code == 403


def _key():
    k = Ed25519PrivateKey.generate()
    pub = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    return k, pub


def test_signature_mise_a_jour_valide_invalide_absente(monkeypatch):
    k, pub = _key()
    monkeypatch.setattr(plugin_security, 'OFFICIAL_PUBLIC_KEYS', (pub,))
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', raising=False)
    monkeypatch.delenv('STELLIO_UPDATE_ALLOW_UNSIGNED', raising=False)
    sha = hashlib.sha256(b'archive').hexdigest()
    sig = k.sign(plugin_security.update_message('Stellio.zip', '1.5.2', sha)).hex()
    assert main._check_update_signature('Stellio.zip', '1.5.2', sha, sig)[0] is True
    assert main._check_update_signature('Stellio.zip', '1.5.3', sha, sig)[1] == 'update_signature_invalid'
    assert main._check_update_signature('Autre.zip', '1.5.2', sha, sig)[0] is False
    assert main._check_update_signature('Stellio.zip', '1.5.2', hashlib.sha256(b'x').hexdigest(), sig)[0] is False
    ok, code, _msg = main._check_update_signature('Stellio.zip', '1.5.2', sha, '')
    assert (ok, code) == (False, 'update_unsigned')


def test_absence_de_signature_autorisee_seulement_par_variable(monkeypatch):
    k, pub = _key()
    monkeypatch.setattr(plugin_security, 'OFFICIAL_PUBLIC_KEYS', (pub,))
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', raising=False)
    monkeypatch.setenv('STELLIO_UPDATE_ALLOW_UNSIGNED', '1')
    sha = hashlib.sha256(b'a').hexdigest()
    assert main._check_update_signature('s.zip', '1', sha, '')[0] is True
    assert main._check_update_signature('s.zip', '1', sha, 'ab' * 64)[0] is False


def test_telechargement_non_signe_supprime_et_refuse(tmp_path, monkeypatch):
    k, pub = _key()
    monkeypatch.setattr(plugin_security, 'OFFICIAL_PUBLIC_KEYS', (pub,))
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', raising=False)
    monkeypatch.delenv('STELLIO_UPDATE_ALLOW_UNSIGNED', raising=False)
    monkeypatch.setattr(main, 'DATA_DIR', str(tmp_path))
    monkeypatch.setattr(main, '_update_forbidden', lambda: None)
    url = 'https://github.com/stellio-app/stellio/releases/download/v9/Stellio-9.zip'
    sha = hashlib.sha256(b'PK-contenu').hexdigest()
    info = {'download_url': url, 'expected_sha256': sha, 'version': '9.0.0', 'asset_filename': 'Stellio-9.zip', 'update_signature': ''}
    monkeypatch.setattr(main, 'check_for_updates', lambda force=False: info)
    made = []

    def dl(u, progress_callback=None, expected_sha256=None):
        p = os.path.join(main._update_private_dir(), 'Stellio-Update-2.zip')
        open(p, 'wb').write(b'PK-contenu')
        made.append(p)
        return p

    monkeypatch.setattr(main, 'download_update', dl)
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = 'user'
        s['csrf_token'] = 't'
    r = c.post('/api/update/download', json={}, headers=H)
    assert r.status_code == 403 and r.get_json()['code'] == 'update_unsigned'
    assert made and not os.path.exists(made[0])
    info['update_signature'] = k.sign(plugin_security.update_message('Stellio-9.zip', '9.0.0', sha)).hex()
    r = c.post('/api/update/download', json={}, headers=H)
    assert r.status_code == 200 and r.get_json()['signature_verified'] is True
