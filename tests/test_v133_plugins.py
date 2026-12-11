import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs-plugins')
LANGS = ['fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh']


def _read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def _bundled_ids():
    bp = os.path.join(ROOT, 'bundled_plugins')
    return sorted(d for d in os.listdir(bp) if os.path.exists(os.path.join(bp, d, 'plugin.json')))


CATALOG = ('gcode-viewer', 'hollow-drain', 'mesh-cut', 'paint-stock', 'split-color')


def _build(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location('build_docs_t', os.path.join(ROOT, 'tools', 'build_docs.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = tmp_path / 'site'
    broken, n, _ = m.build(str(out), '/docs/')
    return m, out, broken, n


def test_site_has_application_and_plugins_parts(tmp_path):
    m, out, broken, _ = _build(tmp_path)
    assert broken == []
    ids = _bundled_ids()
    assert len(ids) == 20
    for lang in LANGS:
        for pid in list(ids) + list(CATALOG):
            assert (out / lang / ('Plugin-' + pid) / 'index.html').is_file(), (lang, pid)
        assert (out / lang / 'Plugin-Index' / 'index.html').is_file()
        assert (out / lang / 'Home' / 'index.html').is_file()
        h = (out / lang / 'Plugin-mqtt' / 'index.html').read_text(encoding='utf-8')
        assert m.P.PART[lang][0] in h and m.P.PART[lang][1] in h
        assert f'<html lang="{lang}"' in h


def test_plugin_pages_share_structure_across_languages(tmp_path):
    _m, out, _b, _n = _build(tmp_path)
    for d in sorted(os.listdir(out / 'fr')):
        if not d.startswith('Plugin-'):
            continue
        ref = (out / 'fr' / d / 'index.html').read_text(encoding='utf-8')
        art = lambda t: t[t.index('<article>'):t.index('</article>')]
        a = art(ref)
        for lang in LANGS:
            t = art((out / lang / d / 'index.html').read_text(encoding='utf-8'))
            assert t.count('<h2') == a.count('<h2') and t.count('<li>') == a.count('<li>'), (lang, d)


def test_plugin_screenshots_are_published_and_referenced(tmp_path):
    _m, out, _b, _n = _build(tmp_path)
    for lang in LANGS:
        for pid in list(_bundled_ids()) + list(CATALOG):
            t = (out / lang / ('Plugin-' + pid) / 'index.html').read_text(encoding='utf-8')
            srcs = re.findall(r'src="/docs/(assets/img/[^"]+\.png)"', t)
            assert srcs, (lang, pid)
            for sr in srcs:
                assert (out / sr).is_file(), (lang, pid, sr)


def test_plugin_pages_are_searchable(tmp_path):
    _m, out, _b, _n = _build(tmp_path)
    for lang in LANGS:
        idx = json.load(open(out / lang / 'search.json', encoding='utf-8'))
        assert any('/Plugin-mqtt/' in e['u'] for e in idx), lang


def test_translations_match_french_structure():
    import sys
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import docs_plugins_content as C
    import docs_plugins_tr as T
    for lang in LANGS:
        if lang == 'fr':
            continue
        assert set(T.TR[lang]) == set(C.PLUGINS), lang
        for pid, v in T.TR[lang].items():
            o = C.PLUGINS[pid]
            for k in ('steps', 'notes', 'intro', 'sections', 'settings'):
                assert len(v.get(k, [])) == len(o.get(k, [])), (lang, pid, k)


def test_docs_plugins_folder_is_gone():
    assert not os.path.exists(os.path.join(ROOT, 'docs-plugins'))


def test_docs_button_and_base_url_in_suite_js():
    s = _read('interface', 'suite.js')
    assert "https://stellio-app.com/docs/" in s
    assert 'pluginDocsBtn' in s and "'/Plugin-'" in s
    assert 'pluginDocsLang' in s and "PLUGIN_DOCS_LANGS" in s
    assert 'su-aligned' in s


def test_updates_badge_markup_and_script():
    h = _read('interface', 'index.html')
    assert 'id="plugins-updates-badge"' in h
    j = _read('interface', 'script.js')
    assert 'setPluginUpdatesBadge' in j and 'refreshPluginUpdatesBadge' in j


def test_aligned_css_present():
    c = _read('interface', 'style.css')
    assert '.su-plugins.su-aligned' in c
    assert 'subgrid' in c


def test_i18n_keys_in_all_languages():
    for lang in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', lang + '.json'), encoding='utf-8'))
        assert d.get('suite.docs'), lang
        assert '{{count}}' in d.get('plugins.updates_available', ''), lang


def test_changelog_133_in_all_languages():
    for f in ('changelog.json', os.path.join('languages', 'changelog.json')):
        d = json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
        e = [x for x in d if x['version'] == '1.3.3'][0]
        for lang in LANGS:
            assert len(e['items'][lang]) == 6, (f, lang)
    assert '## Stellio v1.3.3' in _read('docs', 'RELEASE.md')
    assert _read('release-notes', 'notes.txt').startswith('<!--fr-->')
