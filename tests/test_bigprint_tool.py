"""Page BigPrint (modules/bigprint_tool.py + moteur vendorisé `bigprint/`) : routes, validation, calcul réel d'un aperçu puis enregistrement."""
import importlib.util, os, sys, time
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
trimesh = pytest.importorskip('trimesh')
flask = pytest.importorskip('flask')
pytest.importorskip('manifold3d')
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _client(tmp_path):
    spec = importlib.util.spec_from_file_location('bigprint_tool_t', __import__('conftest').mod_path('bigprint_tool'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    app = flask.Flask('t'); app.secret_key = 'x'
    services = dict(DATA_DIR=str(tmp_path), _is_path_within_sources=lambda p, u: True, _smb_kwargs_for_path=lambda u, p: None, app=app,
                    app_logger=__import__('logging').getLogger('t'), get_db=lambda: None, invalidate_cache=lambda: None,
                    jsonify=flask.jsonify, login_required=lambda f: f, request=flask.request, session={'user_id': 1}, smbclient=None, send_file=flask.send_file)
    mod.init(services)
    return app.test_client(), mod


def _sphere(tmp_path, radius=50):
    p = tmp_path / 'boule.stl'
    trimesh.creation.icosphere(subdivisions=2, radius=radius).export(str(p))
    return p


def _wait(c, timeout=240):
    end = time.time() + timeout
    while time.time() < end:
        d = c.get('/api/bigprint/job').get_json()
        if d['job'] and d['job']['state'] != 'running':
            return d
        time.sleep(0.4)
    raise AssertionError('délai dépassé')


def _settings(model_id, **over):
    s = {"model_id": model_id, "size_mode": "height", "size_value": "0.35", "size_unit": "m", "printer": "custom", "bed": ["200", "200", "200"],
         "purpose": "display", "hollow": "auto", "wall": "4", "material": "pla", "price": "", "dowels": True, "dowel_d": "6", "dowel_depth": "15",
         "clearance": "0.4", "labels": True, "smooth": False, "smooth_angle": "60", "smooth_edge": "5", "up": "z", "margin": "5", "nozzle": "0.4",
         "merge_small": True, "even_cuts": False, "repair": True}
    s.update(over)
    return s


def test_config_expose_imprimantes_et_usages(tmp_path):
    c, _ = _client(tmp_path)
    d = c.get('/api/bigprint/config').get_json()
    assert d['available'] and 'bambu-x1' in d['printers'] and 'display' in d['purposes'] and d['license'].startswith('AGPL')


def test_chemin_invalide_et_format_refuse(tmp_path):
    c, mod = _client(tmp_path)
    assert c.post('/api/bigprint/model', json={'path': str(tmp_path / 'absent.stl')}).status_code == 400
    (tmp_path / 'x.txt').write_text('a')
    r = c.post('/api/bigprint/model', json={'path': str(tmp_path / 'x.txt')})
    assert r.status_code == 400 and 'Format' in r.get_json()['error']
    c.post('/api/bigprint/close')


def test_dossier_destination_et_nom(tmp_path):
    _, mod = _client(tmp_path)
    assert mod._clean_folder_name(' a/b:c. ') == 'a_b_c'
    f = mod._dest_dir(None, 'sous/dossier', 'boule_bigprint')
    assert f == os.path.join(str(tmp_path), 'bigprint_output', 'sous', 'dossier', 'boule_bigprint') and os.path.isdir(f)
    with pytest.raises(ValueError):
        mod._dest_dir(None, '../evasion', 'x')


def test_apercu_puis_enregistrement_reels(tmp_path):
    c, mod = _client(tmp_path)
    info = c.post('/api/bigprint/model', json={'path': str(_sphere(tmp_path))}).get_json()
    assert info['triangles'] > 0 and info['stem'] == 'boule'
    assert c.post('/api/bigprint/preview', json={'settings': _settings(info['id'], wall='abc')}).status_code == 400
    s = _settings(info['id'])
    assert c.post('/api/bigprint/preview', json={'settings': s}).status_code == 200
    d = _wait(c)
    assert d['job']['state'] == 'done', d['job'].get('error')
    assert d['summary']['pieces'] >= 2 and d['summary']['size'][2] == 350
    html = c.get('/api/bigprint/preview.html')
    assert html.status_code == 200 and b'importmap' in html.data and 'data:' in html.headers['Content-Security-Policy']
    assert c.post('/api/bigprint/save', json={'settings': _settings(info['id'], wall='5')}).status_code == 400
    r = c.post('/api/bigprint/save', json={'settings': s, 'folder_name': 'ma_boule'})
    assert r.status_code == 200
    d = _wait(c)
    assert d['job']['state'] == 'done', d['job'].get('error')
    out = os.path.join(str(tmp_path), 'BigPrint', 'ma_boule_bigprint')
    assert d['job']['out'] == out
    assert os.path.exists(os.path.join(out, 'project.3mf')) and os.path.isdir(os.path.join(out, 'pieces')) and os.path.exists(os.path.join(out, 'report.md'))
    assert os.path.basename(d['job']['out']).endswith('_bigprint')
    assert c.post('/api/bigprint/close').status_code == 200


def test_build_copie_le_moteur_bigprint_a_cote_de_main():
    """Régression 1.1.4 : sans copie du moteur dans app/, l'app installée disait « module manquant bigprint » (depuis 1.1.7 : dossier bundled_plugins/ copié en bloc)."""
    wf = open(os.path.join(ROOT, '.github', 'workflows', 'build-and-sign.yml'), encoding='utf-8').read()
    assert wf.count('Copy-Item -Recurse "bundled_plugins"') == 1 and wf.count('cp -R bundled_plugins "$APP_DIR/bundled_plugins"') == 2
    assert wf.count('--paths bundled_plugins/bigprint') == 3
    assert os.path.isfile(os.path.join(ROOT, 'bundled_plugins', 'bigprint', 'bigprint', 'gui.py'))


def test_demo_invite_apercu_seulement(tmp_path):
    """Démo / invité (rôle viewer) : calcul et aperçu autorisés par le garde-fou, mais ni enregistrement ni import de fichier."""
    main = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    wl = main[main.index('_VIEWER_WRITE_WHITELIST = {'):main.index('_VIEWER_BLOCKED_GET_PREFIXES')]
    for route in ('model', 'preview', 'cancel', 'close'):
        assert f"('POST', '/api/bigprint/{route}')" in wl
    assert '/api/bigprint/save' not in wl and '/api/bigprint/upload' not in wl
    c, mod = _client(tmp_path)
    mod.session['role'] = 'viewer'
    assert c.post('/api/bigprint/save', json={'settings': {}}).status_code == 403
    assert c.post('/api/bigprint/upload', data=b'x', headers={'X-Filename': 'a.stl'}).status_code == 403
    info = c.post('/api/bigprint/model', json={'path': str(_sphere(tmp_path))}).get_json()
    assert c.post('/api/bigprint/preview', json={'settings': _settings(info['id'])}).status_code == 200
    _wait(c)
    assert c.get('/api/bigprint/preview.html').status_code == 200
    c.post('/api/bigprint/close')
    html = open(os.path.join(ROOT, 'interface', 'index.html'), encoding='utf-8').read()
    for el in ('id="bp-save-btn"', 'id="bp-pick-upload"'):
        assert 'viewer-hide' in html[html.index(el) - 120:html.index(el)]


def test_demo_limites(tmp_path):
    """Invités / démo : modèle limité, délai entre deux aperçus, plafond horaire, calculs simultanés, sessions isolées par visiteur."""
    c, mod = _client(tmp_path)
    mod.session['role'] = 'viewer'
    mod._VIEWER_HITS.clear()
    with mod.app.test_request_context('/'):
        mod.session['bp_vid'] = 'a'
        assert mod._viewer_preview_allowed() is None
        msg, code = mod._viewer_preview_allowed()
        assert code == 429 and 'patientez' in msg
        mod._VIEWER_HITS[('v', ('viewer', 'a'))] = [mod.time.time() - mod.VIEWER_COOLDOWN_S - 1] * mod.VIEWER_PER_HOUR
        assert 'limite' in mod._viewer_preview_allowed()[0]
        mod._VIEWER_HITS.clear()
        class Busy:
            def busy(self): return True
        for i in range(mod.VIEWER_MAX_ACTIVE):
            mod._SESSIONS[('viewer', f'x{i}')] = {'session': Busy(), 'touched': 0}
        assert 'occupé' in mod._viewer_preview_allowed()[0]
        mod._SESSIONS.clear()
        mod.session['bp_vid'] = 'a'; k1 = mod._sess_key(); mod.session['bp_vid'] = 'b'; k2 = mod._sess_key()
        assert k1 != k2 and k1[0] == 'viewer'
    big = tmp_path / 'gros.stl'
    big.write_bytes(b'0' * (mod.VIEWER_MAX_MODEL_BYTES + 10))
    r = c.post('/api/bigprint/model', json={'path': str(big)})
    assert r.status_code == 400 and 'démo' in r.get_json()['error']
    mod.session['role'] = 'owner'
    mod.session.pop('bp_vid', None)


def test_selecteur_pagine_par_10():
    """Le sélecteur de la bibliothèque est paginé (10 par page), avec flèches et boutons première/dernière page."""
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    js = open(os.path.join(root, 'bundled_plugins', 'bigprint', 'bigprint.js'), encoding='utf-8').read()
    html = open(os.path.join(root, 'interface', 'index.html'), encoding='utf-8').read()
    assert 'PICK_PER_PAGE = 10' in js and 'id="bp-picker-pager"' in html
    assert ".slice(0, 200)" not in js[js.index('function renderPicker'):js.index('async function uploadFile')]
    for icon in ('fa-angles-left', 'fa-angle-left', 'fa-angle-right', 'fa-angles-right'):
        assert icon in js
    assert "addEventListener('input', () => renderPicker())" in js



def test_destination_a_cote_du_fichier_source(tmp_path):
    _, mod = _client(tmp_path)
    import flask
    with flask.Flask('t2').test_request_context():
        mod.session = {'user_id': 1}
        f = mod._beside_dir(str(tmp_path / 'modeles'), 'boule_bigprint')
        assert f == os.path.join(str(tmp_path / 'modeles'), 'BigPrint', 'boule_bigprint') and os.path.isdir(f)
        g = mod._beside_dir(os.path.join(f, 'pieces'), 'autre_bigprint')
        assert g == os.path.join(str(tmp_path / 'modeles'), 'BigPrint', 'autre_bigprint')


def test_coupes_manuelles_au_milieu_et_positions_en_pourcent(tmp_path):
    bp_dir = os.path.join(ROOT, 'bundled_plugins', 'bigprint')
    if bp_dir not in sys.path:
        sys.path.insert(0, bp_dir)
    from bigprint import gui, pipeline
    base = _settings('m', hollow='off')
    opt, _ = gui.options_from_settings(dict(base, cut_x='middle'))
    assert opt.cut_fractions == {0: [0.5]}
    opt, _ = gui.options_from_settings(dict(base, cut_z='custom', cut_z_pos='75, 25 ; 25'))
    assert opt.cut_fractions == {2: [0.25, 0.75]}
    assert gui.options_from_settings(base)[0].cut_fractions is None
    for bad in ('', 'abc', '0', '100', '120'):
        with pytest.raises(gui.SettingsError):
            gui.options_from_settings(dict(base, cut_y='custom', cut_y_pos=bad))
    with pytest.raises(gui.SettingsError):
        gui.options_from_settings(dict(base, cut_y='nimporte'))
    mesh = tmp_path / 'ovoide.stl'
    m = trimesh.creation.icosphere(subdivisions=2, radius=50)
    m.apply_scale([1.0, 1.0, 1.4])
    m.export(str(mesh))
    opt, _ = gui.options_from_settings(dict(base, size_value='0.2', bed=['400', '400', '400'], cut_x='middle', dowels=False, labels=False))
    res = pipeline.run(str(mesh), opt, log=lambda *_: None)
    assert list(res.plan.cuts[0]) and abs(res.plan.cuts[0][0]) < 0.5 and len(res.pieces) == 2


def test_coupes_symetriques_autour_de_l_axe_central(tmp_path):
    bp_dir = os.path.join(ROOT, 'bundled_plugins', 'bigprint')
    if bp_dir not in sys.path:
        sys.path.insert(0, bp_dir)
    from bigprint.split import _optimise_axis
    from manifold3d import Manifold
    box = Manifold.cube([100.0, 100.0, 1000.0], True)
    for max_cell in (700.0, 400.0, 300.0, 245.0, 190.0, 160.0):
        cuts = _optimise_axis(box, 2, -500.0, 500.0, max_cell, True)
        assert all(abs(a + b) < 1e-6 for a, b in zip(cuts, reversed(cuts)))
        if len(cuts) % 2 == 1:
            assert abs(cuts[len(cuts) // 2]) < 1e-6
        else:
            assert all(abs(c) > 1e-6 for c in cuts)
        widths = [b - a for a, b in zip([-500.0] + cuts, cuts + [500.0])]
        assert max(widths) <= max_cell + 1e-6
