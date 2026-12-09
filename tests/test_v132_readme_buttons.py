"""1.3.2 : les boutons de téléchargement du README (SVG, un jeu par langue) existent, sont du XML valide et sont tous référencés."""
import glob
import os
import re
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ('en', 'fr', 'de', 'es', 'it', 'pt', 'zh', 'ja')
READMES = {'en': 'README.md', **{l: f'docs/readme/README_{l}.md' for l in LANGS if l != 'en'}}


def test_every_button_exists_is_valid_svg_and_is_linked():
    for lang, rel in READMES.items():
        text = open(os.path.join(ROOT, rel), encoding='utf-8').read()
        base = os.path.dirname(os.path.join(ROOT, rel))
        imgs = re.findall(r'<img src="([^"]*download-(?:windows|macos|linux)\.[a-z]{2}\.svg)"', text)
        assert [os.path.basename(i) for i in imgs] == [f'download-{k}.{lang}.svg' for k in ('windows', 'macos', 'linux')], rel
        for i in imgs:
            path = os.path.normpath(os.path.join(base, i))
            assert os.path.isfile(path), path
            xml.dom.minidom.parse(path)
        for k in ('windows', 'mac', 'linux'):
            assert f'https://stellio-app.com/download.html?os={k}' in text, (rel, k)
    assert len(glob.glob(os.path.join(ROOT, 'docs', 'readme', 'buttons', '*.svg'))) == 24
