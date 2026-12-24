import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return f.read()


def test_send_to_plugin_label_in_all_languages():
    for k in LANGS:
        d = json.loads(_read('languages', k + '.json'))
        assert '{{name}}' in d['actions.send_to_plugin'], k


def test_actions_menu_has_plugin_box_and_hook():
    assert 'id="ctx-plugins-box"' in _read('interface', 'index.html')
    assert 'renderFilePluginActions(filePath, fileName)' in _read('interface', 'script.js')
    suite = _read('interface', 'suite.js')
    for pid in ('gcode-viewer', 'split-color', 'paint-stock', 'mesh-cut', 'hollow-drain'):
        assert "id: '%s'" % pid in suite
    assert "classList.contains('plugin-off')" in suite
    assert 'n_colors' in suite and 'gcode_id' in suite
