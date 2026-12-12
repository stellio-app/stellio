import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def test_dashboard_grid_hidden_until_config_painted():
    css = _read('interface/style.css')
    js = _read('interface/script.js')
    assert '#dashboard-grid:not(.dashboard-ready)' in css and 'visibility: hidden' in css.split('#dashboard-grid:not(.dashboard-ready)')[1][:60]
    i = js.index('function _paintDashboardConfig')
    assert "classList.add('dashboard-ready')" in js[i:i + 400]
    assert re.search(r"setTimeout\(\(\) => document\.getElementById\('dashboard-grid'\)\?\.classList\.add\('dashboard-ready'\), \d+\)", js)


def test_osmesa_threads_limited_on_linux():
    src = _read('main.py')
    i = src.index("os.environ['PYRENDER_OFFSCREEN'] = '1'")
    assert "LP_NUM_THREADS', '1'" in src[i:i + 300]


def test_eco_mode_runs_a_single_worker_and_saturation_pauses_workers():
    src = _read('main.py')
    assert "def _thumb_floor_workers():" in src and "== 'eco' else 2" in src
    assert "worker_id >= max(_thumb_floor_workers(), _thumb_allowed_workers())" in src
    assert "_thumb_high_pending <= 0 and _machine_saturated()" in src


def test_machine_saturated_uses_load_and_cores():
    src = _read('main.py')
    i = src.index('def _machine_saturated')
    ns = {'os': os, '_effective_cpu_count': lambda: 2}
    exec(src[i:src.index('def _thumb_floor_workers')], ns)
    real = os.getloadavg
    try:
        os.getloadavg = lambda: (9.0, 1.0, 1.0)
        assert ns['_machine_saturated']() is True
        os.getloadavg = lambda: (1.0, 1.0, 1.0)
        assert ns['_machine_saturated']() is False
    finally:
        os.getloadavg = real


def test_resources_line_and_compact_reconcile_json():
    src = _read('main.py')
    assert '[THUMBS] Ressources' in src and 'app_logger.info(_thumb_resources_line())' in src
    i = src.index('def reconcile_thumbnails_with_disk')
    assert 'indent=2' not in src[i:i + 6000]


def test_extension_store_links_work_without_source_folder(tmp_path, monkeypatch):
    from modules import extras131 as m
    monkeypatch.setattr(m, '_ext_source_dir', lambda: str(tmp_path / 'absent'))
    links = m._ext_store_links()
    assert set(links) == {'chrome', 'edge', 'firefox'}
    assert links['firefox'].startswith('https://addons.mozilla.org/')
    src = open(os.path.join(ROOT, 'modules', 'extras131.py'), encoding='utf-8').read()
    i = src.index('def api_extension_setup')
    assert 'has_source' in src[i:i + 2500] and 'not (store_url and not data.get' in src[i:i + 2500]


def test_likes_reveal_button_blink_halo_and_layout():
    import json
    js = _read('interface/script.js')
    css = _read('interface/style.css')
    assert 'data-acct-reveal=' in js and "{ blink: true }" in js
    i = js.index('function _acctCard')
    card = js[i:i + 3500]
    assert card.index('data-acct-open') < card.index('data-acct-reveal') < card.index('acct-break') < card.index('acct.model_page')
    j = js.index('function _blinkFileCard')
    blk = js[j:j + 900]
    assert "addEventListener('mousemove', onMove)" in blk and "'page-library'" in blk and '.nav-btn' in blk
    assert '.file-card--blink' in css and 'infinite' in css.split('.file-card--blink')[1][:200]
    assert '.acct-break' in css
    for c in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.loads(_read(f'languages/{c}.json'))
        assert d['acct.show'] and d['acct.show_in_library']


def test_go_to_file_resolves_windows_and_case_variants():
    import shutil
    import subprocess
    if not shutil.which('node'):
        return
    js = _read('interface/script.js')
    i = js.index('function _resolveLibraryPath')
    fn = js[i:js.index('window.goToFileInLibrary = async function', i)]
    script = fn + """
var allFiles = [{path: 'D:/Biblio/Fantome/Busty Ghost.3mf'}, {path: 'D:/Biblio/Autre/b.stl'}];
var r1 = _resolveLibraryPath('D:\\\\Biblio\\\\Fantome\\\\Busty Ghost.3mf', 'Busty Ghost.3mf');
var r2 = _resolveLibraryPath('d:/biblio/fantome/busty ghost.3mf', '');
var r3 = _resolveLibraryPath('E:\\\\ailleurs\\\\Busty Ghost.3mf', 'Busty Ghost.3mf');
var r4 = _resolveLibraryPath('E:/x/inconnu.stl', 'inconnu.stl');
console.log(JSON.stringify([r1, r2, r3, r4]));
"""
    out = subprocess.run(['node', '-e', script], capture_output=True, text=True, timeout=30).stdout.strip()
    assert out == '["D:/Biblio/Fantome/Busty Ghost.3mf","D:/Biblio/Fantome/Busty Ghost.3mf","D:/Biblio/Fantome/Busty Ghost.3mf",""]'
    assert 'window.goToFileInLibrary = async function' in js


def test_spool_group_badge_and_popup_for_manual_and_tigertag():
    import json
    import shutil
    import subprocess
    js = _read('interface/script.js')
    assert 'function _openSpoolGroupPopup' in js and "data-spool-group" in js
    i = js.index('function _renderManualSpoolCards')
    seg = js[i:i + 4200]
    assert '_spoolGroupKey(sp)' in seg and '${badge}' in seg
    j = js.index('function renderTigerTagGrid')
    assert '${badgeHtml}' in js[j:j + 4500] and 'spool-dup-badge" title' not in js[j:j + 4500]
    for c in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        assert json.loads(_read(f'languages/{c}.json'))['spoolman.group_click']
    if shutil.which('node'):
        k = js.index('const _spoolGroupRegistry')
        fn = js[k:js.index('function _openSpoolGroupPopup')]
        script = "const _t2=(k,f)=>f;const escapeHtml=(x)=>String(x);" + fn + """
const a={name:'PLA',vendor:'eSun',material:'PLA',color_hex:'#FF0000'},b={name:'pla ',vendor:'ESUN',material:'PLA',color_hex:'#ff0000'},c={name:'PLA',vendor:'eSun',material:'PLA',color_hex:'#00ff00'};
const out=[_spoolGroupKey(a)===_spoolGroupKey(b),_spoolGroupKey(a)===_spoolGroupKey(c),_spoolGroupBadge('k',[a],[{weight:'1 g'}]),_spoolGroupBadge('k',[a,b],[{weight:'100 g'},{weight:'900 g'}]).includes('+1')];
console.log(JSON.stringify(out));"""
        r = subprocess.run(['node', '-e', script], capture_output=True, text=True, timeout=30)
        assert r.stdout.strip() == '[true,false,"",true]', r.stderr


def test_material_sections_group_sort_and_hide_empty():
    import json
    import shutil
    import subprocess
    js = _read('interface/script.js')
    assert '_materialSections(reps.map' in js and '_materialSections(Array.from(groups' in js and '_fitMaterialBodies(grid)' in js
    for c in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        assert json.loads(_read(f'languages/{c}.json'))['spoolman.material_other']
    assert '.spool-material-sep' in _read('interface/style.css')
    if not shutil.which('node'):
        return
    k = js.index('const _MATERIAL_ORDER')
    fn = js[k:js.index('document.addEventListener(\'click\', (ev) => {\n    const head')]
    script = "const escapeHtml=(x)=>String(x);const _t2=(k,f)=>f;const document={addEventListener(){}};" + fn + """
const html=_materialSections([{material:'ABS',html:'<a1>'},{material:'pla',html:'<p1>'},{material:'PLA',html:'<p2>'},{material:'',html:'<x>'},{material:'Zeta',html:'<z>'},{material:'PETG',html:'<g>'}]);
const names=[...html.matchAll(/spool-material-sep-name">([^<]*)</g)].map(m=>m[1]);
console.log(JSON.stringify([names, html.indexOf('<p1>')<html.indexOf('<p2>'), html.includes('NYLON')]));"""
    r = subprocess.run(['node', '-e', script], capture_output=True, text=True, timeout=30)
    assert r.stdout.strip() == '[["PLA","PETG","ABS","Zeta","Autre"],true,false]', r.stdout + r.stderr


def test_material_sections_collapsible_and_limited_to_three_rows():
    js = _read('interface/script.js')
    css = _read('interface/style.css')
    assert "stellio-material-collapsed" not in js and "_materialExpanded.clear()" in js and "section.classList.toggle('collapsed')" in js
    assert 'tops.length <= 3' in js and 'tops[3]' in js
    assert '.spool-material-section.collapsed .spool-material-body' in css and 'overflow-y: auto' in css.split('.spool-material-body.limited')[1][:80]


def test_dashboard_rows_use_blinking_halo():
    import pathlib
    js = (pathlib.Path(__file__).resolve().parent.parent / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert "goToFileInLibrary('${escapeJs(f.name)}')" not in js
    assert js.count("{blink:true})") >= 3
    assert "goToFileInLibrary(f.path, f.name, { blink: true })" in js
