import json
import os
import sqlite3
import zipfile

import pytest

from modules import auto_organize, model_facts


class FakeJob:
    def progress(self, *a):
        pass


@pytest.fixture()
def env(tmp_path):
    db = tmp_path / 'f.db'

    def get_db():
        c = sqlite3.connect(db)
        c.row_factory = sqlite3.Row
        return c

    lib = tmp_path / 'lib'
    lib.mkdir()
    files = []
    ns = dict(_is_path_within_sources=lambda p, u: True, app=None, app_logger=None, get_db=get_db, jsonify=None, login_required=lambda f: f,
              request=None, session={'user_id': 1},
              _read_cache_json_safe=lambda: {'files': files}, _resolve_3mf_plate_mesh=None)
    model_facts.init(ns, routes=False)
    model_facts._CACHE.clear()
    return lib, files


def _stl(path, size=10.0):
    trimesh = pytest.importorskip('trimesh')
    trimesh.creation.box(extents=(size, size * 2, size * 3)).export(str(path))


def _entry(path):
    st = os.stat(path)
    return {'path': str(path), 'mtime': st.st_mtime, 'size': st.st_size}


def test_slicer_detection_from_text_and_files():
    assert model_facts.slicer_from_text('BambuStudio-02.01.00.59') == 'bambustudio'
    assert model_facts.slicer_from_text('OrcaSlicer-2.3.0') == 'orcaslicer'
    assert model_facts.slicer_from_text('PrusaSlicer-2.8') == 'prusaslicer'
    assert model_facts.slicer_from_text('Cura_SteamEngine 5.7') == 'cura'
    assert model_facts.slicer_from_text('Snapmaker_Orca 2.1') == 'snapmakerorca'
    assert model_facts.slicer_from_text('', ['Metadata/Slic3r_PE.config']) == 'prusaslicer'
    assert model_facts.slicer_from_text('', ['Metadata/project_settings.config', 'Metadata/plate_1.json']) == 'bambustudio'
    assert model_facts.slicer_from_text('Fusion360') == ''


def test_slicer_of_3mf_reads_application_tag(tmp_path):
    p = tmp_path / 'a.3mf'
    with zipfile.ZipFile(p, 'w') as z:
        z.writestr('3D/3dmodel.model', '<model><metadata name="Application">BambuStudio-02.00</metadata></model>')
    assert model_facts.slicer_of_3mf(str(p)) == 'bambustudio'
    assert model_facts.slicer_of_3mf(str(tmp_path / 'missing.3mf')) == ''


def test_warnings_for_colours_and_settings():
    w = model_facts.slicer_warnings('bambustudio', 3, 'prusaslicer', '.3mf')
    assert 'colors_lost' in w and 'settings_lost' in w
    assert model_facts.slicer_warnings('bambustudio', 3, 'orcaslicer', '.3mf') == []
    assert model_facts.slicer_warnings('bambustudio', 1, 'orcaslicer', '.3mf') == []
    assert model_facts.slicer_warnings('', 3, 'cura', '.3mf') == ['colors_lost']
    assert model_facts.slicer_warnings('bambustudio', 3, 'prusaslicer', '.stl') == []


def test_compute_and_index_and_attach(env):
    lib, files = env
    _stl(lib / 'a.stl', 10)
    _stl(lib / 'b.stl', 20)
    files.extend([_entry(lib / 'a.stl'), _entry(lib / 'b.stl')])
    d = model_facts.compute_file(str(lib / 'a.stl'))
    assert sorted((d['dx'], d['dy'], d['dz'])) == [10.0, 20.0, 30.0]
    assert d['n_colors'] == 1 and d['issues'] == '' and d['tris'] == 12 and d['est_seconds'] > 0
    r = model_facts.build_index(FakeJob(), 1)
    assert r['indexed'] == 2 and r['failed'] == 0
    assert model_facts.build_index(FakeJob(), 1)['unchanged'] == 2
    rows = [{'path': str(lib / 'a.stl')}, {'path': str(lib / 'zzz.stl')}]
    model_facts.attach_facts(rows, 1)
    assert rows[0]['dim_x'] == 10.0 and rows[0]['mesh_issues'] == [] and rows[0]['n_colors'] == 1
    assert 'dim_x' not in rows[1]


def test_open_mesh_is_flagged(env, tmp_path):
    trimesh = pytest.importorskip('trimesh')
    m = trimesh.creation.box(extents=(10, 10, 10))
    m.faces = m.faces[:-2]
    p = tmp_path / 'lib' / 'open.stl'
    m.export(str(p))
    assert 'not_watertight' in model_facts.compute_file(str(p))['issues'].split(',')


def test_organize_rules_use_facts():
    base = {'name': 'a', 'ext': 'stl', 'size_mb': 1, 'license_commercial': 'unknown', 'materials': [], 'printers': [], 'printed': False, 'tags': [], 'age_days': 1}
    f = dict(base, facts=True, dim_max_mm=250.0, colors=3, triangles=900000, print_hours=12.5, slicer_origin='bambustudio', mesh_issues=['not_watertight'])
    nf = dict(base, facts=False)
    for field, op, val, want in (('dim_max_mm', 'gt', '200', True), ('colors', 'lt', '2', False), ('triangles', 'gt', '500000', True),
                                 ('print_hours', 'gt', '10', True), ('slicer_origin', 'is', 'bambustudio', True), ('slicer_origin', 'is', 'cura', False),
                                 ('mesh_issues', 'is', 'yes', True)):
        assert auto_organize.matches({'field': field, 'op': op, 'value': val}, f) is want
        assert auto_organize.matches({'field': field, 'op': op, 'value': val}, nf) is False
    ok, err = auto_organize.validate_rule({'field': 'colors', 'op': 'gt', 'value': '2', 'action': 'tag', 'target': 'Multicolore'})
    assert err is None and ok['field'] == 'colors'
    assert auto_organize.validate_rule({'field': 'slicer_origin', 'op': 'is', 'value': 'inconnu', 'action': 'tag', 'target': 'x'})[1]
    assert auto_organize.validate_rule({'field': 'colors', 'op': 'gt', 'value': 'abc', 'action': 'tag', 'target': 'x'})[1]


def test_thumb_hover_preview_element_is_not_display_none():
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    html = (root / 'interface/index.html').read_text(encoding='utf-8')
    tag = html[html.index('id="thumb-hover-preview"'):].split('>', 1)[0]
    assert 'hidden' not in tag


def test_viewer_title_is_shortened_and_escaped():
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    js = (root / 'interface/script.js').read_text(encoding='utf-8')
    css = (root / 'interface/style.css').read_text(encoding='utf-8')
    assert 'viewer-title-name' in js and 'nameEl.textContent = shown' in js
    assert '.viewer-header h3 .viewer-title-name' in css and 'text-overflow: ellipsis' in css
