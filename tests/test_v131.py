"""1.3.1 : retouches d'interface (bouton « Tout », étoile seule, Filtres dans l'en-tête, pages déplacées dans Suivi, stock de pièces par liste)."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def _nav(html, marker):
    i = html.index(marker)
    return html[i:html.index('>', i)]


def test_pages_moved_into_tracking_rail():
    h = _read('interface/index.html')
    for m in ('data-nav-id="trace"', '<button class="nav-btn" data-page="history"', '<button class="nav-btn" data-page="printed"', 'data-suite-tab="gcode"'):
        assert 'data-cat="track"' in _nav(h, m), m
    assert 'data-cat="print"' in _nav(h, 'data-page="print-queue"')          # « À imprimer bientôt » reste dans Impression


def test_filters_button_in_header_not_sidebar():
    h = _read('interface/index.html')
    assert 'id="header-filters-btn"' in h and 'openFiltersModal()' in _nav(h, 'id="header-filters-btn"')
    side = h[h.index('<div class="sidebar-nav-scroll">'):h.index('id="plugins-btn"')]
    assert 'openFiltersModal' not in side
    assert re.search(r'document\.getElementById\(\'header-filters-btn\'\)', _read('interface/script.js'))


def test_all_profile_button_not_ghost_and_star_without_frame():
    js = _read('interface/script.js')
    assert 'class="btn btn-sm" data-usage-profile="all"' in js and 'btn-ghost btn-sm" data-usage-profile="all"' not in js
    css = _read('interface/style.css')
    tail = css[css.index('/* 1.3.1'):]
    assert 'background: transparent' in tail and '.file-favorite-btn' in tail


def test_parts_stock_types_and_translations():
    js = _read('interface/management.js')
    d = json.loads(re.search(r'const TXT = (\{.*?\});\n', js, re.S).group(1))
    keys = ['s_type', 's_pick', 's_t_nozzle', 's_t_hotend', 's_t_bed', 's_t_belt', 's_t_fan', 's_t_bearing', 's_t_other', 's_f_size', 's_f_model',
            's_f_printer', 's_f_len', 's_f_dim', 's_f_name', 's_m_brass', 's_m_steel', 's_m_copper', 's_m_ruby']
    for l in LANGS:
        assert all(d[l].get(k) for k in keys), l
    assert 'id="sp-type"' in js and 'id="sp-rest" hidden' in js


def test_version_131():
    assert 'CURRENT_VERSION = "1.3.1"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[0]['version'] == '1.3.1' and set(d[0]['items']) == set(LANGS) and {len(v) for v in d[0]['items'].values()} == {27}
    assert "versionName '1.3.1'" in _read('apk-src/app/build.gradle') and 'versionCode 131' in _read('apk-src/app/build.gradle')
    assert os.path.exists(os.path.join(ROOT, 'RELEASE.md'))
    for l in ['README.md'] + [f'docs/readme/README_{x}.md' for x in LANGS if x != 'en'] + [f'docs/wiki/src/{x}.md' for x in LANGS]:
        assert '1.3.1' in _read(l), l


# ── interface (Chromium réel ; ignoré s'il est absent) ──
def test_ui_header_filters_star_and_parts_stock_in_browser():
    import _ui_env as U
    env = U.start(60)
    try:
        U.open_library(env)
        pg = env.page
        assert pg.is_visible('#header-filters-btn')                                    # bouton visible dans la Bibliothèque
        assert pg.evaluate("() => !document.querySelector('.sidebar-nav-scroll [onclick*=\"openFiltersModal\"]')")
        bg = pg.evaluate("() => getComputedStyle(document.querySelector('.file-favorite-btn')).backgroundColor")
        assert bg in ('rgba(0, 0, 0, 0)', 'transparent'), bg                           # étoile seule, sans cadre
        pg.evaluate("() => { document.getElementById('modal-whats-new')?.remove(); }")
        pg.click('#header-filters-btn')
        pg.wait_for_function("() => !document.getElementById('modal-filters').classList.contains('hidden')", timeout=5000)
        # pages déplacées : le rail « Suivi » les contient
        cats = pg.evaluate("() => ['trace','history','printed'].map(p => document.querySelector('.nav-btn[data-page=\"'+p+'\"]').dataset.cat)")
        assert cats == ['track', 'track', 'track']
        # Stock de pièces : liste d'abord, champs ensuite
        posted = []

        def fake(route):
            req = route.request
            if req.method == 'POST' and req.url.endswith('/api/parts-stock'):
                posted.append(json.loads(req.post_data or '{}'))
                return route.fulfill(json={'success': True, 'id': 7})
            return route.fulfill(json={'success': True, 'parts': []})
        pg.route('**/api/parts-stock*', fake)
        pg.evaluate("""() => { document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
            document.getElementById('page-management').classList.add('active'); StellioManagement.load(); }""")
        pg.wait_for_timeout(2500)                                  # laisse finir l'onglet de départ avant de changer d'onglet
        pg.evaluate("() => document.querySelector('#page-management [data-tab=\"stock\"]').click()")
        pg.wait_for_selector('#sp-type', state='attached', timeout=8000)
        assert not pg.is_visible('#sp-rest') and not pg.is_visible('#sp-name')          # rien avant le choix
        pg.select_option('#sp-type', 'nozzle')
        assert pg.is_visible('#sp-rest')
        labels = pg.evaluate("() => [...document.querySelectorAll('#sp-dyn .mg-field span')].map(s => s.textContent)")
        assert labels == ['Size', 'Material', 'Compatible printer'], labels
        pg.select_option('[data-sf="size"]', '0.6 mm')
        pg.select_option('[data-sf="mat"]', index=1)
        pg.fill('[data-sf="printer"]', 'X1C')
        pg.fill('#sp-sku', 'NZ-06')
        pg.fill('#sp-min', '2')
        pg.evaluate("() => document.querySelector('#sp-rest [data-act=\"add\"]').click()")
        pg.wait_for_timeout(800)
        assert posted and posted[0]['name'] == 'Nozzle 0.6 mm (X1C)' and posted[0]['material'] == 'Hardened steel' and posted[0]['sku'] == 'NZ-06'
        pg.select_option('#sp-type', 'other')
        assert pg.evaluate("() => [...document.querySelectorAll('#sp-dyn .mg-field span')].map(s => s.textContent)") == ['Part name', 'Material']
        pg.select_option('#sp-type', '')
        assert not pg.is_visible('#sp-rest')
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()
