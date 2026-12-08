"""1.3.1 : étiquettes QR, commandes en ligne (WooCommerce / Shopify), slicer sans interface (faux programme), boîte de réception de liens, extension, MCP."""
import json
import os
import re
import stat
import sys
import tempfile
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', DISPLAY=':0')
    from conftest import boot_main
    ns = boot_main()
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    uid = row['id']
    lib = tempfile.mkdtemp()
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'x131', 'folder', ?)", (uid, lib))
    conn.execute("INSERT INTO manual_filament_spools (user_id, name, material, color_hex, remaining_g, capacity_g) VALUES (?, 'PLA <Rouge>', 'PLA', '#ff0000', 420, 1000)", (uid,))
    conn.execute("CREATE TABLE IF NOT EXISTS parts_stock (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, name TEXT NOT NULL, sku TEXT DEFAULT '', material TEXT DEFAULT '', qty INTEGER DEFAULT 0)")
    conn.execute("INSERT INTO parts_stock (user_id, name, sku, material, qty) VALUES (?, 'Buse 0.4 mm', 'NZ-04', 'Laiton', 5)", (uid,))
    conn.commit()
    conn.close()
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    return ns, c, uid, lib


def _csrf(c):
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    return {'X-CSRF-Token': ck.value if ck else ''}


def test_new_routes_require_login(srv):
    ns, _, _, _ = srv
    anon = ns['app'].test_client()
    for u in ('/api/labels/spools', '/api/labels/parts', '/api/shop/config', '/api/slicer/status', '/api/slicer/jobs', '/api/imports'):
        assert anon.get(u).status_code in (401, 403, 302), u


def test_labels_are_printable_pages_with_qr_and_escaped_text(srv):
    _, c, _, _ = srv
    r = c.get('/api/labels/spools?size=62x29&base=http://stellio.local:5000')
    html = r.get_data(as_text=True)
    assert r.status_code == 200 and html.count('class="lab"') == 1 and 'data:image/png;base64,' in html
    assert 'PLA &lt;Rouge&gt;' in html and '<Rouge>' not in html and '420/1000 g' in html and 'width:62mm' in html
    p = c.get('/api/labels/parts').get_data(as_text=True)
    assert p.count('class="lab"') == 1 and 'Buse 0.4 mm' in p and 'NZ-04' in p
    assert c.get('/api/labels/spools?ids=99999').get_data(as_text=True).count('class="lab"') == 0
    from modules import extras131 as X
    qr = X._qr_data_uri('http://stellio.local:5000/#spool-1')
    import base64
    assert base64.b64decode(qr.split(',')[1])[:8] == b'\x89PNG\r\n\x1a\n'


class _Resp:
    def __init__(self, data):
        self._d = data

    def raise_for_status(self):
        pass

    def json(self):
        return self._d


WOO = [{'id': 501, 'number': '501', 'billing': {'first_name': 'Ada', 'last_name': 'Lovelace'}, 'total': '42.00', 'currency': 'EUR',
        'line_items': [{'name': 'Support casque', 'quantity': 3, 'sku': 'SC-1'}, {'name': 'Clip', 'quantity': 1, 'sku': ''}]}]
SHOP = {'orders': [{'id': 9001, 'name': '#1001', 'customer': {'first_name': 'Alan', 'last_name': 'Turing'}, 'total_price': '19.90', 'currency': 'EUR',
                    'line_items': [{'title': 'Porte-clés', 'quantity': 2, 'sku': 'PC'}]}]}


def test_shop_config_secret_never_returned_and_sync_is_idempotent(srv, monkeypatch):
    ns, c, uid, _ = srv
    h = _csrf(c)
    from modules import extras131 as X
    assert c.post('/api/shop/config', json={'kind': 'etsy', 'url': 'https://x.io'}, headers=h).status_code == 400
    assert c.post('/api/shop/sync', json={}, headers=h).status_code == 400                           # pas configurée
    assert c.post('/api/shop/config', json={'kind': 'woocommerce', 'url': 'https://boutique.example', 'key': 'ck_1', 'secret': 'cs_SECRET'}, headers=h).status_code == 200
    cfg = c.get('/api/shop/config').get_json()
    assert cfg['kind'] == 'woocommerce' and cfg['has_secret'] is True and 'cs_SECRET' not in json.dumps(cfg)
    seen = {}

    def fake(url, **kw):
        seen['url'], seen['kw'] = url, kw
        return _Resp(WOO)
    monkeypatch.setattr(X, '_http_get', fake)
    r = c.post('/api/shop/sync', json={}, headers=h).get_json()
    assert r == {'success': True, 'fetched': 1, 'imported': 1, 'already': 0}
    assert seen['url'] == 'https://boutique.example/wp-json/wc/v3/orders' and seen['kw']['auth'] == ('ck_1', 'cs_SECRET')
    r2 = c.post('/api/shop/sync', json={}, headers=h).get_json()
    assert r2['imported'] == 0 and r2['already'] == 1
    conn = ns['get_db']()
    p = conn.execute("SELECT name, description FROM projects WHERE user_id = ? AND name LIKE 'Commande 501%'", (uid,)).fetchall()
    conn.close()
    assert len(p) == 1 and 'Ada Lovelace' in p[0]['name'] and '3 × Support casque (SC-1)' in p[0]['description'] and '42.00 EUR' in p[0]['description']
    # secret conservé quand on ré-enregistre sans le redonner
    c.post('/api/shop/config', json={'kind': 'shopify', 'url': 'ma-boutique', 'key': '', 'secret': 'shpat_TOKEN'}, headers=h)
    monkeypatch.setattr(X, '_http_get', lambda url, **kw: (seen.update(url=url, kw=kw), _Resp(SHOP))[1])
    r3 = c.post('/api/shop/sync', json={}, headers=h).get_json()
    assert r3['imported'] == 1 and seen['url'] == 'https://ma-boutique.myshopify.com/admin/api/2024-10/orders.json' and seen['kw']['headers']['X-Shopify-Access-Token'] == 'shpat_TOKEN'


def test_shop_error_is_reported_without_leaking_credentials(srv, monkeypatch):
    _, c, _, _ = srv
    from modules import extras131 as X

    def boom(url, **kw):
        raise ConnectionError('https://x?consumer_secret=cs_SECRET')
    monkeypatch.setattr(X, '_http_get', boom)
    r = c.post('/api/shop/sync', json={}, headers=_csrf(c))
    assert r.status_code == 502 and 'cs_SECRET' not in r.get_data(as_text=True)


FAKE = """#!/bin/sh
# faux slicer de style OrcaSlicer : écrit un G-code dans --outputdir
out=""; model=""
while [ $# -gt 0 ]; do case "$1" in --outputdir) out="$2"; shift 2;; --slice|--load-settings|--load-filaments) shift 2;; *) model="$1"; shift;; esac; done
[ -n "$FAKE_FAIL" ] && exit 3
echo "; fake gcode for $model" > "$out/plate_1.gcode"
"""


def _fake_bin(tmp, name='orca-slicer-fake'):
    p = os.path.join(tmp, name)
    open(p, 'w').write(FAKE)
    os.chmod(p, os.stat(p).st_mode | stat.S_IEXEC)
    return p


def test_slicer_status_without_binary_and_command_lines(srv, monkeypatch):
    ns, c, _, _ = srv
    from modules import extras131 as X
    monkeypatch.delenv('STELLIO_SLICER_BIN', raising=False)
    monkeypatch.setattr(X.shutil, 'which', lambda n: None)
    st = c.get('/api/slicer/status').get_json()
    assert st['available'] is False and st['hint']
    monkeypatch.setenv('DISPLAY', ':0')
    o = X.build_command('/usr/bin/orca-slicer', '/m/a.stl', '/out', ['/p/m.json', '/p/p.json'], ['/p/f.json'])
    assert o == ['/usr/bin/orca-slicer', '--load-settings', '/p/m.json;/p/p.json', '--load-filaments', '/p/f.json', '--slice', '0', '--outputdir', '/out', '/m/a.stl']
    pr = X.build_command('/usr/bin/prusa-slicer', '/m/a.stl', '/out', ['/p/c.ini'], [])
    assert pr == ['/usr/bin/prusa-slicer', '--load', '/p/c.ini', '--export-gcode', '--output', '/out/a.gcode', '/m/a.stl']
    monkeypatch.delenv('DISPLAY')
    monkeypatch.setattr(X.shutil, 'which', lambda n: '/usr/bin/xvfb-run' if n == 'xvfb-run' else None)
    assert X.build_command('/usr/bin/orca-slicer', '/m/a.stl', '/out', [], [])[:2] == ['xvfb-run', '-a']


def test_slicer_job_end_to_end_with_fake_binary(srv, monkeypatch):
    ns, c, _, lib = srv
    h = _csrf(c)
    monkeypatch.setenv('STELLIO_SLICER_BIN', _fake_bin(tempfile.mkdtemp()))
    assert c.get('/api/slicer/status').get_json()['available'] is True
    model = os.path.join(lib, 'cube.stl')
    open(model, 'w').write('solid x\nendsolid x\n')
    prof = os.path.join(lib, 'process.json')
    open(prof, 'w').write('{}')
    assert c.post('/api/slicer/slice', json={'path': '/etc/passwd'}, headers=h).status_code == 400            # hors sources
    assert c.post('/api/slicer/slice', json={'path': model, 'settings': [os.path.join(lib, 'absent.json')]}, headers=h).status_code == 400
    r = c.post('/api/slicer/slice', json={'path': model, 'settings': [prof]}, headers=h)
    assert r.status_code == 202
    jid = r.get_json()['job']
    for _ in range(50):
        j = c.get(f'/api/slicer/jobs/{jid}').get_json()
        if j['status'] != 'running':
            break
        time.sleep(0.1)
    assert j['status'] == 'done' and j['outputs'] == ['plate_1.gcode']
    g = c.get(f'/api/slicer/jobs/{jid}/gcode')
    assert g.status_code == 200 and b'fake gcode for' in g.get_data()
    assert any(x['id'] == jid for x in c.get('/api/slicer/jobs').get_json()['jobs'])
    assert c.get('/api/slicer/jobs/inconnu').status_code == 404
    monkeypatch.setenv('FAKE_FAIL', '1')
    jid2 = c.post('/api/slicer/slice', json={'path': model}, headers=h).get_json()['job']
    for _ in range(50):
        j2 = c.get(f'/api/slicer/jobs/{jid2}').get_json()
        if j2['status'] != 'running':
            break
        time.sleep(0.1)
    assert j2['status'] == 'failed' and not j2['outputs']


def test_import_inbox_from_token_to_download_modal(srv):
    ns, c, uid, _ = srv
    h = _csrf(c)
    tok = c.post('/api/tokens', json={'name': 'ext', 'perm': 'write'}, headers=h).get_json()['token']
    anon = ns['app'].test_client()
    B = {'Authorization': 'Bearer ' + tok}
    assert anon.post('/api/v1/imports', json={'url': 'javascript:alert(1)'}, headers=B).status_code == 400
    assert anon.post('/api/v1/imports', json={'url': 'ftp://x/y'}, headers=B).status_code == 400
    r = anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/1-x', 'title': 'Un modèle'}, headers=B)
    assert r.status_code == 201 and r.get_json()['duplicate'] is False
    assert anon.post('/api/v1/imports', json={'url': 'https://www.printables.com/model/1-x'}, headers=B).get_json()['duplicate'] is True
    assert anon.post('/api/v1/imports', json={'url': 'https://x.io/'}).status_code in (401, 403)              # sans jeton
    lst = c.get('/api/imports').get_json()['imports']
    assert len(lst) == 1 and lst[0]['source'] == 'www.printables.com'
    assert anon.get('/api/v1/imports', headers=B).get_json()['imports'][0]['title'] == 'Un modèle'
    assert c.post(f"/api/imports/{lst[0]['id']}/dismiss", headers=h).status_code == 200
    assert c.get('/api/imports').get_json()['imports'] == []
    ro = c.post('/api/tokens', json={'name': 'lecture', 'perm': 'read'}, headers=h).get_json()['token']
    assert anon.post('/api/v1/imports', json={'url': 'https://x.io/'}, headers={'Authorization': 'Bearer ' + ro}).status_code == 403


def test_openapi_mentions_imports_and_mcp_tools(srv):
    _, c, _, _ = srv
    spec = c.get('/api/v1/openapi.json')
    if spec.status_code == 200:
        assert '/api/v1/imports' in spec.get_data(as_text=True)
    import stellio_mcp as M
    names = {t[0]: t for t in M.TOOLS}
    assert names['stellio_list_import_links'][5] is False and names['stellio_send_model_link'][5] is True and names['stellio_send_model_link'][3] == '/api/v1/imports'


def test_extension_files_are_consistent():
    m = json.loads(_read('browser-extension/manifest.json'))
    assert m['manifest_version'] == 3 and m['action']['default_popup'] == 'popup.html' and 'storage' in m['permissions'] and m['version'] == '1.3.1'
    js = _read('browser-extension/popup.js')
    assert '/api/v1/imports' in js and 'Bearer' in js and 'eval(' not in js
    assert 'popup.js' in _read('browser-extension/popup.html')


def test_ui_wiring_for_new_features():
    h, js = _read('interface/index.html'), _read('interface/script.js')
    assert 'id="spool-labels-btn"' in h and 'href="/api/labels/spools"' in h and 'id="download-inbox"' in h
    assert "'/api/imports'" in js and '#(spool|part)-' in js
    mg = _read('interface/management.js')
    assert "shop: vShop" in mg and '/api/labels/parts' in mg and '/api/shop/sync' in mg
    routes = json.loads(_read('routes.json'))
    for r in ('api_labels_spools', 'api_slicer_slice', 'api_shop_sync', 'v1_import_create', 'api_imports_list'):
        assert any(x[2] == r for x in routes), r


class _Svc:
    """Faux service orcaslicer-headless : enregistre les appels et répond comme décrit dans son README."""
    def __init__(self):
        self.calls = []

    def __call__(self, method, url, **kw):
        self.calls.append((method, url.split(':8070')[-1], kw))
        p = url.split(':8070')[-1]
        R = type('R', (), {'status_code': 200, 'content': b'', 'raise_for_status': lambda s: None})()
        if p == '/health':
            R.json = lambda: {'status': 'ok'}
        elif p == '/3mf':
            R.json = lambda: {'token': 'T-IN'}
        elif p == '/stl/import':
            R.json = lambda: {'draft_token': 'D1'}
        elif p == '/stl/D1/3mf':
            R.json = lambda: {'input_token': 'T-STL'}
        elif p == '/slice/v2':
            R.json = lambda: {'output_token': 'T-OUT', 'estimate': {'time': 3600}}
        elif p == '/3mf/T-OUT':
            R.content = b'PK-sliced'
        elif p.startswith('/profiles/'):
            R.json = lambda: [{'setting_id': 'GM014', 'name': 'Bambu Lab X1C 0.4'}]
        return R


def test_slicer_service_mode_stl_and_3mf(srv, monkeypatch):
    ns, c, _, lib = srv
    from modules import extras131 as X
    h = _csrf(c)
    monkeypatch.delenv('STELLIO_SLICER_BIN', raising=False)
    monkeypatch.setattr(X.shutil, 'which', lambda n: None)
    fake = _Svc()
    monkeypatch.setattr(X, '_svc', fake)
    assert c.post('/api/slicer/config', json={'url': 'file:///etc'}, headers=h).status_code == 400
    assert c.post('/api/slicer/config', json={'url': 'http://orca.lan:8070/'}, headers=h).status_code == 200
    st = c.get('/api/slicer/status').get_json()
    assert st['available'] is True and st['service'] == 'http://orca.lan:8070' and st['service_ok'] is True and st['binary'] is None
    pr = c.get('/api/slicer/profiles/machines').get_json()
    assert pr['profiles'][0]['setting_id'] == 'GM014' and c.get('/api/slicer/profiles/inconnu').status_code == 404
    stl = os.path.join(lib, 'piece.stl')
    open(stl, 'w').write('solid x\nendsolid x\n')
    assert c.post('/api/slicer/slice', json={'path': stl}, headers=h).status_code == 400                    # machine/process/filaments requis
    body = {'path': stl, 'machine_id': 'GM014', 'process_id': 'GP004', 'filament_ids': ['GFSA00']}
    jid = c.post('/api/slicer/slice', json=body, headers=h).get_json()
    assert jid['mode'] == 'service'
    for _ in range(50):
        j = c.get(f"/api/slicer/jobs/{jid['job']}").get_json()
        if j['status'] != 'running':
            break
        time.sleep(0.1)
    assert j['status'] == 'done' and j['outputs'] == ['piece.gcode.3mf'] and j['estimate'] == {'time': 3600}
    assert c.get(f"/api/slicer/jobs/{jid['job']}/gcode").get_data() == b'PK-sliced'
    seq = [(m, p) for m, p, _ in fake.calls if p != '/health' and not p.startswith('/profiles')]
    assert seq == [('POST', '/stl/import'), ('POST', '/stl/D1/3mf'), ('POST', '/slice/v2'), ('GET', '/3mf/T-OUT')]
    sl = [kw for m, p, kw in fake.calls if p == '/slice/v2'][0]['json']
    assert sl == {'input_token': 'T-STL', 'machine_id': 'GM014', 'process_id': 'GP004', 'filament_settings_ids': ['GFSA00'], 'auto_center': True}
    mf = os.path.join(lib, 'plate.3mf')
    open(mf, 'wb').write(b'PK')
    fake.calls.clear()
    j3 = c.post('/api/slicer/slice', json=dict(body, path=mf), headers=h).get_json()['job']
    for _ in range(50):
        if c.get(f'/api/slicer/jobs/{j3}').get_json()['status'] != 'running':
            break
        time.sleep(0.1)
    assert [p for m, p, _ in fake.calls][:2] == ['/3mf', '/slice/v2'] and sl['input_token'] == 'T-STL'
    c.post('/api/slicer/config', json={'url': ''}, headers=h)


# Dernier : ce test démarre un second main.py, dont les services remplacent ceux du module extras131 déjà chargé.
def test_goo_archive_accepts_goo_and_serves_preview(srv, tmp_path):
    from test_goo import _make_goo, LAYERS
    ns, c, uid, lib = srv
    goo = str(tmp_path / 'piece.goo')
    _make_goo(goo)
    conn = ns['get_db']()
    conn.execute("INSERT INTO projects (user_id, name) VALUES (?, 'resine')", (uid,))
    pid = conn.execute('SELECT MAX(id) FROM projects').fetchone()[0]
    conn.commit()
    conn.close()
    ck = c.get_cookie('stellio_csrf')
    csrf = {'X-CSRF-Token': ck.value} if ck else {}
    with open(goo, 'rb') as f:
        r = c.post(f'/api/projects/{pid}/gcodes', data={'file': (f, 'piece.goo')}, content_type='multipart/form-data', headers=csrf)
    assert r.status_code == 200, r.data
    gid = r.get_json()['id']
    conn = ns['get_db']()
    meta = json.loads(conn.execute('SELECT meta FROM project_gcodes WHERE id = ?', (gid,)).fetchone()['meta'])
    conn.close()
    assert meta['format'] == 'goo' and meta['layers'] == LAYERS and meta['has_preview'] is True
    pr = c.get(f'/api/projects/gcodes/{gid}/preview')
    assert pr.status_code == 200 and pr.mimetype == 'image/png' and pr.data[:4] == b'\x89PNG'
    ly = c.get(f'/api/projects/gcodes/{gid}/preview?layer=1')
    assert ly.status_code == 200 and ly.data[:4] == b'\x89PNG'
    assert c.get(f'/api/projects/gcodes/{gid}/preview?layer=99').status_code == 422

def test_goo_open_in_slicer_uses_resin_software(srv, tmp_path, monkeypatch):
    from test_goo import _make_goo
    from modules import gcode_archive as ga
    ns, c, uid, lib = srv
    goo = str(tmp_path / 'ouvre.goo')
    _make_goo(goo)
    conn = ns['get_db']()
    conn.execute("INSERT INTO projects (user_id, name) VALUES (?, 'resine2')", (uid,))
    pid = conn.execute('SELECT MAX(id) FROM projects').fetchone()[0]
    conn.commit()
    conn.close()
    ck = c.get_cookie('stellio_csrf')
    csrf = {'X-CSRF-Token': ck.value} if ck else {}
    with open(goo, 'rb') as f:
        gid = c.post(f'/api/projects/{pid}/gcodes', data={'file': (f, 'ouvre.goo')}, content_type='multipart/form-data', headers=csrf).get_json()['id']
    asked, launched = [], []
    monkeypatch.setattr(ga, 'IS_SERVER_EDITION', False)
    monkeypatch.setattr(ga, 'find_slicer_by_name', lambda n: asked.append(n) or '/fake/resin-slicer')
    monkeypatch.setattr(ga, '_installed_resin_slicer_value', lambda: 'CHITUBOX.exe')
    monkeypatch.setattr(ga.subprocess, 'Popen', lambda cmd, *a, **k: launched.append(cmd))
    monkeypatch.setattr(ga, 'load_settings', lambda: {'default_slicer': 'orca-slicer.exe'})
    r = c.post(f'/api/projects/gcodes/{gid}/open-in-slicer', headers=csrf)
    assert r.status_code == 200, r.data
    assert asked == ['CHITUBOX.exe'] and launched and launched[0][0] == '/fake/resin-slicer' and launched[0][1].endswith('.goo')
    # un G-code ordinaire garde le slicer par défaut
    gp = tmp_path / 'p.gcode'
    gp.write_text('; generated by Test\nG1 X1\n')
    with open(gp, 'rb') as f:
        gid2 = c.post(f'/api/projects/{pid}/gcodes', data={'file': (f, 'p.gcode')}, content_type='multipart/form-data', headers=csrf).get_json()['id']
    asked.clear()
    assert c.post(f'/api/projects/gcodes/{gid2}/open-in-slicer', headers=csrf).status_code == 200
    assert asked == ['orca-slicer.exe']

def test_estimate_with_attached_gcode_reports_gcode_time(srv, tmp_path):
    """Avec un G-code joint, l'estimation renvoie la durée du G-code déjà formatée (l'écran n'affiche plus celle de la géométrie)."""
    ns, c, uid, lib = srv
    stl = os.path.join(lib, 'fledermaus.stl')
    open(stl, 'wb').write(b'solid x\nendsolid x\n')
    gc = tmp_path / 'fledermaus_PLA_13h40m.gcode'
    gc.write_text('; generated by OrcaSlicer 2.4.2\n; estimated printing time (normal mode) = 13h 39m 48s\n; total filament weight [g] : 140.03\n; filament_type = PLA\nG1 X1\n')
    ck = c.get_cookie('stellio_csrf')
    csrf = {'X-CSRF-Token': ck.value} if ck else {}
    with open(gc, 'rb') as f:
        r = c.post('/api/files/gcodes', data={'file': (f, gc.name), 'path': stl}, content_type='multipart/form-data', headers=csrf)
    assert r.status_code == 200, r.data
    r = c.post('/api/slicer/pre-slice-estimate', json={'path': stl}, headers=csrf)
    d = r.get_json()
    assert r.status_code == 200 and d['status'] == 'done' and d['data']['source'] == 'gcode', d
    assert d['data']['time_seconds'] == 49188 and d['data']['time_formatted'] == '13h 39min'
    assert d['data']['weight_g'] == 140.03 and d['data']['material'] == 'PLA'
    # un autre profil demandé : pas le G-code joint
    r2 = c.get('/api/slicer/pre-slice-estimate', query_string={'path': stl, 'profile_id': 'x'})
    assert (r2.get_json() or {}).get('data', {}).get('source') != 'gcode'


def test_mark_sent_endpoint_is_idempotent_and_removable(srv, tmp_path):
    ns, c, uid, lib = srv
    f = os.path.join(lib, 'deja_envoye.stl')
    open(f, 'wb').write(b'solid x\nendsolid x\n')
    h = _csrf(c)
    assert c.post('/api/print-history/sent', json={}, headers=h).status_code == 400
    assert c.post('/api/print-history/sent', json={'path': '../etc/passwd'}, headers=h).status_code == 400
    r = c.post('/api/print-history/sent', json={'path': f}, headers=h)
    assert r.status_code == 200 and r.get_json()['created'] is True
    r = c.post('/api/print-history/sent', json={'path': f}, headers=h)
    assert r.get_json()['created'] is False
    conn = ns['get_db']()
    rows = conn.execute("SELECT result FROM print_history WHERE user_id=? AND file_path=?", (uid, f.replace('\\', '/'))).fetchall()
    conn.close()
    assert len(rows) == 1 and not rows[0]['result']
    r = c.delete('/api/print-history/by-file?sent_only=1&path=' + f, headers=h)
    assert r.status_code == 200
    conn = ns['get_db']()
    n = conn.execute("SELECT COUNT(*) FROM print_history WHERE user_id=? AND file_path=?", (uid, f.replace('\\', '/'))).fetchone()[0]
    conn.close()
    assert n == 0


def test_multiplate_parent_counts_as_sent_when_all_plates_sent(srv):
    ns, _, _, _ = srv
    fn = ns['_multiplate_sent_from_parts']
    d = '/lib/dir'
    hidden = lambda i: f"{d}/.stellio_plateaux/pack_plateau_{i}.3mf"
    legacy = lambda i: f"{d}/pack_plateau_{i}.3mf"
    res = {hidden(1): [''], hidden(2): [''], hidden(3): ['']}
    assert fn(f'{d}/pack.3mf', 3, res) is True
    assert fn(f'{d}/pack.3mf', 3, {hidden(1): [''], hidden(2): ['']}) is False        # un plateau manque
    assert fn(f'{d}/pack.3mf', 3, {hidden(1): [''], legacy(2): [''], hidden(3): ['']}) is True   # ancien emplacement accepté
    assert fn(f'{d}/pack.3mf', 1, res) is False                                         # pas multiplateaux
    assert fn(f'{d}/pack.stl', 3, res) is False
    assert fn(f'{d}/pack.3mf::x', 3, res) is False
    assert fn(f'{d}/pack.3mf', None, res) is False


def test_mark_sent_ui_wiring():
    html = _read('interface/index.html'); js = _read('interface/script.js')
    assert 'id="ctx-sent-btn"' in html and 'actions.already_sent_to_slicer' in html
    assert "/api/print-history/sent" in js and "toast.marked_sent" in js
    for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.loads(_read(f'languages/{l}.json'))
        assert d.get('actions.already_sent_to_slicer') and d.get('toast.marked_sent'), l
    routes = json.loads(_read('routes.json'))
    assert ['/api/print-history/sent', ['POST'], 'api_print_history_mark_sent'] in routes
    assert routes == sorted(routes)


def test_payment_info_is_encrypted_at_rest_and_legacy_text_migrated(srv):
    ns, c, uid, lib = srv
    h = _csrf(c)
    iban = 'IBAN FR76 3000 6000 0112 3456 7890 189 / ref DEVIS'
    r = c.post('/api/quote-portal/settings', json={'payment_info': iban}, headers=h)
    assert r.status_code == 200 and r.get_json()['payment_info'] == iban
    stored = ns['load_settings']()['portal_payment_info']
    assert stored.startswith('enc1:') and 'FR76' not in stored and 'IBAN' not in stored
    assert open(ns['SETTINGS_FILE'], encoding='utf-8').read().count('FR76') == 0
    assert c.get('/api/quote-portal/settings').get_json()['payment_info'] == iban
    # ancien format en clair : lu tel quel puis chiffré
    s_ = ns['load_settings'](); s_['portal_payment_info'] = 'IBAN FR00 LEGACY'; ns['save_settings'](s_)
    assert c.get('/api/quote-portal/settings').get_json()['payment_info'] == 'IBAN FR00 LEGACY'
    assert ns['load_settings']()['portal_payment_info'].startswith('enc1:')
    assert 'LEGACY' not in open(ns['SETTINGS_FILE'], encoding='utf-8').read()
    # vider le texte
    c.post('/api/quote-portal/settings', json={'payment_info': ''}, headers=h)
    assert c.get('/api/quote-portal/settings').get_json()['payment_info'] == ''


def test_quote_email_attachments_are_validated_and_sent(srv, monkeypatch):
    import base64
    ns, c, uid, lib = srv
    pq = ns.get('_clean_email_attachments')
    if pq is None:                       # fonctions du plugin : chargées dans l'espace de main
        import importlib
        pq = None
    mod = None
    for m in list(sys.modules.values()):
        if getattr(m, '__name__', '').endswith('pro_quotes') and hasattr(m, '_clean_email_attachments'):
            mod = m; break
    fn = (mod and mod._clean_email_attachments) or pq
    assert fn, 'validation des pièces jointes introuvable'
    ok = [{'name': 'plan.pdf', 'data': base64.b64encode(b'%PDF-1.4 x').decode()}]
    out, err = fn(ok)
    assert err is None and out[0][0] == 'plan.pdf' and out[0][1] == b'%PDF-1.4 x' and out[0][2] == 'application/pdf'
    assert fn([])[1] is None and fn(None) == ([], None)
    assert fn([{'name': 'virus.exe', 'data': base64.b64encode(b'x').decode()}])[1] == 'bad_attachment'
    assert fn([{'name': '../../etc/passwd', 'data': base64.b64encode(b'x').decode()}])[0][0][0] == 'passwd'
    assert fn([{'name': 'a.txt', 'data': '***pas du base64***'}])[1] == 'bad_attachment'
    assert fn([{'name': 'a.txt', 'data': ''}])[1] == 'bad_attachment'
    assert fn(ok * 6)[1] == 'too_many_attachments'
    big = base64.b64encode(b'0' * (8 * 1024 * 1024)).decode()
    assert fn([{'name': 'a.bin', 'data': big}, {'name': 'b.bin', 'data': big}])[1] == 'attachments_too_large'
    # le message envoyé contient bien le PDF du devis puis les pièces jointes
    sent = {}
    class FakeSMTP:
        def __init__(self, *a, **k): pass
        def ehlo(self): pass
        def starttls(self, **k): pass
        def login(self, *a): pass
        def send_message(self, msg): sent['msg'] = msg
        def quit(self): pass
    import smtplib
    monkeypatch.setattr(smtplib, 'SMTP', FakeSMTP)
    cfg = {'host': 'smtp.test', 'port': 587, 'user': '', 'password': '', 'security': 'starttls', 'from': 'a@b.fr', 'from_name': ''}
    mod._smtp_send(cfg, 'c@d.fr', 'Devis', 'Bonjour', ('devis.pdf', b'%PDF devis'), out)
    names = [p.get_filename() for p in sent['msg'].iter_attachments()]
    assert names == ['devis.pdf', 'plan.pdf']


def test_labels_data_endpoint(srv):
    ns, c, uid, _ = srv
    conn = ns['get_db']()
    conn.execute("INSERT INTO manual_filament_spools (user_id, name, material, color_hex, remaining_g, capacity_g) VALUES (?, 'PETG Test', 'PETG', '#00ff00', 100, 1000)", (uid,))
    conn.commit()
    conn.close()
    j = c.get('/api/labels/data?kind=spools&base=http://stellio.local:5000').get_json()
    assert j['items'] and j['items'][0]['qr'].startswith('http://stellio.local:5000/#spool-') and j['items'][0]['qr_img'].startswith('data:image/png;base64,')
    assert '50x30' in j['sizes'] and c.get('/api/labels/data?kind=spools&base=javascript:alert(1)').status_code == 400
    assert c.get('/api/labels/data?kind=parts').get_json()['kind'] == 'parts'
    assert ns['app'].test_client().get('/api/labels/data').status_code == 401


def test_imports_count_endpoint(srv):
    ns, c, uid, H = srv
    assert ns['app'].test_client().get('/api/imports/count').status_code == 401
    conn = ns['get_db']()
    conn.execute("DELETE FROM import_inbox WHERE user_id = ?", (uid,))
    conn.execute("INSERT INTO import_inbox (user_id, url, title, source, status) VALUES (?, 'https://www.printables.com/model/1-a', 'a', 'www.printables.com', 'pending')", (uid,))
    conn.execute("INSERT INTO import_inbox (user_id, url, title, source, status) VALUES (?, 'https://www.printables.com/model/2-b', 'b', 'www.printables.com', 'pending')", (uid,))
    conn.execute("INSERT INTO import_inbox (user_id, url, title, source, status) VALUES (?, 'https://www.printables.com/model/3-c', 'c', 'www.printables.com', 'done')", (uid,))
    conn.commit()
    conn.close()
    assert c.get('/api/imports/count').get_json() == {'count': 2}


def test_download_modal_shows_inbox_links_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        calls = []

        def fake(route):
            req = route.request
            if req.url.endswith('/dismiss'):
                calls.append(req.url)
                return route.fulfill(json={'success': True})
            return route.fulfill(json={'imports': [{'id': 5, 'url': 'https://www.printables.com/model/1-x', 'title': 'Un modèle', 'source': 'www.printables.com'}]})
        pg.route('**/api/imports**', fake)
        pg.evaluate("() => openDownloadModal()")
        pg.wait_for_function("() => document.querySelectorAll('#download-inbox .download-inbox-row').length === 1", timeout=8000)
        assert pg.evaluate("() => document.getElementById('download-inbox').style.display") != 'none'
        pg.evaluate("() => document.querySelector('#download-inbox .download-inbox-row button').click()")
        pg.wait_for_timeout(600)
        assert pg.evaluate("() => document.getElementById('download-url').value") == 'https://www.printables.com/model/1-x' and calls
        assert pg.evaluate("() => document.getElementById('spool-labels-btn').getAttribute('href')") == '/api/labels/spools'
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_cost_modal_gcode_estimate_hint_and_time_in_browser():
    """Coût de l'impression : invitation à importer le G-code s'il manque ; avec un G-code, durée du G-code (pas celle de la géométrie)
    et réglages de slicer masqués."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => { document.getElementById('modal-whats-new')?.remove(); }")
        state = {'gcode': False}

        def analyze(route):
            route.fulfill(json={'metadata': {'weights': {'pla': 140.0}, 'estimated_time': {'seconds': 260820, 'formatted': '72h 27min'}}})

        def estimate(route):
            if route.request.method == 'POST' or True:
                if state['gcode']:
                    return route.fulfill(json={'status': 'done', 'data': {'weight_g': 140.03, 'time_seconds': 49188,
                                                                          'slicer_name': 'G-code · x.gcode', 'source': 'gcode'}})
                return route.fulfill(json={'status': 'unavailable'})
        pg.route('**/api/files/analyze', analyze)
        pg.route('**/api/slicer/pre-slice-estimate**', estimate)

        def open_modal():
            pg.evaluate("() => openPrintCostModal('/bench/library/x.3mf', 'x.3mf')")
            pg.wait_for_selector('#cost-results .fa-weight-hanging', state='attached', timeout=10000)
            pg.wait_for_timeout(600)
        open_modal()
        txt = pg.inner_text('#cost-results')
        assert 'Approximate estimate' in txt and '72h 27min' in txt            # pas de G-code : on invite à en importer un
        assert pg.is_visible('#cost-slicer-settings-block') and pg.is_visible('#cost-ref-printer-block')
        pg.evaluate("() => closeModal('modal-print-cost')")
        state['gcode'] = True
        open_modal()
        txt = pg.inner_text('#cost-results')
        assert '13h 39min' in txt and '72h' not in txt and '140.0 g' in txt, txt
        assert 'Approximate estimate' not in txt
        assert not pg.is_visible('#cost-slicer-settings-block') and not pg.is_visible('#cost-ref-printer-block')
        assert pg.is_visible('#cost-material-select')                           # la matière reste réglable (prix)
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_viewer_lifts_black_models_so_details_show_in_browser():
    """Un 3MF noir donnait une silhouette noire : l'affichage relève les couleurs très sombres (sans toucher aux couleurs réelles)."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        black = pg.evaluate("() => _viewerLiftRGB(0, 0, 0)")
        assert 0.20 <= black[0] <= 0.28 and black[0] == black[1] == black[2]
        assert pg.evaluate("() => _viewerLiftRGB(1, 0.2, 0.1).slice(0, 3)") == [1, 0.2, 0.1]          # une couleur normale ne bouge pas
        mid = pg.evaluate("() => _viewerLiftRGB(0.1, 0.1, 0.1)")
        assert 0.1 < mid[0] < 0.24                                                                       # progressif, pas de saut
        r = pg.evaluate("""() => { const a = new Float32Array([0,0,0, 0.9,0.9,0.9, 0,0,0]); const avg = _viewerLiftColorArray(a);
            return {avg, a: Array.from(a)}; }""")
        assert round(r['avg'], 2) == 0.30 and r['a'][3] == pytest.approx(0.9) and r['a'][0] >= 0.2
    finally:
        env.close()


def test_email_attachments_ui_wiring():
    js = _read('interface/script.js')
    assert 'id="qm-att-add"' in js and 'attachments' in js and 'quotes.email_attach_bad' in js
    for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.loads(_read(f'languages/{l}.json'))
        assert all(d.get(k) for k in ('quotes.email_attach', 'quotes.email_attach_add', 'quotes.email_attach_hint', 'quotes.email_attach_limit', 'quotes.email_attach_big', 'quotes.email_attach_bad')), l


def test_qr_labels_modal_edit_and_print_in_browser():
    """Fenêtre « Étiquettes QR » : affichage, texte modifiable, impression au format exact du rouleau (pas de page de navigateur)."""
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        png = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
        data = {'kind': 'spools', 'base': 'http://127.0.0.1:5000', 'sizes': {'50x30': [50, 30], '62x29': [62, 29]},
                'items': [{'id': 1, 'qr': 'http://127.0.0.1:5000/#spool-1', 'qr_img': png, 'color': '#ff0000', 'lines': ['PLA Rouge', 'PLA 420/1000 g']},
                          {'id': 2, 'qr': 'http://127.0.0.1:5000/#spool-2', 'qr_img': png, 'color': None, 'lines': ['PETG Noir', 'PETG']}]}
        pg.route('**/api/labels/data**', lambda route: route.fulfill(json=data))
        pg.evaluate("() => { window.__printed = 0; HTMLIFrameElement.prototype.__w = 1; }")
        pg.evaluate("() => openLabelsModal('spools')")
        pg.wait_for_function("() => document.querySelectorAll('#lbl-grid .lbl-card').length === 2", timeout=8000)
        assert pg.evaluate("() => !document.getElementById('modal-labels').classList.contains('hidden')")
        pg.evaluate("() => { const l = document.querySelector('#lbl-grid .lbl-line.l0'); l.lastChild.textContent = 'PLA Rouge Vif'; }")
        pg.evaluate("() => document.querySelectorAll('#lbl-grid input[type=checkbox]')[1].click()")
        pg.select_option('#lbl-size', '62x29')
        pg.fill('#lbl-copies', '2')
        pg.evaluate("() => document.getElementById('lbl-print').click()")
        pg.wait_for_function("() => !!document.getElementById('lbl-print-frame')", timeout=5000)
        doc = pg.evaluate("() => document.getElementById('lbl-print-frame').srcdoc")
        assert '@page{size:62mm 29mm;margin:0}' in doc and doc.count('class="lab"') == 2 and 'PLA Rouge Vif' in doc and 'PETG Noir' not in doc
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_install_extension_button_store_flow_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        seen = []

        def fake(route):
            seen.append(route.request.post_data)
            return route.fulfill(json={'success': True, 'store': True, 'store_url': 'https://addons.mozilla.org/firefox/addon/x/', 'browser': 'firefox', 'local': True,
                                       'opened_browser': True, 'base_url': 'http://127.0.0.1:5000', 'token': 'stl_abc123', 'token_prefix': 'stl_abc1'})
        pg.route('**/api/browser-extension/setup', fake)
        pg.evaluate("() => openDownloadModal()")
        pg.select_option('#ext-browser', 'firefox')
        pg.evaluate("() => document.getElementById('ext-install-btn').click()")
        pg.wait_for_function("() => document.querySelectorAll('#ext-install-result .ext-copy input').length === 2", timeout=8000)
        vals = pg.evaluate("() => [...document.querySelectorAll('#ext-install-result .ext-copy input')].map(i => i.value)")
        assert vals == ['http://127.0.0.1:5000', 'stl_abc123'] and '"manual":false' in seen[0] and '"browser":"firefox"' in seen[0]
        pg.evaluate("() => [...document.querySelectorAll('#ext-install-result a')].find(a => a.getAttribute('href') === '#').click()")
        pg.wait_for_function("() => true")
        pg.wait_for_timeout(500)
        assert '"manual":true' in seen[-1]
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_settings_extension_section_masks_secrets_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        st = {'configured': True, 'connected': True, 'last_used_at': 1790000000, 'prefix': 'stl_abc1', 'base_url': 'http://127.0.0.1:5000', 'browser': 'edge', 'created_at': 1}
        pg.route('**/api/browser-extension/status', lambda r: r.fulfill(json=st))
        pg.route('**/api/browser-extension/reveal', lambda r: r.fulfill(json={'base_url': 'http://127.0.0.1:5000', 'token': 'stl_secret999'}))
        pg.evaluate("() => StellioExt.load()")
        pg.wait_for_function("() => document.querySelectorAll('#ext-settings-box input').length === 2", timeout=8000)
        info = pg.evaluate("() => [...document.querySelectorAll('#ext-settings-box input')].map(i => [i.type, i.value])")
        assert all(t == 'password' for t, _v in info) and not any('secret999' in v for _t, v in info)
        pg.evaluate("() => document.querySelectorAll('#ext-settings-box .btn')[2].click()")      # œil du jeton
        pg.wait_for_function("() => document.querySelectorAll('#ext-settings-box input')[1].value === 'stl_secret999'", timeout=5000)
        assert pg.evaluate("() => document.querySelectorAll('#ext-settings-box input')[1].type") == 'text'
        pg.evaluate("() => document.querySelectorAll('#ext-settings-box .btn')[2].click()")      # le re-clic masque de nouveau
        assert pg.evaluate("() => document.querySelectorAll('#ext-settings-box input')[1].value") != 'stl_secret999'
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_install_panel_closes_when_extension_connects_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        n = {'k': 0}

        def status(route):
            n['k'] += 1
            route.fulfill(json={'configured': True, 'connected': n['k'] >= 2, 'prefix': 'stl_x', 'base_url': 'http://127.0.0.1:5000', 'browser': 'edge'})
        pg.route('**/api/browser-extension/status', status)
        pg.route('**/api/browser-extension/setup', lambda r: r.fulfill(json={'success': True, 'store': True, 'store_url': 'https://microsoftedge.microsoft.com/addons/detail/x',
                                                                           'browser': 'edge', 'local': True, 'opened_browser': True, 'base_url': 'http://127.0.0.1:5000', 'token': 'stl_t'}))
        pg.evaluate("() => openDownloadModal()")
        pg.evaluate("() => document.getElementById('ext-install-btn').click()")
        pg.wait_for_function("() => document.querySelectorAll('#ext-install-result .ext-copy').length === 2", timeout=8000)
        pg.wait_for_function("() => document.getElementById('ext-install-result').style.display === 'none'", timeout=15000)
        assert pg.evaluate("() => document.getElementById('ext-install-result').textContent") == ''
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_download_inbox_live_refresh_scroll_and_cancel_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        dismissed = []
        state = {'items': [{'id': 1, 'url': 'https://www.printables.com/model/1-a', 'title': 'Un', 'source': 'www.printables.com'}]}

        def fake(route):
            req = route.request
            if req.url.endswith('/dismiss'):
                dismissed.append(req.url.split('/')[-2])
                state['items'] = [x for x in state['items'] if str(x['id']) != req.url.split('/')[-2]]
                return route.fulfill(json={'success': True})
            return route.fulfill(json={'imports': state['items']})
        pg.route('**/api/imports**', fake)
        pg.evaluate("() => openDownloadModal()")
        pg.wait_for_function("() => document.querySelectorAll('#download-inbox .download-inbox-row').length === 1", timeout=8000)
        # des liens arrivent pendant que la fenêtre est ouverte : ils s'affichent seuls
        state['items'] = [{'id': i, 'url': f'https://www.printables.com/model/{i}-x', 'title': f'Modèle {i}', 'source': 'www.printables.com'} for i in range(6, 0, -1)]
        pg.wait_for_function("() => document.querySelectorAll('#download-inbox .download-inbox-row').length === 6", timeout=10000)
        m = pg.evaluate("() => { const l = document.querySelector('#download-inbox .download-inbox-list'); return [l.clientHeight, l.scrollHeight, getComputedStyle(l).overflowY]; }")
        assert m[0] == 140 and m[1] == 240 and m[2] == 'auto', m      # 3,5 lignes de 40 px visibles, le reste défile
        # annuler un lien le retire sans le copier dans le champ
        pg.evaluate("() => document.querySelector('#download-inbox .download-inbox-cancel').click()")
        pg.wait_for_function("() => document.querySelectorAll('#download-inbox .download-inbox-row').length === 5", timeout=5000)
        assert dismissed == ['6'] and pg.evaluate("() => document.getElementById('download-url').value") == ''
        assert '(5)' in pg.evaluate("() => document.querySelector('#download-inbox .download-inbox-title').textContent")
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_download_badge_counts_pending_links_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        state = {'n': 0, 'items': []}

        def count(route):
            return route.fulfill(json={'count': state['n']})

        def lst(route):
            return route.fulfill(json={'imports': state['items']})
        pg.route('**/api/imports/count', count)
        pg.route('**/api/imports', lst)
        state['n'] = 3
        pg.wait_for_function("() => { const b = document.getElementById('download-count'); return b && b.style.display !== 'none' && b.textContent === '3'; }", timeout=12000)
        state['n'] = 0
        pg.wait_for_function("() => document.getElementById('download-count').style.display === 'none'", timeout=12000)
        # fenêtre ouverte : l'arrivée d'un lien met à jour la liste ET le badge, sans rien rouvrir
        pg.evaluate("() => openDownloadModal()")
        state['items'] = [{'id': 9, 'url': 'https://www.printables.com/model/9-x', 'title': 'Neuf', 'source': 'www.printables.com'}]
        pg.wait_for_function("() => document.querySelectorAll('#download-inbox .download-inbox-row').length === 1 && document.getElementById('download-count').textContent === '1'", timeout=8000)
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()
