import hashlib
import os
import re

import pytest

import main
from modules import plugin_security

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = 'A' * 32


def test_lien_de_partage_pair_valide_et_refus(monkeypatch):
    monkeypatch.setattr(main.socket, 'getaddrinfo', lambda host, port, proto=0: [(2, 1, 6, '', ('192.168.1.20', port))])
    assert main._peer_share_url_error(f'http://nas.local:5000/share/{TOKEN}') is None
    assert main._peer_share_url_error(f'https://exemple.org/share/{TOKEN}') is None
    for bad in ('file:///etc/passwd', 'ftp://h/share/' + TOKEN, f'http://u:p@h/share/{TOKEN}', f'http://h/share/{TOKEN}?x=1',
                'http://h/api/sources', 'http://h/share/court', f'http://h/share/{TOKEN}/../x', '', 'http://'):
        assert main._peer_share_url_error(bad), bad


def test_adresses_sensibles_refusees(monkeypatch):
    for ip in ('169.254.169.254', '0.0.0.0', '224.0.0.1', '::ffff:169.254.169.254'):
        monkeypatch.setattr(main.socket, 'getaddrinfo', lambda host, port, proto=0, ip=ip: [(2, 1, 6, '', (ip, port))])
        assert main._peer_share_url_error(f'http://h/share/{TOKEN}') == 'Adresse refusée', ip


class _Req:
    def __init__(self, remote, headers=None):
        self.remote_addr = remote
        self.headers = headers or {}


def test_ip_reelle_derriere_proxy_de_confiance(monkeypatch):
    monkeypatch.delenv('STELLIO_TRUSTED_PROXIES', raising=False)
    monkeypatch.setattr(main, 'request', _Req('127.0.0.1', {'X-Forwarded-For': '203.0.113.9, 10.0.0.1'}))
    assert main._client_ip() == '203.0.113.9'
    monkeypatch.setattr(main, 'request', _Req('127.0.0.1', {'CF-Connecting-IP': '198.51.100.4', 'X-Forwarded-For': '1.1.1.1'}))
    assert main._client_ip() == '198.51.100.4'
    monkeypatch.setattr(main, 'request', _Req('127.0.0.1', {'X-Forwarded-For': 'pas-une-ip'}))
    assert main._client_ip() == '127.0.0.1'


def test_en_tete_ignore_si_proxy_inconnu(monkeypatch):
    monkeypatch.delenv('STELLIO_TRUSTED_PROXIES', raising=False)
    monkeypatch.setattr(main, 'request', _Req('203.0.113.50', {'X-Forwarded-For': '1.2.3.4'}))
    assert main._client_ip() == '203.0.113.50'
    monkeypatch.setenv('STELLIO_TRUSTED_PROXIES', '203.0.113.0/24')
    assert main._client_ip() == '1.2.3.4'


def test_blocage_par_nom_et_adresse(monkeypatch):
    main._login_attempts.clear()
    monkeypatch.delenv('STELLIO_TRUSTED_PROXIES', raising=False)
    monkeypatch.setattr(main, 'request', _Req('198.51.100.1'))
    for _ in range(main.LOGIN_MAX_ATTEMPTS):
        main._record_failed_attempt('login', 'Proprio')
    assert main._check_rate_limit('login', 'proprio')[0] is False
    monkeypatch.setattr(main, 'request', _Req('198.51.100.2'))
    assert main._check_rate_limit('login', 'proprio')[0] is True
    main._login_attempts.clear()


def test_plafond_global_par_nom(monkeypatch):
    main._login_attempts.clear()
    monkeypatch.setattr(main, 'request', _Req('198.51.100.1'))
    for i in range(main.LOGIN_USER_MAX_ATTEMPTS):
        monkeypatch.setattr(main, 'request', _Req(f'198.51.100.{i + 1}'))
        main._record_failed_attempt('login', 'cible')
    monkeypatch.setattr(main, 'request', _Req('203.0.113.77'))
    assert main._check_rate_limit('login', 'cible')[0] is False
    main._clear_attempts('login', 'cible')
    assert main._check_rate_limit('login', 'cible')[0] is True
    main._login_attempts.clear()


def test_question_leurre_stable_et_parfois_personnalisee():
    seen = set()
    for i in range(200):
        n = f'inconnu{i}'
        k = main._decoy_security_question_key(n)
        assert k == main._decoy_security_question_key(n) and k in main.SECURITY_QUESTION_KEYS
        seen.add(k)
        if k == 'custom':
            assert main._decoy_custom_question(n) == main._decoy_custom_question(n) and main._decoy_custom_question(n).endswith('?')
    assert 'custom' in seen


def test_sha1_profil_opc_declare_non_cryptographique():
    src = open(os.path.join(ROOT, 'modules', 'slicer_project.py'), encoding='utf-8').read()
    assert not re.search(r'hashlib\.(md5|sha1)\(', src) and '_hl_sha1(' in src


def test_pas_de_jeton_thingiverse_dans_les_journaux():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    assert 'api_token[:' not in src


def test_mise_a_jour_sans_signature_ni_somme_refusee(tmp_path, monkeypatch):
    monkeypatch.setattr(plugin_security, 'OFFICIAL_PUBLIC_KEYS', ())
    monkeypatch.setenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', '1')
    monkeypatch.delenv('STELLIO_UPDATE_ALLOW_UNSIGNED', raising=False)
    monkeypatch.setattr(main, 'DATA_DIR', str(tmp_path))
    monkeypatch.setattr(main, '_update_forbidden', lambda: None)
    info = {'download_url': 'https://github.com/stellio-app/stellio/releases/download/v9/S.zip', 'expected_sha256': None,
            'version': '9.0.0', 'asset_filename': 'S.zip', 'update_signature': ''}
    monkeypatch.setattr(main, 'check_for_updates', lambda force=False: info)
    made = []

    def dl(u, progress_callback=None, expected_sha256=None):
        p = os.path.join(main._update_private_dir(), 'Stellio-Update-9.zip')
        open(p, 'wb').write(b'x')
        made.append(p)
        return p

    monkeypatch.setattr(main, 'download_update', dl)
    c = main.app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = 1
        s['role'] = 'user'
        s['csrf_token'] = 't'
    r = c.post('/api/update/download', json={}, headers={'X-CSRF-Token': 't'})
    assert r.status_code == 403 and r.get_json()['code'] == 'update_no_checksum'
    assert not os.path.exists(made[0])
    info['expected_sha256'] = hashlib.sha256(b'x').hexdigest()
    r = c.post('/api/update/download', json={}, headers={'X-CSRF-Token': 't'})
    assert r.status_code == 200
