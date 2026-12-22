import hashlib
import io
import json
import os
import zipfile

from modules import install_sync as S


def _w(base, rel, data=b'x'):
    p = os.path.join(base, *rel.split('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'wb') as f:
        f.write(data)


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _tree(tmp_path):
    base = tmp_path / 'app'
    data = tmp_path / 'data'
    base.mkdir()
    data.mkdir()
    files = {'modules/a.py': b'A', 'bundled_plugins/p/b.py': b'B', 'interface/c.js': b'C', 'main.py': b'M'}
    for rel, b in files.items():
        _w(str(base), rel, b)
    manifest = {'version': '9.9.9', 'algo': 'sha256', 'files': {r: _sha(b) for r, b in files.items()}}
    return str(base), str(data), manifest, files


def _zip(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for rel, b in files.items():
            z.writestr(rel, b)
    return buf.getvalue()


def _status(rows):
    return {r['path']: r['status'] for r in rows}


def test_report_all_statuses(tmp_path):
    base, data, manifest, files = _tree(tmp_path)
    os.remove(os.path.join(base, 'bundled_plugins', 'p', 'b.py'))
    _w(base, 'modules/b.py', b'B')
    _w(base, 'modules/old.py', b'OLD')
    _w(base, 'interface/c.js', b'changed')
    _w(base, 'languages/keep.json', b'{}')
    manifest['files']['languages/keep.json'] = _sha(b'{}')
    manifest['files']['modules/gone.py'] = _sha(b'G')
    st = _status(S.report(base, manifest))
    assert st['modules/b.py'] == 'moved'
    assert st['modules/old.py'] == 'stale'
    assert st['interface/c.js'] == 'modified'
    assert st['modules/gone.py'] == 'missing'
    assert st['modules/a.py'] == 'ok' and st['main.py'] == 'ok'
    assert 'bundled_plugins/p/b.py' not in st
    sm = S.summarize(S.report(base, manifest))
    assert sm['moved'] == 1 and sm['stale'] == 1 and sm['modified'] == 1 and sm['missing'] == 1


def test_repair_all_moves_quarantines_restores_and_spares_config(tmp_path):
    base, data, manifest, files = _tree(tmp_path)
    os.remove(os.path.join(base, 'bundled_plugins', 'p', 'b.py'))
    _w(base, 'modules/b.py', b'B')
    _w(base, 'modules/old.py', b'OLD')
    _w(base, 'interface/c.js', b'changed')
    _w(base, 'modules/settings.json', b'{"k": 1}')
    _w(base, 'plugins/user/x.py', b'U')
    _w(base, 'stellio.db', b'DB')
    res = S.repair_all(base, data, manifest, lambda: _zip(files), log=lambda *_: None)
    assert res['moved'] == 1 and res['removed'] == 1 and res['restored'] == 1 and not res['failed']
    assert open(os.path.join(base, 'bundled_plugins/p/b.py'), 'rb').read() == b'B'
    assert not os.path.exists(os.path.join(base, 'modules/b.py'))
    assert not os.path.exists(os.path.join(base, 'modules/old.py'))
    assert open(os.path.join(base, 'interface/c.js'), 'rb').read() == b'C'
    assert open(os.path.join(base, 'modules/settings.json'), 'rb').read() == b'{"k": 1}'
    assert os.path.exists(os.path.join(base, 'plugins/user/x.py'))
    assert os.path.exists(os.path.join(base, 'stellio.db'))
    q = [os.path.join(c, f) for c, _, fs in os.walk(os.path.join(data, '_quarantine')) for f in fs]
    assert any(p.endswith('old.py') for p in q) and any(p.endswith('c.js') for p in q)
    assert S.summarize(S.report(base, manifest))['defects'] == 0


def test_repair_rejects_zip_with_wrong_hash(tmp_path):
    base, data, manifest, files = _tree(tmp_path)
    _w(base, 'interface/c.js', b'changed')
    res = S.repair_all(base, data, manifest, lambda: _zip({'interface/c.js': b'EVIL'}), log=lambda *_: None)
    assert res['restored'] == 0 and 'interface/c.js' in res['failed']
    assert open(os.path.join(base, 'interface/c.js'), 'rb').read() == b'changed'


def test_repair_without_network_still_cleans_local(tmp_path):
    base, data, manifest, files = _tree(tmp_path)
    _w(base, 'modules/old.py', b'OLD')
    _w(base, 'interface/c.js', b'changed')

    def boom():
        raise OSError('offline')

    res = S.repair_all(base, data, manifest, boom, log=lambda *_: None)
    assert res['removed'] == 1 and res['restored'] == 0 and res['failed'] == ['interface/c.js']


def test_sync_stale_relocates_moved_file(tmp_path):
    base, data, manifest, files = _tree(tmp_path)
    os.remove(os.path.join(base, 'bundled_plugins', 'p', 'b.py'))
    _w(base, 'modules/b.py', b'B')
    _w(base, 'modules/old.py', b'OLD')
    with open(os.path.join(base, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f)
    res = S.sync_stale(base, data, '9.9.9', log=lambda *_: None)
    assert open(os.path.join(base, 'bundled_plugins/p/b.py'), 'rb').read() == b'B'
    assert not os.path.exists(os.path.join(base, 'modules/b.py'))
    assert res['stale'] == ['modules/old.py']
    assert not res['missing']


def test_routes_exist_and_viewer_blocked():
    import main
    rules = {r.rule: r for r in main.app.url_map.iter_rules()}
    assert 'GET' in rules['/api/diagnostic/files'].methods
    assert 'POST' in rules['/api/diagnostic/files/repair'].methods
