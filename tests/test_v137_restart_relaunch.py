import ntpath
import sys

import main


def test_relance_desktop_exige_exe_existant(monkeypatch, tmp_path):
    exe = tmp_path / 'Stellio.exe'
    exe.write_text('x')
    monkeypatch.delenv('INVOCATION_ID', raising=False)
    monkeypatch.setattr(main.os.path, 'exists', lambda p: p == str(exe))
    monkeypatch.setenv('STELLIO_LAUNCHER_EXE', str(exe))
    assert main._desktop_relaunch_command() == [str(exe)]


def test_relance_desktop_pas_sous_systemd(monkeypatch, tmp_path):
    exe = tmp_path / 'Stellio'
    exe.write_text('x')
    monkeypatch.setenv('INVOCATION_ID', 'abc')
    monkeypatch.setenv('STELLIO_LAUNCHER_EXE', str(exe))
    assert main._desktop_relaunch_command() is None


def test_relance_sources_non_gelees_sans_lanceur(monkeypatch):
    monkeypatch.delenv('INVOCATION_ID', raising=False)
    monkeypatch.delenv('STELLIO_LAUNCHER_EXE', raising=False)
    monkeypatch.delenv('APPIMAGE', raising=False)
    monkeypatch.setattr(main.os.path, 'exists', lambda p: False)
    monkeypatch.setattr(sys, 'frozen', False, raising=False)
    assert main._desktop_relaunch_command() is None


def test_spawn_unix_nettoie_env_pyinstaller(monkeypatch):
    seen = {}

    class P:
        def __init__(self, *a, **k):
            seen['a'] = a
            seen['k'] = k

    monkeypatch.setattr(main.subprocess, 'Popen', P)
    monkeypatch.setattr(main.os, 'name', 'posix')
    monkeypatch.setenv('_MEIPASS2', '/tmp/x')
    assert main._spawn_delayed_relaunch('/opt/Stellio') is True
    assert '_MEIPASS2' not in seen['k']['env']
    assert seen['a'][0][-1] == '/opt/Stellio'


def test_relance_sources_relance_le_script(monkeypatch, tmp_path):
    script = tmp_path / 'main.py'
    script.write_text('x')
    monkeypatch.delenv('INVOCATION_ID', raising=False)
    monkeypatch.delenv('STELLIO_LAUNCHER_EXE', raising=False)
    monkeypatch.delenv('APPIMAGE', raising=False)
    monkeypatch.setattr(sys, 'frozen', False, raising=False)
    monkeypatch.setattr(main.os.path, 'exists', lambda p: p in (str(script), sys.executable))
    monkeypatch.setattr(sys, 'argv', [str(script), '--x'])
    assert main._desktop_relaunch_command() == [sys.executable, str(script), '--x']


def test_quit_restart_sans_lanceur_reste_ouvert(monkeypatch):
    monkeypatch.setattr(main, '_desktop_relaunch_command', lambda: None)
    exits = []
    monkeypatch.setattr(main.os, '_exit', lambda c: exits.append(c))
    with main.app.test_request_context('/api/app/quit', method='POST', json={'restart': True}):
        fn = main.api_quit_app
        fn = getattr(fn, '__wrapped__', fn)
        resp, code = fn()
    assert code == 200
    assert resp.get_json()['manual_restart'] is True
    assert exits == []


def test_spawn_windows_commande_unique_sans_guillemets_echappes(monkeypatch):
    seen = {}

    class P:
        def __init__(self, *a, **k):
            seen['a'] = a
            seen['k'] = k

    monkeypatch.setattr(main.subprocess, 'Popen', P)
    monkeypatch.setattr(main.os, 'name', 'nt')
    monkeypatch.setattr(main.os.path, 'dirname', ntpath.dirname)
    monkeypatch.setenv('_MEIPASS2', 'C:\\x')
    exe = 'C:\\Program Files\\Stellio\\Stellio.exe'
    assert main._spawn_delayed_relaunch([exe]) is True
    line = seen['a'][0]
    assert isinstance(line, str)
    assert line.startswith('cmd /d /s /c "') and line.endswith('"')
    assert '\\"' not in line
    assert 'start "" /D "C:\\Program Files\\Stellio" "' + exe + '"' in line
    assert '_MEIPASS2' not in seen['k']['env']
