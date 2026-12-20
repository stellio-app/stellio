import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, ROOT)
from modules import plugin_host  # noqa: E402


def test_purge_removes_files_of_the_old_core_bigprint(tmp_path):
    base = tmp_path
    (base / 'modules').mkdir()
    (base / 'interface').mkdir()
    (base / 'bigprint').mkdir()
    for rel in ('modules/bigprint_tool.py', 'modules/bigprint_i18n.py', 'interface/bigprint.js', 'bigprint/gui.py', 'modules/other.py'):
        (base / rel).write_text('x', encoding='utf-8')
    gone = plugin_host.purge_stale_files(str(base))
    assert set(gone) == {'modules/bigprint_tool.py', 'modules/bigprint_i18n.py', 'interface/bigprint.js', 'bigprint'}
    assert (base / 'modules' / 'other.py').exists() and not (base / 'bigprint').exists()
    assert plugin_host.purge_stale_files(str(base)) == []


def test_purge_ignores_anything_inside_the_bundled_plugins_folder(tmp_path, monkeypatch):
    bundled = tmp_path / 'bundled_plugins'
    (bundled / 'bigprint' / 'bigprint').mkdir(parents=True)
    (bundled / 'bigprint' / 'plugin.json').write_text('{}', encoding='utf-8')
    (bundled / 'bigprint' / 'bigprint' / 'gui.py').write_text('x', encoding='utf-8')
    monkeypatch.setattr(plugin_host, 'BUNDLED_DIR', str(bundled))
    assert plugin_host.purge_stale_files(str(bundled / 'bigprint')) == []
    assert (bundled / 'bigprint' / 'bigprint' / 'gui.py').exists()


def test_bundled_module_wins_over_a_stale_copy_in_modules(tmp_path):
    plug = tmp_path / 'plug'
    plug.mkdir()
    (plug / 'zz_stale_probe.py').write_text("WHO = 'plugin'\n", encoding='utf-8')
    sys.modules.pop('modules.zz_stale_probe', None)
    mod = plugin_host._import_bundled('zz_stale_probe', str(plug))
    try:
        assert mod.WHO == 'plugin' and sys.modules['modules.zz_stale_probe'] is mod
        assert plugin_host._import_bundled('zz_stale_probe', str(plug)) is mod
    finally:
        sys.modules.pop('modules.zz_stale_probe', None)
