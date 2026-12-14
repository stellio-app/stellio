import main


def test_unc_host_paused_skips_analysis(monkeypatch):
    calls = []
    monkeypatch.setattr(main, 'analyze_3d_file', lambda *a, **k: calls.append(a) or {'x': 1})
    monkeypatch.setattr(main, 'analysis_db_get', lambda p: (None, False))
    monkeypatch.setattr(main, 'analysis_db_put', lambda *a, **k: calls.append('put'))
    monkeypatch.setattr(main, '_smb_host_is_paused', lambda p: True)
    assert main.analyze_3d_file_stored('//192.168.1.76/stl/a.3mf') is None
    assert calls == []


def test_unc_host_unreachable_gets_paused(monkeypatch):
    marked = []

    class Smb:
        @staticmethod
        def stat(*a, **k):
            raise OSError('timeout')

    monkeypatch.setattr(main, 'smbclient', Smb)
    monkeypatch.setattr(main, '_smb_host_is_paused', lambda p: False)
    monkeypatch.setattr(main, '_smb_kwargs_for_any_path', lambda p: None)
    monkeypatch.setattr(main, '_smb_host_mark_down', lambda p, e=None: marked.append(p))
    assert main._unc_host_unavailable('//192.168.1.76/stl/a.3mf') is True
    assert marked == ['//192.168.1.76/stl/a.3mf']


def test_local_path_not_concerned():
    assert main._unc_host_unavailable('/tmp/a.3mf') is False


def test_scan_status_exposes_unavailable_sources(monkeypatch):
    main._last_unreachable_sources[:] = ['omv']
    try:
        c = main.app.test_client()
        with c.session_transaction() as s:
            s['user_id'] = 1
            s['role'] = 'user'
            s['username'] = 'u'
        r = c.get('/api/scan/status')
        assert r.status_code == 200 and r.get_json()['unavailable_sources'] == ['omv']
    finally:
        main._last_unreachable_sources[:] = []
