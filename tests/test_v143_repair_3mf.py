import importlib.util
import json
import os
import zipfile

import numpy as np
import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _module():
    spec = importlib.util.spec_from_file_location('file_convert_t', os.path.join(ROOT, 'bundled_plugins', 'file-tools', 'file_convert.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_repaired_3mf_keeps_colors_and_one_triangle_per_line(tmp_path):
    fc = _module()
    box = trimesh.creation.box(extents=(10, 10, 10))
    rgb = np.array([[255, 0, 0] if i % 2 else [0, 0, 255] for i in range(len(box.faces))])
    out = str(tmp_path / 'r.3mf')
    fc._write_repaired_3mf(out, box.vertices, box.faces, rgb, 'box', {'printer_model': 'X1C', 'other': 1})
    with zipfile.ZipFile(out) as zf:
        model = zf.read('3D/3dmodel.model').decode()
        proj = json.loads(zf.read('Metadata/project_settings.config').decode())
    tri_lines = [ln for ln in model.split('\n') if '<triangle ' in ln]
    assert len(tri_lines) == len(box.faces) and all(ln.count('<triangle ') == 1 for ln in tri_lines)
    assert sum('paint_color' in ln for ln in tri_lines) > 0
    assert sorted(proj['filament_colour']) == ['#0000FF', '#FF0000']
    assert proj['printer_model'] == 'X1C' and 'other' not in proj


def test_transfer_face_rgb_follows_nearest_face():
    fc = _module()
    box = trimesh.creation.box(extents=(10, 10, 10))
    rgb = np.array([[i, 0, 0] for i in range(len(box.faces))])
    moved = trimesh.Trimesh(box.vertices.copy(), box.faces[::-1].copy(), process=False)
    got = fc._transfer_face_rgb(box.vertices, box.faces, rgb, moved.vertices, moved.faces)
    assert (got[:, 0] == rgb[::-1][:, 0]).all()


def test_pymeshfix_result_read_with_both_attribute_names():
    src = open(os.path.join(ROOT, 'bundled_plugins', 'file-tools', 'file_convert.py'), encoding='utf-8').read()
    assert "getattr(fixer, 'points', None)" in src and "getattr(fixer, 'v', None)" in src
