import os
import sys
import zipfile

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = os.path.join(ROOT, 'bundled_plugins', 'bigprint')


@pytest.fixture()
def bp(tmp_path):
    sys.path.insert(0, BP)
    yield tmp_path
    sys.path.remove(BP)


def test_pieces_keep_source_colors(bp):
    pytest.importorskip('manifold3d')
    pytest.importorskip('scipy')
    import trimesh
    from bigprint.export import write_outputs
    from bigprint.pipeline import Options, run

    m = trimesh.creation.icosphere(subdivisions=3, radius=20)
    src = bp / 'ball.stl'
    m.export(str(src))
    lo = m.vertices[np.unique(m.faces)].min(axis=0)
    cen = m.vertices[m.faces].mean(axis=1) - lo
    rgb = np.zeros((len(cen), 3), np.uint8)
    rgb[cen[:, 2] < 20] = (220, 40, 40)
    rgb[cen[:, 2] >= 20] = (240, 200, 30)
    np.savez(str(src) + '.rgb.npz', cen=cen, rgb=rgb)
    res = run(str(src), Options(bed=(30, 30, 30), hollow='off'), log=lambda *a: None)
    assert res.color_src is not None and len(res.pieces) >= 2
    write_outputs(res, bp / 'out', preview=False)
    z = zipfile.ZipFile(bp / 'out' / 'project.3mf')
    model = z.read('3D/3dmodel.model').decode()
    assert 'paint_color' in model
    assert 'filament_colour' in z.read('Metadata/project_settings.config').decode()


def test_no_sidecar_no_colors(bp):
    pytest.importorskip('manifold3d')
    import trimesh
    from bigprint.export import write_outputs
    from bigprint.pipeline import Options, run

    src = bp / 'ball.stl'
    trimesh.creation.icosphere(subdivisions=3, radius=20).export(str(src))
    res = run(str(src), Options(bed=(30, 30, 30), hollow='off'), log=lambda *a: None)
    assert res.color_src is None
    write_outputs(res, bp / 'out', preview=False)
    z = zipfile.ZipFile(bp / 'out' / 'project.3mf')
    assert 'paint_color' not in z.read('3D/3dmodel.model').decode()
    assert 'Metadata/project_settings.config' not in z.namelist()


def test_printer_of_source_3mf_is_kept(bp):
    pytest.importorskip('manifold3d')
    import json
    import trimesh
    from bigprint.export import write_outputs
    from bigprint.pipeline import Options, run

    m = trimesh.creation.icosphere(subdivisions=3, radius=20)
    src = bp / 'ball.3mf'
    m.export(str(src))
    with zipfile.ZipFile(src, 'a') as z:
        z.writestr('Metadata/project_settings.config', json.dumps({'printer_model': 'Bambu Lab A1 mini', 'printer_settings_id': 'Bambu Lab A1 mini 0.4 nozzle',
                                                                  'nozzle_diameter': ['0.4'], 'unrelated': 'x'}))
    res = run(str(src), Options(bed=(30, 30, 30), hollow='off'), log=lambda *a: None)
    write_outputs(res, bp / 'out', preview=False)
    cfg = json.loads(zipfile.ZipFile(bp / 'out' / 'project.3mf').read('Metadata/project_settings.config'))
    assert cfg['printer_model'] == 'Bambu Lab A1 mini' and cfg['nozzle_diameter'] == ['0.4'] and 'unrelated' not in cfg
