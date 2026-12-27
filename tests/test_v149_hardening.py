import glob
import io
import os
import re
import sqlite3
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FSTRING_SQL_BASELINE = {
    'bundled_plugins/stellio-pro/parts_stock.py': 1,
    'bundled_plugins/stellio-pro/pro_orders.py': 1,
    'bundled_plugins/stellio-pro/pro_quotes.py': 3,
    'bundled_plugins/stellio-pro/production_planning.py': 1,
    'bundled_plugins/stellio-pro/quote_portal.py': 1,
    'main.py': 9,
    'modules/_smb_paths.py': 1,
    'modules/access_control.py': 1,
    'modules/auto_organize.py': 1,
    'modules/backup_restore.py': 5,
    'modules/filament_spools.py': 1,
    'modules/migrations.py': 4,
    'modules/openprinttag.py': 1,
    'modules/plugin_host.py': 2,
    'modules/print_enrich.py': 2,
    'modules/svg_library.py': 1,
    'modules/trash_core.py': 4,
}


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as fh:
        return fh.read()


def test_no_eval_in_route_registration():
    files = ['main.py'] + sorted(glob.glob(os.path.join(ROOT, 'modules', '*.py'))) + sorted(glob.glob(os.path.join(ROOT, 'bundled_plugins', '*', '*.py')))
    for f in files:
        rel = os.path.relpath(f, ROOT) if os.path.isabs(f) else f
        assert 'eval(d, g)' not in _read(rel), rel


def test_fstring_sql_sites_do_not_grow():
    found = {}
    files = ['main.py'] + sorted(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, 'modules', '*.py'))) + sorted(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, 'bundled_plugins', '*', '*.py')))
    for rel in files:
        n = len(re.findall(r'execute\(f["\']', _read(rel)))
        if n:
            found[rel.replace(os.sep, '/')] = n
    assert found == FSTRING_SQL_BASELINE


def test_update_helpers_use_literal_column_names():
    for rel in ('modules/filament_spools.py', 'modules/print_enrich.py'):
        src = _read(rel)
        assert 'request.get_json' in src
        assert not re.search(r'fields\.append\(f?["\']?\{?\s*k\b', src)


def _trash():
    import importlib.util
    spec = importlib.util.spec_from_file_location('trash_core_t', os.path.join(ROOT, 'modules', 'trash_core.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_trash_rejects_foreign_table_names():
    mod = _trash()
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE quotes (id INTEGER PRIMARY KEY, label TEXT)')
    assert mod._trash_snapshot(conn, 'quotes', '1=1') == []
    for bad in ('quotes; DROP TABLE quotes', 'sqlite_master', 'nope', '', 'a b', 'quotes--'):
        with pytest.raises(ValueError):
            mod._trash_snapshot(conn, bad, '1=1')
        with pytest.raises(ValueError):
            mod._trash_insert(conn, bad, {'id': 1})
    assert conn.execute('SELECT COUNT(*) FROM quotes').fetchone()[0] == 0


def test_zip_read_capped_refuses_oversized_entry(stellio_app):
    import conftest
    ns = conftest.load_from_main(['_zip_read_capped', '_ZIP_ENTRY_MAX_BYTES'], {'zipfile': zipfile})
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('petit.txt', b'abc')
        zf.writestr('gros.bin', b'\0' * 200000)
    with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as zf:
        assert ns['_zip_read_capped'](zf, 'petit.txt') == b'abc'
        assert len(ns['_zip_read_capped'](zf, 'gros.bin', 300000)) == 200000
        with pytest.raises(ValueError):
            ns['_zip_read_capped'](zf, 'gros.bin', 1000)


def test_session_days_clamped(stellio_app):
    import conftest
    ns = conftest.load_from_main(['_session_days_from_env'])
    f = ns['_session_days_from_env']
    assert f('7') == 7
    assert f('0') == 1
    assert f('999') == 90
    assert f('abc') == 30
    assert f(None) == 30


def test_network_info_hides_remote_when_logged_out(stellio_app):
    c = stellio_app.test_client()
    d = c.get('/api/network-info').get_json()
    assert 'local_url' in d
    assert 'remote_url' not in d and 'remote_ready' not in d


def test_windows_restart_uses_relay_batch(stellio_app):
    import conftest
    ns = conftest.load_from_main(['_windows_relaunch_batch'], {'subprocess': __import__('subprocess'), 'ntpath': __import__('ntpath')})
    txt = ns['_windows_relaunch_batch'](['C:\\Program Files\\Stellio\\Stellio.exe', '--minimized'], 'C:\\t\\r.log')
    assert 'ping -n 6' in txt
    assert 'start "" /D "C:\\Program Files\\Stellio" "C:\\Program Files\\Stellio\\Stellio.exe" --minimized' in txt
    assert txt.index('ping -n 6') < txt.index('start ""')
    assert '\r\n' in txt


def test_bambu_ams_parses_units_and_external(stellio_app):
    import conftest
    ns = conftest.load_from_main(['_bambu_ams_trays'])
    raw = {'ams': {'tray_now': '5', 'ams': [
        {'id': '0', 'humidity': '3', 'tray': [{'id': '0', 'tray_type': 'PLA', 'tray_color': 'FF0000FF', 'remain': 50, 'tray_weight': '1000'}]},
        {'id': '1', 'tray': [{'id': '1', 'tray_type': 'PETG', 'tray_color': '00FF00FF', 'remain': 20}]},
        {'id': '128', 'tray': [{'id': '0', 'tray_type': 'TPU', 'tray_color': '0000FFFF', 'remain': -1}]}]},
        'vt_tray': {'id': '254', 'tray_type': 'ABS', 'tray_color': '111111FF'}}
    out = ns['_bambu_ams_trays'](raw)
    assert [t['id'] for t in out] == ['0', '5', '128', '254']
    assert out[0]['remaining_g'] == 500.0 and out[0]['humidity'] == '3'
    assert out[1]['active'] is True and out[1]['remaining_g'] == 200.0
    assert out[2]['remain_pct'] is None
    assert ns['_bambu_ams_trays']({'ams': {'tray': [{'id': '0', 'tray_type': 'PLA'}]}})[0]['material'] == 'PLA'
    assert ns['_bambu_ams_trays']({}) == []


def test_project_3mf_drops_stale_per_plate_settings(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('slicer_project_t', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    src = tmp_path / 'm.3mf'
    with zipfile.ZipFile(src, 'w') as z:
        z.writestr('3D/3dmodel.model', '<model/>')
        z.writestr('Metadata/project_settings.config', _json.dumps({'printer_model': 'Bambu Lab H3C'}))
        for kind in ('machine', 'process', 'filament'):
            z.writestr('Metadata/%s_settings_1.config' % kind, '{"x": "bambu"}')
        z.writestr('Metadata/model_settings.config', '<config/>')
    out = mod.build_project_3mf(str(src), str(tmp_path), 'json', [], [], base_cfg={'printer_model': 'Generic Klipper Printer'})
    with zipfile.ZipFile(out) as z:
        names = set(z.namelist())
        assert not [n for n in names if n.endswith('_settings_1.config') and 'model' not in n and 'project' not in n]
        assert 'Metadata/model_settings.config' in names
        assert _json.loads(z.read('Metadata/project_settings.config'))['printer_model'] == 'Generic Klipper Printer'


def test_process_profile_switches_machine_of_bambu_project(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('slicer_project_m', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    prof = tmp_path / 'profils'
    prof.mkdir()
    (prof / 'SW X4 PLUS S1.json').write_text(_json.dumps({'type': 'machine', 'name': 'SW X4 PLUS S1', 'printer_model': 'Generic Klipper Printer',
                                                        'gcode_flavor': 'klipper', 'printable_area': ['0x0', '300x0', '300x300', '0x300'], 'nozzle_diameter': ['0.4']}))
    proc = prof / 'SW X4 S1 - 0.20mm.json'
    proc.write_text(_json.dumps({'type': 'process', 'name': 'SW X4 S1 - 0.20mm', 'compatible_printers': ['SW X4 PLUS S1'], 'line_width': '0.42', 'layer_height': '0.2'}))
    cfg = {'printer_settings_id': 'Bambu Lab P2S 0.4 nozzle', 'printer_model': 'Bambu Lab P2S', 'gcode_flavor': 'marlin', 'printable_area': ['0x0', '256x0', '256x256', '0x256']}
    out = mod.merge_json_settings(dict(cfg), [str(proc)], [], extra_roots=[str(prof)])
    assert out['printer_settings_id'] == 'SW X4 PLUS S1'
    assert out['gcode_flavor'] == 'klipper' and out['printable_area'][1] == '300x0'
    assert out['print_settings_id'] == 'SW X4 S1 - 0.20mm'
    same = dict(cfg, printer_settings_id='SW X4 PLUS S1')
    kept = mod.merge_json_settings(dict(same), [str(proc)], [], extra_roots=[str(prof)])
    assert kept['gcode_flavor'] == 'marlin'


def test_profile_lookup_uses_vendor_index_and_late_name(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('slicer_project_v', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    root = tmp_path / 'profiles'
    (root / 'Custom' / 'process').mkdir(parents=True)
    (root / 'Custom' / 'process' / 'klipper_standard.json').write_text(_json.dumps({'type': 'process', 'layer_height': '0.2'}))
    (root / 'Custom.json').write_text(_json.dumps({'name': 'Custom', 'process_list': [{'name': '0.20mm Standard @MyKlipper', 'sub_path': 'process/klipper_standard.json'}]}))
    late = {('k%03d' % i): 'x' * 20 for i in range(80)}
    late['name'] = 'Profil tardif'
    (root / 'tardif.json').write_text(_json.dumps(late))
    found = mod._find_profile('0.20mm Standard @MyKlipper', [str(root)], ('process',))
    assert found and found.endswith('klipper_standard.json')
    assert mod._find_profile('Profil tardif', [str(root)]).endswith('tardif.json')


def test_missing_parent_diagnostic_lists_similar_files(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location('slicer_project_d', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    root = tmp_path / 'system'
    (root / 'Custom' / 'machine').mkdir(parents=True)
    (root / 'Custom' / 'machine' / 'MyKlipper generic.json').write_text('{}')
    txt = mod.describe_missing_parent('MyKlipper 0.4 nozzle', [str(root), str(tmp_path / 'absent')])
    assert 'myklipper' in txt and 'MyKlipper generic.json' in txt and '1 profils JSON' in txt
    assert 'illisible' in txt


def test_profile_lookup_reads_opc_archives(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('slicer_project_o', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    root = tmp_path / 'system'
    root.mkdir()
    with zipfile.ZipFile(root / 'Custom.opc', 'w') as z:
        z.writestr('Custom/machine/MyKlipper 0.4 nozzle.json', _json.dumps({'type': 'machine', 'name': 'MyKlipper 0.4 nozzle', 'inherits': 'fdm_klipper_common', 'nozzle_diameter': ['0.4']}))
        z.writestr('Custom/machine/fdm_klipper_common.json', _json.dumps({'type': 'machine', 'name': 'fdm_klipper_common', 'gcode_flavor': 'klipper'}))
        z.writestr('Custom/process/0.20mm Standard @MyKlipper.json', _json.dumps({'type': 'process', 'name': '0.20mm Standard @MyKlipper', 'layer_height': '0.2'}))
    found = mod._find_profile('MyKlipper 0.4 nozzle', [str(root)], ('machine',))
    assert found and os.path.isfile(found) and os.path.basename(os.path.dirname(found)) == 'machine'
    flat = mod.flatten_json(found, [str(root)])
    assert flat['gcode_flavor'] == 'klipper' and flat['nozzle_diameter'] == ['0.4']
    proc = mod._find_profile('0.20mm Standard @MyKlipper', [str(root)], ('process',))
    assert mod.infer_kind(mod._read_json(proc), proc) == 'process'


def test_parent_profiles_are_read_from_opc_archives(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('slicer_project_o', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    system = tmp_path / 'system'
    system.mkdir()
    with zipfile.ZipFile(system / 'Custom.opc', 'w') as z:
        z.writestr('Custom/machine/fdm_klipper_common.json', _json.dumps({'type': 'machine', 'name': 'fdm_klipper_common', 'gcode_flavor': 'klipper', 'retract_length': ['0.8']}))
        z.writestr('Custom/machine/MyKlipper 0.4 nozzle.json', _json.dumps({'type': 'machine', 'name': 'MyKlipper 0.4 nozzle', 'inherits': 'fdm_klipper_common', 'nozzle_diameter': ['0.4']}))
        z.writestr('Custom/process/0.20mm Standard @MyKlipper.json', _json.dumps({'type': 'process', 'name': '0.20mm Standard @MyKlipper', 'line_width': '0.42', 'layer_height': '0.2'}))
    user = tmp_path / 'user' / 'id' / 'machine'
    user.mkdir(parents=True)
    child = user / 'SW X4 PLUS S1.json'
    child.write_text(_json.dumps({'name': 'SW X4 PLUS S1', 'inherits': 'MyKlipper 0.4 nozzle', 'printable_area': ['0x0', '300x0', '300x300', '0x300']}))
    notes = []
    flat = mod.flatten_json(str(child), [str(system)], 0, notes)
    assert flat['gcode_flavor'] == 'klipper' and flat['nozzle_diameter'] == ['0.4'] and flat['retract_length'] == ['0.8']
    assert not notes
    proc = user.parent / 'process'
    proc.mkdir()
    pchild = proc / 'SW X4 S1.json'
    pchild.write_text(_json.dumps({'name': 'SW X4 S1', 'inherits': '0.20mm Standard @MyKlipper', 'layer_height': '0.16'}))
    pflat = mod.flatten_json(str(pchild), [str(system)], 0, [])
    assert pflat['line_width'] == '0.42' and pflat['layer_height'] == '0.16'


def test_profile_roots_follow_numbered_user_folders(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location('slicer_project_r', os.path.join(ROOT, 'modules', 'slicer_project.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    app = tmp_path / 'Creality' / 'Creality Print' / '6.0'
    (app / 'system').mkdir(parents=True)
    (app / 'user1234567' / 'machine').mkdir(parents=True)
    f = app / 'user1234567' / 'machine' / 'p.json'
    f.write_text('{}')
    roots = mod._profile_roots(str(f))
    assert str(app / 'system') in roots


def test_tree_manifest_is_current():
    import subprocess
    import sys
    res = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'gen_manifest.py'), '--check'], capture_output=True, text=True)
    assert res.returncode == 0, res.stdout


def test_clean_test_folder_moves_stale_files(tmp_path):
    import importlib.util
    import json as _json
    spec = importlib.util.spec_from_file_location('nettoyer_test', os.path.join(ROOT, 'tools', 'nettoyer_test.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    base = tmp_path / 'test'
    (base / 'modules').mkdir(parents=True)
    good = base / 'modules' / 'a.py'
    good.write_text('A', encoding='utf-8')
    (base / 'main.py').write_text('CURRENT_VERSION = "9.9.9"\n', encoding='utf-8')
    (base / 'modules' / 'old.py').write_text('O', encoding='utf-8')
    (base / 'modules' / '__pycache__').mkdir()
    (base / 'plugins').mkdir()
    (base / 'plugins' / 'mine.json').write_text('{}', encoding='utf-8')
    want = {'main.py': mod.sha256(str(base / 'main.py')), 'modules/a.py': mod.sha256(str(good))}
    (base / 'tree-manifest.json').write_text(_json.dumps({'version': '9.9.9', 'files': want}), encoding='utf-8')
    spare = tmp_path / 'spare'
    import builtins
    orig = builtins.input
    builtins.input = lambda prompt='': 'o'
    try:
        assert mod.main(['x', str(base), str(spare)]) == 0
    finally:
        builtins.input = orig
    assert not (base / 'modules' / 'old.py').exists()
    assert not (base / 'modules' / '__pycache__').exists()
    assert (base / 'plugins' / 'mine.json').exists() and good.exists()
    assert list(spare.rglob('old.py'))
