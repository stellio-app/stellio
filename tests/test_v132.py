"""1.3.2 : goulots d'étranglement de la bibliothèque (scan périodique, cache, plateaux 3MF, miniatures, boucle du navigateur)."""
import json
import os
import re
import tempfile
import time
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    ns = boot_main(data_dir=tempfile.mkdtemp(), skip_on_error=False)
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    lib = tempfile.mkdtemp()
    for i in range(12):
        with open(os.path.join(lib, f'm{i}.stl'), 'wb') as f:
            f.write(b'solid x\nendsolid x\n' + bytes(i))
    return ns, lib


def _src(lib):
    return [{'id': 1, 'name': 'lib132', 'type': 'folder', 'path': lib, 'config': ''}]


def _cache(ns):
    return json.load(open(ns['CACHE_FILE'], encoding='utf-8'))


def test_version_132():
    assert 'CURRENT_VERSION = "1.4.8"' in _read('main.py')
    d = json.load(open(os.path.join(ROOT, 'changelog.json'), encoding='utf-8'))
    e = next(x for x in d if x['version'] == '1.3.2')
    assert set(e['items']) == set(LANGS) and len({len(v) for v in e['items'].values()}) == 1
    assert d == json.load(open(os.path.join(ROOT, 'languages', 'changelog.json'), encoding='utf-8'))
    assert "versionName \'1.4.8\'" in _read('apk-src/app/build.gradle') and 'versionCode 148' in _read('apk-src/app/build.gradle')
    assert os.path.exists(os.path.join(ROOT, 'docs', 'RELEASE.md'))


def test_scan_without_change_leaves_cache_file_untouched(srv):
    ns, lib = srv
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    first = _cache(ns)
    assert len(first['files']) == 12
    st1 = os.stat(ns['CACHE_FILE'])
    time.sleep(0.05)
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    st2 = os.stat(ns['CACHE_FILE'])
    assert (st1.st_mtime_ns, st1.st_size) == (st2.st_mtime_ns, st2.st_size)
    assert _cache(ns)['changed_at'] == first['changed_at']


def test_scan_with_a_new_file_rewrites_and_signals_change(srv):
    ns, lib = srv
    before = _cache(ns)
    time.sleep(0.05)
    with open(os.path.join(lib, 'nouveau.stl'), 'wb') as f:
        f.write(b'solid y\nendsolid y\n')
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    after = _cache(ns)
    assert len(after['files']) == 13
    assert after['changed_at'] > before['changed_at']
    app = ns['app']
    c = app.test_client()
    conn = ns['get_db']()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    conn.close()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = row['id'], 'admin', 'admin'
    assert c.get(f"/api/files/changes?since={before['changed_at'] - 1}").get_json()['has_changes'] is True
    assert c.get(f"/api/files/changes?since={after['changed_at'] + 1}").get_json()['has_changes'] is False


def test_unchanged_scan_refreshes_timestamp_after_an_hour_without_signalling_change(srv):
    ns, lib = srv
    cache = _cache(ns)
    cache['timestamp'] -= 7200
    cache['changed_at'] = cache['timestamp'] - 5
    json.dump(cache, open(ns['CACHE_FILE'], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    new = _cache(ns)
    assert time.time() - new['timestamp'] < 60
    assert new['changed_at'] == cache['changed_at']


def test_date_added_is_kept_between_scans(srv):
    ns, lib = srv
    cache = _cache(ns)
    for f in cache['files']:
        f['date_added'] = '2020-01-02 03:04:05'
    json.dump(cache, open(ns['CACHE_FILE'], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(lib, 'm0.stl'), 'ab') as f:
        f.write(b'x')
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    files = {f['name']: f for f in _cache(ns)['files']}
    assert files['m1.stl']['date_added'] == '2020-01-02 03:04:05'
    assert files['m0.stl']['date_added'] == '2020-01-02 03:04:05'


def _make_3mf(path, plates):
    cfg = '<config>' + ''.join(f'<plate><metadata key="plater_id" value="{i + 1}"/></plate>' for i in range(plates)) + '</config>'
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('3D/3dmodel.model', '<model/>')
        z.writestr('Metadata/model_settings.config', cfg)


def test_plate_count_is_memoized_until_the_file_changes(srv):
    ns, _ = srv
    memo = ns['_plate_count_memoized']
    calls = []

    def compute():
        calls.append(1)
        return 3

    ns['_PLATE_COUNT_MEMO'].clear()
    assert memo('/x/a.3mf', 10, 100, compute) == 3
    assert memo('/x/a.3mf', 10, 100, compute) == 3
    assert len(calls) == 1
    assert memo('/x/a.3mf', 11, 100, compute) == 3
    assert memo('/x/a.3mf', 11, 101, compute) == 3
    assert len(calls) == 3


def test_scan_reads_each_3mf_only_once(srv):
    ns, _ = srv
    d = tempfile.mkdtemp()
    for i in range(5):
        _make_3mf(os.path.join(d, f'p{i}.3mf'), 2)
    ns['_PLATE_COUNT_MEMO'].clear()
    g = ns['scan_local_folder'].__globals__
    real = g['get_3mf_plate_count']
    n = []

    def counting(src):
        n.append(1)
        return real(src)

    g['get_3mf_plate_count'] = counting
    try:
        r1 = ns['scan_local_folder'](d)
        r2 = ns['scan_local_folder'](d)
    finally:
        g['get_3mf_plate_count'] = real
    assert len(n) == 5
    assert [f['plate_count'] for f in r1] == [f['plate_count'] for f in r2]


def test_thumbnail_flush_spacing_adapts_to_cost_and_never_loses_updates(srv):
    ns, lib = srv
    ns['_do_background_scan'](_src(lib), None, blocking=True)
    path = _cache(ns)['files'][0]['path']
    g = ns['update_cache_thumb_status'].__globals__
    g['_last_flush_cost'] = 0.0
    g['_last_thumb_flush'] = time.time()
    ns['update_cache_thumb_status'](path, True)
    assert path in ns['_pending_thumb_updates']
    ns['flush_pending_thumb_updates']()
    assert not ns['_pending_thumb_updates']
    assert [f for f in _cache(ns)['files'] if f['path'] == path][0]['has_thumb'] is True
    t = g.get('_trailing_flush_timer')
    if t is not None:
        t.cancel()
        g['_trailing_flush_timer'] = None


def test_client_loop_has_no_giant_join_strings():
    js = _read('interface/script.js')
    body = js[js.index('function startAutoFileMonitor'):]
    body = body[:body.index('function escapeHtml')]
    assert ".join('|')" not in body and '_libChanged' in body


def test_lazy_import_proxy_loads_on_first_use(srv):
    ns, _ = srv
    p = ns['_LazyImport']('json')
    assert 'lazy import json' in repr(p)
    assert p.dumps({'a': 1}) == '{"a": 1}'
    assert hasattr(p, 'loads') and not hasattr(p, 'nexiste_pas')


def test_boot_does_not_import_trimesh_nor_run_the_modules_report_synchronously():
    import subprocess
    import sys
    code = (
        "import os, sys, tempfile, time\n"
        "os.environ.update(STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')\n"
        f"sys.path[:0] = [{os.path.join(ROOT, 'tests')!r}, {ROOT!r}]\n"
        "from conftest import boot_main\n"
        "ns = boot_main(data_dir=tempfile.mkdtemp(), skip_on_error=False)\n"
        "print('TRIMESH', 'trimesh' in sys.modules, 'SCIPY', 'scipy' in sys.modules, 'REPORT', ns['_MODULES_REPORT'] is None)\n"
        "ns['_modules_report_timer'].cancel()\n"
        "import trimesh as _t\n"
        "print('USE', ns['trimesh'].Trimesh is _t.Trimesh, ns['tra'].translation_matrix([1, 2, 3])[0][3])\n"
    )
    out = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, timeout=240, cwd=ROOT)
    assert 'TRIMESH False SCIPY False REPORT True' in out.stdout, out.stdout + out.stderr
    assert 'USE True 1.0' in out.stdout, out.stdout + out.stderr


def test_modules_report_is_available_on_demand(srv):
    ns, _ = srv
    rep = ns['_modules_report_get']()
    assert isinstance(rep, list) and rep and {'import', 'pip', 'installed'} <= set(rep[0])


def test_module_check_stamp_rules(srv):
    import sys
    ns, _ = srv
    fake = sys.modules.get('pyrender')
    if fake is not None and getattr(fake, '__spec__', None) is None:
        sys.modules.pop('pyrender')
    else:
        fake = None
    try:
        _stamp_rules(ns)
    finally:
        if fake is not None:
            sys.modules['pyrender'] = fake


def _stamp_rules(ns):
    key = ns['_module_check_key']()
    assert key and key == ns['_module_check_key']()
    path = os.path.join(tempfile.mkdtemp(), 'sous', 'module_check_ok.json')
    assert ns['_module_check_stamp_valid'](path, key) is False
    ns['_module_check_stamp_write'](path, key)
    assert ns['_module_check_stamp_valid'](path, key) is True
    assert ns['_module_check_stamp_valid'](path, key + 'x') is False
    old = json.load(open(path))
    old['checked_at'] -= 8 * 86400
    json.dump(old, open(path, 'w'))
    assert ns['_module_check_stamp_valid'](path, key) is False
    ns['_module_check_stamp_write'](path, key)
    g = ns['_module_check_stamp_valid'].__globals__
    saved = list(g['_REQUIRED_MODULES'])
    g['_REQUIRED_MODULES'] = saved + [('module_qui_nexiste_pas_xyz', 'x', None, None)]
    try:
        assert ns['_module_check_stamp_valid'](path, key) is False
    finally:
        g['_REQUIRED_MODULES'] = saved


def test_every_download_path_reports_bytes_with_the_percentage():
    """Régression : les téléchargements MakerWorld / Printables / Thingiverse… affichaient « 0.0/0.0 Mo » car seul le % était publié."""
    src = _read('main.py')
    lines = src.split('\n')
    idx = [i for i, l in enumerate(lines) if "['percentage'] = base_pct + file_pct" in l]
    assert len(idx) == 5
    for i in idx:
        assert "['current'] = downloaded_bytes" in lines[i + 1] and "['total'] = total_bytes" in lines[i + 2]


def test_download_progress_endpoint_returns_bytes(srv):
    ns, _ = srv
    ns['active_downloads'][991] = {'filename': 'a.3mf', 'percentage': 50, 'current': 5 * 1048576, 'total': 10 * 1048576}
    try:
        c = ns['app'].test_client()
        with c.session_transaction() as s:
            s['user_id'], s['role'], s['username'] = 1, 'admin', 'admin'
        d = c.get('/api/download/progress/991').get_json()
        assert d['current'] == 5 * 1048576 and d['total'] == 10 * 1048576 and d['percentage'] == 50
    finally:
        ns['active_downloads'].pop(991, None)


def _step_writer():
    src = _read('bundled_plugins/file-tools/file_convert.py')
    ns = {'np': pytest.importorskip('numpy')}
    exec(src[src.index('def _step_text'):src.index('CONVERT_UNIT_TO_MM')], ns)
    return ns


def test_converter_offers_step_and_stp_as_output():
    html = _read('interface/index.html')
    out = html[html.index('id="converter-output-format"'):]
    out = out[:out.index('</select>')]
    assert 'value="step"' in out and 'value="stp"' in out
    plugin = _read('bundled_plugins/file-tools/file_convert.py')
    assert "'step': ('step', 'step'), 'stp': ('step', 'stp')" in plugin
    js = _read('interface/script.js')
    assert "outputFormat === 'step' || outputFormat === 'stp'" in js and 'converter-step-note' in js
    for lang in LANGS:
        assert json.load(open(os.path.join(ROOT, 'languages', f'{lang}.json'), encoding='utf-8'))['converter.step_note'].strip()


def test_step_export_roundtrips_through_opencascade(tmp_path):
    cascadio = pytest.importorskip('cascadio')
    trimesh = pytest.importorskip('trimesh')
    w = _step_writer()['_write_step_faceted']
    for mesh in (trimesh.creation.box(extents=(20, 30, 40)), trimesh.creation.cylinder(radius=8, height=25, sections=48)):
        p = tmp_path / 'p.stp'
        w(mesh, str(p), "Pièce d'essai")
        text = p.read_text(encoding='ascii')
        assert text.startswith('ISO-10303-21;') and text.rstrip().endswith('END-ISO-10303-21;') and 'MANIFOLD_SOLID_BREP' in text
        glb = tmp_path / 'p.glb'
        cascadio.step_to_glb(str(p), str(glb), tol_linear=0.02, tol_angular=0.25, tol_relative=False)
        sc = trimesh.load(str(glb), force='scene')
        back = trimesh.util.concatenate(list(sc.geometry.values()))
        back.apply_scale(1000.0)
        assert abs(back.volume - mesh.volume) < 0.01 * mesh.volume
        assert (abs(back.extents - mesh.extents) < 0.01).all()


def test_step_export_limits_and_rules(tmp_path):
    trimesh = pytest.importorskip('trimesh')
    ns = _step_writer()
    assert ns['_step_text']("é'x") == "_''x"
    ns['STEP_MAX_FACES'] = 10
    with pytest.raises(ValueError, match='Trop de facettes'):
        ns['_write_step_faceted'](trimesh.creation.icosphere(subdivisions=2), str(tmp_path / 'x.step'), 'x')
    empty = trimesh.Trimesh()
    with pytest.raises(ValueError):
        ns['_write_step_faceted'](empty, str(tmp_path / 'y.step'), 'y')
    assert "src_ext in STEP_EXTS and target_ext in STEP_EXTS" in _read('bundled_plugins/file-tools/file_convert.py')


def _login_admin(ns):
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
    _H.update({'X-CSRF-Token': ck.value if ck else ''})
    return c, row['id']


_H = {}


def test_extension_setup_creates_token_folder_and_zip(srv, monkeypatch):
    ns, _ = srv
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})
    opened = []
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: opened.append(('dir', p)) or True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: opened.append((b, u)) or True)
    c, uid = _login_admin(ns)
    anon = ns['app'].test_client()
    assert anon.post('/api/browser-extension/setup', json={}).status_code == 401
    assert anon.get('/api/browser-extension/zip').status_code == 401
    r = c.post('/api/browser-extension/setup', json={'browser': 'edge', 'base_url': 'http://192.168.1.20:5000'}, headers=_H)
    j = r.get_json()
    assert r.status_code == 200 and j['success'] and j['extensions_url'] == 'edge://extensions'
    preset = json.load(open(os.path.join(X._ext_target_dir(), 'preset.json'), encoding='utf-8'))
    assert preset['url'] == 'http://192.168.1.20:5000' and preset['token'].startswith('stl_')
    assert j['token'] == preset['token'] and j['base_url'] == preset['url']
    assert os.path.isfile(os.path.join(X._ext_target_dir(), 'manifest.json'))
    B = {'Authorization': 'Bearer ' + preset['token']}
    assert anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/9-x'}, headers=B).status_code == 201
    assert anon.get('/api/v1/printers', headers=B).status_code == 403
    r2 = c.post('/api/browser-extension/setup', json={}, headers=_H, environ_overrides={'REMOTE_ADDR': '127.0.0.1'})
    j2 = r2.get_json()
    assert j2['local'] and j2['folder'] == X._ext_target_dir() and ('dir', X._ext_target_dir()) in opened and ('chrome', 'chrome://extensions') in opened
    opened.clear()
    j3 = c.post('/api/browser-extension/setup', json={}, headers=_H, environ_overrides={'REMOTE_ADDR': '192.168.1.50'}).get_json()
    assert not j3['local'] and j3['folder'] == '' and not opened
    conn = ns['get_db']()
    n = conn.execute("SELECT COUNT(*) FROM api_tokens WHERE user_id = ? AND name = ? AND revoked_at IS NULL", (uid, X.EXT_TOKEN_NAME)).fetchone()[0]
    conn.close()
    assert n == 1
    assert anon.post('/api/v1/imports', json={'url': 'https://x.io/a'}, headers=B).status_code in (401, 403)
    mf = json.load(open(os.path.join(X._ext_target_dir(), 'manifest.json'), encoding='utf-8'))
    assert mf['icons']['128'] == 'icons/icon128.png' and os.path.isfile(os.path.join(X._ext_target_dir(), 'icons', 'icon48.png'))
    assert 'default_area' not in mf['action']
    jf = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'open': False}, headers=_H).get_json()
    assert jf['success'] and json.load(open(os.path.join(X._ext_target_dir(), 'manifest.json'), encoding='utf-8'))['action']['default_area'] == 'navbar'
    c.post('/api/browser-extension/setup', json={'open': False}, headers=_H)
    z = c.get('/api/browser-extension/zip')
    assert z.status_code == 200 and z.mimetype == 'application/zip'
    import io
    names = zipfile.ZipFile(io.BytesIO(z.data)).namelist()
    assert 'stellio-extension/manifest.json' in names and 'stellio-extension/preset.json' in names and 'stellio-extension/popup.js' in names


def test_extension_setup_refused_for_viewer_and_bad_url(srv, monkeypatch):
    ns, _ = srv
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: True)
    c, uid = _login_admin(ns)
    conn = ns['get_db']()
    conn.execute("INSERT OR IGNORE INTO users (username, password_hash, role, owner_id) VALUES ('invite132', 'x', 'viewer', ?)", (uid,))
    conn.commit()
    vid = conn.execute("SELECT id FROM users WHERE username = 'invite132'").fetchone()['id']
    conn.close()
    with c.session_transaction() as s:
        s['role'], s['viewer_id'] = 'viewer', vid
    assert c.post('/api/browser-extension/setup', json={}, headers=_H).status_code == 403
    with c.session_transaction() as s:
        s['role'] = 'admin'
    j = c.post('/api/browser-extension/setup', json={'base_url': 'javascript:alert(1)', 'open': False}, headers=_H).get_json()
    assert j['base_url'].startswith('http://localhost')


def test_extension_files_and_ui_wiring():
    popup = _read('browser-extension/popup.js')
    assert 'preset.json' in popup and 'permissions.contains' in popup
    assert 'installBrowserExtension' in _read('interface/script.js') and 'ext-install-btn' in _read('interface/index.html')
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', f'{l}.json'), encoding='utf-8'))
        for k in ('ext.install_btn', 'ext.ready', 'ext.note', 'ext.step_chrome', 'ext.step_firefox', 'ext.zip', 'ext.error'):
            assert d.get(k), (l, k)
    assert not os.path.exists(os.path.join(ROOT, 'browser-extension', 'preset.json'))


def test_extension_cors_preflight_passes_even_with_windows_browser_block(srv):
    ns, _ = srv
    app = ns['app']
    anon = app.test_client()
    ext = 'moz-extension://abc-123'
    r = anon.options('/api/v1/imports', headers={'Origin': ext, 'Access-Control-Request-Method': 'POST', 'Access-Control-Request-Headers': 'authorization,content-type'})
    assert r.status_code == 204 and r.headers['Access-Control-Allow-Origin'] == ext and 'Authorization' in r.headers['Access-Control-Allow-Headers']
    r2 = anon.options('/api/v1/imports', headers={'Origin': 'https://evil.example', 'Access-Control-Request-Method': 'POST'})
    assert 'Access-Control-Allow-Origin' not in r2.headers
    g = ns['_desktop_only_guard']
    ns_g = g.__globals__
    old = ns_g['BLOCK_PC_BROWSER']
    ns_g['BLOCK_PC_BROWSER'] = True
    try:
        assert anon.options('/api/v1/imports', headers={'Origin': ext}).status_code == 204
        assert anon.get('/api/files').status_code == 403
        assert anon.get('/api/ping').status_code == 200
        assert anon.options('/api/v1/imports', headers={'Origin': 'https://evil.example'}).status_code == 403
    finally:
        ns_g['BLOCK_PC_BROWSER'] = old
    r3 = anon.post('/api/v1/imports', json={'url': 'https://x.io/'}, headers={'Origin': ext})
    assert r3.headers.get('Access-Control-Allow-Origin') == ext


def test_extension_popup_follows_latest_preset_and_retries_on_refused_token():
    js = _read('browser-extension/popup.js')
    assert 'manual: true' in js and "no-store" in js and 'r.status === 401 || r.status === 403' in js and 'let s = await api.storage.local.get' in js


def test_extension_store_flow_and_manual_fallback(srv, monkeypatch, tmp_path):
    ns = srv[0]
    c, _uid = _login_admin(ns)
    from modules import extras131 as X
    opened = []
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: opened.append((b, u)) or True)
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})
    j0 = c.post('/api/browser-extension/setup', json={'browser': 'firefox'}, headers=_H).get_json()
    assert j0['success'] and not j0.get('store') and 'zip_url' in j0
    monkeypatch.setattr(X, '_ext_store_links', lambda: {'firefox': 'https://addons.mozilla.org/firefox/addon/envoyer-vers-stellio/'})
    opened.clear()
    j = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'base_url': 'http://192.168.1.20:5000'}, environ_overrides={'REMOTE_ADDR': '127.0.0.1'}, headers=_H).get_json()
    assert j['store'] and j['store_url'].startswith('https://addons.mozilla.org/') and j['token'].startswith('stl_') and j['base_url'] == 'http://192.168.1.20:5000'
    assert opened == [('firefox', j['store_url'])]
    anon = ns['app'].test_client()
    assert anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/77-x'}, headers={'Authorization': 'Bearer ' + j['token']}).status_code == 201
    jm = c.post('/api/browser-extension/setup', json={'browser': 'firefox', 'manual': True, 'open': False}, headers=_H).get_json()
    assert jm['success'] and not jm.get('store') and 'extensions_url' in jm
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
    ns = srv[0]
    from modules import extras131 as X
    monkeypatch.setattr(X, '_ext_open_folder', lambda p: True)
    monkeypatch.setattr(X, '_ext_open_browser', lambda b, u: True)
    monkeypatch.setattr(X, '_ext_store_links', lambda: {})
    c, uid = _login_admin(ns)
    anon = ns['app'].test_client()
    assert anon.get('/api/browser-extension/status').status_code == 401
    assert anon.post('/api/browser-extension/reveal').status_code == 401
    c.post('/api/browser-extension/revoke', headers=_H)
    assert c.get('/api/browser-extension/status').get_json() == {'configured': False, 'connected': False}
    assert c.post('/api/browser-extension/reveal', headers=_H).status_code == 404
    j = c.post('/api/browser-extension/setup', json={'browser': 'edge', 'base_url': 'http://192.168.1.20:5000', 'open': False}, headers=_H).get_json()
    st = c.get('/api/browser-extension/status').get_json()
    assert st['configured'] and not st['connected'] and st['base_url'] == 'http://192.168.1.20:5000' and 'token' not in st and st['browser'] == 'edge'
    rv = c.post('/api/browser-extension/reveal', headers=_H)
    assert rv.status_code == 200 and rv.headers['Cache-Control'] == 'no-store' and rv.get_json()['token'].startswith('stl_')
    assert c.get('/api/browser-extension/reveal').status_code in (404, 405)
    tok = rv.get_json()['token']
    assert anon.get('/api/v1/me', headers={'Authorization': 'Bearer ' + tok}).status_code == 200
    assert c.get('/api/browser-extension/status').get_json()['connected'] is True
    c.post('/api/browser-extension/setup', json={'browser': 'edge', 'open': False}, headers=_H)
    assert c.get('/api/browser-extension/status').get_json()['connected'] is False
    assert c.post('/api/browser-extension/reveal', headers=_H).get_json()['token'] != tok
    assert c.post('/api/browser-extension/revoke', headers=_H).get_json()['success']
    assert c.get('/api/browser-extension/status').get_json()['configured'] is False
    assert anon.get('/api/v1/me', headers={'Authorization': 'Bearer ' + tok}).status_code == 401


def test_extension_popup_saves_settings_before_asking_permission():
    """La fenêtre d'autorisation de Chrome/Edge ferme le panneau : les réglages doivent déjà être enregistrés à ce moment-là."""
    js = _read('browser-extension/popup.js')
    save = js[js.index("$('save').onclick"):js.index("$('send').onclick")]
    assert save.index('storage.local.set') < save.index('permissions.request')


def test_ext_open_browser_windows_uses_resolved_exe_and_reports_missing(monkeypatch):
    """Firefox : on lance l'exécutable trouvé (et non « start firefox » qui répond « ok » même s'il est introuvable)."""
    import importlib, subprocess
    m = importlib.import_module('modules.extras131')
    calls = []
    monkeypatch.setattr(m.os, 'name', 'nt')
    monkeypatch.setattr(m.subprocess, 'Popen', lambda *a, **k: calls.append(a[0]))
    monkeypatch.setattr(m, '_ext_find_exe_windows', lambda b: r'C:\Program Files\Mozilla Firefox\firefox.exe' if b == 'firefox' else '')
    assert m._ext_open_browser('firefox', 'https://addons.mozilla.org/addon/stellio-app/') is True
    assert calls == [[r'C:\Program Files\Mozilla Firefox\firefox.exe', 'https://addons.mozilla.org/addon/stellio-app/']]
    calls.clear()
    assert m._ext_open_browser('chrome', 'https://x') is False and calls == []
