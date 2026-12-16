import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _src():
    return (ROOT / 'main.py').read_text(encoding='utf-8')


def test_inprocess_render_waits_for_window_gate():
    s = _src()
    i = s.index('def generate_thumbnail_pyrender(')
    j = s.index('def _generate_thumbnail_pyrender_impl', i)
    body = s[i:j]
    assert body.index('_thumb_ui_gate_wait()') > body.index('return isolated')
    assert body.index('_thumb_ui_gate_wait()') < body.index('result = {}')


def test_gate_is_open_off_windows_and_released_by_window_events():
    s = _src()
    assert "if sys.platform != 'win32':\n    _THUMB_UI_GATE.set()" in s
    assert 'window.events.loaded += lambda: _thumb_ui_gate_open_later(3.0)' in s
    k = s.index("PyWebView échec")
    assert '_thumb_ui_gate_open()' in s[k - 200:k]
