import ast
import os
import sys
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _src(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def _load_slicer_profiles(monkeypatch, platform, home):
    import importlib.util
    spec = importlib.util.spec_from_file_location('sp_t', os.path.join(ROOT, 'modules', 'slicer_profiles.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.sys = types.SimpleNamespace(platform=platform)
    monkeypatch.setenv('HOME', str(home))
    monkeypatch.delenv('APPDATA', raising=False)
    return m


def test_slicer_profile_bases_on_macos_and_linux(tmp_path, monkeypatch):
    (tmp_path / 'Library' / 'Application Support').mkdir(parents=True)
    m = _load_slicer_profiles(monkeypatch, 'darwin', tmp_path)
    assert m._slicer_config_bases() == [str(tmp_path / 'Library' / 'Application Support')]
    (tmp_path / '.config').mkdir()
    m = _load_slicer_profiles(monkeypatch, 'linux', tmp_path)
    assert m._slicer_config_bases() == [str(tmp_path / '.config')]


def test_slicer_profile_bases_on_windows_use_appdata(tmp_path, monkeypatch):
    m = _load_slicer_profiles(monkeypatch, 'win32', tmp_path)
    monkeypatch.setenv('APPDATA', str(tmp_path))
    assert m._slicer_config_bases() == [str(tmp_path)]


def test_versioned_dirs_do_not_hardcode_backslashes():
    m = ast.parse(_src('modules', 'slicer_profiles.py'))
    for n in ast.walk(m):
        if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'SLICER_VERSIONED_USER_DIRS' for t in n.targets):
            assert '\\\\' not in ast.unparse(n)
            return
    raise AssertionError('SLICER_VERSIONED_USER_DIRS introuvable')


def test_mac_orca_profiles_are_imported_from_application_support(tmp_path, monkeypatch):
    base = tmp_path / 'Library' / 'Application Support' / 'OrcaSlicer' / 'user' / '1234567' / 'filament'
    base.mkdir(parents=True)
    (base / 'My PLA.json').write_text('{"name": "My PLA", "type": "filament"}', encoding='utf-8')
    m = _load_slicer_profiles(monkeypatch, 'darwin', tmp_path)
    seen = []
    m._scan_dir_for_profiles = lambda d, *a, **k: seen.append(d)
    m._scan_versioned_user_dir = lambda b, *a, **k: seen.append(b)
    m._scan_creality_print_dir = lambda *a, **k: None
    m._get_profiles_watch_dir = lambda: ''
    m.SLICER_SUBDIR_TYPE_HINTS = {}
    m.app_logger = types.SimpleNamespace(debug=lambda *a, **k: None, info=lambda *a, **k: None)
    m._autodetect_new_slicer_profiles([], 1)
    assert str(tmp_path / 'Library' / 'Application Support' / 'OrcaSlicer' / 'user') in seen


def test_macos_path_ollama_and_language_fixes_present():
    main = _src('main.py')
    assert "sys.platform == 'darwin'" in main and '/opt/homebrew/bin' in main
    assert '/Applications/Ollama.app/Contents/Resources/ollama' in main
    assert "'defaults', 'read', '-g', 'AppleLanguages'" in main
    assert '_xml_escape(str(a))' in main
    assert 'Apple Silicon' in _src('bundled_plugins', 'ai-ollama', 'ai_ollama.py')


def test_macos_language_parser():
    import re
    import subprocess
    tree = ast.parse(_src('main.py'))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '_macos_ui_lang')
    out = '(\n    "fr-FR",\n    "en-FR"\n)\n'
    fake = types.SimpleNamespace(run=lambda *a, **k: types.SimpleNamespace(stdout=out))
    ns = {'subprocess': fake, 're': re, '_SUPPORTED_UI_LANGS': {'fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh'}}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), 'x', 'exec'), ns)
    assert ns['_macos_ui_lang']() == 'fr'
    out = '(\n    "zh-Hans-CN",\n    "en-CN"\n)\n'
    assert ns['_macos_ui_lang']() == 'zh'
    out = '(\n    "ko-KR",\n    "ja-JP"\n)\n'
    assert ns['_macos_ui_lang']() == 'ja'
