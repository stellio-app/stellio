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
    assert '_embed_profiles_for_slicer(p, slicer_family, settings_paths, filament_paths)' in batch
    assert "settings_paths, filament_paths = [], []" in batch
