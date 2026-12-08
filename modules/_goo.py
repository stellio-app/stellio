"""Lecture des fichiers .goo (imprimantes résine Elegoo / Anycubic Photon Mono, format « GOO » v3).

Module autonome (aucune dépendance à main.py) : en-tête, aperçu intégré, définitions de couches
et décodage RLE des images de couche. Le format a été validé sur un fichier réel : 992 couches de
1920×1080, chaque couche décode exactement 2 073 600 pixels, somme de contrôle valide sur toutes
les couches, volume recalculé à 0,01 % de celui de l'en-tête.

Structure (grand-boutiste) :
  en-tête : version(4) magie(8) logiciel(32) version(24) date(24) imprimante(32) type(32) profil(32)
            AA(u16) niveaux de gris(u16) flou(u16) aperçu 116×116 RGB565 + \r\n  aperçu 290×290 RGB565 + \r\n
            nb couches(u32) résolution X/Y(u16) miroirs(2) largeur/hauteur/Z machine(f32×3) hauteur couche(f32)
            exposition(f32) mode délai(u8) 7 délais(f32) exposition fond(f32) couches de fond(u32)
            16 f32 (levée/rétraction fond et normales) PWM fond/normal(u16×2) par-couche(u8)
            durée(u32 s) volume(f32 mm³) masse(f32 g) coût(f32) symbole(8) adresse des couches(u32)
            niveau de gris(u8) couches de transition(u16)
  couche  : pause(u16) 15×f32 PWM(u16) \r\n longueur(u32) données \r\n
  données : 0x55, puis des segments RLE, puis 1 octet de contrôle = ~somme(octets entre 0x55 et lui) & 0xFF.
  segment : octet d'en-tête = type(2 bits) | taille(2 bits) | 4 bits de poids faible de la longueur
            type 0 = pixels à 0, 1 = valeur donnée (octet qui suit l'en-tête), 2 = écart ±(4 bits) par
            rapport à la valeur précédente (longueur 1, ou 1 octet de longueur si le bit 4 est levé),
            3 = pixels à 255. Pour les types 0, 1 et 3 : « taille » octets supplémentaires, poids
            fort d'abord, donnent les bits de poids fort de la longueur (longueur = extra << 4 | 4 bits).
"""
import struct
import zlib

MAGIC_DLP = b'\x07\x00\x00\x00DLP\x00'
SMALL_PREVIEW = (116, 116)
BIG_PREVIEW = (290, 290)

_LAYER_FMT = '>H' + 'f' * 15 + 'H'
_LAYER_SIZE = struct.calcsize(_LAYER_FMT)


class GooError(ValueError):
    pass


def _text(buf):
    """Champ texte à longueur fixe : jusqu'au premier octet nul."""
    return bytes(buf).split(b'\0', 1)[0].decode('latin-1', 'replace').strip()


def read_header(data):
    """En-tête d'un .goo (octets ou début du fichier : ≥ 200 Ko suffisent) → dict. Lève GooError si ce n'est pas un .goo v3."""
    if len(data) < 200 or data[:1] != b'V' or data[4:12] != MAGIC_DLP:
        raise GooError('not_goo')
    h = {
        'version': _text(data[0:4]),
        'software': _text(data[12:44]),
        'software_version': _text(data[44:68]),
        'created': _text(data[68:92]),
        'printer': _text(data[92:124]),
        'printer_type': _text(data[124:156]),
        'profile': _text(data[156:188]),
    }
    o = 188
    h['antialiasing'], h['grey_level'], h['blur_level'] = struct.unpack('>HHH', data[o:o + 6])
    o += 6
    h['small_preview_offset'] = o
    o += SMALL_PREVIEW[0] * SMALL_PREVIEW[1] * 2 + 2
    h['big_preview_offset'] = o
    o += BIG_PREVIEW[0] * BIG_PREVIEW[1] * 2 + 2
    if len(data) < o + 200:
        raise GooError('truncated')
    h['layer_count'], h['res_x'], h['res_y'], h['mirror_x'], h['mirror_y'] = struct.unpack('>IHHBB', data[o:o + 10])
    o += 10
    (h['display_width'], h['display_height'], h['machine_z'],
     h['layer_height'], h['exposure']) = struct.unpack('>5f', data[o:o + 20])
    o += 20
    h['delay_mode'] = data[o]
    o += 1
    (h['light_off_delay'], h['bottom_wait_after_cure'], h['bottom_wait_after_lift'], h['bottom_wait_before_cure'],
     h['wait_after_cure'], h['wait_after_lift'], h['wait_before_cure']) = struct.unpack('>7f', data[o:o + 28])
    o += 28
    h['bottom_exposure'], h['bottom_layers'] = struct.unpack('>fI', data[o:o + 8])
    o += 8
    lift = struct.unpack('>16f', data[o:o + 64])
    o += 64
    h['bottom_lift_distance'], h['bottom_lift_speed'], h['lift_distance'], h['lift_speed'] = lift[0:4]
    h['bottom_retract_distance'], h['bottom_retract_speed'], h['retract_distance'], h['retract_speed'] = lift[4:8]
    h['bottom_pwm'], h['pwm'], h['per_layer_settings'] = struct.unpack('>HHB', data[o:o + 5])
    o += 5
    h['print_time_s'], h['volume_mm3'], h['weight_g'], h['cost'] = struct.unpack('>Ifff', data[o:o + 16])
    o += 16
    h['currency'] = _text(data[o:o + 8])
    o += 8
    h['layer_def_offset'], = struct.unpack('>I', data[o:o + 4])
    o += 4
    h['grey_scale_level'], h['transition_layers'] = struct.unpack('>BH', data[o:o + 3])
    if not (0 < h['layer_count'] < 1_000_000 and 0 < h['res_x'] <= 65535 and 0 < h['res_y'] <= 65535):
        raise GooError('bad_header')
    return h


def read_header_file(path):
    with open(path, 'rb') as f:
        return read_header(f.read(262144))


def _rgb565_to_rgb(buf, big_endian=False):
    out = bytearray(len(buf) // 2 * 3)
    j = 0
    for i in range(0, len(buf) - 1, 2):
        v = (buf[i] << 8 | buf[i + 1]) if big_endian else (buf[i + 1] << 8 | buf[i])
        out[j] = ((v >> 11) & 31) * 255 // 31
        out[j + 1] = ((v >> 5) & 63) * 255 // 63
        out[j + 2] = (v & 31) * 255 // 31
        j += 3
    return bytes(out)


def _png(width, height, rgb=None, gray=None):
    """PNG minimal sans dépendance (RVB ou niveaux de gris 8 bits)."""
    if rgb is not None:
        bpp, ctype, raw = 3, 2, rgb
    else:
        bpp, ctype, raw = 1, 0, gray
    stride = width * bpp
    rows = b''.join(b'\0' + bytes(raw[y * stride:(y + 1) * stride]) for y in range(height))

    def chunk(tag, body):
        c = struct.pack('>I', len(body)) + tag + body
        return c + struct.pack('>I', zlib.crc32(tag + body) & 0xFFFFFFFF)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, ctype, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(rows, 6)) + chunk(b'IEND', b''))


def _preview_is_blank(buf):
    return not any(buf)


def preview_png(path):
    """Aperçu intégré (290×290, sinon 116×116) en PNG, ou None s'il est vide."""
    with open(path, 'rb') as f:
        head = f.read(262144)
    h = read_header(head)
    for (w, hh), off in ((BIG_PREVIEW, h['big_preview_offset']), (SMALL_PREVIEW, h['small_preview_offset'])):
        buf = head[off:off + w * hh * 2]
        if len(buf) == w * hh * 2 and not _preview_is_blank(buf):
            return _png(w, hh, rgb=_rgb565_to_rgb(buf, big_endian=True))
    return None


def iter_layers(path, header=None):
    """Produit, pour chaque couche, un dict {exposure, z, lift, …, 'data': octets RLE} (lecture séquentielle du fichier)."""
    with open(path, 'rb') as f:
        h = header or read_header(f.read(262144))
        f.seek(h['layer_def_offset'])
        for i in range(h['layer_count']):
            raw = f.read(_LAYER_SIZE + 2 + 4)
            if len(raw) < _LAYER_SIZE + 6:
                raise GooError('truncated_layer')
            v = struct.unpack(_LAYER_FMT, raw[:_LAYER_SIZE])
            n, = struct.unpack('>I', raw[_LAYER_SIZE + 2:_LAYER_SIZE + 6])
            if n > 512 * 1024 * 1024:
                raise GooError('bad_layer')
            data = f.read(n)
            f.read(2)
            yield {'index': i, 'pause': v[0], 'z': v[2], 'exposure': v[3], 'lift_distance': v[8], 'lift_speed': v[9],
                   'retract_distance': v[12], 'retract_speed': v[13], 'pwm': v[16], 'data': data}


def read_layer(path, index, header=None):
    """Couche `index` (dict, comme iter_layers) sans lire les précédentes que par leur en-tête."""
    with open(path, 'rb') as f:
        h = header or read_header(f.read(262144))
        if not 0 <= index < h['layer_count']:
            raise GooError('bad_index')
        f.seek(h['layer_def_offset'])
        for i in range(index + 1):
            raw = f.read(_LAYER_SIZE + 6)
            if len(raw) < _LAYER_SIZE + 6:
                raise GooError('truncated_layer')
            n, = struct.unpack('>I', raw[_LAYER_SIZE + 2:_LAYER_SIZE + 6])
            if i < index:
                f.seek(n + 2, 1)
                continue
            v = struct.unpack(_LAYER_FMT, raw[:_LAYER_SIZE])
            return {'index': i, 'z': v[2], 'exposure': v[3], 'data': f.read(n)}
    raise GooError('bad_index')


def checksum_ok(data):
    return len(data) >= 3 and data[0] == 0x55 and ((~sum(data[1:-1])) & 0xFF) == data[-1]


def decode_runs(data):
    """Segments RLE d'une couche → liste de (valeur 0-255, longueur). Lève GooError si le flux est corrompu."""
    if not checksum_ok(data):
        raise GooError('bad_checksum')
    runs = []
    i, end, cur = 1, len(data) - 1, 0
    try:
        while i < end:
            b = data[i]
            i += 1
            t = b >> 6
            if t == 2:
                mag = b & 15
                n = 1
                if b & 0x10:
                    n = data[i]
                    i += 1
                cur = (cur - mag) if (b & 0x20) else (cur + mag)
                val = cur & 255
            else:
                size = (b >> 4) & 3
                if t == 1:
                    val = data[i]
                    i += 1
                else:
                    val = 0 if t == 0 else 255
                ext = 0
                for _ in range(size):
                    ext = (ext << 8) | data[i]
                    i += 1
                n = (ext << 4) | (b & 15)
                cur = val
            runs.append((val, n))
    except IndexError:
        raise GooError('bad_rle')
    return runs


def decode_layer(data, width, height):
    """Image d'une couche : octets 8 bits (niveaux de gris), width×height, ligne par ligne."""
    total = width * height
    out = bytearray(total)
    pos = 0
    for val, n in decode_runs(data):
        if pos + n > total:
            raise GooError('bad_size')
        if val:
            out[pos:pos + n] = bytes([val]) * n
        pos += n
    if pos != total:
        raise GooError('bad_size')
    return bytes(out)


def layer_png(path, index, max_width=480, header=None):
    """Couche `index` en PNG (niveaux de gris), réduite à max_width de large au plus."""
    h = header or read_header_file(path)
    w, hh = h['res_x'], h['res_y']
    img = decode_layer(read_layer(path, index, h)['data'], w, hh)
    step = max(1, -(-w // max_width))
    if step > 1:
        # réduction « maximum » par blocs : conserve les fins détails au lieu de les faire disparaître
        nw, nh = w // step, hh // step
        out = bytearray(nw * nh)
        for y in range(nh):
            rows = [img[(y * step + k) * w:(y * step + k) * w + nw * step] for k in range(step)]
            for x in range(nw):
                m = 0
                for r in rows:
                    m = max(m, max(r[x * step:(x + 1) * step]))
                out[y * nw + x] = m
        return _png(nw, nh, gray=bytes(out))
    return _png(w, hh, gray=img)


def meta_for_library(path):
    """Réglages d'un .goo sous la forme attendue par les puces de l'archive G-code (mêmes clés que pour un G-code)."""
    h = read_header_file(path)
    secs = int(h['print_time_s'] or 0)
    m = {
        'material': 'Résine',
        'layer': ('%.3f' % h['layer_height']).rstrip('0').rstrip('.'),
        'slicer': (h['software'] + (' ' + h['software_version'] if h['software_version'] else '')).strip()[:80],
        'printer': h['printer'] or h['printer_type'],
        'format': 'goo',
        'layers': h['layer_count'],
        'resolution': '%dx%d' % (h['res_x'], h['res_y']),
        'exposure_s': round(h['exposure'], 2),
        'bottom_exposure_s': round(h['bottom_exposure'], 2),
        'bottom_layers': h['bottom_layers'],
        'volume_ml': round(h['volume_mm3'] / 1000.0, 2),
        'height_mm': round(h['layer_height'] * h['layer_count'], 2),
        'has_preview': True,
    }
    if secs > 0:
        m['time'] = f"{secs // 3600}h {(secs % 3600) // 60:02d}m"
        m['time_s'] = secs
    if h['weight_g'] and h['weight_g'] > 0:
        m['weight'] = ('%.2f' % h['weight_g']).rstrip('0').rstrip('.')
        m['weight_g'] = round(h['weight_g'], 2)
    return m
