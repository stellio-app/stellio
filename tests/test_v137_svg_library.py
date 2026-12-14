import importlib.util
import logging
import os
import sqlite3

import pytest
from flask import Flask, jsonify, request, session

from conftest import mod_path

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10"/></svg>'


@pytest.fixture
def lib(tmp_path):
    spec = importlib.util.spec_from_file_location('svg_library_test', mod_path('svg_library'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    db = str(tmp_path / 'db.sqlite')
    c = sqlite3.connect(db)
    c.executescript("""CREATE TABLE sources (id INTEGER PRIMARY KEY, user_id INT, name TEXT, type TEXT, path TEXT, config TEXT);
    CREATE TABLE favorites (file_path TEXT, user_id INT);
    CREATE TABLE tags (id INTEGER PRIMARY KEY, name TEXT UNIQUE, color TEXT DEFAULT '#4ea1d3');
    CREATE TABLE file_tags (file_path TEXT, tag_id INT);""")
    c.commit()
    c.close()

    def get_db():
        conn = sqlite3.connect(db)
        conn.row_factory = sqlite3.Row
        return conn

    app = Flask('t')
    app.secret_key = 'x'

    @app.before_request
    def _s():
        session['user_id'] = 1

    ns = {'app': app, 'app_logger': logging.getLogger('t'), 'get_db': get_db, 'jsonify': jsonify, 'login_required': lambda f: f, 'request': request, 'session': session}
    m.init(ns)
    m._INDEX.clear()
    m._plugin_ready = lambda: True
    return m, app.test_client(), get_db, tmp_path


def _w(path, data=SVG):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data)


def _src(get_db, name, kind, path):
    c = get_db()
    c.execute("INSERT INTO sources (user_id, name, type, path, config) VALUES (1, ?, ?, ?, '{}')", (name, kind, path))
    c.commit()
    c.close()


def test_scan_finds_svg_in_folders_and_single_files_and_skips_system_dirs(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    _w(os.path.join(root, 'a.svg'))
    _w(os.path.join(root, 'icons', 'b.SVG'))
    _w(os.path.join(root, '._a.svg'))
    _w(os.path.join(root, '@eaDir', 'c.svg'))
    _w(os.path.join(root, '#recycle', 'd.svg'))
    _w(os.path.join(root, '.hidden', 'e.svg'))
    _w(os.path.join(root, 'model.stl'), 'x')
    single = str(tmp / 'solo' / 'logo.svg')
    _w(single)
    _src(get_db, 'Ma biblio', 'folder', root)
    _src(get_db, 'Solo', 'file', single)
    _src(get_db, 'Absent', 'folder', str(tmp / 'nope'))
    m.get_index(1, wait=True)
    d = c.get('/api/svg-library').get_json()
    names = sorted((f['source'], f['folder'], f['name']) for f in d['files'])
    assert names == [('Ma biblio', '', 'a.svg'), ('Ma biblio', 'icons', 'b.SVG'), ('Solo', '', 'logo.svg')]
    assert d['count'] == 3 and d['scanning'] is False


def test_status_hidden_without_svg_or_plugin_and_shown_with_both(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    os.makedirs(root)
    _src(get_db, 'B', 'folder', root)
    m.get_index(1, wait=True)
    assert c.get('/api/svg-library/status').get_json()['available'] is False
    _w(os.path.join(root, 'x.svg'))
    c.post('/api/svg-library/refresh')
    m.get_index(1, force=True, wait=True)
    assert c.get('/api/svg-library/status').get_json() == {'available': True, 'plugin': True, 'count': 1, 'scanning': False}
    m._plugin_ready = lambda: False
    assert c.get('/api/svg-library/status').get_json()['available'] is False
    r = c.get('/api/svg-library')
    assert r.status_code == 403 and r.get_json()['code'] == 'svg_plugin_missing'
    assert c.get('/api/svg-library/raw?path=x').status_code == 403
    assert c.get('/api/svg-library/content?path=x').status_code == 403


def test_raw_and_content_only_serve_indexed_svg_files(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    _w(os.path.join(root, 'a b (1).svg'))
    _w(str(tmp / 'secret.txt'), 'secret')
    _src(get_db, 'B', 'folder', root)
    m.get_index(1, wait=True)
    p = os.path.join(root, 'a b (1).svg').replace('\\', '/')
    r = c.get('/api/svg-library/raw', query_string={'path': p})
    assert r.status_code == 200 and r.mimetype == 'image/svg+xml' and r.data.decode() == SVG
    assert 'sandbox' in r.headers['Content-Security-Policy'] and r.headers['X-Content-Type-Options'] == 'nosniff'
    j = c.get('/api/svg-library/content', query_string={'path': p}).get_json()
    assert j['svg'] == SVG and j['name'] == 'a b (1).svg'
    for bad in (str(tmp / 'secret.txt'), os.path.join(root, '..', 'secret.txt'), '/etc/passwd'):
        assert c.get('/api/svg-library/raw', query_string={'path': bad}).status_code == 404
        assert c.get('/api/svg-library/content', query_string={'path': bad}).status_code == 404


def test_list_carries_favorites_and_tags_and_drops_deleted_files(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    a, b = os.path.join(root, 'a.svg'), os.path.join(root, 'b.svg')
    _w(a)
    _w(b)
    _src(get_db, 'B', 'folder', root)
    conn = get_db()
    conn.execute("INSERT INTO favorites (file_path, user_id) VALUES (?, 1)", (a.replace('\\', '/'),))
    conn.execute("INSERT INTO tags (id, name, color) VALUES (1, 'logo', '#ff0000')")
    conn.execute("INSERT INTO file_tags (file_path, tag_id) VALUES (?, 1)", (b.replace('\\', '/'),))
    conn.commit()
    conn.close()
    m.get_index(1, wait=True)
    files = {f['name']: f for f in c.get('/api/svg-library').get_json()['files']}
    assert files['a.svg']['favorite'] is True and files['b.svg']['favorite'] is False
    assert files['b.svg']['tags'] == [{'name': 'logo', 'color': '#ff0000'}]
    os.remove(a)
    assert [f['name'] for f in c.get('/api/svg-library').get_json()['files']] == ['b.svg']


def test_unknown_new_file_is_found_by_a_rescan_on_miss(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    _w(os.path.join(root, 'a.svg'))
    _src(get_db, 'B', 'folder', root)
    m.get_index(1, wait=True)
    new = os.path.join(root, 'renamed.svg')
    _w(new)
    m._INDEX[1]['ts'] -= 10
    r = c.get('/api/svg-library/raw', query_string={'path': new.replace('\\', '/')})
    assert r.status_code == 200


def test_changing_sources_resets_the_index(lib):
    m, c, get_db, tmp = lib
    root = str(tmp / 'lib')
    _w(os.path.join(root, 'a.svg'))
    _src(get_db, 'B', 'folder', root)
    m.get_index(1, wait=True)
    conn = get_db()
    conn.execute("DELETE FROM sources")
    conn.commit()
    conn.close()
    idx = m.get_index(1, wait=True)
    assert idx['files'] == []
