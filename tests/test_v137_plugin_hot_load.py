import pytest
from flask import Flask

from modules import plugin_host as ph


def _app():
    app = Flask('hot')

    @app.route('/ping')
    def ping():
        return 'ok'

    c = app.test_client()
    assert c.get('/ping').status_code == 200
    return app, c


def test_hot_load_adds_routes_after_first_request(monkeypatch):
    app, c = _app()
    monkeypatch.setattr(ph, '_LOADED', {})
    monkeypatch.setitem(ph._MAIN, 'app', app)
    monkeypatch.setitem(ph._MAIN, 'get_db', lambda: None)
    started = []

    class Mod:
        @staticmethod
        def autostart():
            started.append(1)

    def fake_load(ns):
        app.add_url_rule('/api/x/demo/hello', 'demo_hello', lambda: 'salut')
        ph._LOADED['demo'] = [Mod]
        return ['demo']

    monkeypatch.setattr(ph, 'load_enabled', fake_load)
    with pytest.raises(AssertionError):
        app.add_url_rule('/zz', 'zz', lambda: 'x')
    assert ph.hot_load('demo') is True
    assert c.get('/api/x/demo/hello').data == b'salut'
    assert started == [1]
    with pytest.raises(AssertionError):
        app.add_url_rule('/zz2', 'zz2', lambda: 'x')


def test_hot_load_failure_keeps_restart_required(monkeypatch):
    app, _c = _app()
    monkeypatch.setattr(ph, '_LOADED', {})
    monkeypatch.setitem(ph._MAIN, 'app', app)
    monkeypatch.setitem(ph._MAIN, 'get_db', lambda: None)

    def boom(ns):
        raise RuntimeError('x')

    monkeypatch.setattr(ph, 'load_enabled', boom)
    assert ph.hot_load('demo') is False
    with pytest.raises(AssertionError):
        app.add_url_rule('/zz3', 'zz3', lambda: 'x')


def test_enable_without_restart_when_hot_load_works(tmp_path, monkeypatch):
    monkeypatch.setattr(ph, '_LOADED', {})

    def fake_hot(pid):
        ph._LOADED[pid] = []
        return True

    monkeypatch.setattr(ph, 'hot_load', fake_hot)
    r = ph.set_enabled('obico', True, str(tmp_path))
    assert r == {'enabled': True, 'restart_required': False}


def test_install_asks_restart_only_for_update_of_a_loaded_plugin(monkeypatch):
    import importlib.util
    from conftest import mod_path
    spec = importlib.util.spec_from_file_location('plugins_hot_test', mod_path('plugins'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    monkeypatch.setattr(ph, '_LOADED', {'demo': []})
    host = {'id': 'demo', 'host': {'modules': ['x']}}
    assert m._install_needs_restart({'manifest': host, 'action': 'installed'}) is False
    assert m._install_needs_restart({'manifest': host, 'action': 'updated'}) is True
    assert m._install_needs_restart({'manifest': dict(host, id='other'), 'action': 'updated'}) is False
    assert m._install_needs_restart({'manifest': {'id': 'demo'}, 'action': 'updated'}) is False
