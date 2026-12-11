"""Stellio 1.3.2 : bibliothèque en trois vues (grille, liste, détails) et tri par dossier en sections dépliables (nom du dossier seul)."""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tests'))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']
NEW_KEYS = ['view.gallery', 'view.list', 'view.details', 'library.folder_collapse', 'library.folder_expand']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def test_three_view_buttons_and_translations():
    html = _read('interface/index.html')
    for v in ('gallery', 'list', 'details'):
        assert 'class="view-btn' in html and f'data-view="{v}"' in html
    for lang in LANGS:
        data = json.loads(_read(f'languages/{lang}.json'))
        for k in NEW_KEYS:
            assert data.get(k), (lang, k)


def test_folder_sections_use_likes_style_and_show_name_only():
    js = _read('interface/script.js')
    a = js.index('function buildFolderBlock(')
    body = js[a:js.index('const LAZY_RENDER_AFTER')]
    assert 'inv-section folder-section' in body and 'source-banner folder-section-banner' in body and 'inv-toggle' in body
    assert 'folder-block-path' not in body and 'folder-preview-thumb' not in body and 'file_count' not in body


def test_views_and_folder_sections_in_browser():
    import _ui_env as U
    env = U.start(120)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => document.querySelector('#modal-whats-new')?.remove()")
        for view, cls in (('list', 'file-card--list'), ('details', 'file-card--details'), ('gallery', None)):
            pg.evaluate("(v) => document.querySelector('.view-btn[data-view=\"' + v + '\"]').click()", view)
            pg.wait_for_timeout(500)
            st = pg.evaluate("() => ({g: document.getElementById('files-grid').className, a: document.querySelector('.view-btn.active').dataset.view, cards: document.querySelectorAll('#files-grid .file-card').length, ls: document.querySelectorAll('#files-grid .file-card--list').length, dv: document.querySelectorAll('#files-grid .file-card--details').length, stored: localStorage.getItem('stellio-library-view')})")
            assert st['a'] == view and st['stored'] == view and view in st['g'] and st['cards'] > 0, st
            assert (st['ls'] > 0) == (cls == 'file-card--list') and (st['dv'] > 0) == (cls == 'file-card--details'), st
        pg.evaluate("() => document.querySelector('.view-btn[data-view=\"list\"]').click()")
        pg.reload()
        U.open_library(env)
        assert pg.evaluate("() => document.querySelector('.view-btn.active').dataset.view") == 'list'
        assert pg.evaluate("() => document.querySelectorAll('#files-grid .file-card--list').length") > 0
        pg.evaluate("() => { const s = document.getElementById('sort-select'); s.value = 'folder-asc'; s.dispatchEvent(new Event('change', {bubbles: true})); }")
        pg.wait_for_function("() => document.querySelectorAll('#files-grid .folder-section').length > 1", timeout=15000)
        info = pg.evaluate("() => { const s = document.querySelector('#files-grid .folder-section'); return {name: s.querySelector('.folder-section-name').textContent.trim(), banner: s.querySelector('.folder-section-banner').innerText.trim(), collapsed: s.classList.contains('inv-collapsed'), key: s.dataset.folderKey, cards: s.querySelectorAll('.file-card').length}; }")
        assert info['name'] == info['banner'] == info['key'].split('/')[-1] and info['collapsed'] and info['cards'] > 0, info
        assert pg.evaluate("() => document.querySelectorAll('#files-grid .folder-section:not(.inv-collapsed)').length") == 0
        assert not pg.evaluate("() => document.querySelector('#files-grid .folder-section .file-card').offsetParent !== null")
        pg.evaluate("() => document.querySelector('#files-grid .folder-section .folder-section-banner').click()")
        assert pg.evaluate("() => document.querySelector('#files-grid .folder-section .file-card').offsetParent !== null")
        saved = pg.evaluate("() => JSON.parse(localStorage.getItem('stellio-library-folders-open') || '{}')")
        assert saved.get(info['key']) is True
        pg.evaluate("() => document.querySelector('#files-grid .folder-section .inv-toggle').click()")
        assert not pg.evaluate("() => document.querySelector('#files-grid .folder-section .file-card').offsetParent !== null")
        assert not pg.evaluate("() => JSON.parse(localStorage.getItem('stellio-library-folders-open') || '{}')[document.querySelector('#files-grid .folder-section').dataset.folderKey]")
        assert not [l for l in env.logs if l.startswith('PAGEERROR')], env.logs
    finally:
        env.close()


def test_details_columns_server_fields_and_sorting():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')
    import time
    from conftest import boot_main
    import tempfile
    ns = boot_main(data_dir=tempfile.mkdtemp())
    app = ns['app']
    conn = ns['get_db']()
    conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
    conn.commit()
    uid = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()['id']
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 's', 'folder', '/s/lib')", (uid,))
    conn.execute("INSERT INTO print_history (user_id, file_path, file_name, sent_at, result, time_recorded_at) VALUES (?, '/s/lib/a.stl', 'a.stl', '2026-03-01 10:00:00', 'success', '2026-03-02 09:00:00')", (uid,))
    conn.execute("INSERT INTO print_history (user_id, file_path, file_name, sent_at, result) VALUES (?, '/s/lib/a.stl', 'a.stl', '2026-04-01 10:00:00', 'failed')", (uid,))
    conn.execute("INSERT INTO print_history (user_id, file_path, file_name, sent_at, result) VALUES (?, '/s/lib/b.stl', 'b.stl', '2026-05-01 10:00:00', '')", (uid,))
    conn.execute("INSERT INTO project_gcodes (user_id, project_id, file_path, name, stored_name, size, meta, notes) VALUES (?, 0, '/s/lib/a.stl', 'a.gcode', 'a.gcode', 10, ?, '')",
                 (uid, json.dumps({'time_s': 5400, 'weight_g': 12.34, 'material': 'PETG'})))
    conn.commit()
    conn.close()
    files = [{'name': n, 'path': '/s/lib/' + n, 'extension': '.stl', 'size': 10, 'source': 'library', 'subdir': '', 'date_added': '2026-01-01 10:00:00', 'mtime': 1767000000,
              'has_thumb': False, 'has_metadata': False, 'multi_plate': False, 'plate_count': 1} for n in ('a.stl', 'b.stl', 'c.stl')]
    json.dump({'timestamp': time.time(), 'files': files}, open(ns['CACHE_FILE'], 'w', encoding='utf-8'), ensure_ascii=False)
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    for url in ('/api/files?limit=10', '/api/files'):
        d = c.get(url).get_json()
        rows = d['files'] if isinstance(d, dict) else d
        by = {f['name']: f for f in rows}
        a, b, cc = by['a.stl'], by['b.stl'], by['c.stl']
        assert a['gc_time_s'] == 5400 and a['gc_weight_g'] == 12.3 and a['gc_filament'] == 'PETG', (url, a)
        assert a['sent_at'] == '2026-04-01 10:00:00' and a['printed_at'] == '2026-03-02 09:00:00', (url, a)
        assert b['sent_at'] == '2026-05-01 10:00:00' and not {'gc_time_s', 'gc_weight_g', 'gc_filament', 'printed_at'} & set(b), (url, b)
        assert not {'gc_time_s', 'sent_at', 'printed_at'} & set(cc), (url, cc)


def test_details_header_has_sort_chevrons_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => document.querySelector('#modal-whats-new')?.remove()")
        pg.evaluate("() => document.querySelector('.view-btn[data-view=\"details\"]').click()")
        pg.wait_for_selector('#files-grid .dv-header', timeout=10000)
        assert pg.evaluate("() => document.querySelectorAll('#files-grid .dv-header .dv-h').length") == 10
        assert pg.evaluate("() => document.querySelectorAll('#files-grid .file-card--details').length") > 0
        pg.evaluate("() => { allFiles.forEach((f, i) => { if (i % 2) { f.gc_time_s = 100 * (i + 1); f.gc_weight_g = i; f.gc_filament = 'PLA'; f.sent_at = '2026-0' + (1 + i % 9) + '-01 10:00:00'; } }); filteredFiles = allFiles.slice(); }")
        pg.evaluate("() => document.querySelector('.dv-h[data-sort-key=\"ptime\"]').click()")
        pg.wait_for_timeout(600)
        order = pg.evaluate("() => filteredFiles.map(f => f.gc_time_s || 0)")
        assert pg.evaluate("() => currentSort") == 'ptime-asc'
        filled = [x for x in order if x]
        assert order[0] != 0 and order[-1] == 0 and filled == sorted(filled)
        pg.evaluate("() => document.querySelector('.dv-h[data-sort-key=\"ptime\"]').click()")
        pg.wait_for_timeout(600)
        order = pg.evaluate("() => filteredFiles.map(f => f.gc_time_s || 0)")
        filled = [x for x in order if x]
        assert pg.evaluate("() => currentSort") == 'ptime-desc' and filled == sorted(filled, reverse=True) and order[-1] == 0
        assert pg.evaluate("() => document.querySelector('.dv-h.active i').className").endswith('fa-sort-down')
        assert not [l for l in env.logs if l.startswith('PAGEERROR')], env.logs
    finally:
        env.close()


def test_header_sort_keeps_folder_sections_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => document.querySelector('#modal-whats-new')?.remove()")
        pg.evaluate("() => document.querySelector('.view-btn[data-view=\"details\"]').click()")
        pg.evaluate("() => { const s = document.getElementById('sort-select'); s.value = 'folder-asc'; s.dispatchEvent(new Event('change', {bubbles: true})); }")
        pg.wait_for_selector('#files-grid .folder-section', timeout=15000)
        pg.evaluate("() => { allFiles.forEach((f, i) => { if (i % 2) f.gc_time_s = 100 * (i + 1); }); filteredFiles = allFiles.slice(); renderFiles(); }")
        pg.wait_for_timeout(500)
        pg.evaluate("() => document.querySelector('.dv-h[data-sort-key=\"ptime\"]').click()")
        pg.wait_for_timeout(600)
        assert pg.evaluate("() => currentSort") == 'folder-asc'
        assert pg.evaluate("() => document.querySelectorAll('#files-grid .folder-section').length") >= 1
        groups = pg.evaluate("() => [...document.querySelectorAll('#files-grid .folder-section-grid')].map(g => [...g.querySelectorAll('.dv-time')].map(e => e.textContent.trim() !== ''))")
        assert any(any(g) for g in groups)
        for g in groups:
            assert g == sorted(g, reverse=True), groups
        pg.evaluate("() => document.querySelector('.dv-h[data-sort-key=\"ptime\"]').click()")
        pg.wait_for_timeout(600)
        assert pg.evaluate("() => folderInnerSort") == 'ptime-desc'
        assert pg.evaluate("() => document.querySelector('.dv-h.active i').className").endswith('fa-sort-down')
        assert not [l for l in env.logs if l.startswith('PAGEERROR')], env.logs
    finally:
        env.close()


def test_print_columns_endpoint_and_instant_refresh():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')
    from conftest import boot_main
    import tempfile
    ns = boot_main(data_dir=tempfile.mkdtemp())
    app = ns['app']
    conn = ns['get_db']()
    conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
    conn.commit()
    uid = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()['id']
    conn.close()
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    url = '/api/files/print-columns?path=/s/lib/a.stl'
    assert c.get('/api/files/print-columns').status_code == 400
    d = c.get(url).get_json()
    assert d == {'columns': {}, 'printed': False, 'sent': False}
    conn = ns['get_db']()
    conn.execute("INSERT INTO print_history (user_id, file_path, file_name, sent_at, result) VALUES (?, '/s/lib/a.stl', 'a.stl', '2026-04-01 10:00:00', '')", (uid,))
    conn.execute("INSERT INTO project_gcodes (user_id, project_id, file_path, name, stored_name, size, meta, notes) VALUES (?, 0, '/s/lib/a.stl', 'a.gcode', 'a.gcode', 10, ?, '')", (uid, json.dumps({'time_s': 600, 'weight_g': 3, 'material': 'PLA'})))
    conn.commit()
    conn.close()
    d = c.get(url).get_json()
    assert d['sent'] and not d['printed'] and d['columns']['gc_time_s'] == 600 and d['columns']['sent_at'] == '2026-04-01 10:00:00'
    other = c.get('/api/files/print-columns?path=/s/lib/b.stl').get_json()
    assert other['columns'] == {} and not other['sent']


def test_refresh_hooks_wired_in_script():
    js = _read('interface/script.js')
    assert js.count('refreshFilePrintColumns(') >= 6
    assert "stellio:file-gcodes-changed', (e) => refreshFilePrintColumns" in js


def test_row_refreshes_without_rescan_in_browser():
    import _ui_env as U
    env = U.start(30)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => document.querySelector('#modal-whats-new')?.remove()")
        pg.evaluate("() => document.querySelector('.view-btn[data-view=\"details\"]').click()")
        pg.wait_for_selector('#files-grid .file-card--details', timeout=10000)
        path = pg.evaluate("() => document.querySelector('#files-grid .file-card--details').dataset.path")
        before = pg.evaluate("(p) => [...document.querySelectorAll('#files-grid .file-card--details')].find(c => c.dataset.path === p).querySelector('.dv-time').textContent.trim()", path)
        assert before == ''
        pg.evaluate("""() => { const of = window.fetch; window.fetch = (u, o) => String(u).includes('/api/files/print-columns') ? Promise.resolve(new Response(JSON.stringify({columns: {gc_time_s: 5400, gc_weight_g: 12.3, gc_filament: 'PETG', sent_at: '2026-05-01 10:00:00'}, printed: false, sent: true}), {status: 200})) : of(u, o); }""")
        pg.evaluate("(p) => refreshFilePrintColumns(p)", path)
        pg.wait_for_function("(p) => { const c = [...document.querySelectorAll('#files-grid .file-card--details')].find(c => c.dataset.path === p); return c && c.querySelector('.dv-time').textContent.trim() === '1 h 30'; }", arg=path, timeout=5000)
        row = pg.evaluate("(p) => { const c = [...document.querySelectorAll('#files-grid .file-card--details')].find(c => c.dataset.path === p); return {w: c.querySelector('.dv-weight').textContent.trim(), f: c.querySelector('.dv-filament').textContent.trim(), d: c.querySelector('.dv-sentat').textContent.trim()}; }", path)
        assert row['w'] == '12.3 g' and row['f'] == 'PETG' and row['d'] != ''
    finally:
        env.close()
