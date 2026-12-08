"""Explorateur de dossiers intégré : sélecteur de secours quand la fenêtre native n'existe pas (Linux, navigateur, conteneur)."""
import os
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    ns = boot_main()
    ns['app'].config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    if not row:
        conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
        conn.commit()
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
    conn.close()
    return ns, row['id']


def _client(ns, uid, role='admin'):
    c = ns['app'].test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, role, role
    return c


def test_fs_browse_lists_folders_and_filters_files(srv, tmp_path):
    ns, uid = srv
    c = _client(ns, uid)
    (tmp_path / 'Modeles').mkdir()
    (tmp_path / 'alpha').mkdir()
    (tmp_path / '.cache').mkdir()
    (tmp_path / 'a.stl').write_bytes(b'x')
    (tmp_path / 'notes.txt').write_bytes(b'x')
    j = c.get('/api/fs/browse', query_string={'path': str(tmp_path)}).get_json()
    assert [d['name'] for d in j['dirs']] == ['alpha', 'Modeles'] and j['files'] == [] and j['path'] == str(tmp_path)
    assert j['parent'] == os.path.dirname(str(tmp_path)) and j['shortcuts']
    j = c.get('/api/fs/browse', query_string={'path': str(tmp_path), 'files': '1', 'hidden': '1'}).get_json()
    assert [d['name'] for d in j['dirs']] == ['.cache', 'alpha', 'Modeles'] and [f['name'] for f in j['files']] == ['a.stl']
    j = c.get('/api/fs/browse').get_json()                      # sans chemin : dossier personnel
    assert j['path'] == os.path.abspath(os.path.expanduser('~'))


def test_fs_browse_errors_and_access_rules(srv, tmp_path):
    ns, uid = srv
    c = _client(ns, uid)
    r = c.get('/api/fs/browse', query_string={'path': str(tmp_path / 'absent')})
    assert r.status_code == 404 and r.get_json()['error']
    assert ns['app'].test_client().get('/api/fs/browse').status_code == 401
    conn = ns['get_db']()
    conn.execute("INSERT OR IGNORE INTO users (username, password_hash, role, owner_id) VALUES ('invite_fs', 'x', 'viewer', ?)", (uid,))
    conn.commit()
    vid = conn.execute("SELECT id FROM users WHERE username = 'invite_fs'").fetchone()['id']
    conn.close()
    cv = _client(ns, uid)
    with cv.session_transaction() as s:
        s['role'], s['viewer_id'] = 'viewer', vid
    try:
        assert cv.get('/api/fs/browse').status_code == 403
    finally:                                   # ne laisse aucune trace dans la base partagée par les autres modules de test
        conn = ns['get_db']()
        conn.execute("DELETE FROM users WHERE username = 'invite_fs'")
        conn.commit()
        conn.close()
    if os.name != 'nt' and os.geteuid() != 0:
        d = tmp_path / 'ferme'
        d.mkdir()
        d.chmod(0)
        try:
            assert c.get('/api/fs/browse', query_string={'path': str(d)}).status_code == 403
        finally:
            d.chmod(0o755)


def test_viewer_prefix_and_ui_wiring():
    assert "'/api/fs'" in open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert 'window.stellioPickPath' in js and '/api/fs/browse' in js
    for lang in ('fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh'):
        t = open(os.path.join(ROOT, 'languages', f'{lang}.json'), encoding='utf-8').read()
        assert '"fs.choose"' in t and '"fs.title_files"' in t, lang
