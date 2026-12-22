import json
import os
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import slicer_project as sp


def _write(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data if isinstance(data, str) else json.dumps(data))
    return str(path)


def _make_3mf(path, cfg=None):
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('[Content_Types].xml', '<Types/>')
        z.writestr('3D/3dmodel.model', '<model/>')
        if cfg is not None:
            z.writestr(sp.JSON_CONFIG, json.dumps(cfg))
    return str(path)


def test_json_merge_printer_process_filament(tmp_path):
    printer = _write(tmp_path / 'p.json', {'type': 'machine', 'name': 'Ma X1', 'nozzle_diameter': ['0.6'], 'inherits': 'x', 'from': 'user'})
    process = _write(tmp_path / 'q.json', {'type': 'process', 'name': 'Rapide', 'layer_height': '0.28'})
    fil = _write(tmp_path / 'f.json', {'type': 'filament', 'name': 'PETG Bleu', 'nozzle_temperature': ['250'], 'filament_colour': ['#112233']})
    src = _make_3mf(tmp_path / 'm.3mf', {'filament_colour': ['#AA0000', '#00BB00'], 'layer_height': '0.2'})
    out = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'json', [printer, process], [fil])
    assert os.path.basename(out) == 'm.3mf'
    cfg = json.loads(zipfile.ZipFile(out).read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg['nozzle_diameter'] == ['0.6'] and cfg['layer_height'] == '0.28'
    assert cfg['printer_settings_id'] == 'Ma X1' and cfg['print_settings_id'] == 'Rapide'
    assert cfg['nozzle_temperature'] == ['250', '250']
    assert cfg['filament_settings_id'] == ['PETG Bleu', 'PETG Bleu']
    assert cfg['filament_colour'] == ['#AA0000', '#00BB00']
    assert 'inherits' not in cfg and 'from' not in cfg
    assert zipfile.ZipFile(out).read('3D/3dmodel.model') == b'<model/>'
    assert json.loads(zipfile.ZipFile(src).read(sp.JSON_CONFIG).decode('utf-8'))['layer_height'] == '0.2'


def test_json_single_filament_takes_profile_colour(tmp_path):
    fil = _write(tmp_path / 'f.json', {'type': 'filament', 'name': 'PLA', 'filament_colour': ['#112233']})
    src = _make_3mf(tmp_path / 'm.3mf')
    out = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'json', [], [fil])
    cfg = json.loads(zipfile.ZipFile(out).read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg['filament_colour'] == ['#112233']


def test_stl_source_uses_converter(tmp_path):
    stl = _write(tmp_path / 'cube.stl', 'solid x\nendsolid x\n')
    printer = _write(tmp_path / 'p.json', {'type': 'machine', 'name': 'Imp', 'bed_shape': '0x0'})

    def conv(p):
        import io
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as z:
            z.writestr('3D/3dmodel.model', '<model/>')
        return buf.getvalue()

    out = sp.build_project_3mf(stl, str(tmp_path / 'tmp'), 'json', [printer], [], conv)
    assert out.endswith('cube.3mf')
    assert json.loads(zipfile.ZipFile(out).read(sp.JSON_CONFIG).decode('utf-8'))['printer_settings_id'] == 'Imp'


def test_ini_family(tmp_path):
    ini = _write(tmp_path / 'f.ini', '[filament:PLA]\ntemperature = 215\nfilament_colour = #FF0000\ninherits = base\n')
    src = _make_3mf(tmp_path / 'm.3mf')
    out = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'ini', [], [ini])
    text = zipfile.ZipFile(out).read(sp.INI_CONFIG).decode('utf-8')
    assert '; temperature = 215' in text and '; filament_colour = #FF0000' in text and 'inherits' not in text


def test_remove_and_sweep(tmp_path):
    src = _make_3mf(tmp_path / 'm.3mf')
    out = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'json', [], [])
    folder = os.path.dirname(out)
    sp.remove_temp(out)
    assert not os.path.exists(folder)
    out2 = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'json', [], [])
    old = time.time() - 99999
    os.utime(os.path.dirname(out2), (old, old))
    keep = tmp_path / 'tmp' / 'autre'
    keep.mkdir()
    assert sp.sweep(str(tmp_path / 'tmp')) == 1
    assert keep.exists() and not os.path.exists(out2)
    src_plain = tmp_path / 'plain'
    src_plain.mkdir()
    sp.remove_temp(str(src_plain / 'x.3mf'))
    assert src_plain.exists()


def _embed_namespace(tmp_path):
    import ast
    import logging
    import trimesh
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = open(os.path.join(root, 'main.py'), encoding='utf-8').read()
    node = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == '_embed_profiles_for_slicer')
    ns = {
        'os': os, 'trimesh': trimesh, 'app_logger': logging.getLogger('t'),
        'get_slice_temp_dir': lambda: str(tmp_path / 'slice'),
        'load_model_mesh': lambda p, ext: trimesh.creation.box((10, 10, 10)),
        '_SLICER_LOAD_SETTINGS_FAMILIES': ('orcaslicer', 'bambustudio'),
        '_SLICER_LOAD_INI_FAMILIES': ('prusaslicer',),
    }
    exec(compile(ast.Module([node], []), 'main_extract', 'exec'), ns)
    return ns['_embed_profiles_for_slicer']


def test_embed_helper_from_stl_and_fallbacks(tmp_path):
    embed = _embed_namespace(tmp_path)
    printer = _write(tmp_path / 'p.json', {'type': 'machine', 'name': 'Ma X1', 'nozzle_diameter': ['0.6']})
    stl = _write(tmp_path / 'a.stl', 'solid x\nendsolid x\n')
    out = embed(stl, 'orcaslicer', [printer], [])
    assert out and out.endswith('a.3mf') and os.path.exists(out)
    assert '3D/3dmodel.model' in zipfile.ZipFile(out).namelist()
    cfg = json.loads(zipfile.ZipFile(out).read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg['printer_settings_id'] == 'Ma X1'
    sp.remove_temp(out)
    assert not os.path.exists(out)
    assert embed(stl, 'orcaslicer', [], []) is None
    assert embed(stl, 'chitubox', [printer], []) is None
    assert embed(_write(tmp_path / 'a.gcode', 'G1'), 'orcaslicer', [printer], []) is None


def test_batch_route_uses_embedding():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = open(os.path.join(root, 'main.py'), encoding='utf-8').read()
    batch = src[src.index('def api_slicer_send_batch'):src.index("@app.route('/api/picker/folder'")]
    assert '_embed_profiles_for_slicer(p, slicer_family, settings_paths, filament_paths, slicer_path, tpl_cfg)' in batch
    assert "settings_paths, filament_paths = [], []" in batch


def _tree(tmp_path):
    root = tmp_path / 'Orca'
    sysd = root / 'system' / 'Vendor'
    (sysd / 'process').mkdir(parents=True)
    (sysd / 'machine').mkdir(parents=True)
    user = root / 'user' / '123' / 'process'
    user.mkdir(parents=True)
    _write(sysd / 'process' / 'fdm_process_common.json', {'type': 'process', 'name': 'fdm_process_common', 'line_width': '0.42', 'outer_wall_line_width': '0.45', 'seam_position': 'aligned'})
    _write(sysd / 'process' / '0.20mm Standard @Vendor.json', {'type': 'process', 'name': '0.20mm Standard @Vendor', 'inherits': 'fdm_process_common', 'layer_height': '0.2', 'sparse_infill_density': '15%'})
    _write(sysd / 'machine' / 'fdm_machine_common.json', {'type': 'machine', 'name': 'fdm_machine_common', 'layer_change_gcode': 'G92 E0', 'use_relative_e_distances': '1'})
    _write(sysd / 'machine' / 'Sidewinder X4 S1.json', {'type': 'machine', 'name': 'Sidewinder X4 S1', 'inherits': 'fdm_machine_common', 'nozzle_diameter': ['0.4'], 'printable_area': ['0x0', '300x0', '300x300', '0x300']})
    prof = _write(user / 'SW X4 S1 - perso.json', {'type': 'process', 'name': 'SW X4 S1 - perso', 'from': 'User', 'inherits': '0.20mm Standard @Vendor',
                                                    'seam_gap': '-5%', 'compatible_printers': ['Sidewinder X4 S1'], 'seam_position': 'back'})
    return prof


def test_user_profile_inherits_system_chain_and_printer(tmp_path):
    prof = _tree(tmp_path)
    src = _make_3mf(tmp_path / 'm.3mf')
    out = sp.build_project_3mf(src, str(tmp_path / 'tmp'), 'json', [prof], [])
    cfg = json.loads(zipfile.ZipFile(out).read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg['line_width'] == '0.42' and cfg['outer_wall_line_width'] == '0.45'
    assert cfg['layer_height'] == '0.2' and cfg['sparse_infill_density'] == '15%'
    assert cfg['seam_position'] == 'back'
    assert cfg['print_settings_id'] == 'SW X4 S1 - perso'
    assert cfg['printer_settings_id'] == 'Sidewinder X4 S1'
    assert cfg['layer_change_gcode'] == 'G92 E0' and cfg['use_relative_e_distances'] == '1'
    assert cfg['nozzle_diameter'] == ['0.4']
    assert cfg['seam_gap'] == '0%'
    assert 'inherits' not in cfg and 'compatible_printers' not in cfg


def test_unknown_parent_and_cycle_do_not_crash(tmp_path):
    a = _write(tmp_path / 'a.json', {'type': 'process', 'name': 'a', 'inherits': 'b', 'x': '1'})
    _write(tmp_path / 'b.json', {'type': 'process', 'name': 'b', 'inherits': 'a', 'y': '2'})
    c = _write(tmp_path / 'c.json', {'type': 'process', 'name': 'c', 'inherits': 'introuvable', 'z': '3'})
    cfg = sp.merge_json_settings({}, [a, c], [])
    assert cfg['x'] == '1' and cfg['y'] == '2' and cfg['z'] == '3'


def test_explicit_printer_profile_wins_over_fallback(tmp_path):
    prof = _tree(tmp_path)
    printer = _write(tmp_path / 'mine.json', {'type': 'machine', 'name': 'Ma machine', 'nozzle_diameter': ['0.6']})
    cfg = sp.merge_json_settings({}, [printer, prof], [])
    assert cfg['printer_settings_id'] == 'Ma machine' and cfg['nozzle_diameter'] == ['0.6']


def test_extra_roots_locate_installed_vendor_profiles(tmp_path):
    vend = tmp_path / 'Slicer' / 'resources' / 'profiles' / 'V' / 'process'
    vend.mkdir(parents=True)
    _write(vend / 'Base.json', {'type': 'process', 'name': 'Base', 'line_width': '0.5'})
    alone = tmp_path / 'user'
    alone.mkdir()
    prof = _write(alone / 'mine.json', {'type': 'process', 'name': 'mine', 'inherits': 'Base', 'layer_height': '0.1'})
    cfg = sp.merge_json_settings({}, [prof], [], [str(tmp_path / 'Slicer' / 'resources' / 'profiles')])
    assert cfg['line_width'] == '0.5' and cfg['layer_height'] == '0.1'


def test_exported_profiles_with_comma_text_arrays(tmp_path):
    printer = _write(tmp_path / 'p.json', {'name': 'SW X4 PLUS S1', 'type': 'printer', 'z_hop': '0.8', 'inherits': 'MyKlipper 0.4 nozzle',
                                           'printable_area': '0x0,300x0,300x300,0x300', 'retraction_length': '0.5', 'version': '1.9.0.2',
                                           'machine_start_gcode': 'START_PRINT EXTRUDER_TEMP=[nozzle_temperature_initial_layer]'})
    process = _write(tmp_path / 'r.json', {'name': 'SW perso', 'type': 'print', 'inherits': '0.20mm Standard @MyKlipper', 'seam_gap': '-5%',
                                           'inner_wall_speed': '250,250,250', 'print_extruder_id': '1,1,1', 'wall_loops': '4',
                                           'print_extruder_variant': '"Direct Drive Standard";"Direct Drive High Flow";"Direct Drive Extra High Flow"',
                                           'filename_format': '{input_filename_base}_{layer_height}mm.gcode'})
    fil = _write(tmp_path / 'f.json', {'name': 'PLA satin', 'type': 'filament', 'inherits': 'Generic PLA @System', 'version': '2.3.1.10',
                                       'nozzle_temperature': '200,200,200,200,200,200', 'filament_wipe': 'nil,nil,nil,nil,nil,nil',
                                       'filament_max_volumetric_speed': '16,200,200,200,200,200', 'textured_plate_temp': '65',
                                       'filament_extruder_variant': '"Direct Drive Standard";"Direct Drive High Flow";"Direct Drive Extra High Flow";"Bowden Standard";"Bowden High Flow";"Bowden Extra High Flow"'})
    cfg = sp.merge_json_settings({'filament_colour': ['#111', '#222']}, [printer, process], [fil])
    assert cfg['printable_area'] == ['0x0', '300x0', '300x300', '0x300']
    assert cfg['retraction_length'] == ['0.5'] and cfg['z_hop'] == ['0.8']
    assert cfg['inner_wall_speed'] == '250' and cfg['print_extruder_id'] == ['1']
    assert cfg['print_extruder_variant'] == ['Direct Drive Standard']
    assert cfg['wall_loops'] == '4' and cfg['seam_gap'] == '0%'
    assert cfg['filename_format'].startswith('{input_filename_base}')
    assert cfg['machine_start_gcode'].startswith('START_PRINT')
    assert cfg['nozzle_temperature'] == ['200', '200'] and cfg['filament_wipe'] == ['nil', 'nil']
    assert cfg['filament_max_volumetric_speed'] == ['16', '16'] and cfg['textured_plate_temp'] == ['65', '65']
    assert cfg['filament_extruder_variant'] == ['Direct Drive Standard'] * 2
    assert cfg['printer_settings_id'] == 'SW X4 PLUS S1' and cfg['print_settings_id'] == 'SW perso'
    assert 'version' not in cfg


def test_missing_parent_uses_fallback_values_and_reports(tmp_path):
    process = _write(tmp_path / 'r.json', {'name': 'SW perso', 'type': 'print', 'inherits': 'Introuvable', 'wall_loops': '4'})
    printer = _write(tmp_path / 'p.json', {'name': 'Ma imprimante', 'type': 'printer', 'inherits': 'Introuvable 2', 'printable_area': '0x0,300x0,300x300,0x300'})
    notes = []
    cfg = sp.merge_json_settings({}, [printer, process], [], None, notes)
    assert cfg['line_width'] and cfg['outer_wall_line_width'] and cfg['layer_height']
    assert cfg['wall_loops'] == '4' and cfg['printer_settings_id'] == 'Ma imprimante'
    assert cfg['nozzle_diameter'] == ['0.4'] and cfg['use_relative_e_distances'] == '1'
    assert 'G92 E0' in cfg['before_layer_change_gcode']
    assert any('Introuvable' in n for n in notes) and any('secours' in n for n in notes)


def test_mesh_becomes_bambu_style_project_centered_on_bed(tmp_path):
    import numpy as np
    import xml.etree.ElementTree as ET
    v = np.array([[0, 0, 0], [20, 0, 0], [20, 10, 0], [0, 10, 0], [0, 0, 6], [20, 0, 6], [20, 10, 6], [0, 10, 6]], dtype=float)
    f = np.array([[0, 1, 2], [0, 2, 3], [4, 6, 5], [4, 7, 6], [0, 4, 5], [0, 5, 1], [1, 5, 6], [1, 6, 2], [2, 6, 7], [2, 7, 3], [3, 7, 4], [3, 4, 0]])
    stl = _write(tmp_path / 'Ma Piece.stl', 'x')
    printer = _write(tmp_path / 'p.json', {'name': 'Imp', 'type': 'printer', 'printable_area': '0x0,300x0,300x300,0x300'})
    out = sp.build_project_3mf(stl, str(tmp_path / 'tmp'), 'json', [printer], [], None, None, None, lambda p: (v, f))
    z = zipfile.ZipFile(out)
    names = z.namelist()
    for n in ('Metadata/project_settings.config', 'Metadata/model_settings.config', '3D/3dmodel.model', '[Content_Types].xml', '_rels/.rels'):
        assert n in names
    obj = [n for n in names if n.startswith('3D/Objects/')][0]
    ns = {'m': 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
    root = ET.fromstring(z.read(obj))
    assert len(root.findall('.//m:vertex', ns)) == 8 and len(root.findall('.//m:triangle', ns)) == 12
    main_model = ET.fromstring(z.read('3D/3dmodel.model'))
    item = main_model.find('.//m:item', ns)
    t = item.get('transform').split()
    assert abs(float(t[9]) - 150) < 1e-6 and abs(float(t[10]) - 150) < 1e-6 and abs(float(t[11]) - 3) < 1e-6
    ET.fromstring(z.read('Metadata/model_settings.config'))
    cfg = json.loads(z.read('Metadata/project_settings.config').decode('utf-8'))
    assert cfg['printer_settings_id'] == 'Imp'
    assert b'BambuStudio' in z.read('3D/3dmodel.model')
