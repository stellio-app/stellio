import importlib.util
import io
import json
import logging
import os
import re
import sqlite3
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _backup_module(tmp_path):
    m = _load('modules/backup_restore.py', 'backup_restore_t')
    m.DATA_DIR = str(tmp_path)
    m.DB_PATH = str(tmp_path / 'stellio.db')
    m.SETTINGS_FILE = str(tmp_path / 'app_settings.json')
    m.KEY_FILE = str(tmp_path / 'encryption.key')
    m.app_logger = logging.getLogger('t')
    m.invalidate_cache = lambda: None
    m._settings_cache = {}
    return m


def _make_zip(path, rows):
    db = path.parent / 'src.db'
    c = sqlite3.connect(db)
    c.execute('CREATE TABLE t (v TEXT)')
    c.executemany('INSERT INTO t VALUES (?)', [(r,) for r in rows])
    c.commit()
    c.close()
    with zipfile.ZipFile(path, 'w') as zf:
        zf.write(db, 'stellio.db')
        zf.writestr('manifest.json', json.dumps({'included': {}, 'exported_at': '2026-01-01T00:00:00'}))


def test_restore_backup_drops_stale_wal_and_keeps_wal_data_in_safety_copy(tmp_path):
    m = _backup_module(tmp_path)
    live = sqlite3.connect(m.DB_PATH)
    live.execute('PRAGMA journal_mode=WAL')
    live.execute('PRAGMA wal_autocheckpoint=0')
    live.execute('CREATE TABLE t (v TEXT)')
    live.executemany('INSERT INTO t VALUES (?)', [('live-%d' % i,) for i in range(50)])
    live.commit()
    snap = {}
    for suffix in ('', '-wal', '-shm'):
        with open(m.DB_PATH + suffix, 'rb') as fh:
            snap[suffix] = fh.read()
    live.close()
    for suffix, data in snap.items():
        with open(m.DB_PATH + suffix, 'wb') as fh:
            fh.write(data)
    assert os.path.getsize(m.DB_PATH + '-wal') > 0
    zp = tmp_path / 'b.zip'
    _make_zip(zp, ['restored'])
    result, err = m._restore_backup_zip(str(zp))
    assert err is None and result['partial'] is False
    assert not os.path.exists(m.DB_PATH + '-wal')
    assert not os.path.exists(m.DB_PATH + '-shm')
    c = sqlite3.connect(m.DB_PATH)
    assert [r[0] for r in c.execute('SELECT v FROM t')] == ['restored']
    assert c.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
    c.close()
    s = sqlite3.connect(os.path.join(result['backed_up_to'], 'stellio.db'))
    assert s.execute('SELECT COUNT(*) FROM t').fetchone()[0] == 50
    s.close()


def test_copy_db_consistent_includes_uncheckpointed_wal(tmp_path):
    m = _backup_module(tmp_path)
    live = sqlite3.connect(m.DB_PATH)
    live.execute('PRAGMA journal_mode=WAL')
    live.execute('PRAGMA wal_autocheckpoint=0')
    live.execute('CREATE TABLE t (v TEXT)')
    live.execute("INSERT INTO t VALUES ('x')")
    live.commit()
    dest = str(tmp_path / 'copy.db')
    m._copy_db_consistent(dest)
    live.close()
    c = sqlite3.connect(dest)
    assert c.execute('SELECT COUNT(*) FROM t').fetchone()[0] == 1
    c.close()


def test_aes_gcm_migration_copy_uses_sqlite_backup_api():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    i = src.index("backup = DB_PATH + '.avant-gcm'")
    block = src[i:i + 500]
    assert 'conn.backup(' in block and 'shutil.copy2(DB_PATH' not in block


def test_spoolman_normalize_url():
    m = _load('bundled_plugins/spoolman/spoolman.py', 'spoolman_t')
    assert m.normalize_url('192.168.1.5:7912') == 'http://192.168.1.5:7912'
    assert m.normalize_url(' http://x:7912/ ') == 'http://x:7912'
    assert m.normalize_url('https://s.example/') == 'https://s.example'
    assert m.normalize_url(None) == ''
    assert m.normalize_url('   ') == ''


def test_spoolman_route_invalid_url_is_not_internal_error(monkeypatch):
    m = _load('bundled_plugins/spoolman/spoolman.py', 'spoolman_t2')
    import flask
    app = flask.Flask('t')
    m.request = flask.request
    m.jsonify = flask.jsonify
    m.app_logger = logging.getLogger('t')

    class Resp:
        status_code = 200
        ok = True

        def json(self):
            raise ValueError('not json')

    def fake_get(url, **kw):
        if url.startswith('http://http:'):
            import requests
            raise requests.exceptions.InvalidURL('bad')
        return Resp()

    monkeypatch.setattr(m.requests, 'get', fake_get)
    with app.test_request_context('/api/spoolman/spools?url=192.168.1.5:7912'):
        r, code = m.api_spoolman_spools()
        assert code == 502
    with app.test_request_context('/api/spoolman/spools?url=%20'):
        r, code = m.api_spoolman_spools()
        assert code == 400


def test_js_event_handlers_escape_with_escape_js():
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    bad = re.findall(r'''on(?:click|change)="[^"]*'\$\{escapeHtml\([^}]*\}''', js)
    assert bad == []
    assert "openPhotoLightbox('${API}${p.url}', '${escapeJs(p.file_name)}')" in js
    assert "load3DModel('${escapeJs(filePath)}'" in js
    assert "openMaintenanceModal(${p.id}, '${escapeJs(p.name)}'" in js


def test_download_url_normalisation_and_error_handlers():
    sys.path.insert(0, os.path.join(ROOT, 'tests'))
    from conftest import load_from_main
    ns = load_from_main(['_normalize_download_url'], {'re': re})
    f = ns['_normalize_download_url']
    assert f('www.printables.com/model/123') == 'https://www.printables.com/model/123'
    assert f('thingiverse.com/thing:123') == 'https://thingiverse.com/thing:123'
    assert f('https://makerworld.com/fr/models/1') == 'https://makerworld.com/fr/models/1'
    assert f('  ') == '' and f(None) == ''
    assert f('C:\\Models\\a.stl') == 'C:\\Models\\a.stl'
    assert f('/home/u/a.stl') == '/home/u/a.stl'
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    i = src.index("def api_download_file():")
    body = src[i:i + 40000]
    assert '_normalize_download_url(data.get' in body
    assert 'requests.exceptions.MissingSchema' in body and 'requests.exceptions.Timeout' in body


def test_remote_access_uses_local_port_helper():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    i = src.index("def api_remote_access_toggle():")
    assert '_local_port()' in src[i:i + 900] and 'SERVER_PORT, app_logger' not in src[i:i + 900]


LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def test_changelog_134_in_all_languages_and_four_places():
    for f in ('changelog.json', os.path.join('languages', 'changelog.json')):
        d = json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
        assert d[5]['version'] == '1.3.4'
        assert set(d[5]['items']) == set(LANGS)
        for lang in LANGS:
            assert len(d[5]['items'][lang]) == 20, (f, lang)
    rel = open(os.path.join(ROOT, 'docs', 'RELEASE.md'), encoding='utf-8').read()
    assert '## Stellio v1.3.4' in rel
    notes = open(os.path.join(ROOT, 'release-notes', 'notes.txt'), encoding='utf-8').read()
    assert notes.startswith('<!--fr-->')


def test_release_notes_file_has_each_language_once_and_generator_uses_current_notes():
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import release_notes as rn
    text = open(os.path.join(ROOT, 'release-notes', 'notes.txt'), encoding='utf-8').read()
    markers = re.findall(r'^<!--\s*([a-z]{2})\s*-->\s*$', text, re.M)
    assert sorted(markers) == sorted(LANGS) and len(markers) == len(set(markers))
    sections = rn.parse(text)
    assert 'tableau de bord' in ' '.join(sections['fr']).lower() and len(sections["fr"]) == 15
    assert all(len(sections[c]) == 15 for c in LANGS)


def test_spool_duplicate_button_keys_and_logic():
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert 'openSpoolInventoryModal(null, ${s.id})' in js
    assert 'function openSpoolInventoryModal(spoolId, duplicateOfId)' in js
    assert 'spool-inv-copies' in js and 'Math.min(20' in js
    for lang in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', lang + '.json'), encoding='utf-8'))
        for k in ('spoolman.duplicate', 'spoolman.duplicate_spool', 'spoolman.copies', 'spoolman.spools_created'):
            assert d.get(k), (lang, k)
        assert '{{count}}' in d['spoolman.spools_created']


def test_plugin_store_buttons_row_wraps():
    css = open(os.path.join(ROOT, 'interface', 'style.css'), encoding='utf-8').read()
    assert '.su-store-btns { display: flex; flex-wrap: wrap;' in css
    assert '.su-store-btns { display: flex; flex-wrap: nowrap;' not in css


def _tigertag_module():
    return _load('modules/tigertag.py', 'tigertag_t')


def test_tigertag_twin_spools_are_merged_only_when_explicitly_linked():
    m = _tigertag_module()
    a = {'uid': 'AA', 'name': 'Satin Black', 'twin_tag_uid': 'bb', 'weight_available': 0}
    b = {'uid': 'BB', 'name': 'Satin Black', 'twin_tag_uid': 'AA', 'weight_available': 0}
    c = {'uid': 'CC', 'name': 'Satin Black', 'weight_available': 1000}
    kept, dropped = m._tigertag_merge_twins([a, b, c])
    assert [d['uid'] for d in kept] == ['AA', 'CC'] and dropped == 1
    kept, dropped = m._tigertag_merge_twins([{'uid': 'A1', 'name': 'x'}, {'uid': 'A2', 'name': 'x'}])
    assert len(kept) == 2 and dropped == 0
    kept, dropped = m._tigertag_merge_twins([{'uid': 'A1', 'twin': ''}, {'uid': 'A2', 'twin': 'ZZ'}, {'uid': 'A3', 'twin': True}])
    assert len(kept) == 3 and dropped == 0


def test_tigertag_diagnostic_summarises_raw_inventory(monkeypatch):
    m = _tigertag_module()
    raw = [{'uid': 'AA', 'name': 'Red', 'weight': 1000, 'weight_available': 900, 'twin_tag_uid': 'BB', 'note': 'x' * 100, 'obj': {'a': 1}},
           {'uid': 'BB', 'name': 'Red', 'weight': 1000, 'weight_available': 900}]
    monkeypatch.setattr(m, '_tigertag_fetch_inventory_raw', lambda uid: raw)
    d = m._tigertag_diagnostic(1)
    assert d['count_raw'] == 2 and d['count_after_twins'] == 1 and d['twins_dropped'] == 1
    assert d['spools'][0]['extra']['twin_tag_uid'] == 'BB' and len(d['spools'][0]['extra']["note"]) == 40
    assert 'obj' not in d['spools'][0]['extra']


def test_tigertag_groups_are_annotated_with_total_weight():
    m = _tigertag_module()
    base = {'name': 'White', 'material': 'PLA', 'vendor': 'X', 'color_name': 'White', 'color_hex': '#ffffff'}
    slots = [dict(base, source_id='A', remaining_g=1000), dict(base, source_id='B', remaining_g=138),
             dict(base, name='Red', color_hex='#ff0000', source_id='C', remaining_g=500)]
    out = m._tigertag_annotate_groups(slots)
    assert [s['group_count'] for s in out] == [2, 2, 1]
    assert out[0]['group_total_g'] == 1138 and out[1]['group_total_g'] == 1138 and out[2]['group_total_g'] == 500


def test_group_total_makes_file_printable_with_spool_change_warning():
    ns = {}
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    a = src.index('def _slot_usable_g(slot):')
    b = src.index('def _get_spool_remaining_g(')
    exec(src[a:b], ns)
    low = {'remaining_g': 138, 'group_count': 2, 'group_total_g': 1138}
    assert ns['_slot_usable_g'](low) == 1138
    assert ns['_slot_needs_spool_change'](low, 400) is True
    assert ns['_slot_needs_spool_change'](low, 100) is False
    assert ns['_slot_needs_spool_change'](low, 2000) is False
    alone = {'remaining_g': 138, 'group_count': 1, 'group_total_g': 138}
    assert ns['_slot_usable_g'](alone) == 138 and ns['_slot_needs_spool_change'](alone, 400) is False


def test_spool_change_strings_exist_in_all_languages():
    import json
    for c in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.load(open(os.path.join(ROOT, 'languages', f'{c}.json'), encoding='utf-8'))
        for k in ('preprint.spool_change', 'slicer.spool_change', 'spoolman.compat_change_title'):
            assert '{{total}}' in d[k] and '{{count}}' in d[k], (c, k)


def test_header_right_does_not_wrap_on_wide_screens():
    css = open(os.path.join(ROOT, 'interface', 'style.css'), encoding='utf-8').read()
    tail = css[css.rindex('@media (min-width: 1600px)'):]
    assert 'flex-wrap: nowrap' in tail and '.header-library-info' in tail and 'flex: 0 0 auto' in tail


def test_watchdog_logs_are_ascii_and_busy_service_gets_more_patience():
    sh = open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
    for line in sh.splitlines():
        if line.strip().startswith('log "') or ' log "' in line:
            assert all(ord(c) < 128 for c in line), line
    assert 'LIMIT=10' in sh and 'busy "$PID"' in sh and '-m 30' in sh


def test_sleep_inhibit_refused_is_remembered_and_not_retried(monkeypatch):
    import subprocess, threading, time as _time, shutil
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    a = src.index('_ES_CONTINUOUS = 0x80000000')
    b = src.index('def get_base_path():')
    calls = []

    class P:
        def poll(self):
            return 1

        def terminate(self):
            pass

    class Log:
        def info(self, m):
            calls.append(m)
        warning = info

    class FakeSub:
        DEVNULL = -3

        @staticmethod
        def Popen(*a, **k):
            calls.append('popen')
            return P()

    ns = {'sys': type('S', (), {'platform': 'linux'}), 'threading': threading, 'subprocess': FakeSub,
          'shutil': type('H', (), {'which': staticmethod(lambda n: '/bin/x')}), 'time': type('T', (), {'sleep': staticmethod(lambda s: None)}),
          'app_logger': Log()}
    exec(src[a:b], ns)
    ns['_prevent_system_sleep'](True)
    ns['_prevent_system_sleep'](False)
    ns['_prevent_system_sleep'](True)
    assert calls.count('popen') == 1 and ns['_sleep_inhibit_unavailable'] is True


def test_tigertag_refresh_error_carries_googles_reason(monkeypatch):
    import requests as rq
    m = _tigertag_module()
    m._tigertag_ensure_firebase_config = lambda: None
    m._tigertag_firebase_config = {'api_key': 'k'}

    class R:
        status_code = 400

        def json(self):
            return {'error': {'code': 400, 'message': 'TOKEN_EXPIRED'}}

    monkeypatch.setattr(m.requests, 'post', lambda *a, **k: R())
    try:
        m._tigertag_refresh_id_token('x' * 50)
        assert False
    except rq.exceptions.HTTPError as e:
        assert 'TOKEN_EXPIRED' in str(e) and 'HTTP 400' in str(e)


def _git(cwd, *args):
    import subprocess
    return subprocess.run(['git', '-c', 'user.email=a@b.c', '-c', 'user.name=t', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def test_install_script_installs_latest_tag_and_saves_local_changes(tmp_path):
    import subprocess
    sh = open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
    block = sh[sh.index('resolve_ref() {'):sh.index('ok "Code source à jour."')]
    origin = tmp_path / 'origin'
    origin.mkdir()
    _git(origin, 'init', '-q', '-b', 'main')
    (origin / 'v.txt').write_text('1.0')
    _git(origin, 'add', '.')
    _git(origin, 'commit', '-qm', 'one')
    _git(origin, 'tag', 'v1.0.0')
    (origin / 'v.txt').write_text('1.1')
    _git(origin, 'commit', '-qam', 'two')
    _git(origin, 'tag', 'v1.10.0')
    (origin / 'v.txt').write_text('main-dev')
    _git(origin, 'commit', '-qam', 'three')
    work = tmp_path / 'work'
    script = 'info(){ echo "$1"; }\nwarn(){ echo "WARN $1"; }\nerr(){ echo "ERR $1"; }\nok(){ echo "OK $1"; }\nbackup_before_update(){ GUARD_BACKUP=/nonexistent; }\nSTELLIO_REPO="%s"\nSTELLIO_REF=""\nSTELLIO_DIR="%s"\n' % (origin, work) + block
    r = subprocess.run(['bash', '-ec', script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (work / 'v.txt').read_text() == '1.1' and 'v1.10.0' in r.stdout
    (work / 'v.txt').write_text('local edit')
    r = subprocess.run(['bash', '-ec', script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (work / 'v.txt').read_text() == '1.1' and 'WARN' in r.stdout
    assert any(p.name.endswith('.patch') for p in tmp_path.glob('stellio-local-changes-*'))
    pinned = script.replace('STELLIO_REF=""', 'STELLIO_REF="v1.0.0"')
    r = subprocess.run(['bash', '-ec', pinned], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (work / 'v.txt').read_text() == '1.0'


def test_password_policy_login_ip_limit_archives_and_cookie_helpers():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    assert src.count('< MIN_PASSWORD_LENGTH') == 6 and 'MIN_PASSWORD_LENGTH = 10' in src
    assert 'len(password) < 3' not in src and 'len(new_password) < 3' not in src
    ns = {}
    a = src.index('ARCHIVE_MAX_FILES = 100_000')
    b = src.index('def safe_extract_zip(zf, target_dir):')
    exec('class UnsafeArchiveError(Exception):\n    pass\n' + src[a:b], ns)
    ns['_assert_archive_limits'](10, 1000)
    for args in ((100_001, 0), (1, 21 * 1024 ** 3)):
        try:
            ns['_assert_archive_limits'](*args)
            assert False
        except ns['UnsafeArchiveError']:
            pass
    assert "_server_bind_host" in src and "os.environ.get('STELLIO_BIND'" in src
    assert '_AutoSecureSessionInterface' in src
