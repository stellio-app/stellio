import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NODE = shutil.which('node')


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return f.read()


def _node(code):
    if not NODE:
        pytest.skip('node absent')
    r = subprocess.run([NODE, '-e', code], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def _helper_source():
    s = _read('interface/suite.js')
    a = s.index('const StellioWork = (function () {')
    b = s.index('window.StellioWork = StellioWork;')
    return s[a:b]


def test_history_undo_redo_semantics():
    out = _node(
        "const calls=[];async function api(u,b,m){calls.push([u,m||'GET']);return {draft:null};}\n"
        + _helper_source()
        + "\nconst h=StellioWork.history(3);\n"
        "h.push('a');h.push('b');\n"
        "const r=[h.canUndo(),h.undo('c'),h.undo('b'),h.undo('a'),h.canRedo(),h.redo('a'),h.redo('b')];\n"
        "h.push('x');r.push(h.canRedo());\n"
        "const g=StellioWork.history(2);g.push('1');g.push('2');g.push('3');r.push(g.undo('4'),g.undo('3'),g.undo('2'));\n"
        "console.log(JSON.stringify(r));"
    )
    assert json.loads(out) == [True, 'b', 'a', None, True, 'b', 'c', False, '3', '2', None]


def test_draft_debounces_and_sends_last_value():
    out = _node(
        "const calls=[];async function api(u,b,m){calls.push([u,m||'GET',b]);return {draft:b||null,saved:1};}\n"
        + _helper_source()
        + "\nconst d=StellioWork.draft('plate',20);d.save({n:1});d.save({n:2});\n"
        "setTimeout(async()=>{const l=await d.load();await d.clear();console.log(JSON.stringify([calls.filter(c=>c[1]==='PUT').length,calls.find(c=>c[1]==='PUT')[2],l,calls[calls.length-1][1]]));},120);"
    )
    n, sent, loaded, last = json.loads(out)
    assert n == 1 and sent == {'n': 2} and last == 'DELETE'


def test_draft_route_roundtrip_and_rules():
    from conftest import boot_main
    ns = boot_main(data_dir=tempfile.mkdtemp())
    app = ns['app']
    c = app.test_client()
    assert c.get('/api/work/draft/plate').status_code in (401, 302, 403)
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = 1, 'admin', 'admin'
    assert c.get('/api/work/draft/plate').get_json()['draft'] is None
    assert c.get('/api/work/draft/evil').status_code == 404
    tok = c.get_cookie('stellio_csrf')
    H = {'X-CSRF-Token': tok.value if tok else ''}
    r = c.put('/api/work/draft/plate', data=json.dumps({'plates': [1], 'x': 'é'}), content_type='application/json', headers=H)
    assert r.status_code == 200
    got = c.get('/api/work/draft/plate').get_json()
    assert got['draft'] == {'plates': [1], 'x': 'é'} and got['saved']
    assert c.put('/api/work/draft/plate', data='[1,2]', content_type='application/json', headers=H).status_code == 400
    assert c.put('/api/work/draft/plate', data='x' * 1600000, content_type='application/json', headers=H).status_code == 413
    assert c.get('/api/work/draft/bigprint').get_json()['draft'] is None
    assert c.delete('/api/work/draft/plate', headers=H).status_code == 200
    assert c.get('/api/work/draft/plate').get_json()['draft'] is None


def test_precheck_levels():
    from bigprint import resources as R
    assert R.precheck(100000, False, 1.5, 8000)['level'] == 'ok'
    r = R.precheck(2000000, False, 1.5, 64000)
    assert r['level'] == 'danger' and 'triangles_limit' in r['reasons']
    r = R.precheck(500000, False, 1.5, 1000)
    assert r['level'] == 'danger' and 'memory_short' in r['reasons']
    r = R.precheck(300000, False, 1.5, 1500)
    assert r['level'] == 'warn'
    assert R.precheck(300000, True, 1.5, 100000)['need_mb'] > R.precheck(300000, False, 1.5, 100000)['need_mb']
    assert R.precheck(10, False, 99999, 8000)['limit_mtri'] == 50.0
    assert R.precheck(10, False, None, None)['level'] in ('ok', 'warn', 'danger')
    assert R.available_mb() is None or R.available_mb() > 0


def test_tolerance_suggestions():
    s = _read('bundled_plugins/bigprint/bigprint.js')
    a = s.index('const FIT_CLEARANCE')
    b = s.index('function wireTolerances')
    out = _node(s[a:b] + "\nconsole.log(JSON.stringify([suggestTolerances(0.4,'snug',6),suggestTolerances(0.6,'press',6),suggestTolerances(0.4,'loose',2),suggestTolerances(undefined,'x')]));")
    a1, a2, a3, a4 = json.loads(out)
    assert a1 == {'clearance': 0.25, 'wall': 0.8, 'minPin': 3, 'pinOk': True}
    assert a2['clearance'] == 0.25 and a2['wall'] == 1.2 and a2['minPin'] == 5
    assert a3['clearance'] == 0.5 and a3['pinOk'] is False
    assert a4['clearance'] == 0.25


def test_quality_report_on_real_cut():
    pytest.importorskip('trimesh')
    pytest.importorskip('manifold3d')
    from bigprint import gui, pipeline
    import trimesh
    d = tempfile.mkdtemp()
    try:
        p = os.path.join(d, 'cube.stl')
        trimesh.creation.box(extents=(100, 80, 60)).export(p)
        opt, price = gui.options_from_settings({
            'size_mode': 'scale', 'size_value': '2', 'size_unit': 'mm', 'printer': 'custom', 'bed': ['150', '150', '150'],
            'dowels': True, 'material': 'pla', 'purpose': 'display', 'nozzle': '0.4', 'wall': '1.2', 'hollow': 'auto', 'margin': '5',
            'up': 'z', 'smooth': False, 'smooth_angle': '40', 'smooth_edge': '1', 'dowel_d': '6', 'dowel_depth': '12', 'clearance': '0.2',
            'labels': False, 'repair': True, 'merge_small': True, 'even_cuts': True, 'price': ''})
        res = pipeline.run(p, opt, log=lambda *a: None)
        q = gui.summarize(res, price)['quality']
    finally:
        shutil.rmtree(d, ignore_errors=True)
    assert q['pieces'] == q['pieces_valid'] == q['pieces_fit_bed'] >= 2
    assert q['volume_cm3'] > 0
    assert q['interfaces'] >= 1 and q['interfaces_pinned'] + q['interfaces_unpinned'] == q['interfaces']
    assert q['dowels'] >= q['interfaces_pinned']


def test_translations_cover_new_keys():
    sys.path.insert(0, ROOT)
    keys = ['bigprint.undo', 'bigprint.redo', 'bigprint.max_tri', 'bigprint.quality', 'bigprint.q_honest', 'bigprint.heavy_risk', 'bigprint.fit', 'bigprint.tol_calc', 'bigprint.tol_honest',
            'suite.undo_step', 'suite.redo_step', 'suite.draft_plate', 'suite.draft_restore']
    for lg in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.loads(_read(f'languages/{lg}.json'))
        for k in keys:
            assert d.get(k), (lg, k)
        for k in ('bigprint.q_unpinned', 'bigprint.heavy_tri', 'bigprint.tol_result'):
            assert re.search(r'\{[a-z]+\}', d[k]), (lg, k)


def test_ui_hooks_present():
    html = _read('interface/index.html')
    for i in ('bp-undo-btn', 'bp-redo-btn', 'bp-draft-bar', 'bp-max_tri', 'bp-fit', 'bp-tol-btn', 'bp-tol-apply', 'bp-tol-out'):
        assert f'id="{i}"' in html, i
    js = _read('interface/suite.js')
    for i in ('su-pundo', 'su-predo', '_plateDraft', 'draft_plate'):
        assert i in js, i
    tool = _read('bundled_plugins/bigprint/bigprint_tool.py')
    assert "'/api/bigprint/precheck'" in tool
