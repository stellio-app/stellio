import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import time
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import update_guard as ug


def _tree(base, files):
    for rel, text in files.items():
        p = os.path.join(base, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)


def _db(path, value):
    c = sqlite3.connect(path)
    c.execute('CREATE TABLE IF NOT EXISTS t (v TEXT)')
    c.execute('DELETE FROM t')
    c.execute('INSERT INTO t VALUES (?)', (value,))
    c.commit()
    c.close()


def _val(path):
    c = sqlite3.connect(path)
    try:
        return c.execute('SELECT v FROM t').fetchone()[0]
    finally:
        c.close()


@pytest.fixture
def world(tmp_path):
    app, new, data = tmp_path / 'app', tmp_path / 'new', tmp_path / 'data'
    for d in (app, new, data):
        d.mkdir()
    _tree(str(app), {'main.py': 'V = 1\n', 'modules/a.py': 'A = 1\n', 'venv/keep.txt': 'x', 'interface/s.js': 'old'})
    _tree(str(new), {'main.py': 'V = 2\n', 'modules/a.py': 'A = 2\n', 'modules/b.py': 'B = 2\n', 'interface/s.js': 'new', '.git/x': 'no', 'venv/zz': 'no'})
    _db(str(data / 'stellio.db'), 'avant')
    return str(app), str(new), str(data)


def _apply(app, new):
    for root, dirs, files in os.walk(new):
        dirs[:] = [d for d in dirs if d not in ('.git', 'venv')]
        for f in files:
            rel = os.path.relpath(os.path.join(root, f), new)
            dest = os.path.join(app, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(os.path.join(root, f), dest)


def test_snapshot_then_rollback_restores_files_created_files_and_database(world):
    app, new, data = world
    info = ug.snapshot(app, new, data, '1.0.0', '2.0.0', os.path.join(data, 'stellio.db'))
    assert sorted(info['replaced']) == ['interface/s.js', 'main.py', 'modules/a.py'] and info['created'] == ['modules/b.py']
    ug.mark_pending(data, info)
    _apply(app, new)
    _db(os.path.join(data, 'stellio.db'), 'apres')
    assert ug.rollback(data, 'health_failed', 'cause détaillée') is True
    assert open(os.path.join(app, 'main.py')).read() == 'V = 1\n' and open(os.path.join(app, 'modules/a.py')).read() == 'A = 1\n'
    assert open(os.path.join(app, 'interface/s.js')).read() == 'old'
    assert not os.path.exists(os.path.join(app, 'modules/b.py')) and os.path.exists(os.path.join(app, 'venv/keep.txt'))
    assert _val(os.path.join(data, 'stellio.db')) == 'avant'
    assert [f for f in os.listdir(data) if f.startswith('stellio.db.failed-')]
    assert not os.path.exists(ug.pending_path(data))
    f = ug.read_failure(data)
    assert f['reason'] == 'health_failed' and f['restored'] is True and f['from_version'] == '1.0.0' and f['to_version'] == '2.0.0' and 'cause détaillée' in f['detail']
    assert ug.dismiss_failure(data) is True and ug.read_failure(data) == {}


def test_boot_check_counts_then_rolls_back_on_third_failed_start(world):
    app, new, data = world
    log = os.path.join(data, 'stellio.log')
    open(log, 'w').write('INFO ok\nTraceback (most recent call last):\n  File "main.py", line 3\nModuleNotFoundError: No module named \'xyz\'\n')
    info = ug.snapshot(app, new, data, '1.0.0', '2.0.0', os.path.join(data, 'stellio.db'))
    ug.mark_pending(data, info)
    _apply(app, new)
    assert ug.boot_check(data, '2.0.0', log) == 'counted'
    assert ug.boot_check(data, '2.0.0', log) == 'counted'
    assert ug.boot_check(data, '2.0.0', log) == 'rolled_back'
    assert open(os.path.join(app, 'main.py')).read() == 'V = 1\n'
    f = ug.read_failure(data)
    assert f['reason'] == 'boot_failed' and 'ModuleNotFoundError' in f['detail']
    assert ug.boot_check(data, '1.0.0', log) == 'none'


def test_boot_check_confirms_a_version_that_stayed_up(world):
    app, new, data = world
    info = ug.snapshot(app, new, data, '1.0.0', '2.0.0')
    ug.mark_pending(data, info)
    assert ug.boot_check(data, '2.0.0') == 'counted'
    p = ug.pending_info(data)
    p['last_boot'] = time.time() - ug.GRACE_SECONDS - 5
    ug.mark_pending(data, p)
    assert ug.boot_check(data, '2.0.0') == 'confirmed' and ug.pending_info(data) == {}
    assert not os.path.exists(info['backup_dir'])
    assert ug.confirm(data) is False


def test_confirm_deletes_the_backup_after_a_successful_update(world):
    app, new, data = world
    info = ug.snapshot(app, new, data, '1.0.0', '2.0.0', os.path.join(data, 'stellio.db'))
    ug.mark_pending(data, info)
    assert os.path.isdir(info['backup_dir'])
    assert ug.confirm(data) is True
    assert not os.path.exists(info['backup_dir']) and ug.pending_info(data) == {}
    assert os.path.isdir(app) and os.path.exists(os.path.join(data, 'stellio.db'))


def test_precheck_python_detects_syntax_errors(tmp_path):
    (tmp_path / 'ok.py').write_text('x = 1\n')
    (tmp_path / 'bad.py').write_text('def f(:\n')
    (tmp_path / 'note.txt').write_text('def f(:\n')
    errs = ug.precheck_python(str(tmp_path), ['ok.py', 'bad.py', 'note.txt'])
    assert len(errs) == 1 and errs[0].startswith('bad.py ligne 1')


def test_rollback_without_backup_reports_it(tmp_path):
    assert ug.rollback(str(tmp_path), 'unknown', 'x') is False
    assert ug.read_failure(str(tmp_path))['restored'] is False


def test_failure_file_written_with_utf8_bom_by_powershell_is_readable(tmp_path):
    with open(ug.failed_path(str(tmp_path)), 'w', encoding='utf-8-sig') as fh:
        json.dump({'reason': 'health_failed', 'detail': 'é', 'restored': True}, fh)
    assert ug.read_failure(str(tmp_path))['detail'] == 'é'


def test_old_backups_are_pruned(world):
    app, new, data = world
    for i in range(5):
        os.makedirs(os.path.join(ug.backups_root(data), f'2026010{i}-000000-x'))
    ug.snapshot(app, new, data, '1.0.0', '2.0.0')
    assert len(os.listdir(ug.backups_root(data))) == ug.KEEP_BACKUPS


class _NS:
    def __init__(self, g):
        self.__dict__['_g'] = g

    def __getattr__(self, k):
        return self._g[k]


def _patch_zip(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for k, v in files.items():
            z.writestr('Stellio-2.0.0/' + k, v)
    return buf.getvalue()


def _linux_update(monkeypatch, tmp_path, zip_files, readonly=None):
    from conftest import boot_main
    ns = boot_main(data_dir=str(tmp_path / 'data'))
    app_dir, data = tmp_path / 'appdir', str(tmp_path / 'data')
    app_dir.mkdir()
    _tree(str(app_dir), {'main.py': 'V = 1\n', 'check.py': 'C = 1\n'})
    g = ns['install_update'].__globals__
    monkeypatch.setitem(g, 'BASE_DIR', str(app_dir))
    monkeypatch.setitem(g, 'CURRENT_VERSION', '1.0.0')
    monkeypatch.setitem(g, '_cleanup_before_exit', lambda: None)
    assert g['BASE_DIR'] == str(app_dir) and g['DATA_DIR'] == data
    monkeypatch.setattr(sys, 'platform', 'linux')
    exits = []
    monkeypatch.setattr(os, '_exit', lambda c: exits.append(('exit', c)) or (_ for _ in ()).throw(RuntimeError('exit')))
    monkeypatch.setattr(os, 'execv', lambda *a: exits.append(('execv',)) or (_ for _ in ()).throw(RuntimeError('exit')))
    monkeypatch.delenv('INVOCATION_ID', raising=False)
    monkeypatch.delenv('STELLIO_LAUNCHER_EXE', raising=False)
    z = tmp_path / 'Stellio-patch-2.0.0.zip'
    z.write_bytes(_patch_zip(zip_files))
    return ns, str(app_dir), data, str(z), exits


def test_linux_update_with_a_syntax_error_is_rolled_back_with_a_cause(monkeypatch, tmp_path):
    ns, app_dir, data, z, exits = _linux_update(monkeypatch, tmp_path, {'main.py': 'def broken(:\n', 'check.py': 'C = 2\n', 'new.py': 'N = 1\n'})
    assert ns['install_update'](z) is False
    assert open(os.path.join(app_dir, 'main.py')).read() == 'V = 1\n' and open(os.path.join(app_dir, 'check.py')).read() == 'C = 1\n'
    assert not os.path.exists(os.path.join(app_dir, 'new.py')) and not exits
    f = ug.read_failure(data)
    assert f['reason'] == 'syntax_error' and 'main.py' in f['detail'] and f['restored'] is True and f['to_version'] == '2.0.0'
    assert ug.pending_info(data) == {}


def test_linux_update_with_failed_copy_is_rolled_back(monkeypatch, tmp_path):
    ns, app_dir, data, z, exits = _linux_update(monkeypatch, tmp_path, {'main.py': 'V = 2\n', 'check.py': 'C = 2\n'})
    import shutil as sh
    real = sh.copy2

    def flaky(src, dst, *a, **k):
        if os.path.basename(dst) == 'check.py' and os.path.dirname(dst) == app_dir:
            raise PermissionError('Permission denied')
        return real(src, dst, *a, **k)

    monkeypatch.setattr(sh, 'copy2', flaky)
    assert ns['install_update'](z) is False
    assert open(os.path.join(app_dir, 'main.py')).read() == 'V = 1\n'
    f = ug.read_failure(data)
    assert f['reason'] == 'copy_failed' and 'Permission denied' in f['detail'] and not exits


def test_linux_update_success_keeps_a_pending_marker_until_confirmed(monkeypatch, tmp_path):
    ns, app_dir, data, z, exits = _linux_update(monkeypatch, tmp_path, {'main.py': 'V = 2\n', 'check.py': 'C = 2\n'})
    ns['install_update'](z)
    assert open(os.path.join(app_dir, 'main.py')).read() == 'V = 2\n'
    p = ug.pending_info(data)
    assert p['from_version'] == '1.0.0' and p['to_version'] == '2.0.0' and os.path.isdir(os.path.join(p['backup_dir'], 'files'))
    assert exits == [('execv',)] and ug.read_failure(data) == {}


def test_failure_routes_report_and_dismiss(stellio_app, tmp_path, monkeypatch):
    gl = stellio_app.view_functions['api_login'].__globals__
    monkeypatch.setitem(gl, 'DATA_DIR', str(tmp_path))
    main = _NS(gl)
    c = stellio_app.test_client()
    conn = main.get_db()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    conn.close()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = row['id'], 'admin', 'admin'
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    H = {'X-CSRF-Token': ck.value if ck else ''}
    first = c.get('/api/update/last-failure')
    assert first.get_json() == {'failed': False}, first.status_code
    ug.write_failure(main.DATA_DIR, 'health_failed', 'boum', '1.0.0', '2.0.0', True, 'install-pi')
    d = c.get('/api/update/last-failure').get_json()
    assert d['failed'] is True and d['reason'] == 'health_failed' and d['detail'] == 'boum'
    assert c.post('/api/update/last-failure/dismiss', json={}, headers=H).get_json() == {'success': True}
    assert c.get('/api/update/last-failure').get_json() == {'failed': False}


def test_windows_relay_batch_restores_when_health_check_fails(stellio_app):
    main = _NS(stellio_app.view_functions['api_login'].__globals__)
    info = {'backup_dir': r'C:\Users\Moi\AppData\Roaming\Stellio\update-backups\x', 'db_backup': r'C:\d\bk\stellio.db', 'db_path': r'C:\d\stellio.db', 'to_version': '2.0.0'}
    b = main._build_windows_relay_batch(r'C:\t\relay.log', 'Stellio.exe', 'xcopy /s /y a b', 'start /min "" "C:\\x\\Stellio.exe"', info, r'C:\Stellio\app', 5000, r'C:\Users\Moi\AppData\Roaming\Stellio', '1.0.0')
    assert b.endswith('\r\n') and '\n' not in b.replace('\r\n', '')
    order = [b.index(k) for k in ('xcopy /s /y a b', 'set INSTALL_RC=%errorlevel%', 'if not "%INSTALL_RC%"=="0" goto restore', 'Invoke-WebRequest', 'if errorlevel 1 goto restore', 'goto done', ':restore', 'robocopy', 'copy /y', 'update-pending.json', 'update-failed.json', ':done')]
    assert order == sorted(order)
    assert "'http://127.0.0.1:5000/api/ping'" in b and '"' + os.path.join(info['backup_dir'], 'files') + '" "C:\\Stellio\\app"' in b
    assert b.count('start /min') == 2
    plain = main._build_windows_relay_batch(r'C:\t\relay.log', 'Stellio.exe', 'xcopy a b', 'start /min "" "C:\\x\\Stellio.exe"', None, r'C:\Stellio\app', 5000, r'C:\d', '1.0.0')
    assert 'robocopy' not in plain and 'goto restore' not in plain and plain.count('start /min') == 1


def _run_unix_block(tmp_path, curl_ok):
    from conftest import boot_main
    ns = boot_main(data_dir=str(tmp_path / 'dd'))
    data = tmp_path / 'data'
    data.mkdir(exist_ok=True)
    bkdir = data / 'update-backups' / 'x-app'
    bkdir.mkdir(parents=True)
    db, bk = data / 'stellio.db', bkdir / 'stellio.db'
    db.write_text('NOUVELLE')
    bk.write_text('ANCIENNE')
    log = tmp_path / 'stellio.log'
    log.write_text('ligne 1\nTraceback "x"\\ y\nImportError: boom\n')
    marker = tmp_path / 'restored.txt'
    lines = ns['_unix_guard_check_block'](5000, str(log), str(data), str(db), str(bk), '1.0.0', '2.0.0',
                                          [f'echo restore >> {marker}'], f'echo relance >> {marker}')
    script = tmp_path / 'relay.sh'
    script.write_text('sleep() { :; }\n' + '\n'.join(lines) + '\n')
    bindir = tmp_path / 'bin'
    bindir.mkdir(exist_ok=True)
    (bindir / 'curl').write_text('#!/bin/bash\nexit %d\n' % (0 if curl_ok else 22))
    (bindir / 'curl').chmod(0o755)
    r = subprocess.run(['bash', str(script)], capture_output=True, text=True, env=dict(os.environ, PATH=str(bindir) + os.pathsep + os.environ['PATH']))
    return r, db, marker, data


def test_unix_relay_block_restores_database_and_reports_when_stellio_does_not_answer(tmp_path):
    r, db, marker, data = _run_unix_block(tmp_path, False)
    assert r.returncode == 0, r.stderr
    assert marker.read_text().split() == ['restore', 'relance'] and db.read_text() == 'ANCIENNE'
    assert (data / 'update-backups' / 'x-app' / 'stellio.db').exists()
    f = json.load(open(data / 'update-failed.json', encoding='utf-8'))
    assert f['reason'] == 'health_failed' and 'ImportError: boom' in f['detail'] and f['from_version'] == '1.0.0' and f['to_version'] == '2.0.0'


def test_unix_relay_block_does_nothing_when_stellio_answers(tmp_path):
    r, db, marker, data = _run_unix_block(tmp_path, True)
    assert r.returncode == 0 and not marker.exists() and db.read_text() == 'NOUVELLE' and not (data / 'update-failed.json').exists()
    assert not (data / 'update-backups' / 'x-app').exists()


def test_failure_notice_is_shown_then_dismissed_in_browser():
    import time as _t
    import _ui_env
    env = _ui_env.start(5)
    try:
        data_dir = env.ns['DATA_DIR'] if hasattr(env, 'ns') else None
        if data_dir is None:
            pytest.skip('dossier de données indisponible')
        ug.write_failure(data_dir, 'health_failed', "ModuleNotFoundError: No module named 'zzz'", '1.3.5', '1.3.6', True, 'install-pi')
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        _t.sleep(3)
        pg.evaluate('() => UpdateManager.checkUpdateFailure()')
        _t.sleep(1.5)
        assert pg.locator('#update-failure-overlay').is_visible()
        txt = pg.locator('#update-failure-overlay').inner_text()
        assert '1.3.5' in txt and 'zzz' in txt
        pg.click('#update-failure-ok')
        _t.sleep(1)
        assert pg.locator('#update-failure-overlay').count() == 0
        assert ug.read_failure(data_dir) == {}
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()


def test_timelapse_button_and_printer_option_depend_on_the_plugin():
    import re
    html = open(os.path.join(ROOT, 'interface', 'index.html'), encoding='utf-8').read()
    btn = re.search(r'<button[^>]*onclick="openTimelapseModal\(\)"[^>]*>', html).group(0)
    assert 'data-host-plugin="timelapse"' in btn
    assert 'id="group-timelapse" data-host-plugin="timelapse"' in html
    for needle in ('id="dashboard-widget-timelapses"', 'data-page="timelapses"', 'id="page-timelapses"'):
        line = [ln for ln in html.splitlines() if needle in ln][0]
        assert 'data-host-plugin="timelapse"' in line


def test_quick_relaunches_after_a_ready_start_do_not_roll_back(world):
    app, new, data = world
    info = ug.snapshot(app, new, data, '1.0.0', '2.0.0')
    ug.mark_pending(data, info)
    assert ug.boot_check(data, '2.0.0') == 'counted'
    assert ug.mark_ready(data) is True
    assert ug.boot_check(data, '2.0.0') == 'confirmed'
    assert ug.pending_info(data) == {}
