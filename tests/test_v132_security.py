"""1.3.2 : secrets chiffrés en AES-256-GCM (authentifié, ancien format AES-CFB toujours lisible) et mots de passe hachés avec scrypt (anciens hash PBKDF2 / SHA-256 toujours acceptés puis remplacés à la connexion)."""
import hashlib
import os
import sqlite3

import pytest

os.environ.setdefault('STELLIO_NO_AUTO_INSTALL', '1')
os.environ.setdefault('STELLIO_PLUGIN_NO_BUILTIN_KEY', '1')


@pytest.fixture(scope='module')
def ns():
    import conftest
    return conftest.boot_main()


def _legacy_encrypt(ns, plain):
    iv = os.urandom(16)
    pad = 16 - (len(plain) % 16)
    c = ns['Cipher'](ns['algorithms'].AES(ns['ENCRYPTION_KEY']), ns['CFB'](iv), backend=ns['default_backend']())
    e = c.encryptor()
    return f"{iv.hex()}:{(e.update(plain.encode() + bytes([pad] * pad)) + e.finalize()).hex()}"


def test_new_secrets_are_authenticated_and_tamper_is_detected(ns):
    enc = ns['encrypt_password']('mot-de-passe-é€')
    assert enc.startswith('v2:') and ns['_is_encrypted_format'](enc) and not ns['_is_legacy_encrypted'](enc)
    assert ns['decrypt_password'](enc) == 'mot-de-passe-é€'
    assert ns['encrypt_password']('mot-de-passe-é€') != enc
    head, nonce, body = enc.split(':')
    flipped = body[:-1] + ('0' if body[-1] != '0' else '1')
    assert ns['decrypt_password'](f'{head}:{nonce}:{flipped}') is None


def test_legacy_cfb_secrets_still_decrypt(ns):
    old = _legacy_encrypt(ns, 'ancien-secret')
    assert ns['_is_legacy_encrypted'](old) and ns['decrypt_password'](old) == 'ancien-secret'
    assert ns['decrypt_account_secret'](old) == 'ancien-secret'


def test_upgrade_moves_legacy_secrets_to_gcm_and_keeps_a_backup(ns):
    conn = sqlite3.connect(ns['DB_PATH'])
    conn.row_factory = sqlite3.Row
    cols = {r[1] for r in conn.execute('PRAGMA table_info(account_credentials)')}
    need = {'user_id', 'platform', 'password_encrypted', 'api_key', 'session_cookies'}
    if not need <= cols:
        pytest.skip('schéma account_credentials différent')
    notnull = [r[1] for r in conn.execute('PRAGMA table_info(account_credentials)') if r[3] and r[4] is None and not r[5] and r[1] not in need]
    names = ['user_id', 'platform', 'password_encrypted', 'api_key', 'session_cookies'] + notnull
    vals = [1, 'TestSite', _legacy_encrypt(ns, 'pw'), _legacy_encrypt(ns, 'key'), _legacy_encrypt(ns, 'cookie')] + ['x'] * len(notnull)
    conn.execute(f"INSERT INTO account_credentials ({','.join(names)}) VALUES ({','.join('?' * len(names))})", vals)
    conn.commit()
    conn.close()
    assert ns['upgrade_legacy_secrets_to_gcm']() >= 1
    assert os.path.exists(ns['DB_PATH'] + '.avant-gcm')
    conn = sqlite3.connect(ns['DB_PATH'])
    row = conn.execute("SELECT password_encrypted, api_key, session_cookies FROM account_credentials WHERE platform='TestSite'").fetchone()
    conn.close()
    assert all(v.startswith('v2:') for v in row)
    assert [ns['decrypt_password'](v) for v in row] == ['pw', 'key', 'cookie']
    assert ns['upgrade_legacy_secrets_to_gcm']() == 0


def test_password_hashes_scrypt_and_legacy_formats(ns):
    h = ns['hash_pw_strong']('S3cret!')
    assert h.startswith('scrypt$') and ns['verify_pw_strong']('S3cret!', h) and not ns['verify_pw_strong']('autre', h)
    assert not ns['_is_legacy_hash'](h)
    salt = os.urandom(16).hex()
    pb = f"pbkdf2_sha256$200000${salt}${hashlib.pbkdf2_hmac('sha256', b'vieux', bytes.fromhex(salt), 200000).hex()}"
    assert ns['verify_pw_strong']('vieux', pb) and ns['_is_legacy_hash'](pb)
    sha = hashlib.sha256(b'tresvieux').hexdigest()
    assert ns['verify_pw_strong']('tresvieux', sha) and ns['_is_legacy_hash'](sha)
    assert not ns['verify_pw_strong']('x', 'scrypt$999999$8$2$' + salt + '$00')
    assert not ns['verify_pw_strong']('x', 'scrypt$garbage')
