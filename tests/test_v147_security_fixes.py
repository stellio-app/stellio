import hashlib
import json
import os
import re
from pathlib import Path

from conftest import load_from_main

ROOT = Path(__file__).resolve().parent.parent
LANGS = ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja')


def _bind_ns(edition, settings, first_launch=False, saved=None):
    store = dict(settings)

    def _save(s):
        if saved is not None:
            saved.append(dict(s))
        store.clear()
        store.update(s)

    return load_from_main(['_server_bind_host', '_lan_access_enabled'], {
        'IS_SERVER_EDITION': edition,
        'load_settings': lambda: store,
        'save_settings': _save,
        'is_first_launch': lambda: first_launch,
    })


def test_bind_server_edition_keeps_all_interfaces(monkeypatch):
    monkeypatch.delenv('STELLIO_BIND', raising=False)
    assert _bind_ns(True, {'lan_access': False})['_server_bind_host']() == '0.0.0.0'


def test_bind_env_variable_wins(monkeypatch):
    monkeypatch.setenv('STELLIO_BIND', '192.168.1.5')
    assert _bind_ns(False, {'lan_access': False})['_server_bind_host']() == '192.168.1.5'


def test_bind_desktop_follows_setting(monkeypatch):
    monkeypatch.delenv('STELLIO_BIND', raising=False)
    assert _bind_ns(False, {'lan_access': False})['_server_bind_host']() == '127.0.0.1'
    assert _bind_ns(False, {'lan_access': True})['_server_bind_host']() == '0.0.0.0'


def test_bind_desktop_new_install_is_local_only(monkeypatch):
    monkeypatch.delenv('STELLIO_BIND', raising=False)
    saved = []
    ns = _bind_ns(False, {}, first_launch=True, saved=saved)
    assert ns['_server_bind_host']() == '127.0.0.1'
    assert saved and saved[-1]['lan_access'] is False


def test_bind_desktop_existing_install_unchanged(monkeypatch):
    monkeypatch.delenv('STELLIO_BIND', raising=False)
    saved = []
    ns = _bind_ns(False, {}, first_launch=False, saved=saved)
    assert ns['_server_bind_host']() == '0.0.0.0'
    assert saved and saved[-1]['lan_access'] is True


def test_decoy_question_is_stable_and_valid():
    class _App:
        secret_key = 'k' * 64

    ns = load_from_main(['_decoy_security_question_key', 'SECURITY_QUESTION_KEYS'], {'app': _App(), 'hashlib': hashlib})
    f = ns['_decoy_security_question_key']
    assert f('inconnu') == f('inconnu') == f(' INCONNU ')
    assert f('x') in ns['SECURITY_QUESTION_KEYS'] - {'custom'}
    assert len({f(f'user{i}') for i in range(60)}) > 1


def test_security_question_route_is_limited_and_uniform():
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    body = src[src.index("def api_get_security_question"):src.index("def _decoy_security_question_key")]
    assert "_check_ip_rate_limit('secq')" in body and '429' in body
    assert '404' not in body and 'Utilisateur introuvable' not in body
    assert '_decoy_security_question_key(username)' in body


def test_csp_hardening_headers():
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    seg = src[src.index('def _set_security_headers'):src.index('_CSP_REPORT_ONLY_POLICY = (')]
    assert "form-action 'self'" in seg and "object-src 'none'" in seg and "frame-ancestors 'self'" in seg
    assert "'Permissions-Policy'" in seg and '_csp_strict()' in seg
    cond = seg.index('if _csp_strict()')
    strict, wide = seg[seg.rindex('+ (', 0, cond):cond], seg[cond:seg.index("object-src")]
    assert "connect-src 'self' ws: wss: blob: data:" in strict and 'http:' not in strict.replace('https:', '')
    assert "connect-src 'self' http: https:" in wide


def test_revoked_plugin_keys(monkeypatch, tmp_path):
    from modules import plugin_security as ps
    monkeypatch.setattr(ps, 'DATA_DIR', str(tmp_path))
    monkeypatch.delenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', raising=False)
    monkeypatch.delenv('STELLIO_PLUGIN_REVOKED_KEYS', raising=False)
    official = ps.OFFICIAL_PUBLIC_KEYS[0]
    other = 'ab' * 32
    monkeypatch.setenv('STELLIO_PLUGIN_PUBKEYS', other)
    assert official in ps.trusted_keys() and other in ps.trusted_keys()
    monkeypatch.setenv('STELLIO_PLUGIN_REVOKED_KEYS', ps.fingerprint(official))
    assert ps.trusted_keys() == [other]
    (tmp_path / 'plugins').mkdir()
    (tmp_path / 'plugins' / 'revoked_keys.json').write_text(json.dumps([other]), encoding='utf-8')
    assert ps.trusted_keys() == [ps.NO_TRUSTED_KEY]
    assert ps.verify('a' * 128, b'm', ps.trusted_keys()) is None


def test_lan_access_ui_and_i18n():
    html = (ROOT / 'interface/index.html').read_text(encoding='utf-8')
    js = (ROOT / 'interface/script.js').read_text(encoding='utf-8')
    assert 'id="lan-access-toggle"' in html and 'toggleLanAccess(this.checked)' in html
    assert 'window.toggleLanAccess' in js and 'lan_access: enabled' in js
    for lg in LANGS:
        d = json.loads((ROOT / 'languages' / f'{lg}.json').read_text(encoding='utf-8'))
        for k in ('settings.lan_access', 'settings.lan_access_hint', 'toast.lan_access_restart'):
            assert d.get(k), (lg, k)


def test_docs_mention_new_settings():
    sec = (ROOT / 'docs/SECURITY.md').read_text(encoding='utf-8')
    for needle in ('STELLIO_BIND', 'STELLIO_CSP_STRICT', 'STELLIO_PLUGIN_REVOKED_KEYS', 'revoked_keys.json'):
        assert needle in sec, needle
    assert re.search(r'\d+\.\d+\.\d+', (ROOT / 'docs/RELEASE.md').read_text(encoding='utf-8'))


def test_update_prompt_comes_first_after_sign_in():
    src = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    i = src.index('async init() {', src.index('const UpdateManager'))
    seg = src[i:i + 1500]
    assert seg.index('checkForUpdates(true)') < seg.index('checkAndShowChangelog()')
    main = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    assert 'def _prewarm_update_check' in main
    assert main.count('_prewarm_update_check()') >= 2


def test_plugin_install_is_serialized_and_restart_offered_once():
    js = open(os.path.join(ROOT, 'interface', 'suite.js'), encoding='utf-8').read()
    assert 'plBusy' in js and 'restartOpen' in js and "tr('plugin_busy'" in js
    for lang in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.load(open(os.path.join(ROOT, 'languages', lang + '.json'), encoding='utf-8'))
        assert d.get('suite.plugin_busy')


def _smb_paths():
    import importlib.util
    spec = importlib.util.spec_from_file_location('smb_paths_under_test', str(ROOT / 'modules' / '_smb_paths.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_smb_paths_are_cleaned():
    m = _smb_paths()
    assert m.clean_unc('\\\\\\\\DISKSTATION2\\\\Objets 3D') == '\\\\DISKSTATION2\\Objets 3D'
    assert m.clean_unc('//nas//share/sub/') == '\\\\nas\\share\\sub'
    assert m.clean_unc('C:\\x') == 'C:\\x'
    assert m.clean_part('\\\\NAS\\') == 'NAS'
    assert m.clean_part('\\Objets 3D') == 'Objets 3D'


def test_smb_source_repair_remaps_file_paths():
    import sqlite3
    m = _smb_paths()
    c = sqlite3.connect(':memory:')
    c.execute('create table sources(id integer primary key, type text, path text)')
    c.execute('create table favorites(file_path text)')
    c.execute("insert into sources values(1, 'smb', ?)", ('\\\\\\\\DISKSTATION2\\\\Objets 3D',))
    for p in ('////DISKSTATION2//Objets 3D/a/b.stl', '////DISKSTATION2//Objets 3DX/z.stl', 'C:/x/y.stl'):
        c.execute('insert into favorites values(?)', (p,))
    assert m.repair_sources(c) == [('\\\\\\\\DISKSTATION2\\\\Objets 3D', '\\\\DISKSTATION2\\Objets 3D')]
    assert c.execute('select path from sources').fetchone()[0] == '\\\\DISKSTATION2\\Objets 3D'
    got = sorted(r[0] for r in c.execute('select file_path from favorites'))
    assert got == ['////DISKSTATION2//Objets 3DX/z.stl', '//DISKSTATION2/Objets 3D/a/b.stl', 'C:/x/y.stl']
    assert m.repair_sources(c) == []


def test_smb_cleanup_is_wired_in_main_and_form():
    main = (ROOT / 'main.py').read_text(encoding='utf-8')
    assert 'def _repair_smb_sources' in main and main.count('_repair_smb_sources()') >= 1
    assert "_smb_paths.clean_unc(path)" in main and '_smb_paths.clean_part(' in main
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert js.count(".filter(Boolean).join('')") >= 2


def test_switch_user_menu_only_with_several_accounts():
    main = (ROOT / 'main.py').read_text(encoding='utf-8')
    assert 'def _accounts_count' in main and main.count('"accounts_count": _accounts_count()') == 2
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    i = js.index('function setupSwitchUser')
    seg = js[i:i + 1800]
    assert 'accounts_count' in seg and '>= 2' in seg and '/api/auth/logout' in seg and 'REMEMBER_LOGIN_KEY' in seg and 'location.reload()' in seg
    assert 'setupSwitchUser(user)' in js
    for lang in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.load(open(str(ROOT / 'languages' / (lang + '.json')), encoding='utf-8'))
        for k in ('title', 'question', 'yes', 'no'):
            assert d.get('auth.switch_user_' + k)
