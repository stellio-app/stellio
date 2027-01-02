"""Stellio 1.2.6 : notes qui suivent le fichier, premier affichage par page, module thumb_recent."""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tests'))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


@pytest.fixture(scope='module')
def real():
    from conftest import boot_main
    return boot_main()


def _note(real, uid, path, body):
    conn = real['get_db']()
    try:
        conn.execute("INSERT OR REPLACE INTO model_notes (user_id, file_path, body, updated) VALUES (?, ?, ?, 1)", (uid, path, body))
        conn.commit()
    finally:
        conn.close()


def _get(real, uid, path):
    conn = real['get_db']()
    try:
        r = conn.execute("SELECT body FROM model_notes WHERE user_id = ? AND file_path = ?", (uid, path)).fetchone()
        return r['body'] if r else None
    finally:
        conn.close()


def test_notes_follow_rename(real):
    _note(real, 9001, '/lib/a.stl', 'notice')
    real['_follow_model_notes']('/lib/a.stl', '/lib/b.stl')
    assert _get(real, 9001, '/lib/a.stl') is None and _get(real, 9001, '/lib/b.stl') == 'notice'


def test_notes_follow_windows_paths(real):
    _note(real, 9002, 'C:\\lib\\a.stl', 'win')
    real['_follow_model_notes']('C:\\lib\\a.stl', 'C:\\lib\\sub\\a.stl')
    assert _get(real, 9002, 'C:\\lib\\a.stl') is None and _get(real, 9002, 'C:/lib/sub/a.stl') == 'win'


def test_notes_follow_is_safe(real):
    real['_follow_model_notes']('', '/x')
    real['_follow_model_notes']('/same', '/same')
    real['_follow_model_notes']('/absent', '/other')


def test_first_page_in_script_and_bigprint_header():
    s = _read('interface/script.js')
    assert 'FIRST_PAGE_SIZE' in s and 'limit=${FIRST_PAGE_SIZE}&offset=0' in s
    m = _read('main.py')
    i = m.index("'total': len(_sel)")
    assert "X-Bigprint-Count" in m[i:i + 700]


def test_thumb_recent_module_present():
    assert os.path.exists(os.path.join(ROOT, 'modules', 'thumb_recent.py'))


def test_changelog_and_version_126():
    assert 'CURRENT_VERSION = "1.5.2"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[26]['version'] == '1.2.6' and set(d[24]['items']) == set(LANGS)
        assert len({len(v) for v in d[23]['items'].values()}) == 1
    assert "versionName \'1.5.2\'" in _read('apk-src/app/build.gradle')
    mgr = os.path.join(ROOT, 'tools', 'stellio_manager.bat')
    if os.path.exists(mgr):
        assert b'\r\n' in open(mgr, 'rb').read()
