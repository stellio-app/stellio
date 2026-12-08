"""Page site/download.html : redirige vers le bon fichier de la dernière version (lue via l'API GitHub, ici simulée)."""
import json
import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, '..', 'site', 'download.html')
B = 'https://github.com/stellio-app/stellio/releases/download/v1.3.1/'
ASSETS = [{'name': n, 'size': 5 * 1048576, 'browser_download_url': B + n} for n in [
    'SHA256SUMS.txt', 'Stellio-Setup-1.3.1.exe', 'Stellio-Setup-1.3.1.exe.sha256', 'Stellio-v1.3.1-macOS-arm64.dmg', 'Stellio-v1.3.1-macOS-arm64.dmg.sha256',
    'Stellio-v1.3.1-macOS-x86_64.dmg', 'Stellio-v1.3.1-portable-win64.zip', 'Stellio-v1.3.1-x86_64.AppImage', 'Stellio-v1.3.1-x86_64.AppImage.sha256', 'Stellio-v1.3.1-x86_64.AppImage.zsync']]
ASSETS.append({'name': 'evil.exe', 'size': 1, 'browser_download_url': 'https://evil.example/evil.exe'})


@pytest.fixture(scope='module')
def browser():
    pw = pytest.importorskip('playwright.sync_api')
    p = pw.sync_playwright().start()
    b = p.chromium.launch()
    yield b
    b.close()
    p.stop()


def _open(browser, query, api='ok', ua=None, locale='en-US'):
    ctx = browser.new_context(locale=locale, user_agent=ua, accept_downloads=True) if ua else browser.new_context(locale=locale, accept_downloads=True)
    pg = ctx.new_page()
    asked = []
    if api == 'ok':
        pg.route('https://api.github.com/**', lambda r: r.fulfill(json={'name': 'Stellio v1.3.1', 'tag_name': 'v1.3.1', 'assets': ASSETS}, headers={'access-control-allow-origin': '*'}))
    else:
        pg.route('https://api.github.com/**', lambda r: r.fulfill(status=403, json={'message': 'rate limit'}, headers={'access-control-allow-origin': '*'}))
    pg.route('https://github.com/**', lambda r: (asked.append(r.request.url), r.fulfill(status=200, body=b'x', headers={'content-disposition': 'attachment; filename=f.bin', 'content-type': 'application/octet-stream'}))[1])
    pg.goto('file://' + os.path.abspath(PAGE) + query)
    return ctx, pg, asked


@pytest.mark.skipif(not os.path.exists(PAGE), reason='dossier site absent')
@pytest.mark.parametrize('query,expected', [('?os=windows', 'Stellio-Setup-1.3.1.exe'), ('?os=linux', 'Stellio-v1.3.1-x86_64.AppImage'),
                                            ('?os=mac&arch=arm64', 'Stellio-v1.3.1-macOS-arm64.dmg'), ('?os=mac&arch=x86_64', 'Stellio-v1.3.1-macOS-x86_64.dmg')])
def test_download_page_starts_the_right_file(browser, query, expected):
    ctx, pg, asked = _open(browser, query)
    try:
        pg.wait_for_function("() => document.getElementById('msg').textContent.includes('starting')", timeout=8000)
        for _ in range(40):
            if asked:
                break
            pg.wait_for_timeout(100)
        assert asked and asked[0] == B + expected, asked
        links = pg.eval_on_selector_all('a.btn', 'els => els.map(e => e.href)')
        assert all(l.startswith(B) for l in links) and not any('evil' in l for l in links)
        assert not any(l.endswith(('.sha256', '.zsync')) for l in links)
    finally:
        ctx.close()


@pytest.mark.skipif(not os.path.exists(PAGE), reason='dossier site absent')
def test_download_page_mac_without_known_arch_lets_the_user_choose_and_unknown_os_lists_all(browser):
    ctx, pg, asked = _open(browser, '?os=mac')
    try:
        pg.wait_for_selector('a.btn', timeout=8000)
        pg.wait_for_timeout(1500)
        txt = pg.inner_text('main')
        if not asked:                                                        # architecture non détectée (cas du navigateur de test) : choix proposé
            assert 'Which Mac' in txt and 'Apple Silicon' in txt and 'Intel' in txt
    finally:
        ctx.close()
    ctx, pg, asked = _open(browser, '', ua='Mozilla/5.0 (Android 14; Mobile) AppleWebKit/537.36 Chrome/124 Mobile Safari/537.36')
    try:
        pg.wait_for_selector('a.btn', timeout=8000)
        pg.wait_for_timeout(1200)
        assert asked == [] and pg.locator('a.btn').count() == 5 and 'Choose your system' in pg.inner_text('main')
    finally:
        ctx.close()


@pytest.mark.skipif(not os.path.exists(PAGE), reason='dossier site absent')
def test_download_page_falls_back_to_releases_page_when_api_fails_and_is_translated(browser):
    ctx, pg, asked = _open(browser, '?os=windows', api='ko', locale='fr-FR')
    try:
        pg.wait_for_function("() => document.getElementById('msg').textContent.includes('Impossible')", timeout=8000)
        assert pg.get_attribute('#msg a', 'href') == 'https://github.com/stellio-app/stellio/releases/latest' and asked == []
        assert pg.title() == 'Télécharger Stellio'
    finally:
        ctx.close()
