"""Stellio — analyse d'un fichier G-code pour le diagnostic S.O.S Print.

Lecture en flux (jamais le fichier entier en mémoire) : en-tête du slicer, bloc de réglages en fin de fichier, puis mesures réelles sur les
déplacements (vitesses par type de ligne, débit volumétrique, rétractions, températures, ventilateur, temps par couche).
Le résultat est un petit dictionnaire sérialisable (quelques Ko) utilisé comme faits mesurés dans les consignes données à l'IA.
"""
import math
import re
import time

MAX_BYTES = 400 * 1024 * 1024
MAX_SECONDS = 40.0
TAIL_BYTES = 600 * 1024

_DENSITY = {'PLA': 1.24, 'PETG': 1.27, 'ABS': 1.04, 'ASA': 1.07, 'TPU': 1.21, 'PA': 1.14, 'PC': 1.20}

_WANTED_CONFIG = (
    'nozzle_diameter', 'filament_diameter', 'filament_type', 'filament_settings_id', 'printer_settings_id', 'print_settings_id', 'printer_model',
    'layer_height', 'initial_layer_print_height', 'first_layer_height', 'initial_layer_height',
    'nozzle_temperature', 'nozzle_temperature_initial_layer', 'temperature', 'first_layer_temperature',
    'bed_temperature', 'hot_plate_temp', 'textured_plate_temp', 'cool_plate_temp', 'eng_plate_temp', 'first_layer_bed_temperature',
    'outer_wall_speed', 'inner_wall_speed', 'sparse_infill_speed', 'internal_solid_infill_speed', 'top_surface_speed', 'initial_layer_speed',
    'initial_layer_infill_speed', 'travel_speed', 'small_perimeter_speed', 'perimeter_speed', 'external_perimeter_speed', 'infill_speed',
    'first_layer_speed', 'bridge_speed', 'default_acceleration', 'outer_wall_acceleration', 'inner_wall_acceleration', 'sparse_infill_acceleration',
    'initial_layer_acceleration', 'travel_acceleration', 'max_volumetric_speed', 'filament_max_volumetric_speed',
    'retraction_length', 'retract_length', 'retraction_speed', 'retract_speed', 'deretraction_speed', 'z_hop', 'retract_lift', 'wipe', 'retract_before_wipe',
    'fan_max_speed', 'fan_min_speed', 'close_fan_the_first_x_layers', 'disable_fan_first_layers', 'full_fan_speed_layer', 'overhang_fan_speed',
    'cooling', 'fan_always_on', 'slow_down_layer_time', 'slow_down_min_speed', 'fan_cooling_layer_time', 'min_layer_time',
    'sparse_infill_density', 'fill_density', 'sparse_infill_pattern', 'fill_pattern', 'wall_loops', 'perimeters', 'top_shell_layers', 'bottom_shell_layers',
    'top_solid_layers', 'bottom_solid_layers', 'seam_position', 'support_material', 'enable_support', 'brim_type', 'brim_width', 'skirt_loops',
    'enable_prime_tower', 'wipe_tower', 'prime_tower_width', 'wipe_tower_width', 'ironing_type', 'ironing', 'spiral_mode', 'enable_arc_fitting', 'arc_fitting',
    'pressure_advance', 'enable_pressure_advance', 'filament_flow_ratio', 'extrusion_multiplier', 'line_width', 'outer_wall_line_width', 'extrusion_width',
    'precise_outer_wall', 'ensure_vertical_shell_thickness', 'detect_thin_wall', 'detect_overhang_wall', 'bridge_flow', 'xy_hole_compensation',
    'xy_contour_compensation', 'elefant_foot_compensation', 'gcode_flavor', 'machine_max_acceleration_x', 'printable_height', 'bed_shape',
)

_FEATURE_ALIASES = (
    ('outer_wall', ('outer wall', 'external perimeter', 'wall-outer', 'wall_outer', 'outer perimeter')),
    ('inner_wall', ('inner wall', 'perimeter', 'wall-inner', 'wall_inner', 'overhang perimeter')),
    ('infill', ('sparse infill', 'internal infill', 'infill', 'fill')),
    ('solid_infill', ('internal solid infill', 'solid infill', 'top surface', 'bottom surface', 'skin', 'top solid infill')),
    ('bridge', ('bridge', 'overhang')),
    ('support', ('support',)),
    ('tower', ('prime tower', 'wipe tower', 'wipe_tower', 'purge')),
    ('skirt', ('skirt', 'brim')),
    ('ironing', ('ironing',)),
)


def _feature_class(name):
    n = name.lower()
    for key, words in _FEATURE_ALIASES:
        if any(w in n for w in words):
            if key == 'inner_wall' and 'outer' in n:
                return 'outer_wall'
            if key == 'infill' and 'solid' in n:
                return 'solid_infill'
            return key
    return 'other'


def _num(text, default=None):
    try:
        return float(text)
    except (TypeError, ValueError):
        return default


def _first_num(value):
    m = re.search(r'-?\d+(?:\.\d+)?', str(value or ''))
    return float(m.group(0)) if m else None


def _median(values):
    if not values:
        return None
    s = sorted(values)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2.0


def _read_tail(fh, size):
    try:
        fh.seek(0, 2)
        end = fh.tell()
        fh.seek(max(0, end - TAIL_BYTES))
        raw = fh.read(TAIL_BYTES)
        fh.seek(0)
        return raw.decode('utf-8', 'replace')
    except Exception:
        return ''


def _parse_config_text(text):
    cfg = {}
    for line in text.splitlines():
        if len(line) < 5 or line[0] != ';':
            continue
        m = re.match(r';\s*([A-Za-z0-9_]+)\s*=\s*(.*)$', line)
        if m and m.group(1) in _WANTED_CONFIG and m.group(1) not in cfg:
            cfg[m.group(1)] = m.group(2).strip()[:80]
    for key in ('material_print_temperature', 'material_bed_temperature', 'retraction_amount', 'retraction_speed', 'speed_print', 'speed_wall_0',
                'speed_wall_x', 'speed_infill', 'speed_travel', 'speed_layer_0', 'cool_fan_speed', 'infill_sparse_density', 'layer_height',
                'material_flow', 'acceleration_print', 'adhesion_type', 'support_enable'):
        m = re.search(r'\\n' + key + r'\s*=\s*([^\\\n"]+)', text)
        if m and key not in cfg:
            cfg[key] = m.group(1).strip()[:40]
    return cfg


def _detect_slicer(head_lines, text_tail):
    blob = '\n'.join(head_lines[:60]) + '\n' + text_tail[-4000:]
    for pat, name in ((r'generated by (OrcaSlicer[^\r\n]*)', None), (r'generated by (BambuStudio[^\r\n]*)', None), (r'generated by (PrusaSlicer[^\r\n]*)', None),
                      (r'generated by (SuperSlicer[^\r\n]*)', None), (r'(Cura_SteamEngine[^\r\n]*)', None), (r'(Simplify3D[^\r\n]*)', None),
                      (r'generated by (Slic3r[^\r\n]*)', None), (r'(IdeaMaker[^\r\n]*)', None), (r'(Creality ?Print[^\r\n]*)', None),
                      (r'(Elegoo ?Slicer[^\r\n]*)', None), (r'(Snapmaker[ _]Orca[^\r\n]*)', None), (r'(Flashprint[^\r\n]*)', None)):
        m = re.search(pat, blob, re.I)
        if m:
            return m.group(1).strip()[:60]
    return ''


def analyze_gcode(fh, size=None, now=time.time):
    started = now()
    head_lines = []
    tail_text = _read_tail(fh, size)
    cfg = _parse_config_text(tail_text)

    x = y = z = e = 0.0
    f = 1500.0
    abs_xyz = True
    abs_e = True
    feature = 'other'
    layer = -1
    layer_z = {}
    layer_z_set = set()
    layer_time = {}
    layer_len = {}
    layer_fan = {}
    layer_nozzle = {}
    layer_speed_sum = {}
    layer_speed_len = {}
    feat_len = {}
    feat_time = {}
    feat_vmax = {}
    feat_flow_max = {}
    feat_flow_t = {}
    feat_flow_w = {}
    feat_names = {}
    travel_speeds = []
    travel_total = 0.0
    retr_dist = []
    retr_speed = []
    retr_layers = {}
    nozzle_events = []
    bed_events = []
    chamber_events = []
    fan_now = 0.0
    fan_max = 0.0
    fan_first_on_layer = None
    fan_changes = 0
    accel_events = []
    pa_events = []
    tools = set()
    m600 = 0
    cmds = {'G28': 0, 'G29': 0, 'bed_mesh': 0, 'qgl': 0, 'z_tilt': 0, 'M221': 0, 'M220': 0, 'arcs': 0, 'M204': 0}
    min_x = min_y = 1e9
    max_x = max_y = -1e9
    max_z = 0.0
    e_total = 0.0
    total_time = 0.0
    lines_seen = 0
    partial = False
    first_ext_z = None
    flow_peak = 0.0
    flow_peak_feature = ''
    cur_nozzle = None
    cur_bed = None
    layer_bed = {}
    fil_area = math.pi * (float(_first_num(cfg.get('filament_diameter')) or 1.75) / 2.0) ** 2

    def start_layer():
        layer_fan.setdefault(layer, fan_now)
        layer_nozzle.setdefault(layer, cur_nozzle)
        layer_bed.setdefault(layer, cur_bed)

    for raw in fh:
        lines_seen += 1
        if lines_seen & 0x3FFF == 0 and now() - started > MAX_SECONDS:
            partial = True
            break
        try:
            line = raw.decode('utf-8', 'replace') if isinstance(raw, (bytes, bytearray)) else raw
        except Exception:
            continue
        if lines_seen <= 80:
            head_lines.append(line)
            if lines_seen == 80 and not cfg:
                cfg.update(_parse_config_text('\n'.join(head_lines)))
        if not line or line in ('\n', '\r\n'):
            continue
        c = line[0]
        if c == ';':
            if line.startswith(';TYPE:'):
                feature = line[6:].strip()
                feat_names[feature] = _feature_class(feature)
            elif line.startswith(';LAYER_CHANGE') or line.startswith(';LAYER:'):
                if line.startswith(';LAYER:'):
                    n = _num(line[7:].strip())
                    if n is not None and n < 0:
                        continue
                layer += 1
                start_layer()
            continue
        sp = line.split(';', 1)[0].split()
        if not sp:
            continue
        cmd = sp[0]
        if cmd == 'G1' or cmd == 'G0':
            nx, ny, nz, ne = x, y, z, None
            nf = f
            for tok in sp[1:]:
                t0 = tok[0]
                if t0 == 'X':
                    v = _num(tok[1:])
                    if v is not None:
                        nx = v if abs_xyz else x + v
                elif t0 == 'Y':
                    v = _num(tok[1:])
                    if v is not None:
                        ny = v if abs_xyz else y + v
                elif t0 == 'Z':
                    v = _num(tok[1:])
                    if v is not None:
                        nz = v if abs_xyz else z + v
                elif t0 == 'E':
                    v = _num(tok[1:])
                    if v is not None:
                        ne = v
                elif t0 == 'F':
                    v = _num(tok[1:])
                    if v is not None and v > 0:
                        nf = v
            f = nf
            de = 0.0
            if ne is not None:
                de = (ne - e) if abs_e else ne
                e = ne if abs_e else e + ne
            dx, dy = nx - x, ny - y
            dxy = math.hypot(dx, dy)
            speed = f / 60.0
            if de > 1e-6 and dxy > 1e-6:
                if layer < 0:
                    layer = 0
                    start_layer()
                if layer not in layer_z_set:
                    layer_z_set.add(layer)
                    layer_z[layer] = nz
                if first_ext_z is None:
                    first_ext_z = nz
                if nz > max_z:
                    max_z = nz
                dt = dxy / speed if speed > 0 else 0.0
                fc = feat_names.get(feature) or _feature_class(feature)
                feat_len[fc] = feat_len.get(fc, 0.0) + dxy
                feat_time[fc] = feat_time.get(fc, 0.0) + dt
                if speed > feat_vmax.get(fc, 0.0):
                    feat_vmax[fc] = speed
                if dxy > 0.4 and dt > 0:
                    flow = de * fil_area / dt
                    if flow < 80:
                        if flow > feat_flow_max.get(fc, 0.0):
                            feat_flow_max[fc] = flow
                        feat_flow_t[fc] = feat_flow_t.get(fc, 0.0) + dt
                        feat_flow_w[fc] = feat_flow_w.get(fc, 0.0) + flow * dt
                        if flow > flow_peak:
                            flow_peak = flow
                            flow_peak_feature = feature
                layer_time[layer] = layer_time.get(layer, 0.0) + dt
                layer_len[layer] = layer_len.get(layer, 0.0) + dxy
                layer_speed_sum[layer] = layer_speed_sum.get(layer, 0.0) + speed * dxy
                layer_speed_len[layer] = layer_speed_len.get(layer, 0.0) + dxy
                total_time += dt
                e_total += de
                if nx < min_x:
                    min_x = nx
                if ny < min_y:
                    min_y = ny
                if nx > max_x:
                    max_x = nx
                if ny > max_y:
                    max_y = ny
            elif de < -1e-6:
                if dxy < 0.3:
                    retr_dist.append(round(-de, 2))
                    retr_speed.append(speed)
                    retr_layers[layer] = retr_layers.get(layer, 0) + 1
            elif dxy > 1e-6 and de <= 1e-6:
                dt = dxy / speed if speed > 0 else 0.0
                if layer >= 0:
                    layer_time[layer] = layer_time.get(layer, 0.0) + dt
                total_time += dt
                if dxy > 2.0 and nz == z:
                    travel_speeds.append((speed, dxy))
                    travel_total += dxy
            x, y, z = nx, ny, nz
        elif cmd == 'G90':
            abs_xyz = True
        elif cmd == 'G91':
            abs_xyz = False
        elif cmd == 'M82':
            abs_e = True
        elif cmd == 'M83':
            abs_e = False
        elif cmd == 'G92':
            for tok in sp[1:]:
                if tok[0] == 'E':
                    v = _num(tok[1:])
                    if v is not None:
                        e = v
        elif cmd in ('M104', 'M109'):
            for tok in sp[1:]:
                if tok[0] == 'S':
                    v = _num(tok[1:])
                    if v is not None and v >= 0:
                        cur_nozzle = v
                        if not nozzle_events or nozzle_events[-1][1] != v:
                            nozzle_events.append((layer, v))
        elif cmd in ('M140', 'M190'):
            for tok in sp[1:]:
                if tok[0] == 'S':
                    v = _num(tok[1:])
                    if v is not None:
                        cur_bed = v
                        if not bed_events or bed_events[-1][1] != v:
                            bed_events.append((layer, v))
        elif cmd in ('M141', 'M191'):
            for tok in sp[1:]:
                if tok[0] == 'S':
                    v = _num(tok[1:])
                    if v is not None and (not chamber_events or chamber_events[-1][1] != v):
                        chamber_events.append((layer, v))
        elif cmd == 'M106':
            pidx = None
            val = 255.0
            for tok in sp[1:]:
                if tok[0] == 'S':
                    val = _num(tok[1:], 255.0)
                elif tok[0] == 'P':
                    pidx = _num(tok[1:])
            if pidx in (None, 0, 1):
                pct = round(min(255.0, max(0.0, val)) / 255.0 * 100.0, 1)
                if pct != fan_now:
                    fan_changes += 1
                fan_now = pct
                if pct > fan_max:
                    fan_max = pct
                if pct > 0 and fan_first_on_layer is None:
                    fan_first_on_layer = max(layer, 0)
                if layer >= 0:
                    layer_fan[layer] = pct
        elif cmd == 'M107':
            if fan_now != 0:
                fan_changes += 1
            fan_now = 0.0
            if layer >= 0:
                layer_fan[layer] = 0.0
        elif cmd == 'M204':
            for tok in sp[1:]:
                if tok[0] in 'SP':
                    v = _num(tok[1:])
                    if v:
                        accel_events.append(v)
            cmds['M204'] += 1
        elif cmd == 'M900' or cmd.startswith('SET_PRESSURE_ADVANCE'):
            for tok in sp[1:]:
                if tok[0] == 'K' or tok.upper().startswith('ADVANCE='):
                    v = _num(tok[1:] if tok[0] == 'K' else tok.split('=', 1)[1])
                    if v is not None:
                        pa_events.append(v)
        elif cmd == 'SET_VELOCITY_LIMIT':
            for tok in sp[1:]:
                if tok.upper().startswith('ACCEL='):
                    v = _num(tok.split('=', 1)[1])
                    if v:
                        accel_events.append(v)
        elif cmd == 'G28':
            cmds['G28'] += 1
        elif cmd == 'G29':
            cmds['G29'] += 1
        elif cmd.startswith('BED_MESH_CALIBRATE') or cmd.startswith('BED_MESH_PROFILE'):
            cmds['bed_mesh'] += 1
        elif cmd == 'QUAD_GANTRY_LEVEL':
            cmds['qgl'] += 1
        elif cmd == 'Z_TILT_ADJUST':
            cmds['z_tilt'] += 1
        elif cmd == 'M221':
            cmds['M221'] += 1
        elif cmd == 'M220':
            cmds['M220'] += 1
        elif cmd in ('G2', 'G3'):
            cmds['arcs'] += 1
        elif cmd == 'M600':
            m600 += 1
        elif len(cmd) in (2, 3) and cmd[0] == 'T' and cmd[1:].isdigit():
            tools.add(cmd)
    if layer < 0:
        layer = -1
    layers = layer + 1

    def fan_layers():
        return [layer_fan[k] for k in sorted(layer_fan) if k >= 0]

    ln = [(k, layer_nozzle[k]) for k in sorted(layer_nozzle) if k >= 0 and layer_nozzle[k]]
    first_layer_temp = ln[0][1] if ln else None
    later = [v for k, v in ln if k >= 2]
    main_temp = _median(later) if later else (ln[-1][1] if ln else None)
    nozzle_changes = sum(1 for (_a, va), (_b, vb) in zip(ln, ln[1:]) if va != vb)
    lb = [(k, layer_bed[k]) for k in sorted(layer_bed) if k >= 0 and layer_bed[k] is not None]
    bed_first = lb[0][1] if lb else None
    laterb = [v for k, v in lb if k >= 2]
    bed_main = _median(laterb) if laterb else (lb[-1][1] if lb else None)

    layer_heights = []
    zs = [layer_z[k] for k in sorted(layer_z) if k >= 0]
    for a, b in zip(zs, zs[1:]):
        d = round(b - a, 3)
        if 0.02 <= d <= 1.6:
            layer_heights.append(d)
    lh_med = _median(layer_heights)
    first_lh = zs[0] if zs else first_ext_z

    def avg_speed(key):
        t = feat_time.get(key)
        return round(feat_len[key] / t, 1) if t and feat_len.get(key) else None

    first_layer_speed = None
    if layer_speed_len.get(0):
        first_layer_speed = round(layer_speed_sum[0] / layer_speed_len[0], 1)
    ts = sorted(travel_speeds)
    travel_med = None
    if ts:
        acc, half = 0.0, travel_total / 2.0
        for sp_, ln in ts:
            acc += ln
            if acc >= half:
                travel_med = round(sp_, 1)
                break

    ltimes = [layer_time[k] for k in sorted(layer_time) if k >= 1 and layer_len.get(k, 0) > 5]
    short_layers = [t for t in ltimes if t < 8.0]
    fl = fan_layers()
    fan_typ = _median([v for v in fl[3:] if v > 0]) if len(fl) > 3 else (max(fl) if fl else None)

    fil_len = e_total
    fil_vol = fil_len * fil_area
    ftype = str(cfg.get('filament_type') or '').split(';')[0].strip().upper()
    density = _DENSITY.get(ftype, 1.24)
    fil_g = round(fil_vol / 1000.0 * density, 1) if fil_len > 0 else None

    est = None
    m = re.search(r'estimated printing time[^=]*=\s*([^\r\n]+)', tail_text + '\n'.join(head_lines))
    if m:
        est = m.group(1).strip()[:30]
    if not est:
        mt = re.search(r'^;TIME:(\d+)', '\n'.join(head_lines), re.M)
        if mt:
            hh, rr = divmod(int(mt.group(1)), 3600)
            est = f"{hh}h {rr // 60}m"
    if not est and total_time:
        h, rem = divmod(int(total_time), 3600)
        est = f"{h}h {rem // 60}m (rough estimate from moves, without acceleration)"

    ret_med = _median(retr_dist)
    out = {
        'slicer': _detect_slicer(head_lines, tail_text),
        'flavor': cfg.get('gcode_flavor', ''),
        'partial': bool(partial),
        'lines': lines_seen,
        'layers': layers,
        'print_height_mm': round(max_z, 2) if max_z else None,
        'footprint_mm': [round(max_x - min_x, 1), round(max_y - min_y, 1)] if max_x > min_x and max_y > min_y else None,
        'estimated_time': est,
        'filament_mm': round(fil_len, 0) if fil_len else None,
        'filament_g': fil_g,
        'layer_height': lh_med,
        'first_layer_height': round(first_lh, 3) if first_lh else None,
        'nozzle_temp_first_layer': first_layer_temp,
        'nozzle_temp': main_temp,
        'nozzle_temp_changes': nozzle_changes,
        'bed_temp_first_layer': bed_first,
        'bed_temp': bed_main,
        'chamber_temp': chamber_events[-1][1] if chamber_events else None,
        'fan_first_on_layer': fan_first_on_layer,
        'fan_max_pct': round(fan_max) if fan_max else 0,
        'fan_typical_pct': round(fan_typ) if fan_typ else None,
        'fan_changes': fan_changes,
        'speed_mm_s': {k: avg_speed(k) for k in ('outer_wall', 'inner_wall', 'infill', 'solid_infill', 'bridge', 'support', 'tower', 'ironing') if avg_speed(k)},
        'speed_max_mm_s': {k: round(v, 1) for k, v in feat_vmax.items() if k in ('outer_wall', 'inner_wall', 'infill', 'solid_infill') and v},
        'first_layer_speed': first_layer_speed,
        'travel_speed': travel_med,
        'flow_mm3_s_peak': round(flow_peak, 1) if flow_peak else None,
        'flow_peak_feature': flow_peak_feature,
        'flow_mm3_s_avg': {k: round(feat_flow_w[k] / feat_flow_t[k], 1) for k in feat_flow_t if feat_flow_t[k] > 0 and k in ('outer_wall', 'inner_wall', 'infill', 'solid_infill')},
        'flow_mm3_s_max': {k: round(v, 1) for k, v in feat_flow_max.items() if k in ('outer_wall', 'inner_wall', 'infill', 'solid_infill')},
        'retractions': len(retr_dist),
        'retraction_mm': ret_med,
        'retraction_speed': round(_median(retr_speed), 1) if retr_speed else None,
        'retractions_per_layer': round(len(retr_dist) / layers, 1) if layers and retr_dist else 0,
        'layer_time_min_s': round(min(ltimes), 1) if ltimes else None,
        'layers_under_8s': len(short_layers),
        'acceleration': accel_events[0] if accel_events else None,
        'acceleration_changes': len(set(accel_events)),
        'pressure_advance': pa_events[0] if pa_events else None,
        'features': sorted({v for v in feat_names.values() if v != 'other'}),
        'tools': sorted(tools),
        'color_changes': m600,
        'commands': {k: v for k, v in cmds.items() if v},
        'config': {k: v for k, v in cfg.items() if v not in ('', 'nil')},
    }
    infill = _first_num(cfg.get('sparse_infill_density') or cfg.get('fill_density') or cfg.get('infill_sparse_density'))
    if infill is not None:
        out['infill_pct'] = infill
    tower = _first_num(cfg.get('prime_tower_width') or cfg.get('wipe_tower_width'))
    if tower is not None and ('tower' in out['features'] or len(tools) > 1 or m600):
        out['prime_tower_width'] = tower
    return out


def settings_from_analysis(a):
    s = {}

    def put(key, value, low, high):
        try:
            v = float(value)
        except (TypeError, ValueError):
            return
        if low <= v <= high:
            s[key] = int(v) if v == int(v) else round(v, 3)

    put('nozzle_temp', a.get('nozzle_temp') or a.get('nozzle_temp_first_layer'), 120, 450)
    put('bed_temp', a.get('bed_temp') or a.get('bed_temp_first_layer'), 0, 150)
    put('layer_height', a.get('layer_height'), 0.04, 1.5)
    sp = a.get('speed_mm_s') or {}
    put('outer_wall_speed', sp.get('outer_wall'), 1, 1000)
    put('inner_wall_speed', sp.get('inner_wall'), 1, 1000)
    put('infill_speed', sp.get('infill'), 1, 1000)
    put('first_layer_speed', a.get('first_layer_speed'), 1, 500)
    put('travel_speed', a.get('travel_speed'), 1, 1500)
    put('retraction_distance', a.get('retraction_mm'), 0, 20)
    put('retraction_speed', a.get('retraction_speed'), 1, 200)
    put('fan_speed', a.get('fan_typical_pct') if a.get('fan_typical_pct') is not None else a.get('fan_max_pct'), 0, 100)
    put('infill', a.get('infill_pct'), 0, 100)
    put('prime_tower_width', a.get('prime_tower_width'), 5, 200)
    speeds = [v for v in (sp.get('outer_wall'), sp.get('inner_wall'), sp.get('infill')) if v]
    if speeds:
        put('print_speed', sorted(speeds)[len(speeds) // 2], 1, 1000)
    return s
