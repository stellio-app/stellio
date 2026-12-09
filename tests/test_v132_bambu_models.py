"""1.3.2 : modèles Bambu Lab récents (A2L, H2D Pro, H3C, P3C) dans la liste, et flux caméra automatique (RTSPS puis port 6000) pour ceux dont le protocole n'est pas confirmé."""
import json
import os
import re
import tempfile

import pytest

import conftest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture(scope='module')
def ns():
    os.environ['STELLIO_NO_AUTO_INSTALL'] = '1'
    os.environ['STELLIO_PLUGIN_NO_BUILTIN_KEY'] = '1'
    return conftest.boot_main(data_dir=tempfile.mkdtemp())


def test_models_are_selectable_and_translated():
    html = open(os.path.join(ROOT, 'interface', 'index.html'), encoding='utf-8').read()
    block = html[html.index('id="printer-bambu-model"'):]
    block = block[:block.index('</select>')]
    values = re.findall(r'<option value="([^"]+)"', block)
    assert {'A2L', 'H2D_PRO', 'H3C', 'P3C', 'X2D', 'P2S', 'H2C'} <= set(values) and len(values) == len(set(values))
    for lg in ('fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh'):
        d = json.load(open(os.path.join(ROOT, 'languages', lg + '.json'), encoding='utf-8'))
        for k in re.findall(r'data-i18n="(printers\.bambu_model_[a-z0-9_]+)"', block):
            assert k in d, (lg, k)


def test_camera_protocol_by_model(ns):
    g = ns['_generate_bambu_auto_stream'].__globals__
    assert {'H2D_PRO'} <= g['BAMBU_RTSP_PORT322_MODELS'] and {'A2L', 'H3C', 'P3C'} == g['BAMBU_CAMERA_AUTO_MODELS']
    assert not g['BAMBU_RTSP_PORT322_MODELS'] & g['BAMBU_CAMERA_AUTO_MODELS']


def test_auto_stream_falls_back_to_port_6000_when_rtsp_gives_nothing(ns):
    fn = ns['_generate_bambu_auto_stream']
    g = fn.__globals__
    saved = {k: g[k] for k in ('_generate_bambu_rtsp_mjpeg_stream', '_generate_bambu_mjpeg_stream', 'FFMPEG_TOOL')}
    try:
        g['FFMPEG_TOOL'] = 'ffmpeg'
        g['_generate_bambu_rtsp_mjpeg_stream'] = lambda ip, code: iter(())
        g['_generate_bambu_mjpeg_stream'] = lambda ip, code: iter([b'jpeg-6000'])
        assert list(fn('1.2.3.4', 'c')) == [b'jpeg-6000']
        g['_generate_bambu_rtsp_mjpeg_stream'] = lambda ip, code: iter([b'rtsp-1', b'rtsp-2'])
        assert list(fn('1.2.3.4', 'c')) == [b'rtsp-1', b'rtsp-2']
        g['FFMPEG_TOOL'] = None
        assert list(fn('1.2.3.4', 'c')) == [b'jpeg-6000']
    finally:
        g.update(saved)
