"""Stellio 1.3.0 : liste de fichiers par page côté serveur (tri, recherche, totaux, recherche par chemins) et grille paginée de l'interface."""
import json
import os
import sys
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tests'))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


# ── serveur ──
@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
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
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'm130', 'folder', '/m130/lib')", (uid,))
    conn.commit()
    conn.close()
    n = 400
    files = []
    for i in range(n):
        files.append({'name': ('Éléphant %03d.stl' if i % 7 == 0 else 'Modèle %03d.3mf') % i, 'path': '/m130/lib/c%02d/f%03d' % (i % 9, i) + ('.stl' if i % 7 == 0 else '.3mf'),
                      'extension': '.stl' if i % 7 == 0 else '.3mf', 'size': 1000 + (i * 37) % 997, 'source': 'library', 'subdir': 'c%02d' % (i % 9),
                      'date_added': '2026-01-01 10:00:00', 'mtime': 1767000000 + (i * 101) % 389, 'has_thumb': False, 'has_metadata': False, 'multi_plate': False, 'plate_count': 1})
    # un projet BigPrint, qui ne doit pas apparaître dans la liste normale
    files.append({'name': 'bp.stl', 'path': '/m130/lib/x_bigprint/bp.stl', 'extension': '.stl', 'size': 5, 'source': 'library', 'subdir': 'x_bigprint', 'date_added': '2026-01-01 10:00:00', 'mtime': 1767000001,
                  'has_thumb': False, 'has_metadata': False, 'multi_plate': False, 'plate_count': 1})
    with open(ns['CACHE_FILE'], 'w', encoding='utf-8') as f:
        json.dump({'timestamp': time.time(), 'files': files}, f, ensure_ascii=False)
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    return ns, c, uid


def test_fast_page_equals_slice_of_full_list(srv):
    ns, c, uid = srv
    full = c.get('/api/files').get_json()
    assert isinstance(full, list) and len(full) == 400 and not any('bigprint' in f['path'] for f in full)
    d = c.get('/api/files?limit=50&offset=20').get_json()
    assert d['files'] == full[20:70] and d['total'] == 400 and d['offset'] == 20 and d['limit'] == 50
    r = c.get('/api/files?limit=1')
    assert r.headers['X-Bigprint-Count'] == '1' and r.headers['Cache-Control'] == 'no-store'
    bp = c.get('/api/files?limit=10&bigprint=1').get_json()
    assert [f['name'] for f in bp['files']] == ['bp.stl'] and bp['total'] == 1


def test_enrichment_fields_present_on_fast_page(srv):
    ns, c, uid = srv
    f = c.get('/api/files?limit=1').get_json()['files'][0]
    assert {'tags', 'weight_g', 'print_status'} <= set(f) and f['print_status'] == 'never' and f['tags'] == []


def test_search_matches_name_or_path_with_real_hits(srv):
    ns, c, uid = srv
    full = c.get('/api/files').get_json()
    ref = [f for f in full if 'éléphant 02' in (f['name'] + ' ' + f['path']).lower()]
    assert len(ref) >= 2
    d = c.get('/api/files?limit=100&q=%C3%89l%C3%A9phant%2002').get_json()
    assert d['files'] == ref and d['total'] == len(ref)
    d = c.get('/api/files?limit=5&offset=3&q=c03').get_json()
    ref = [f for f in full if 'c03' in (f['name'] + ' ' + f['path']).lower()]
    assert d['files'] == ref[3:8] and d['total'] == len(ref)


@pytest.mark.parametrize('sort', ['name-asc', 'name-desc', 'size-asc', 'size-desc', 'date-asc', 'date-desc', 'folder-asc', 'folder-desc'])
def test_server_sort_is_total_and_consistent(srv, sort):
    ns, c, uid = srv
    full = c.get('/api/files').get_json()
    pages, off = [], 0
    while True:
        d = c.get(f'/api/files?limit=60&offset={off}&sort={sort}').get_json()
        pages += d['files']
        off += 60
        if off >= d['total']:
            break
    assert len(pages) == 400 and len({f['path'] for f in pages}) == 400            # aucune perte, aucun doublon d'une page à l'autre
    kind, way = sort.split('-')
    keys = {'name': lambda f: ns['_fold'](f['name']), 'size': lambda f: f['size'], 'date': lambda f: f['mtime'], 'folder': lambda f: f['path'].rsplit('/', 1)[0].casefold()}
    ks = [keys[kind](f) for f in pages]
    assert ks == sorted(ks, reverse=(way == 'desc'))


def test_sort_ignores_accents_like_a_person_would(srv):
    ns, c, uid = srv
    names = [f['name'] for f in c.get('/api/files?limit=400&sort=name-asc').get_json()['files']]
    assert names.index('Éléphant 000.stl') < names.index('Modèle 001.3mf')        # « E » avant « M », accent ignoré


def test_unknown_sort_and_tag_sort_keep_index_order(srv):
    ns, c, uid = srv
    base = c.get('/api/files?limit=30').get_json()['files']
    assert c.get('/api/files?limit=30&sort=tag-asc').get_json()['files'] == base
    assert c.get('/api/files?limit=30&sort=nimporte').get_json()['files'] == base


def test_tag_filter_with_pagination_still_works_and_sorts(srv):
    ns, c, uid = srv
    p = c.get('/api/files?limit=5&tags=inexistant&sort=name-asc')
    assert p.status_code == 200 and p.get_json()['total'] == 0
    conn = ns['get_db']()
    conn.execute("INSERT OR IGNORE INTO tags (name, color) VALUES ('t130', '#fff')")
    tid = conn.execute("SELECT id FROM tags WHERE name='t130'").fetchone()['id']
    paths = [f['path'] for f in c.get('/api/files?limit=3&sort=size-desc').get_json()['files']]
    for pth in paths:
        conn.execute('INSERT INTO file_tags (file_path, tag_id) VALUES (?, ?)', (pth, tid))
    conn.commit()
    conn.close()
    d = c.get('/api/files?limit=10&tags=t130&sort=size-desc').get_json()
    assert d['total'] == 3 and [f['path'] for f in d['files']] == paths
    fast = c.get('/api/files?limit=3&sort=size-desc').get_json()['files']
    assert [t['name'] for t in fast[0]['tags']] == ['t130']                       # le chemin rapide complète aussi les étiquettes


def test_invalid_paging_params_are_rejected_on_both_paths(srv):
    ns, c, uid = srv
    assert c.get('/api/files?limit=abc').status_code == 400
    assert c.get('/api/files?limit=5&offset=x').status_code == 400
    assert c.get('/api/files?limit=5&offset=x&tags=a').status_code == 400
    d = c.get('/api/files?limit=999999&offset=-5').get_json()
    assert d['limit'] == 5000 and d['offset'] == 0


def test_summary_counts(srv):
    ns, c, uid = srv
    d = c.get('/api/files/summary').get_json()
    assert d['total'] == 400 and d['bigprint'] == 1 and sum(d['by_extension'].values()) == 400 and d['by_source'] == {'library': 400}
    assert d['by_extension']['.stl'] == len([i for i in range(400) if i % 7 == 0])


def _csrf(c):
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    return {'X-CSRF-Token': ck.value if ck else ''}


def test_lookup_by_paths_and_limits(srv):
    ns, c, uid = srv
    h = _csrf(c)
    full = c.get('/api/files').get_json()
    want = [full[3]['path'], full[200]['path'], '/inconnu']
    r = c.post('/api/files/lookup', json={'paths': want}, headers=h)
    assert r.status_code == 200
    got = r.get_json()['files']
    assert [f['path'] for f in got] == want[:2] and got[0] == full[3] and got[1] == full[200]
    assert c.post('/api/files/lookup', json={'paths': 'x'}, headers=h).status_code == 400
    assert c.post('/api/files/lookup', json={'paths': [1]}, headers=h).status_code == 400
    assert c.post('/api/files/lookup', json={'paths': ['a'] * 501}, headers=h).status_code == 400
    assert c.post('/api/files/lookup', json={'paths': []}, headers=h).get_json() == {'files': []}


def test_new_routes_require_login(srv):
    ns, c, uid = srv
    anon = ns['app'].test_client()
    for method, url in (('get', '/api/files/summary'), ('post', '/api/files/lookup')):
        assert getattr(anon, method)(url).status_code in (401, 302, 403)


def test_fast_path_follows_index_changes(srv):
    ns, c, uid = srv
    cf = ns['CACHE_FILE']
    d = json.load(open(cf, encoding='utf-8'))
    before = c.get('/api/files?limit=1&offset=0&sort=name-asc').get_json()['total']
    d['files'] = d['files'][:100]
    d['timestamp'] = time.time()
    json.dump(d, open(cf, 'w', encoding='utf-8'), ensure_ascii=False)
    after = c.get('/api/files?limit=1&offset=0&sort=name-asc').get_json()['total']
    assert before == 400 and after == 100


# ── interface (Chromium réel ; ignoré s'il est absent) ──
def test_paged_grid_in_real_browser():
    import _ui_env as U
    env = U.start(1500, threshold=500)
    try:
        U.open_library(env)
        pg = env.page
        st = pg.evaluate(U.STATE)
        assert st['paged'] and st['paged']['total'] == 1500 and st['all'] == 300 and st['footer'].startswith('1500')
        assert '/api/files' not in [u.split(env.port.__str__())[-1] for u in env.requests]          # jamais la liste entière
        for _ in range(10):                                          # défilement : pages suivantes jusqu'à la fin
            if pg.evaluate(U.STATE)['all'] >= 1500:
                break
            pg.evaluate("() => (document.getElementById('files-page-sentinel') || document.getElementById('files-more-sentinel'))?.scrollIntoView({block: 'center'})")
            pg.wait_for_timeout(1200)
        st = pg.evaluate(U.STATE)
        assert st['all'] == 1500 and st['paged']['offset'] == 1500 and pg.evaluate("() => !document.getElementById('files-page-sentinel')")
        pg.fill('#global-search', 'Modèle 000123')                    # recherche faite par le serveur
        pg.wait_for_timeout(1800)
        st = pg.evaluate(U.STATE)
        assert st['paged']['q'] == 'Modèle 000123' and st['paged']['total'] == st['all'] == 1 and st['footer'].startswith('1 ')
        pg.fill('#global-search', '')
        pg.wait_for_timeout(1800)
        assert pg.evaluate(U.STATE)['paged']['total'] == 1500
        pg.evaluate("() => { const s = document.getElementById('sort-select'); s.value = 'size-desc'; s.dispatchEvent(new Event('change', {bubbles: true})); }")
        pg.wait_for_timeout(1800)
        sizes = pg.evaluate('() => filteredFiles.slice(0, 20).map(f => f.size)')
        assert sizes == sorted(sizes, reverse=True) and pg.evaluate(U.STATE)['paged']['sort'] == 'size-desc'
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_filter_or_folder_sort_switches_to_full_load_once():
    import _ui_env as U
    env = U.start(1200, threshold=500)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate("() => { activeTypeFilters = ['.stl']; applyFilters(); }")        # filtre de type : fonction qui exige la liste entière
        pg.wait_for_timeout(3000)
        st = pg.evaluate(U.STATE)
        assert st['paged']['full'] is True and st['all'] == 1200 and st['filtered'] == 300
        full_calls = [u for u in env.requests if u.rstrip('?').endswith('/api/files')]
        assert len(full_calls) == 1
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_small_library_stays_classic():
    import _ui_env as U
    env = U.start(400)                                                # seuil par défaut : 30 000
    try:
        U.open_library(env)
        st = env.page.evaluate(U.STATE)
        assert st['paged'] is None and st['all'] == 400 and st['footer'].startswith('400')
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


# ── fichiers et version ──
def test_paged_js_is_wired_and_budgeted():
    assert '<script src="paged.js"></script>' in _read('interface/index.html') and '/paged.js' in _read('interface/sw.js')
    assert "@app.route('/paged.js')" in _read('main.py') and 'ui_paged_script' in _read('main.py')
    assert os.path.getsize(os.path.join(ROOT, 'interface', 'paged.js')) < 14 * 1024
    js = _read('interface/paged.js')
    assert 'eval(' not in js and 'innerHTML' not in js.replace("el.innerHTML = ''", '')
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', l + '.json'), encoding='utf-8'))
        assert d['paged.loading'] and d['paged.loading_all']
    assert ['/api/files/summary', ['GET'], 'api_files_summary'] in json.load(open(os.path.join(ROOT, 'routes.json')))


def test_version_130():
    assert 'CURRENT_VERSION = "1.3.0"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[0]['version'] == '1.3.0' and set(d[0]['items']) == set(LANGS) and len({len(v) for v in d[0]['items'].values()}) == 1
    assert "versionName '1.3.0'" in _read('apk-src/app/build.gradle') and 'versionCode 130' in _read('apk-src/app/build.gradle')
    assert os.path.exists(os.path.join(ROOT, 'RELEASE.md'))
