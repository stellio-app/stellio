from modules import plugins


def _m(**kw):
    base = {'id': 'demo-x', 'name': 'Demo', 'api': 1, 'version': '1.0.1', 'entry': 'main.py', 'permissions': []}
    base.update(kw)
    return base


def test_homepage_https_conserve():
    m, err = plugins.validate_manifest(_m(homepage='https://github.com/stellio-app/stellio-plugins/tree/main/plugins/svg-print'))
    assert err is None
    assert m['homepage'].startswith('https://github.com/')


def test_homepage_non_https_ignore():
    for bad in ('http://exemple.org/x', 'javascript:alert(1)', 'https://a.b/"onclick=x', ''):
        m, err = plugins.validate_manifest(_m(homepage=bad))
        assert err is None
        assert 'homepage' not in m
