import os
import tempfile


class _NS:
    def __init__(self, g):
        self.__dict__['_g'] = g

    def __getattr__(self, k):
        return self._g[k]


def _client(app, main):
    c = app.test_client()
    conn = main.get_db()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    conn.close()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = row['id'], 'admin', 'admin'
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    return c, {'X-CSRF-Token': ck.value if ck else ''}, row['id']


def test_svg_files_stay_out_of_the_3d_library_and_use_existing_file_routes(stellio_app, monkeypatch):
    gl = stellio_app.view_functions['api_login'].__globals__
    main = _NS(gl)
    c, H, uid = _client(stellio_app, main)
    monkeypatch.setattr(main.svg_library, 'get_db', main.get_db)
    monkeypatch.setattr(main.file_origin_delete, 'get_db', main.get_db)
    monkeypatch.setattr(main.file_origin_delete, '_is_path_within_sources', main._is_path_within_sources)
    d = tempfile.mkdtemp()
    for rel in ('a.svg', 'sub/b.svg', 'm.stl'):
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(b'solid x\nendsolid x\n' if rel.endswith('stl') else b'<svg xmlns="http://www.w3.org/2000/svg"/>')
    solo = os.path.join(tempfile.mkdtemp(), 'solo.svg')
    open(solo, 'w').write('<svg xmlns="http://www.w3.org/2000/svg"/>')
    conn = main.get_db()
    conn.execute("DELETE FROM sources WHERE user_id = ?", (uid,))
    conn.execute("INSERT INTO sources (user_id, name, type, path, config) VALUES (?, 'lib', 'folder', ?, '{}')", (uid, d))
    conn.execute("INSERT INTO sources (user_id, name, type, path, config) VALUES (?, 'solo', 'file', ?, '{}')", (uid, solo))
    conn.commit()
    conn.close()
    srcs = [dict(r) for r in main.get_db().execute("SELECT * FROM sources WHERE user_id = ?", (uid,)).fetchall()]
    found = main.scan_local_folder(d)
    assert [f['name'] for f in found] == ['m.stl']
    main._do_background_scan(srcs, uid, blocking=True)
    cached = [f['path'] for f in __import__('json').load(open(main.CACHE_FILE, encoding='utf-8'))['files']]
    assert not any(p.lower().endswith('.svg') for p in cached)

    monkeypatch.setattr(main.svg_library, '_plugin_ready', lambda: False)
    st = c.get('/api/svg-library/status').get_json()
    assert st['available'] is False and st['plugin'] is False
    monkeypatch.setattr(main.svg_library, '_plugin_ready', lambda: True)
    main.svg_library._INDEX.clear()
    main.svg_library.get_index(uid, wait=True)
    names = sorted(f['name'] for f in c.get('/api/svg-library').get_json()['files'])
    assert names == ['a.svg', 'b.svg', 'solo.svg']
    pa = os.path.join(d, 'a.svg').replace('\\', '/')
    r = c.post('/api/files/rename', json={'file_path': pa, 'new_name': 'renamed'}, headers=H)
    assert r.status_code == 200 and r.get_json()['new_path'].endswith('/renamed.svg')
    assert os.path.exists(os.path.join(d, 'renamed.svg'))
    r = c.post('/api/favorites', json={'path': r.get_json()['new_path']}, headers=H)
    assert r.get_json()['favorited'] is True
    r = c.post('/api/files/tags', json={'path': os.path.join(d, 'renamed.svg').replace('\\', '/'), 'tags': ['logo']}, headers=H)
    assert r.status_code == 200
    r = c.post('/api/files/delete', json={'file_path': os.path.join(d, 'sub', 'b.svg').replace('\\', '/')}, headers=H)
    assert r.status_code == 200 and not os.path.exists(os.path.join(d, 'sub', 'b.svg'))
    c.post('/api/svg-library/refresh', json={}, headers=H)
    main.svg_library.get_index(uid, force=True, wait=True)
    files = {f['name']: f for f in c.get('/api/svg-library').get_json()['files']}
    assert sorted(files) == ['renamed.svg', 'solo.svg']
    assert files['renamed.svg']['favorite'] is True and files['renamed.svg']['tags'][0]['name'] == 'logo'
    extra = os.path.join(tempfile.mkdtemp(), 'dropped.svg')
    open(extra, 'w').write('<svg xmlns="http://www.w3.org/2000/svg"/>')
    rs = c.post('/api/sources/drop', json={'paths': [extra]}, headers=H)
    assert rs.status_code == 200, rs.get_data(as_text=True)
    body = rs.get_json()
    assert [a['type'] for a in body.get('added', [])] == ['file'] and not body.get('skipped')
