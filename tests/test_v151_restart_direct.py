import sys

import main


def _fake_popen(seen, fail_first=False):
    calls = []

    class P:
        def __init__(self, *a, **k):
            calls.append((a, k))
            if fail_first and len(calls) == 1:
                raise OSError('breakaway refusé')
            seen['a'] = a
            seen['k'] = k

    seen['calls'] = calls
    return P


def test_relance_directe_windows_attend_ancien_pid(monkeypatch):
    seen = {}
    monkeypatch.setattr(main.subprocess, 'Popen', _fake_popen(seen))
    monkeypatch.setattr(main.os, 'name', 'nt')
    monkeypatch.setattr(sys, 'frozen', True, raising=False)
    monkeypatch.setenv('_MEIPASS2', 'C:\\x')
    exe = 'C:\\Program Files\\Stellio\\Stellio.exe'
    assert main._spawn_direct_relaunch([exe]) is True
    assert seen['a'][0] == [exe]
    env = seen['k']['env']
    assert env['STELLIO_WAIT_PID'] == str(main.os.getpid())
    assert '_MEIPASS2' not in env
    assert seen['k']['cwd'] == 'C:\\Program Files\\Stellio'


def test_relance_directe_retombe_sans_breakaway(monkeypatch):
    seen = {}
    monkeypatch.setattr(main.subprocess, 'Popen', _fake_popen(seen, fail_first=True))
    monkeypatch.setattr(main.os, 'name', 'nt')
    monkeypatch.setattr(sys, 'frozen', True, raising=False)
    assert main._spawn_direct_relaunch(['C:\\Stellio\\Stellio.exe']) is True
    assert len(seen['calls']) == 2


def test_relance_directe_ignoree_hors_windows_ou_sources(monkeypatch):
    seen = {}
    monkeypatch.setattr(main.subprocess, 'Popen', _fake_popen(seen))
    monkeypatch.setattr(main.os, 'name', 'posix')
    monkeypatch.setattr(sys, 'frozen', True, raising=False)
    assert main._spawn_direct_relaunch(['/opt/Stellio']) is False
    monkeypatch.setattr(main.os, 'name', 'nt')
    monkeypatch.setattr(sys, 'frozen', False, raising=False)
    assert main._spawn_direct_relaunch(['C:\\Stellio\\Stellio.exe']) is False
    assert seen.get('calls', []) == []


def test_quit_redemarrage_direct_quitte_en_code_0(monkeypatch):
    monkeypatch.setattr(main, '_desktop_relaunch_command', lambda: ['C:\\Stellio\\Stellio.exe'])
    monkeypatch.setattr(main, '_spawn_direct_relaunch', lambda cmd: True)
    monkeypatch.setattr(main, '_spawn_delayed_relaunch', lambda cmd: (_ for _ in ()).throw(AssertionError('relais inutile')))
    monkeypatch.setattr(main, '_cleanup_before_exit', lambda: None)
    exits = []

    class Stop(Exception):
        pass

    def fake_exit(c):
        exits.append(c)
        raise Stop()

    monkeypatch.setattr(main.os, '_exit', fake_exit)
    monkeypatch.setattr(main.time, 'sleep', lambda s: None)
    started = []

    class T:
        def __init__(self, target=None, daemon=None, **k):
            self.target = target

        def start(self):
            started.append(self.target)

        def join(self, timeout=None):
            if self.target:
                self.target()

    class Timer:
        def __init__(self, *a, **k):
            pass

        def start(self):
            pass

    monkeypatch.setattr(main.threading, 'Thread', T)
    monkeypatch.setattr(main.threading, 'Timer', Timer)
    with main.app.test_request_context('/api/app/quit', method='POST', json={'restart': True}):
        fn = getattr(main.api_quit_app, '__wrapped__', main.api_quit_app)
        resp, code = fn()
    assert code == 200
    try:
        started[0]()
    except Stop:
        pass
    assert exits == [0]
