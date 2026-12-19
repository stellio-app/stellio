"""Sovol Slicer : slicer à part entière, de la famille Orca (détection, profils, listes de choix)."""
import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


@pytest.fixture(scope='module')
def ns():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    return boot_main()


def test_registered_everywhere(ns):
    c = ns['_SLICER_CANDIDATES']['sovolslicer']
    assert c['name'] == 'Sovol Slicer' and c['win'][0] and c['mac'] and c['linux'] and c['appimage']
    assert ns['SLICER_ID_TO_DEFAULT_VALUE']['sovolslicer'] == 'sovol-slicer.exe'
    assert 'sovolslicer' in ns['_SLICER_LOAD_SETTINGS_FAMILIES']
    assert ns['_slicer_reads_cad_natively']('Sovol Slicer', 'C:/Program Files/Sovol Slicer/sovol-slicer.exe')
    html = _read('interface/index.html')
    assert '<option value="sovol-slicer.exe">Sovol Slicer</option>' in html and '<option value="sovolslicer">Sovol Slicer</option>' in html
    sp = _read('modules/slicer_profiles.py')
    assert "'sovolslicer'" in sp and 'SovolSlicer' in sp and 'Sovol Slicer' in sp
    assert "sovolslicer: 'Sovol Slicer'" in _read('interface/script.js')


def test_family_resolution(ns):
    f = ns['_resolve_slicer_family']
    assert f('C:/Program Files/Sovol Slicer/sovol-slicer.exe', 'sovol-slicer.exe') == 'sovolslicer'
    assert f('C:/x/SovolSlicer.exe', None) == 'sovolslicer'
    assert f('/home/u/Applications/Sovol_Slicer_Linux.AppImage', None) == 'sovolslicer'
    assert f('C:/x/orca-slicer.exe', None) == 'orcaslicer'
    assert f('C:/x/inconnu.exe', None) is None


def test_orca_profiles_fit_sovol_but_not_the_reverse(ns):
    fit = ns['_profile_fits_family']
    assert fit('orcaslicer', 'sovolslicer') and fit('sovolslicer', 'sovolslicer') and fit('', 'sovolslicer')
    assert not fit('bambustudio', 'sovolslicer') and not fit('sovolslicer', 'orcaslicer')
