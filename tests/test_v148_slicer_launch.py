import json
import logging
import subprocess
import sys
import tempfile

import pytest

from conftest import load_from_main

LANGS = ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja')


def _ns():
    return load_from_main(['_launch_slicer', '_is_latin1'], {
        'subprocess': subprocess, 'tempfile': tempfile, 'app_logger': logging.getLogger('t148'),
    })


def test_programme_qui_echoue_aussitot_leve_une_erreur():
    launch = _ns()['_launch_slicer']
    with pytest.raises(RuntimeError, match='code 3'):
        launch([sys.executable, '-c', 'import sys; sys.stderr.write("boom"); sys.exit(3)'])


def test_programme_qui_se_termine_proprement_ou_continue_est_accepte():
    launch = _ns()['_launch_slicer']
    launch([sys.executable, '-c', 'pass'])
    launch([sys.executable, '-c', 'import time; time.sleep(2.5)'])


def test_en_tete_non_latin1_detecte():
    is_latin1 = _ns()['_is_latin1']
    assert is_latin1('abc=é') and not is_latin1('abc…') and not is_latin1('x→y')


def test_message_slicer_introuvable_dans_les_8_langues():
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for lang in LANGS:
        d = json.load(open(os.path.join(root, 'languages', f'{lang}.json'), encoding='utf-8'))
        assert '{{slicer}}' in d['toast.slicer_not_found']


def test_cura_lance_l_interface_et_non_le_moteur(tmp_path, monkeypatch):
    ns = load_from_main(['_cura_launch_path'], {'os': __import__('os'), 'sys': sys, 'glob': __import__('glob'), 'shutil': __import__('shutil')})
    monkeypatch.setattr(ns['sys'], 'platform', 'win32')
    (tmp_path / 'CuraEngine.exe').write_text('x')
    (tmp_path / 'UltiMaker-Cura.exe').write_text('x')
    (tmp_path / 'uninstall.exe').write_text('x')
    got = ns['_cura_launch_path']({'path': str(tmp_path / 'CuraEngine.exe')})
    assert got.endswith('UltiMaker-Cura.exe')
    (tmp_path / 'UltiMaker-Cura.exe').unlink()
    assert ns['_cura_launch_path']({'path': str(tmp_path / 'CuraEngine.exe')}) is None
    assert ns['_cura_launch_path'](None) is None
