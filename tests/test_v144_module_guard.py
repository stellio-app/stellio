import os
import sys
import types

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, ROOT)
import check_deps  # noqa: E402


def _src(name):
    return open(os.path.join(ROOT, name), encoding='utf-8').read()


def test_deep_check_accepts_a_tuple_of_attributes_and_names_the_missing_one():
    fake = types.ModuleType('fake_guard_mod')
    fake.Manifold = object
    sys.modules['fake_guard_mod'] = fake
    try:
        ok, why = check_deps.deep_check_module('fake_guard_mod', ('Manifold', 'Mesh'))
        assert not ok and "'Mesh'" in why and 'incompatible' in why and 'mauvais paquet' not in why
        fake.Mesh = object
        assert check_deps.deep_check_module('fake_guard_mod', ('Manifold', 'Mesh')) == (True, None)
    finally:
        sys.modules.pop('fake_guard_mod', None)


def test_required_modules_probe_every_api_used_by_bigprint():
    by_name = {m[0]: m for m in check_deps.REQUIRED_MODULES}
    assert set(by_name['manifold3d'][2]) >= {'Manifold', 'CrossSection', 'Mesh', 'OpType'}
    assert by_name['scipy.spatial'][2] == 'cKDTree'
    assert by_name['skimage.measure'][2] == 'marching_cubes'


def test_installed_versions_reads_metadata_without_importing():
    v = check_deps.installed_versions([('nonexistent_pkg_zz', 'nonexistent-pkg-zz', None, None), ('x', 'pip', None, None)])
    assert v['nonexistent-pkg-zz'] is None and v['pip']


def test_startup_stamp_depends_on_package_versions_and_is_renewed_daily():
    src = _src('main.py')
    assert 'importlib.metadata' in src and 'sorted(versions.items()' in src
    assert '_MODULE_CHECK_MAX_AGE = 86400' in src
    assert src.count('("Manifold", "CrossSection", "Mesh", "OpType")') >= 1


def test_plugin_load_failures_are_recorded_and_shown():
    from modules import plugin_host as ph
    ph._FAILED['zz'] = 'ImportError: x'
    try:
        assert ph.load_error('zz') == 'ImportError: x' and ph.load_error('absent') == ''
    finally:
        ph._FAILED.pop('zz', None)
    assert 'load_error' in _src('modules/plugins.py') and 'load_error' in _src('interface/suite.js') and 'load_error' in _src('interface/script.js')
