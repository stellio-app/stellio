import ast
import logging
import os
import re
import sys
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WANT_FUNCS = {'_tigertag_server_extra_roots', '_tigertag_studio_platform_bases', '_tigertag_studio_candidate_roots', '_tigertag_studio_scan_tokens'}
WANT_VARS = {'_TIGERTAG_STUDIO_TOKEN_RE', '_TIGERTAG_STUDIO_TOKEN_LOOSE_RE', '_TIGERTAG_STUDIO_MAX_FILE_SIZE', 'TIGERTAG_STUDIO_EXTRA_ROOT_MAX_FILES',
             '_TIGERTAG_STUDIO_MIN_TOKEN_LEN', '_TIGERTAG_STUDIO_UTF16_MARKER', '_TIGERTAG_STUDIO_SKIP_DIRS', '_TIGERTAG_STUDIO_SKIP_EXT'}
TOKEN = 'A' * 24 + 'm4c-t0ken_' + 'B' * 20


def _ns(platform, home, monkeypatch):
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    tree = ast.parse(src)
    keep = []
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in WANT_FUNCS:
            keep.append(n)
        elif isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in WANT_VARS for t in n.targets):
            keep.append(n)
    mod = ast.Module(body=keep, type_ignores=[])
    fake_sys = types.SimpleNamespace(platform=platform)
    ns = {'os': os, 're': re, 'sys': fake_sys, 'app_logger': logging.getLogger('t'), 'IS_SERVER_EDITION': False,
          'load_settings': lambda: {}}
    exec(compile(mod, 'main_extract', 'exec'), ns)
    monkeypatch.setenv('HOME', str(home))
    monkeypatch.setenv('USERPROFILE', str(home))
    monkeypatch.delenv('APPDATA', raising=False)
    monkeypatch.delenv('LOCALAPPDATA', raising=False)
    return ns


def test_macos_application_support_is_scanned(tmp_path, monkeypatch):
    d = tmp_path / 'Library' / 'Application Support' / 'TigerTag Studio' / 'IndexedDB'
    d.mkdir(parents=True)
    (d / '000003.log').write_bytes(b'xx"refreshToken":"' + TOKEN.encode() + b'"yy')
    (tmp_path / 'Library' / 'Application Support' / 'Other App').mkdir()
    ns = _ns('darwin', tmp_path, monkeypatch)
    roots = ns['_tigertag_studio_candidate_roots']()
    assert roots == [str(tmp_path / 'Library' / 'Application Support' / 'TigerTag Studio')]
    assert ns['_tigertag_studio_scan_tokens']() == [TOKEN]


def test_macos_containers_and_loose_pattern(tmp_path, monkeypatch):
    d = tmp_path / 'Library' / 'Containers' / 'com.tigertag.studio' / 'Data'
    d.mkdir(parents=True)
    (d / 'leveldb.ldb').write_bytes(b'\x00refreshToken\x22\x00' + TOKEN.encode() + b'\x00')
    ns = _ns('darwin', tmp_path, monkeypatch)
    assert ns['_tigertag_studio_scan_tokens']() == [TOKEN]


def test_linux_config_is_scanned_and_windows_stays_unchanged(tmp_path, monkeypatch):
    d = tmp_path / '.config' / 'tigertag-studio'
    d.mkdir(parents=True)
    (d / 'Local Storage.ldb').write_bytes(b'"refreshToken":"' + TOKEN.encode() + b'"')
    ns = _ns('linux', tmp_path, monkeypatch)
    assert ns['_tigertag_studio_scan_tokens']() == [TOKEN]
    ns = _ns('win32', tmp_path, monkeypatch)
    assert ns['_tigertag_studio_candidate_roots']() == []
    assert ns['_tigertag_studio_scan_tokens']() == []


def test_windows_appdata_still_works(tmp_path, monkeypatch):
    ad = tmp_path / 'Roaming'
    d = ad / 'TigerTag Studio'
    d.mkdir(parents=True)
    (d / 'a.json').write_text('{"refreshToken":"' + TOKEN + '"}', encoding='utf-8')
    ns = _ns('win32', tmp_path, monkeypatch)
    monkeypatch.setenv('APPDATA', str(ad))
    assert ns['_tigertag_studio_scan_tokens']() == [TOKEN]


def test_message_no_longer_says_pc_only():
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    assert 'Aucune session TigerTag Studio trouvée sur cet ordinateur' in src
    assert '~/Library/Application Support' in src


def test_caches_are_skipped_and_newest_token_comes_first(tmp_path, monkeypatch):
    base = tmp_path / 'Library' / 'Application Support' / 'TigerTag Studio'
    (base / 'Cache').mkdir(parents=True)
    (base / 'Local Storage').mkdir()
    old, new = 'O' * 50, 'N' * 50
    (base / 'Cache' / 'f_000001').write_bytes(b'"refreshToken":"' + b'C' * 50 + b'"')
    (base / 'Local Storage' / 'a.log').write_bytes(b'"refreshToken":"' + old.encode() + b'" "refreshToken":"' + new.encode() + b'"')
    (base / 'Local Storage' / 'noise.bin').write_bytes(b'nothing here')
    ns = _ns('darwin', tmp_path, monkeypatch)
    assert ns['_tigertag_studio_scan_tokens']() == [new, old]


def test_short_fragments_are_not_tested_as_tokens(tmp_path, monkeypatch):
    d = tmp_path / 'Library' / 'Application Support' / 'TigerTag Studio'
    d.mkdir(parents=True)
    (d / 'x.log').write_bytes(b'refreshToken short_fragment_abcdefghijklmnopq')
    ns = _ns('darwin', tmp_path, monkeypatch)
    assert ns['_tigertag_studio_scan_tokens']() == []
