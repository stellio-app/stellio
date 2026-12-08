"""Lecture des fichiers .goo (résine) : en-tête, aperçu, décodage RLE, archive G-code, route d'aperçu."""
import io
import os
import struct
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import _goo  # noqa: E402

W, H, LAYERS = 40, 20, 3


def _rle(pixels):
    """Encodeur de test : segments « valeur » (type 1), 0 (type 0), 255 (type 3), en essayant toutes les tailles de longueur."""
    out = bytearray([0x55])
    i = 0
    while i < len(pixels):
        v = pixels[i]
        j = i
        while j < len(pixels) and pixels[j] == v:
            j += 1
        n = j - i
        i = j
        t = 0 if v == 0 else (3 if v == 255 else 1)
        ext = n >> 4
        size = 0 if ext == 0 else (1 if ext < 1 << 8 else (2 if ext < 1 << 16 else 3))
        out.append((t << 6) | (size << 4) | (n & 15))
        if t == 1:
            out.append(v)
        out += ext.to_bytes(size, 'big') if size else b''
    out.append((~sum(out[1:])) & 0xFF)
    return bytes(out)


def _make_goo(path, with_preview=True, layers=None):
    layers = layers or [bytes([0] * 300 + [255] * 120 + [128] * 5 + [0] * (W * H - 425)) for _ in range(LAYERS)]
    hdr = b'V3.0' + _goo.MAGIC_DLP
    hdr += b'TestSlicer'.ljust(32, b'\0') + b'9.9'.ljust(24, b'\0') + b'2026-12-01 10:00:00'.ljust(24, b'\0')
    hdr += b'Saturn'.ljust(32, b'\0') + b'Resin'.ljust(32, b'\0') + b'Profil'.ljust(32, b'\0')
    hdr += struct.pack('>HHH', 8, 0, 0)
    small = bytearray(116 * 116 * 2)
    big = bytearray(290 * 290 * 2)
    if with_preview:
        for k in range(0, len(big), 2):
            big[k:k + 2] = b'\xf8\x00'          # rouge pur en RGB565 grand-boutiste
    hdr += bytes(small) + b'\r\n' + bytes(big) + b'\r\n'
    hdr += struct.pack('>IHHBB', len(layers), W, H, 0, 0)
    hdr += struct.pack('>5f', 10.0, 5.0, 150.0, 0.05, 3.0) + b'\x01' + struct.pack('>7f', *([0.0] * 7))
    hdr += struct.pack('>fI', 50.0, 8) + struct.pack('>16f', *([5.0, 65.0] * 4 + [0.0] * 8))
    hdr += struct.pack('>HHB', 255, 255, 0) + struct.pack('>Ifff', 1234, 4000.0, 4.5, 0.0) + b'$'.ljust(8, b'\0')
    off = len(hdr) + 4 + 3
    hdr += struct.pack('>I', off) + struct.pack('>BH', 0, 10)
    assert len(hdr) == off
    body = b''
    for n, px in enumerate(layers):
        data = _rle(px)
        body += struct.pack('>H15fH', 0, 200.0, 0.05 * (n + 1), 3.0, *([0.0] * 4), 5.0, 65.0, 0.0, 0.0, 5.0, 150.0, 0.0, 0.0, 255)
        body += b'\r\n' + struct.pack('>I', len(data)) + data + b'\r\n'
    with open(path, 'wb') as f:
        f.write(hdr + body + _goo.MAGIC_DLP[::-1][:0] + b'\x00\x00\x00\x07\x00\x00\x00DLP\x00')


@pytest.fixture()
def goo(tmp_path):
    p = tmp_path / 'piece.goo'
    _make_goo(str(p))
    return str(p)


def test_header_fields(goo):
    h = _goo.read_header_file(goo)
    assert (h['layer_count'], h['res_x'], h['res_y']) == (LAYERS, W, H)
    assert h['software'] == 'TestSlicer' and h['printer'] == 'Saturn'
    assert round(h['layer_height'], 3) == 0.05 and h['exposure'] == 3.0 and h['bottom_exposure'] == 50.0
    assert h['bottom_layers'] == 8 and h['print_time_s'] == 1234 and h['weight_g'] == 4.5


def test_layers_roundtrip_and_checksum(goo):
    h = _goo.read_header_file(goo)
    seen = 0
    for L in _goo.iter_layers(goo, h):
        assert _goo.checksum_ok(L['data'])
        img = _goo.decode_layer(L['data'], W, H)
        assert len(img) == W * H and img[299] == 0 and img[300] == 255 and img[420] == 128
        seen += 1
    assert seen == LAYERS
    assert _goo.read_layer(goo, 2)['z'] == pytest.approx(0.15)


def test_long_runs_use_extended_lengths(tmp_path):
    p = tmp_path / 'big.goo'
    _make_goo(str(p), layers=[bytes([0] * (W * H))] * 1)
    img = _goo.decode_layer(_goo.read_layer(str(p), 0)['data'], W, H)
    assert not any(img)
    # run de 300 000 pixels : taille de longueur 3 octets
    data = _rle(bytes([255]) * 300000)
    assert sum(n for _, n in _goo.decode_runs(data)) == 300000


def test_diff_chunks_follow_previous_value():
    # 0x55 | Normal(1 px, 100) | Diff +5 (1 px) | Diff -3, longueur 4 | contrôle
    body = bytes([0x41, 100, 0x85, 0xB3 & 0xFF, 4])
    # 0x85 = diff, signe +, longueur 1, mag 5 ; 0xB3 = diff, signe −, longueur dans l'octet suivant, mag 3
    data = bytes([0x55]) + body + bytes([(~sum(body)) & 0xFF])
    assert _goo.decode_runs(data) == [(100, 1), (105, 1), (102, 4)]


def test_corrupted_data_is_rejected():
    with pytest.raises(_goo.GooError):
        _goo.decode_runs(b'\x55\x41\x10\x00')
    with pytest.raises(_goo.GooError):
        _goo.read_header(b'not a goo file' * 30)


def test_preview_is_a_red_png_and_blank_preview_is_none(goo, tmp_path):
    png = _goo.preview_png(goo)
    assert png[:8] == b'\x89PNG\r\n\x1a\n'
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert('RGB')
    assert im.size == (290, 290) and im.getpixel((5, 5)) == (255, 0, 0)
    blank = tmp_path / 'blank.goo'
    _make_goo(str(blank), with_preview=False)
    assert _goo.preview_png(str(blank)) is None


def test_layer_png_and_meta(goo):
    from PIL import Image
    im = Image.open(io.BytesIO(_goo.layer_png(goo, 0)))
    assert im.size == (W, H)
    m = _goo.meta_for_library(goo)
    assert m['material'] == 'Résine' and m['layers'] == LAYERS and m['layer'] == '0.05'
    assert m['time'] == '0h 20m' and m['time_s'] == 1234 and m['weight_g'] == 4.5 and m['volume_ml'] == 4.0
    assert m['resolution'] == f'{W}x{H}' and m['slicer'] == 'TestSlicer 9.9'


def test_ui_wiring():
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert js.count('.bgcode,.goo') == 2 and '|bgcode|goo)$/i.test(f.name)' in js
    assert "'.bgcode', '.goo'" in js and 'gcode-thumb' in js


def test_resin_slicer_choice(monkeypatch):
    from modules import gcode_archive as ga
    monkeypatch.setattr(ga, '_installed_resin_slicer_value', lambda: 'CHITUBOX.exe')
    # réglage explicite : prioritaire
    assert ga.resin_slicer_name({'default_resin_slicer': 'LycheeSlicer.exe'}, 'orca-slicer.exe') == 'LycheeSlicer.exe'
    # slicer par défaut déjà capable de résine : conservé
    assert ga.resin_slicer_name({}, 'PreForm.exe') == 'PreForm.exe'
    # slicer FDM par défaut : on prend le logiciel résine détecté
    assert ga.resin_slicer_name({}, 'orca-slicer.exe') == 'CHITUBOX.exe'
    assert ga.resin_slicer_name({'default_resin_slicer': 'system_default'}, 'orca-slicer.exe') == 'CHITUBOX.exe'
    # rien de détecté : application associée par le système
    monkeypatch.setattr(ga, '_installed_resin_slicer_value', lambda: '')
    assert ga.resin_slicer_name({}, 'orca-slicer.exe') == 'system_default'
    monkeypatch.setattr(ga, '_installed_resin_slicer_value', None)
    assert ga.resin_slicer_name({}, 'system_default') == 'system_default'
    assert ga.RESIN_FILE_EXTS == ('.goo',)


def test_resin_setting_ui_wiring():
    html = open(os.path.join(ROOT, 'interface', 'index.html'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'interface', 'script.js'), encoding='utf-8').read()
    assert 'id="default-resin-slicer-select"' in html and 'default_resin_slicer' in js
