import os
import re

MAIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'main.py')


def _src():
    with open(MAIN, encoding='utf-8') as f:
        return f.read()


def test_isolation_applies_to_every_file_when_enabled():
    s = _src()
    assert 'if THUMB_ISOLATE and (heavy or THUMB_ISOLATE_ALL):' in s
    assert re.search(r"if isolated is not None:\n\s+return isolated", s)


def test_isolate_all_default_follows_platform_or_env(monkeypatch):
    s = _src()
    start = s.index('def _thumb_isolate_all_default')
    end = s.index('THUMB_ISOLATE_ALL = ', start)
    ns = {'os': os}
    exec(s[start:end], ns)
    fn = ns['_thumb_isolate_all_default']
    monkeypatch.setenv('STELLIO_THUMB_ISOLATE_ALL', '1')
    assert fn() is True
    monkeypatch.setenv('STELLIO_THUMB_ISOLATE_ALL', '0')
    assert fn() is False
    monkeypatch.delenv('STELLIO_THUMB_ISOLATE_ALL')

    ns['sys'] = type('S', (), {'platform': 'linux'})
    assert fn() is True
    ns['sys'] = type('S', (), {'platform': 'win32'})
    assert fn() is False
