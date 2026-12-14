import os

import pytest

sync_api = pytest.importorskip('playwright.sync_api')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = open(os.path.join(ROOT, 'interface', 'suite.js'), encoding='utf-8').read()
CSS = open(os.path.join(ROOT, 'interface', 'style.css'), encoding='utf-8').read()

STUBS = """
window.API = ''; window.IS_VIEWER = false; window.__calls = []; window.__routes = {};
window.fetch = async (url, opt) => {
  const body = opt && opt.body ? JSON.parse(opt.body) : null;
  const method = (opt && opt.method) || 'GET';
  window.__calls.push({ url, method, body });
  const key = method + ' ' + url.split('?')[0];
  const h = window.__routes[key];
  const res = typeof h === 'function' ? h(body, url) : (h === undefined ? {} : h);
  return { ok: !(res && res.__status >= 400), status: (res && res.__status) || 200, json: async () => res, text: async () => JSON.stringify(res) };
};
"""

FILES = [
    {'path': '/lib/logos/a.svg', 'name': 'a.svg', 'source': 'Biblio', 'folder': 'logos', 'size': 10, 'mtime': 1, 'favorite': False, 'tags': []},
    {'path': '/lib/logos/b (1).svg', 'name': 'b (1).svg', 'source': 'Biblio', 'folder': 'logos', 'size': 10, 'mtime': 2, 'favorite': True, 'tags': [{'name': 'logo', 'color': '#ff0000'}]},
    {'path': '/lib/c.svg', 'name': 'c.svg', 'source': 'Biblio', 'folder': '', 'size': 10, 'mtime': 3, 'favorite': False, 'tags': []},
]


@pytest.fixture(scope='module')
def page():
    try:
        pw = sync_api.sync_playwright().start()
        br = pw.chromium.launch()
    except Exception as e:
        pytest.skip(f'Chromium indisponible : {e}')
    pg = br.new_page(viewport={'width': 1100, 'height': 900})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: d.accept())
    pg.set_content(f'<html><head><style>{CSS}</style></head><body><button id="nav-svglib-btn" style="display:none"></button><button data-plugin-ui="svg-print" id="plug"></button><div id="suite-page-title"></div><div id="su-body"></div></body></html>')
    pg.add_script_tag(content=STUBS)
    pg.evaluate("""() => { window.__plugClicks = 0; document.getElementById('plug').addEventListener('click', () => { window.__plugClicks++; }); }""")
    pg.add_script_tag(content=JS)
    pg.errs = errs
    yield pg
    br.close()
    pw.stop()


def _routes(pg, files, available=True):
    pg.evaluate("""([files, available]) => {
      window.__calls = [];
      window.__routes = {
        'GET /api/svg-library/status': { available, plugin: true, count: files.length, scanning: false },
        'GET /api/svg-library': { files: JSON.parse(JSON.stringify(files)), count: files.length, scanning: false },
        'GET /api/tags': [{ id: 1, name: 'logo', color: '#ff0000', count: 1 }],
        'POST /api/favorites': (b) => ({ favorited: true }),
        'POST /api/files/tags': { message: 'ok' },
        'POST /api/files/rename': (b) => ({ success: true, new_path: b.file_path.replace(/[^/]+$/, b.new_name) }),
        'POST /api/files/delete': { success: true },
        'POST /api/svg-library/refresh': { scanning: true },
      };
    }""", [files, available])


def _render(pg):
    pg.evaluate("""async () => { const b = document.getElementById('su-body'); b.innerHTML = ''; const box = document.createElement('div'); b.appendChild(box); await window.StellioSuite._tabs.svglib.render(box); }""")


def test_nav_button_follows_availability(page):
    _routes(page, FILES, available=False)
    page.evaluate("() => window.StellioSuite.refreshSvgLibNav()")
    assert page.evaluate("() => document.getElementById('nav-svglib-btn').style.display") == 'none'
    _routes(page, FILES, available=True)
    page.evaluate("() => window.StellioSuite.refreshSvgLibNav()")
    assert page.evaluate("() => document.getElementById('nav-svglib-btn').style.display") == ''


def test_grid_search_filters_and_favorites(page):
    _routes(page, FILES)
    _render(page)
    assert page.locator('.svgl-card').count() == 3
    src = page.locator('.svgl-card img').nth(1).get_attribute('src')
    assert 'path=%2Flib%2Flogos%2Fb%20(1).svg&v=2' in src
    page.fill('#svgl-q', 'logos')
    assert page.locator('.svgl-card').count() == 2
    page.fill('#svgl-q', '')
    page.select_option('#svgl-tag', 'logo')
    assert page.locator('.svgl-card').count() == 1
    page.select_option('#svgl-tag', '')
    page.click('#svgl-fav')
    assert page.locator('.svgl-card').count() == 1
    page.click('#svgl-fav')
    page.locator('.svgl-card').nth(0).locator('[data-a=fav]').click()
    page.wait_for_timeout(100)
    calls = page.evaluate("() => window.__calls.filter(c => c.url === '/api/favorites')")
    assert calls and calls[0]['body'] == {'path': '/lib/logos/a.svg'}
    assert page.locator('.svgl-card').nth(0).locator('.svgl-on').count() == 1


def test_tags_rename_delete_and_open(page):
    _routes(page, FILES)
    _render(page)
    card = page.locator('.svgl-card').nth(2)
    card.locator('[data-a=tag]').click()
    page.locator('.svgl-tags input').fill('logo, neuf')
    page.keyboard.press('Enter')
    page.wait_for_timeout(100)
    c = page.evaluate("() => window.__calls.find(c => c.url === '/api/files/tags')")
    assert c['body'] == {'path': '/lib/c.svg', 'tags': ['logo', 'neuf']}
    assert page.locator('.svgl-card').nth(2).locator('.svgl-chip').count() == 2
    page.locator('.svgl-card').nth(2).locator('[data-a=rename]').click()
    page.locator('.svgl-name input').fill('nouveau')
    page.keyboard.press('Enter')
    page.wait_for_timeout(100)
    c = page.evaluate("() => window.__calls.find(c => c.url === '/api/files/rename')")
    assert c['body'] == {'file_path': '/lib/c.svg', 'new_name': 'nouveau.svg'}
    assert page.locator('.svgl-name').nth(2).inner_text() == 'nouveau.svg'
    page.locator('.svgl-card').nth(0).locator('[data-a=del]').click()
    page.wait_for_timeout(200)
    c = page.evaluate("() => window.__calls.find(c => c.url === '/api/files/delete')")
    assert c['body'] == {'file_path': '/lib/logos/a.svg'}
    assert page.locator('.svgl-card').count() == 2
    page.locator('.svgl-card').nth(0).locator('[data-a=open]').click()
    page.wait_for_timeout(100)
    assert page.evaluate("() => window.__plugClicks") == 1
    assert not page.errs


def test_empty_message_when_no_match(page):
    _routes(page, FILES)
    _render(page)
    page.fill('#svgl-q', 'zzzz')
    assert page.locator('.svgl-card').count() == 0
    assert page.locator('#svgl-empty').inner_text() != ''
