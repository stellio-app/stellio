"""Environnement d'essai de l'interface (non collecté par pytest) : vrai main.py + bibliothèque synthétique + Chromium (Playwright).
Les tests qui l'utilisent sont ignorés si Playwright ou Chromium sont absents."""
import json
import os
import tempfile
import threading
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def start(n, threshold=None):
    pytest.importorskip('playwright.sync_api')
    from conftest import boot_main
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')
    ns = boot_main(data_dir=tempfile.mkdtemp())
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
    conn.commit()
    uid = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()['id']
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'bench', 'folder', '/bench/library')", (uid,))
    conn.commit()
    conn.close()
    exts = ['.stl', '.3mf', '.obj', '.gcode']
    files = []
    for i in range(n):
        d = 'Collection %03d' % (i % 50)
        files.append({'name': 'Modèle %06d%s' % (i, exts[i % 4]), 'path': '/bench/library/%s/Modèle %06d%s' % (d, i, exts[i % 4]), 'extension': exts[i % 4],
                      'size': 1000000 + ((i * 7919) % n) * 37, 'source': 'library', 'subdir': d, 'date_added': '2026-01-01 10:00:00',
                      'mtime': 1767000000 + ((i * 104729) % n), 'has_thumb': False, 'has_metadata': False, 'multi_plate': False, 'plate_count': 1})
    json.dump({'timestamp': time.time(), 'files': files}, open(ns['CACHE_FILE'], 'w', encoding='utf-8'), ensure_ascii=False)
    from werkzeug.serving import make_server
    srv = make_server('127.0.0.1', 0, app, threaded=True)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    port = srv.server_port
    cookies = [{'name': k.key, 'value': k.value, 'url': f'http://127.0.0.1:{port}/'} for k in c._cookies.values()]
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    try:
        browser = pw.chromium.launch()
    except Exception as e:      # Chromium absent
        pw.stop()
        srv.shutdown()
        pytest.skip(f'Chromium indisponible : {type(e).__name__}')
    ctx = browser.new_context(viewport={'width': 1400, 'height': 900})
    ctx.add_cookies(cookies)
    ctx.add_init_script("try{localStorage.setItem('stellio_tour_done_v2','1');localStorage.setItem('stellio-last-seen-version','%s')}catch(e){}" % ns['CURRENT_VERSION'])
    if threshold is not None:
        ctx.add_init_script("try{localStorage.setItem('stellio-paged-threshold','%d')}catch(e){}" % threshold)
    page = ctx.new_page()
    env = type('Env', (), {})()
    env.ns, env.page, env.port, env.cache_file, env.files = ns, page, port, ns['CACHE_FILE'], files
    env.logs, env.requests = [], []
    page.on('pageerror', lambda e: env.logs.append('PAGEERROR ' + str(e)[:300]))
    page.on('request', lambda r: env.requests.append(r.url) if '/api/files' in r.url else None)

    def close():
        try:
            browser.close()
            pw.stop()
        finally:
            srv.shutdown()
    env.close = close
    return env


def open_library(env):
    pg = env.page
    pg.goto(f'http://127.0.0.1:{env.port}/')
    try:
        pg.get_by_role('button', name='Yes').click(timeout=8000)
    except Exception:
        pass
    pg.wait_for_timeout(3500)
    pg.add_style_tag(content='.modal-overlay.active,.modal.active{display:none!important}')
    pg.evaluate("() => document.querySelector('.nav-btn[data-page=\"library\"]').click()")
    pg.wait_for_selector('#page-library.active', timeout=15000)
    pg.wait_for_function("() => document.querySelectorAll('#files-grid .file-card').length > 0", timeout=30000)
    pg.wait_for_timeout(1500)


STATE = ("() => ({paged: window.__paged && {total: __paged.total, offset: __paged.offset, full: __paged.full, sort: __paged.sort, q: __paged.q}, "
         "all: allFiles.length, filtered: filteredFiles.length, cards: document.querySelectorAll('#files-grid .file-card').length, "
         "footer: document.getElementById('file-count-display').textContent})")
