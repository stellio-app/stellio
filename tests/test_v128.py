"""Stellio 1.2.8 : règles à enchaînement ET/OU prioritaire, page Plugins du site pilotée par les fichiers de langue, budgets de poids."""
import gzip
import json
import os
import re
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


F = {'name': 'vase.stl', 'ext': 'stl', 'size_mb': 5, 'license_commercial': 'yes', 'materials': [], 'printers': [], 'printed': False, 'tags': []}


def C(v, **k):
    return dict({'field': 'name', 'op': 'contains', 'value': v}, **k)


def test_and_binds_tighter_than_or():
    from modules import auto_organize as ao
    assert ao.rule_matches(dict(C('vase'), extra=[C('zzz'), C('vase', join='or')]), F)               # A ET zzz OU vase
    assert not ao.rule_matches(dict(C('vase'), extra=[C('zzz', join='and'), C('qqq', join='or')]), F)  # (A ET zzz) OU qqq
    assert not ao.rule_matches(dict(C('zzz'), extra=[C('vase', join='or'), C('qqq', join='and')]), F)  # zzz OU (vase ET qqq)
    assert ao.rule_matches(dict(C('zzz'), extra=[C('vase', join='or'), C('stl', join='and')]), F)      # zzz OU (vase ET stl)


def test_legacy_logic_still_works():
    from modules import auto_organize as ao
    assert ao.rule_matches(dict(C('zzz'), logic='or', extra=[C('vase')]), F)
    assert not ao.rule_matches(dict(C('zzz'), logic='and', extra=[C('vase')]), F)
    assert ao.rule_matches(C('vase'), F) and not ao.rule_matches(dict(C('vase'), negate=True), F)


def test_validate_keeps_join_and_drops_bad_join():
    from modules import auto_organize as ao
    base = {'name': 'r', 'field': 'name', 'op': 'contains', 'value': 'a', 'action': 'tag', 'target': 't'}
    ok, err = ao.validate_rule(dict(base, extra=[C('b', join='or'), C('c', join='bidon')]))
    assert err is None and ok['extra'][0]['join'] == 'or' and 'join' not in ok['extra'][1]


def test_organize_ui_dynamic_rows_and_i18n():
    s = _read('interface/suite.js')
    assert 'su-oextra' in s and 'xcollect' in s and 'data-xrm' in s and 'su-of2' not in s
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, 'languages', l + '.json'), encoding='utf-8'))
        assert d['suite.org_add_cond'] and d['suite.org_remove_cond'] and d['suite.org_prio'], l


SITE = os.path.join(os.path.dirname(ROOT), 'site')


def test_plugins_page_is_language_file_driven():
    """Le site n'est pas dans le dépôt : on vérifie seulement si le dossier voisin existe (archive complète)."""
    p = os.path.join(SITE, 'plugins.html')
    if not os.path.exists(p):
        pytest.skip('site absent')
    s = open(p, encoding='utf-8').read()
    assert 'var TX' not in s and 'data-pl=' not in s
    keys = set(re.findall(r'data-i18n="plugins\.([a-z_0-9]+)"', s))
    for l in LANGS:
        d = json.load(open(os.path.join(SITE, 'assets', 'languages', l + '.json'), encoding='utf-8'))['plugins']
        assert keys <= set(d), (l, keys - set(d))


def test_size_budgets():
    """Garde-fous (1.2.8) : l'interface ne doit pas grossir sans qu'on le décide."""
    budgets = {'script.js': 1800, 'suite.js': 220, 'v113.js': 220, 'management.js': 90, 'style.css': 420, 'index.html': 620}   # Ko bruts
    gz = {'script.js': 420, 'index.html': 95}                                                                                  # Ko compressés
    for name, kb in budgets.items():
        raw = open(os.path.join(ROOT, 'interface', name), 'rb').read()
        assert len(raw) / 1024 <= kb, f'{name} dépasse {kb} Ko ({len(raw) // 1024} Ko)'
        if name in gz:
            assert len(gzip.compress(raw, 6)) / 1024 <= gz[name], f'{name} compressé dépasse {gz[name]} Ko'


def test_bench_tool_present_and_docker_precompiles():
    assert os.path.exists(os.path.join(ROOT, 'tools', 'bench_startup.py'))
    assert 'compileall' in _read('Dockerfile')


def test_version_128():
    assert 'CURRENT_VERSION = "1.3.1"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[3]['version'] == '1.2.8' and set(d[3]['items']) == set(LANGS) and len({len(v) for v in d[3]['items'].values()}) == 1
    assert "versionName '1.3.1'" in _read('apk-src/app/build.gradle')
