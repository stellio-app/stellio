"""1.3.1 : bouton « Installer l'extension navigateur » (fenêtre Télécharger)."""
import io
import json
import os
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', DISPLAY=':0')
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
    return ns, c, row['id'], {'X-CSRF-Token': ck.value if ck else ''}


def test_setup_creates_token_folder_and_zip(srv, monkeypatch):
    ns, c, uid, H = srv
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})   # ce test couvre le parcours « dossier » ; le parcours boutique a ses propres tests
    opened = []
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: opened.append(('dir', p)) or True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: opened.append((b, u)) or True)
    anon = ns['app'].test_client()
    assert anon.post('/api/browser-extension/setup', json={}).status_code == 401
    assert anon.get('/api/browser-extension/zip').status_code == 401
    j = c.post('/api/browser-extension/setup', json={'browser': 'edge', 'base_url': 'http://192.168.1.20:5000'}, headers=H).get_json()
    assert j['success'] and j['extensions_url'] == 'edge://extensions'
    preset = json.load(open(os.path.join(X._ext_target_dir(), 'preset.json'), encoding='utf-8'))
    assert preset['url'] == 'http://192.168.1.20:5000' and preset['token'].startswith('stl_')
    assert j['token'] == preset['token'] and j['base_url'] == preset['url']
    B = {'Authorization': 'Bearer ' + preset['token']}
    assert anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/9-x'}, headers=B).status_code == 201
    assert anon.get('/api/v1/printers', headers=B).status_code == 403
    j2 = c.post('/api/browser-extension/setup', json={}, headers=H, environ_overrides={'REMOTE_ADDR': '127.0.0.1'}).get_json()
    assert j2['local'] and ('dir', X._ext_target_dir()) in opened and ('chrome', 'chrome://extensions') in opened
    opened.clear()
    j3 = c.post('/api/browser-extension/setup', json={}, headers=H, environ_overrides={'REMOTE_ADDR': '192.168.1.50'}).get_json()
    assert not j3['local'] and j3['folder'] == '' and not opened
    conn = ns['get_db']()
    n = conn.execute("SELECT COUNT(*) FROM api_tokens WHERE user_id = ? AND name = ? AND revoked_at IS NULL", (uid, X.EXT_TOKEN_NAME)).fetchone()[0]
    conn.close()
    assert n == 1
    assert anon.post('/api/v1/imports', json={'url': 'https://x.io/a'}, headers=B).status_code in (401, 403)
    mf = json.load(open(os.path.join(X._ext_target_dir(), 'manifest.json'), encoding='utf-8'))
    assert mf['icons']['128'] == 'icons/icon128.png' and os.path.isfile(os.path.join(X._ext_target_dir(), 'icons', 'icon48.png'))
    assert 'default_area' not in mf['action']      # Chrome/Edge : pas de clé inconnue (avertissement dans chrome://extensions)
    jf = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'open': False}, headers=H).get_json()
    assert jf['success'] and json.load(open(os.path.join(X._ext_target_dir(), 'manifest.json'), encoding='utf-8'))['action']['default_area'] == 'navbar'
    c.post('/api/browser-extension/setup', json={'open': False}, headers=H)   # remet le dossier au réglage Chrome
    z = c.get('/api/browser-extension/zip')
    names = zipfile.ZipFile(io.BytesIO(z.data)).namelist()
    assert z.status_code == 200 and 'stellio-extension/manifest.json' in names and 'stellio-extension/preset.json' in names


def test_setup_bad_url_and_viewer(srv, monkeypatch):
    ns, c, uid, H = srv
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: True)
    j = c.post('/api/browser-extension/setup', json={'base_url': 'javascript:alert(1)', 'open': False}, headers=H).get_json()
    assert j['base_url'].startswith('http://localhost')
    conn = ns['get_db']()
    conn.execute("INSERT OR IGNORE INTO users (username, password_hash, role, owner_id) VALUES ('invite131', 'x', 'viewer', ?)", (uid,))
    conn.commit()
    vid = conn.execute("SELECT id FROM users WHERE username = 'invite131'").fetchone()['id']
    conn.close()
    v = ns['app'].test_client()
    with v.session_transaction() as s:
        s['user_id'], s['role'], s['username'], s['viewer_id'] = uid, 'viewer', 'invite131', vid
    v.get('/api/auth/me')
    ck = v.get_cookie('stellio_csrf')
    assert v.post('/api/browser-extension/setup', json={}, headers={'X-CSRF-Token': ck.value if ck else ''}).status_code == 403


def test_files_and_ui_wiring():
    assert 'preset.json' in _read('browser-extension/popup.js') and 'permissions.contains' in _read('browser-extension/popup.js')
    assert 'installBrowserExtension' in _read('interface/script.js') and 'ext-install-btn' in _read('interface/index.html')
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', f'{l}.json'), encoding='utf-8'))
        for k in ('ext.install_btn', 'ext.ready', 'ext.note', 'ext.step_chrome', 'ext.step_firefox', 'ext.zip', 'ext.error'):
            assert d.get(k), (l, k)
    assert not os.path.exists(os.path.join(ROOT, 'browser-extension', 'preset.json'))


def test_extension_cors_preflight_passes_even_with_windows_browser_block(srv):
    ns, c, uid, H = srv
    app = ns['app']
    anon = app.test_client()
    ext = 'moz-extension://abc-123'
    r = anon.options('/api/v1/imports', headers={'Origin': ext, 'Access-Control-Request-Method': 'POST', 'Access-Control-Request-Headers': 'authorization,content-type'})
    assert r.status_code == 204 and r.headers['Access-Control-Allow-Origin'] == ext and 'Authorization' in r.headers['Access-Control-Allow-Headers']
    # un site web quelconque n'obtient pas d'en-tête CORS
    r2 = anon.options('/api/v1/imports', headers={'Origin': 'https://evil.example', 'Access-Control-Request-Method': 'POST'})
    assert 'Access-Control-Allow-Origin' not in r2.headers
    # simulation du blocage Windows (adresse locale, sans jeton d'application) : la pré-vérification d'extension passe, une page normale reste bloquée
    g = ns['_desktop_only_guard']
    ns_g = g.__globals__
    old = ns_g['BLOCK_PC_BROWSER']
    ns_g['BLOCK_PC_BROWSER'] = True
    try:
        assert anon.options('/api/v1/imports', headers={'Origin': ext}).status_code == 204
        assert anon.get('/api/files').status_code == 403
        assert anon.options('/api/v1/imports', headers={'Origin': 'https://evil.example'}).status_code == 403
    finally:
        ns_g['BLOCK_PC_BROWSER'] = old
    # la réponse réelle porte l'en-tête, sinon le navigateur refuse de lire le résultat
    r3 = anon.post('/api/v1/imports', json={'url': 'https://x.io/'}, headers={'Origin': ext})
    assert r3.headers.get('Access-Control-Allow-Origin') == ext


def test_extension_popup_follows_latest_preset_and_retries_on_refused_token():
    js = _read('browser-extension/popup.js')
    assert 'manual: true' in js and "no-store" in js and 'r.status === 401 || r.status === 403' in js and 'let s = await api.storage.local.get' in js


def test_extension_store_flow_and_manual_fallback(srv, monkeypatch, tmp_path):
    ns, c, _uid, _h = srv
    from modules import extras131 as X
    opened = []
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: opened.append((b, u)) or True)
    # sans adresse de boutique renseignée : parcours « dossier » inchangé
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})
    j0 = c.post('/api/browser-extension/setup', json={'browser': 'firefox'}, headers=_h).get_json()
    assert j0['success'] and not j0.get('store') and 'zip_url' in j0
    # avec une adresse de boutique : la fiche s'ouvre dans le navigateur choisi, adresse et jeton sont renvoyés pour être collés
    monkeypatch.setattr(X, '_ext_store_links', lambda: {'firefox': 'https://addons.mozilla.org/firefox/addon/envoyer-vers-stellio/'})
    opened.clear()
    j = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'base_url': 'http://192.168.1.20:5000'}, environ_overrides={'REMOTE_ADDR': '127.0.0.1'}, headers=_h).get_json()
    assert j['store'] and j['store_url'].startswith('https://addons.mozilla.org/') and j['token'].startswith('stl_') and j['base_url'] == 'http://192.168.1.20:5000'
    assert opened == [('firefox', j['store_url'])]
    anon = ns['app'].test_client()
    assert anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/77-x'}, headers={'Authorization': 'Bearer ' + j['token']}).status_code == 201
    # « installer à la main » reste possible
    jm = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'manual': True, 'open': False}, headers=_h).get_json()
    assert jm['success'] and not jm.get('store') and 'extensions_url' in jm
    # le dossier préparé ne contient pas le fichier des adresses de boutique
    assert not os.path.exists(os.path.join(X._ext_target_dir(), 'store-links.json'))


def test_extension_store_links_only_accept_official_https_hosts(tmp_path, monkeypatch):
    from modules import extras131 as X
    d = tmp_path / 'browser-extension'
    d.mkdir()
    (d / 'store-links.json').write_text(json.dumps({'chrome': 'https://evil.example/x', 'edge': 'http://microsoftedge.microsoft.com/addons/detail/abc',
                                                    'firefox': 'https://addons.mozilla.org/firefox/addon/x/'}), encoding='utf-8')
    monkeypatch.setattr(X, '_ext_source_dir', lambda: str(d))
    assert X._ext_store_links() == {'firefox': 'https://addons.mozilla.org/firefox/addon/x/'}
    (d / 'store-links.json').write_text('{ pas du json', encoding='utf-8')
    assert X._ext_store_links() == {}


def test_extension_credentials_status_reveal_revoke(srv, monkeypatch):
    ns, c, uid, _h = srv
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: True)
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})
    anon = ns['app'].test_client()
    assert anon.get('/api/browser-extension/status').status_code == 401
    assert anon.post('/api/browser-extension/reveal').status_code == 401
    c.post('/api/browser-extension/revoke', headers=_h)
    assert c.get('/api/browser-extension/status').get_json() == {'configured': False, 'connected': False}
    assert c.post('/api/browser-extension/reveal', headers=_h).status_code == 404
    j = c.post('/api/browser-extension/setup', json={'browser': 'edge', 'base_url': 'http://192.168.1.20:5000', 'open': False}, headers=_h).get_json()
    st = c.get('/api/browser-extension/status').get_json()
    assert st['configured'] and not st['connected'] and st['base_url'] == 'http://192.168.1.20:5000' and 'token' not in st and st['browser'] == 'edge'
    rv = c.post('/api/browser-extension/reveal', headers=_h)
    assert rv.status_code == 200 and rv.headers['Cache-Control'] == 'no-store' and rv.get_json()['token'].startswith('stl_')
    assert c.get('/api/browser-extension/reveal').status_code in (404, 405)   # jamais accessible en GET
    # première utilisation (test de connexion de l'extension : GET /api/v1/me) -> « connectée »
    tok = rv.get_json()['token']
    assert anon.get('/api/v1/me', headers={'Authorization': 'Bearer ' + tok}).status_code == 200
    assert c.get('/api/browser-extension/status').get_json()['connected'] is True
    # nouveau jeton : l'état repart à « en attente » et le réaffichage donne le nouveau
    c.post('/api/browser-extension/setup', json={'browser': 'edge', 'open': False}, headers=_h)
    assert c.get('/api/browser-extension/status').get_json()['connected'] is False
    assert c.post('/api/browser-extension/reveal', headers=_h).get_json()['token'] != tok
    assert c.post('/api/browser-extension/revoke', headers=_h).get_json()['success']
    assert c.get('/api/browser-extension/status').get_json()['configured'] is False
    assert anon.get('/api/v1/me', headers={'Authorization': 'Bearer ' + tok}).status_code == 401


def test_extension_popup_saves_settings_before_asking_permission():
    """La fenêtre d'autorisation de Chrome/Edge ferme le panneau : les réglages doivent déjà être enregistrés à ce moment-là."""
    js = _read('browser-extension/popup.js')
    save = js[js.index("$('save').onclick"):js.index("$('send').onclick")]
    assert save.index('storage.local.set') < save.index('permissions.request')
