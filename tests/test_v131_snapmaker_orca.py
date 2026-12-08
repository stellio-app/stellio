"""Snapmaker Orca : slicer à part entière (détection, famille de profils, listes de choix)."""
import os
import re
import tempfile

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
    c = ns['_SLICER_CANDIDATES']['snapmakerorca']
    assert c['name'] == 'Snapmaker Orca' and c['win'][0] and c['mac'] and c['linux'] and c['appimage']
    assert ns['SLICER_ID_TO_DEFAULT_VALUE']['snapmakerorca'] == 'snapmaker-orca.exe'
    assert 'snapmakerorca' in ns['_SLICER_LOAD_SETTINGS_FAMILIES']
    assert ns['_slicer_reads_cad_natively']('Snapmaker Orca', 'C:/Program Files/Snapmaker_Orca/snapmaker-orca.exe')
    html = _read('interface/index.html')
    assert '<option value="snapmaker-orca.exe">Snapmaker Orca</option>' in html and '<option value="snapmakerorca">Snapmaker Orca</option>' in html
    assert 'snapmakerorca' in _read('modules/slicer_profiles.py') and 'Snapmaker_Orca' in _read('modules/slicer_profiles.py')


def test_family_resolution(ns):
    f = ns['_resolve_slicer_family']
    assert f('C:/Program Files/Snapmaker_Orca/snapmaker-orca.exe', 'snapmaker-orca.exe') == 'snapmakerorca'
    assert f('/home/u/Applications/Snapmaker_Orca_Linux_V2.3.1.AppImage', 'snapmaker-orca.exe') == 'snapmakerorca'
    assert f('/usr/bin/snapmaker-orca', 'snapmaker-orca.exe') == 'snapmakerorca'
    assert f('/usr/bin/orca-slicer', None) == 'orcaslicer'          # avant : aucune famille sous Linux
    assert f('C:/x/orca-slicer.exe', None) == 'orcaslicer'
    assert f('C:/x/inconnu.exe', None) is None


def test_orca_profiles_fit_snapmaker_but_not_the_reverse(ns):
    fit = ns['_profile_fits_family']
    assert fit('orcaslicer', 'snapmakerorca') and fit('snapmakerorca', 'snapmakerorca') and fit('', 'snapmakerorca') and fit('x', None)
    assert not fit('bambustudio', 'snapmakerorca') and not fit('snapmakerorca', 'orcaslicer') and not fit('prusaslicer', 'orcaslicer')


def test_appimage_found_on_linux(ns, tmp_path, monkeypatch):
    if os.name == 'nt':
        pytest.skip('AppImage : Linux seulement')
    import sys
    monkeypatch.setattr(sys, 'platform', 'linux')
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('PATH', str(tmp_path / 'vide'))
    assert ns['locate_slicer_by_id']('snapmakerorca') is None
    d = tmp_path / 'Applications'
    d.mkdir()
    f = d / 'Snapmaker_Orca_Linux_V2.3.1.AppImage'
    f.write_bytes(b'x')
    assert ns['locate_slicer_by_id']('snapmakerorca') is None        # pas exécutable : ignoré
    f.chmod(0o755)
    assert ns['locate_slicer_by_id']('snapmakerorca') == str(f)
    assert any(s['id'] == 'snapmakerorca' for s in ns['detect_installed_slicers']())
