import importlib.util
import json
import os
import sys
import zipfile

import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import slicer_project as sp


def _module():
    spec = importlib.util.spec_from_file_location('file_convert_e', os.path.join(ROOT, 'bundled_plugins', 'file-tools', 'file_convert.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(path)


def _real_builder(tmp_path, printer, process, fil):
    def build(mesh_path, out_path, user_id, printer_id=None, process_profile_id=None, material_type=None, filament_colour=None, **kw):
        def mesh_loader(p):
            m = trimesh.load(p, force='mesh')
            return m.vertices, m.faces
        built = sp.build_project_3mf(mesh_path, str(tmp_path / 'tmp'), 'json', [printer, process], [fil], None, None, [], mesh_loader)
        os.replace(built, out_path)
        return {'ok': True, 'note': '', 'profiles': []}
    return build


def test_clean_embed_validates_fields():
    fc = _module()
    assert fc._clean_embed(None, 1) is None
    assert fc._clean_embed({'enabled': False}, 1) is None
    got = fc._clean_embed({'enabled': True, 'printer_id': '3', 'filament_colour': 'red', 'material_type': 'PETG'}, 7)
    assert got['user_id'] == 7 and got['printer_id'] == '3' and got['filament_colour'] is None and got['material_type'] == 'PETG'
    assert fc._clean_embed({'enabled': True, 'filament_colour': '#a1b2c3'}, 1)['filament_colour'] == '#a1b2c3'


def test_converted_3mf_carries_printer_process_filament(tmp_path):
    fc = _module()
    printer = _json(tmp_path / 'p.json', {'type': 'machine', 'name': 'Ma X1', 'nozzle_diameter': ['0.6'], 'printable_area': ['0x0', '256x0', '256x256', '0x256']})
    process = _json(tmp_path / 'q.json', {'type': 'process', 'name': 'Rapide', 'layer_height': '0.28'})
    fil = _json(tmp_path / 'f.json', {'type': 'filament', 'name': 'PETG Bleu', 'nozzle_temperature': ['250'], 'filament_colour': ['#112233']})
    fc._build_3mf_with_settings = _real_builder(tmp_path, printer, process, fil)
    mesh = trimesh.creation.box(extents=(20, 20, 20))
    out = str(tmp_path / 'cube.3mf')
    applied, note = fc._export_3mf_with_settings(mesh, out, 'cube', {'user_id': 1, 'printer_id': '1', 'process_profile_id': None, 'material_type': None, 'filament_colour': None})
    assert applied is True
    with zipfile.ZipFile(out) as z:
        cfg = json.loads(z.read(sp.JSON_CONFIG).decode('utf-8'))
        assert any(n.endswith('.model') for n in z.namelist())
    assert cfg['nozzle_diameter'] == ['0.6'] and cfg['layer_height'] == '0.28'
    assert cfg['printer_settings_id'] == 'Ma X1' and cfg['filament_settings_id'] == ['PETG Bleu']
    loaded = trimesh.load(out, force='mesh')
    assert len(loaded.faces) == len(mesh.faces)
    assert abs(loaded.extents.max() - 20) < 1e-3


def test_falls_back_to_plain_3mf_when_no_profile(tmp_path):
    fc = _module()
    fc._build_3mf_with_settings = lambda *a, **k: {'ok': False, 'note': 'aucun profil', 'profiles': []}
    mesh = trimesh.creation.box(extents=(10, 10, 10))
    out = str(tmp_path / 'plain.3mf')
    applied, note = fc._export_3mf_with_settings(mesh, out, 'plain', {'user_id': 1, 'printer_id': '9', 'process_profile_id': None, 'material_type': None, 'filament_colour': None})
    assert applied is False and note == 'aucun profil'
    assert len(trimesh.load(out, force='mesh').faces) == len(mesh.faces)
    assert not [n for n in os.listdir(tmp_path) if n.startswith('conv3mf_')]


def test_no_service_gives_plain_3mf(tmp_path):
    fc = _module()
    fc._build_3mf_with_settings = None
    out = str(tmp_path / 'x.3mf')
    applied, note = fc._export_3mf_with_settings(trimesh.creation.box(extents=(5, 5, 5)), out, 'x', {'user_id': 1, 'printer_id': '1', 'process_profile_id': None, 'material_type': None, 'filament_colour': None})
    assert applied is False and os.path.exists(out)


def test_profile_without_type_field_is_recognised(tmp_path):
    process = _json(tmp_path / 'q.json', {
        'name': 'Perso', 'from': 'User', 'inherits': 'Parent introuvable',
        'print_extruder_id': ['1', '1', '1'],
        'print_extruder_variant': ['Direct Drive Standard', 'Direct Drive High Flow', 'Direct Drive Extra High Flow'],
        'inner_wall_speed': ['250', '250', '250'], 'sparse_infill_density': '5%', 'wall_loops': '4'})
    notes = []
    cfg = sp.merge_json_settings({}, [process], [], None, notes)
    assert cfg['print_settings_id'] == 'Perso'
    assert 'line_width' in cfg and cfg['line_width'] != '0'
    assert cfg['nozzle_diameter'] == ['0.4']
    assert cfg['inner_wall_speed'] == ['250'] and cfg['print_extruder_variant'] == ['Direct Drive Standard']
    assert any('aucun profil imprimante' in n for n in notes)


def test_typeless_machine_and_filament_profiles_are_merged(tmp_path):
    printer = _json(tmp_path / 'm.json', {'name': 'Ma machine', 'printable_area': ['0x0', '300x0', '300x300', '0x300'], 'nozzle_diameter': ['0.4'], 'printer_model': 'X'})
    process = _json(tmp_path / 'q.json', {'name': 'Perso', 'layer_height': '0.2'})
    fil = _json(tmp_path / 'f.json', {'name': 'PLA noir', 'filament_type': ['PLA'], 'nozzle_temperature': ['210']})
    notes = []
    cfg = sp.merge_json_settings({}, [printer, process], [fil], None, notes)
    assert cfg['printer_settings_id'] == 'Ma machine' and cfg['printable_area'][1] == '300x0'
    assert cfg['print_settings_id'] == 'Perso' and cfg['filament_settings_id'] == ['PLA noir']
    assert not any('aucun profil imprimante' in n for n in notes)


def test_parents_found_in_default_install_folder(tmp_path, monkeypatch):
    prof_root = tmp_path / 'ProgramFiles' / 'OrcaSlicer' / 'resources' / 'profiles' / 'MyKlipper'
    (prof_root / 'process').mkdir(parents=True)
    (prof_root / 'machine').mkdir(parents=True)
    (prof_root / 'process' / '0.20mm Standard @MyKlipper.json').write_text(json.dumps({'type': 'process', 'name': '0.20mm Standard @MyKlipper', 'line_width': '0.42', 'outer_wall_line_width': '0.45', 'layer_height': '0.2'}), encoding='utf-8')
    (prof_root / 'machine' / 'MyKlipper 0.4 nozzle.json').write_text(json.dumps({'type': 'machine', 'name': 'MyKlipper 0.4 nozzle', 'nozzle_diameter': ['0.4'], 'gcode_flavor': 'klipper'}), encoding='utf-8')
    monkeypatch.setenv('ProgramFiles', str(tmp_path / 'ProgramFiles'))
    work = tmp_path / 'work'
    work.mkdir()
    proc = _json(work / 'proc.json', {'name': 'Perso', 'type': 'print', 'inherits': '0.20mm Standard @MyKlipper', 'wall_loops': '4'})
    prn = _json(work / 'prn.json', {'name': 'Ma X4', 'type': 'printer', 'inherits': 'MyKlipper 0.4 nozzle', 'printable_area': '0x0,300x0,300x300,0x300'})
    notes = []
    cfg = sp.merge_json_settings({}, [prn, proc], [], None, notes)
    assert cfg['line_width'] == '0.42' and cfg['outer_wall_line_width'] == '0.45' and cfg['gcode_flavor'] == 'klipper'
    assert cfg['printer_settings_id'] == 'Ma X4' and cfg['print_settings_id'] == 'Perso'
    assert not any('introuvable' in n for n in notes)


def test_filament_colour_comes_from_default_colour(tmp_path):
    fil = _json(tmp_path / 'f.json', {'name': 'PLA blanc', 'type': 'filament', 'default_filament_colour': '#FFFFFF', 'nozzle_temperature': '200,200'})
    cfg = sp.merge_json_settings({}, [], [fil], None, [])
    assert cfg['filament_colour'] == ['#FFFFFF'] and cfg['filament_settings_id'] == ['PLA blanc']


def test_parent_found_by_name_field_when_file_name_differs(tmp_path):
    root = tmp_path / 'sys' / 'MyKlipper' / 'process'
    root.mkdir(parents=True)
    (root / 'fdm_klipper_standard_020.json').write_text(json.dumps({'type': 'process', 'name': '0.20mm Standard @MyKlipper', 'line_width': '0.42'}), encoding='utf-8')
    proc = _json(tmp_path / 'proc.json', {'name': 'Perso', 'type': 'print', 'inherits': '0.20mm Standard @MyKlipper', 'wall_loops': '4'})
    notes = []
    cfg = sp.merge_json_settings({}, [proc], [], [str(tmp_path / 'sys')], notes)
    assert cfg['line_width'] == '0.42'
    assert not any('introuvable' in n for n in notes)


def test_template_3mf_settings_are_copied_unchanged(tmp_path):
    ref = {'printer_settings_id': 'Ma machine', 'print_settings_id': 'Mon process', 'filament_settings_id': ['PLA'],
           'printable_area': ['0x0', '300x0', '300x300', '0x300'], 'seam_gap': '-5%', 'inner_wall_speed': ['250', '250', '250'],
           'print_extruder_variant': ['Direct Drive Standard', 'Direct Drive High Flow', 'Direct Drive Extra High Flow'], 'machine_max_acceleration_x': ['20000'] * 6}
    stl = str(tmp_path / 'cube.stl')
    trimesh.creation.box(extents=(20, 20, 20)).export(stl)

    def loader(p):
        m = trimesh.load(p, force='mesh')
        return m.vertices, m.faces
    out = sp.build_project_3mf(stl, str(tmp_path / 'tmp'), 'json', [], [], None, None, [], loader, ref)
    with zipfile.ZipFile(out) as z:
        cfg = json.loads(z.read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg == ref


def test_embed_for_slicer_with_template_only(tmp_path, monkeypatch):
    import types
    src = open(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'main.py'), encoding='utf-8').read()
    assert "def _load_template_3mf_cfg(" in src and "tpl_cfg" in src
    assert src.count("base_cfg)") >= 2


def test_template_overrides_settings_already_in_source_3mf(tmp_path):
    stl = str(tmp_path / 'cube.stl')
    trimesh.creation.box(extents=(20, 20, 20)).export(stl)

    def loader(p):
        m = trimesh.load(p, force='mesh')
        return m.vertices, m.faces
    first = sp.build_project_3mf(stl, str(tmp_path / 'a'), 'json', [], [], None, None, [], loader, {'print_settings_id': 'ancien', 'seam_gap': '1%'})
    ref = {'print_settings_id': 'modele', 'seam_gap': '-5%', 'inner_wall_speed': ['250', '250', '250']}
    out = sp.build_project_3mf(first, str(tmp_path / 'b'), 'json', [], [], None, None, [], loader, ref)
    with zipfile.ZipFile(out) as z:
        cfg = json.loads(z.read(sp.JSON_CONFIG).decode('utf-8'))
    assert cfg == ref
