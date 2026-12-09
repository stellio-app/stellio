"""Stellio 1.3.2 : l'installateur Windows ne doit pas écrire dans les dossiers « tous les utilisateurs » en mode utilisateur simple."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _iss():
    return open(os.path.join(ROOT, 'packaging', 'stellio-setup.iss'), encoding='utf-8-sig').read()


def test_shortcuts_follow_install_mode():
    s = _iss()
    assert '{commonprograms}' not in s and '{commondesktop}' not in s
    assert s.count('{autoprograms}') == 2 and s.count('{autodesktop}') == 1


def test_default_dir_depends_on_privileges():
    s = _iss()
    assert 'DefaultDirName={code:DefaultAppDir}' in s
    assert 'function DefaultAppDir' in s and "{localappdata}" in s and 'IsAdminInstallMode' in s
    assert 'Permissions: users-full; Check: IsAdminInstallMode' in s


def test_progress_banner_hides_zero_over_zero():
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert "(data.total ? `${data.files_with_thumb}/${data.total}`" in js
