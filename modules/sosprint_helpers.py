"""Stellio — S.O.S Print : conversations, cas de référence, réglages

Module séparé de main.py (même schéma que print_session.py) : main.py appelle `sosprint_helpers.init(globals())` une fois
toutes ses fonctions définies ; init() reçoit les services de main.py puis enregistre les routes.
Généré avec tools/split_module.py ; les tests importent ce module directement avec de faux services.
"""
import base64
import json
import os
import re

_REQUIRED = (
    'SOSPRINT_CONV_PHOTOS_DIR',
    'get_db',
    'session',
)
_OPTIONAL = ()
_OVERRIDABLE = ('base64', 'json', 'os', 're', )

_MAIN = {}
SOSPRINT_CONV_PHOTOS_DIR = None
get_db = None
session = None


SOSPRINT_HARD_MAX_QUESTIONS = 1000

def _sosprint_get_conversation(conv_id, user_id):
    conn = get_db()
    try:
        conv = conn.execute(
            "SELECT * FROM sos_print_conversations WHERE id=? AND user_id=?",
            (conv_id, user_id)
        ).fetchone()
        if not conv:
            return None, []
        messages = conn.execute(
            "SELECT * FROM sos_print_messages WHERE conversation_id=? ORDER BY created_at ASC, id ASC",
            (conv_id,)
        ).fetchall()
        return conv, messages
    finally:
        conn.close()

def _sosprint_touch_conversation(conv_id, **fields):
    if not fields:
        return
    sets = ", ".join(f"{k}=?" for k in fields.keys())
    values = list(fields.values()) + [conv_id]
    conn = get_db()
    try:
        conn.execute(
            f"UPDATE sos_print_conversations SET {sets}, updated_at=CURRENT_TIMESTAMP WHERE id=?",
            values
        )
        conn.commit()
    finally:
        conn.close()

def _sosprint_add_message(conv_id, role, content='', image_filename=None):
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO sos_print_messages (conversation_id, role, content, image_filename) VALUES (?, ?, ?, ?)",
            (conv_id, role, content, image_filename)
        )
        conn.commit()
    finally:
        conn.close()

def _sosprint_conversation_photos_b64(conv_id, max_photos=3):
    conn = get_db()
    try:
        rows = conn.execute(
            """SELECT image_filename FROM sos_print_messages
               WHERE conversation_id=? AND image_filename IS NOT NULL
               ORDER BY created_at DESC, id DESC LIMIT ?""",
            (conv_id, max_photos)
        ).fetchall()
    finally:
        conn.close()
    out = []
    for r in rows:
        path = os.path.join(SOSPRINT_CONV_PHOTOS_DIR, r['image_filename'])
        try:
            with open(path, 'rb') as f:
                out.append(base64.b64encode(f.read()).decode('utf-8'))
        except Exception:
            continue
    return out

def _sosprint_resolved_reference_cases(user_id, material, description, exclude_conv_id=None, limit=3):
    conn = get_db()
    try:
        rows = conn.execute(
            """SELECT id, material, description, resolution_note, last_causes, updated_at
               FROM sos_print_conversations
               WHERE user_id=? AND status='resolved' AND resolution_note != ''
               ORDER BY updated_at DESC LIMIT 40""",
            (user_id,)
        ).fetchall()
    finally:
        conn.close()

    stopwords = {
        'le','la','les','de','des','du','un','une','et','ou','a','au','aux','en','sur','dans',
        'mon','ma','mes','avec','pour','ce','cette','ces','est','sont','plus','moins','tres',
        'the','and','with','for','has','have','this','that'
    }
    desc_words = {
        re.sub(r'[^a-zà-ÿ0-9]', '', w.lower())
        for w in (description or '').split()
    }
    desc_words = {w for w in desc_words if len(w) >= 4 and w not in stopwords}

    scored = []
    for r in rows:
        if exclude_conv_id and r['id'] == exclude_conv_id:
            continue
        score = 0
        if (r['material'] or '').upper() == (material or '').upper():
            score += 2
        row_words = {
            re.sub(r'[^a-zà-ÿ0-9]', '', w.lower())
            for w in (r['description'] or '').split()
        }
        score += len(desc_words & row_words)
        if score > 0:
            scored.append((score, r))

    scored.sort(key=lambda x: x[0], reverse=True)
    out = []
    for score, r in scored[:limit]:
        try:
            causes = json.loads(r['last_causes']) if r['last_causes'] else []
        except Exception:
            causes = []
        out.append({
            "description": r['description'],
            "resolution_note": r['resolution_note'],
            "causes": causes,
        })
    return out

def _sosprint_reference_cases_block(cases: list) -> str:
    if not cases:
        return ""
    lines = []
    for c in cases:
        lines.append(
            f"- Problem: \"{(c['description'] or '')[:150]}\" → Confirmed working fix: "
            f"\"{(c['resolution_note'] or '')[:200]}\""
        )
    return (
        "Reference: this user has already SOLVED these similar problems before (confirmed fixes, "
        "not just hypotheses). Give them real weight if they match the current case:\n"
        + "\n".join(lines) + "\n"
    )

_SOSPRINT_STOP = frozenset((
    'the', 'and', 'for', 'you', 'your', 'are', 'was', 'were', 'have', 'has', 'did', 'does', 'with', 'that', 'this', 'from', 'what', 'which', 'when', 'how',
    'est', 'sont', 'les', 'des', 'une', 'vous', 'votre', 'vos', 'avez', 'avec', 'que', 'qui', 'quel', 'quelle', 'quels', 'quelles', 'dans', 'sur', 'pour', 'pas', 'plus', 'aux', 'est-ce',
    'der', 'die', 'das', 'und', 'sie', 'ist', 'sind', 'haben', 'mit', 'für', 'ein', 'eine', 'wie', 'was', 'welche',
    'los', 'las', 'una', 'usted', 'tiene', 'con', 'por', 'para', 'qué', 'cuál', 'como', 'cómo', 'del',
    'uma', 'você', 'tem', 'com', 'para', 'qual', 'quais', 'como', 'dos', 'das', 'nos',
    'gli', 'una', 'che', 'con', 'per', 'quale', 'quali', 'come', 'nel', 'della', 'hai', 'avete',
))


def _sosprint_tokens(text):
    import unicodedata
    t = unicodedata.normalize('NFKD', str(text or '').lower())
    t = ''.join(ch for ch in t if not unicodedata.combining(ch))
    out = set()
    for w in re.findall(r'[a-z0-9]+|[\u4e00-\u9fff\u3040-\u30ff]', t):
        if re.match(r'[\u4e00-\u9fff\u3040-\u30ff]', w):
            out.add(w)
        elif len(w) >= 4 and w not in _SOSPRINT_STOP:
            out.add(w[:6])
    return out


def _sosprint_is_repeat(question, asked, threshold=0.55):
    qt = _sosprint_tokens(question)
    if not qt:
        return False
    qn = ' '.join(sorted(qt))
    import difflib
    for old in asked:
        ot = _sosprint_tokens(old)
        if not ot:
            continue
        inter = len(qt & ot)
        union = len(qt | ot)
        if union and inter / union >= threshold:
            return True
        if min(len(qt), len(ot)) >= 2 and inter / min(len(qt), len(ot)) >= 0.85:
            return True
        if difflib.SequenceMatcher(None, qn, ' '.join(sorted(ot))).ratio() >= 0.82:
            return True
    return False


_SOSPRINT_CLOSED_MODELS = re.compile(
    r"(?<![a-z0-9])(x1c|x1e|x1 ?carbon|x1|p1s|p2s|h2[dsc]|h3c|p3c|voron|trident|ratrig|qidi|q1 ?pro|x-?max|x-?plus|x-?smart|core ?one|"
    r"k1c|k1 ?max|k1|k2 ?plus|k2|ad5x|adventurer ?5|raise3d|ultimaker|zortrax|centauri|kobra ?s1|snapmaker ?(?:j1|u1|artisan)|"
    r"bambu ?lab ?(?:x1|p1s|h2))(?![a-z0-9])", re.IGNORECASE)

_SOSPRINT_ENV_QUESTION = re.compile(
    r"temp[ée]rature (?:ambiante|de la pi[èe]ce|de la salle|du local|de l.atelier|dans la pi[èe]ce)|ambiant|courants? d.air|"
    r"humidit[ée] (?:ambiante|de la pi[èe]ce|de l.air)|pi[èe]ce (?:est|froide|chaude|ferm)|atelier|garage|"
    r"(?:imprimante|machine|caisson|enceinte).{0,40}(?:ferm[ée]e?|ouverte?|enclos|caisson|enceinte|capot)|"
    r"room temperature|ambient|drafts?|draughts?|enclosure|air conditioning|"
    r"raumtemperatur|umgebungstemperatur|zugluft|geh[äa]use|"
    r"temperatura ambiente|corrientes? de aire|correntes? de ar|correnti d.aria|"
    r"室温|环境温度|穿堂风|通风|密闭|封闭|室内温度|"
    r"周囲温度|隙間風|エンクロージャ", re.IGNORECASE)


def _sosprint_enclosure_state(name='', brand='', cfg=None, chamber_sensor=False):
    cfg = cfg if isinstance(cfg, dict) else {}
    for k, v in cfg.items():
        kl = str(k).lower()
        if any(w in kl for w in ('enclos', 'caisson', 'closed', 'ferme')):
            vs = str(v).strip().lower()
            if vs in ('1', 'true', 'yes', 'oui', 'closed', 'ferme', 'fermé', 'fermée', 'enclosed'):
                return 'closed'
            if vs in ('0', 'false', 'no', 'non', 'open', 'ouvert', 'ouverte'):
                return 'open'
    if chamber_sensor:
        return 'closed'
    hay = ' '.join(str(x) for x in (name, brand, cfg.get('model'), cfg.get('printer_model'), cfg.get('type')) if x)
    if hay and _SOSPRINT_CLOSED_MODELS.search(hay):
        return 'closed'
    return ''


def _sosprint_is_env_question(question):
    return bool(_SOSPRINT_ENV_QUESTION.search(str(question or '')))


def _sosprint_clean_question(question):
    q = re.sub(r'\s+', ' ', str(question or '')).strip()
    q = re.sub(r'^(?:\d+[\).:-]\s*|[-*•]\s*)', '', q).strip('"\'“”«» ')
    m = re.search(r'[?？]', q)
    if m:
        q = q[:m.end()]
    return q[:240]


def _sosprint_asked_questions(qa_history, conversation_id=None, user_id=None):
    asked = []
    for qa in qa_history or []:
        if isinstance(qa, dict) and qa.get('question'):
            asked.append(str(qa['question']))
    if conversation_id and user_id:
        try:
            _conv, msgs = _sosprint_get_conversation(int(conversation_id), user_id)
            for m in msgs or []:
                if m['role'] == 'question' and m['content']:
                    asked.append(str(m['content']))
        except Exception:
            pass
    seen, out = set(), []
    for q in asked:
        k = q.strip().lower()
        if k and k not in seen:
            seen.add(k)
            out.append(q.strip())
    return out


SOSPRINT_QUESTION_RULES = (
    "Rules for the question (strict): ask exactly ONE question, short, in one sentence, that the user can answer from what they can see or do; "
    "it must be directly useful to rule out or confirm one of the remaining hypotheses; it must be consistent with everything already "
    "known (the problem description, the settings, the printer environment and every earlier answer, which are facts: never contradict them "
    "or ask about something they already settle). Never ask the same thing twice, even reworded or about the same topic: if a point "
    "was asked, treat its answer as final and move on to a different aspect. Do not assume anything the user did not say.\n"
)



def _sosprint_section(raw_text: str, start_marker: str, end_marker: str = None) -> str:
    idx = raw_text.upper().find(start_marker.upper())
    if idx == -1:
        return ""
    start = idx + len(start_marker)
    if end_marker:
        end_idx = raw_text.upper().find(end_marker.upper(), start)
        if end_idx != -1:
            return raw_text[start:end_idx].strip()
    return raw_text[start:].strip()

def _sosprint_parse_causes(block: str, max_items: int = 6) -> list:
    causes = []
    for line in block.splitlines():
        line = line.strip()
        line = re.sub(r'^[-*•]\s*', '', line)
        line = re.sub(r'^\d+[\.\)]\s*', '', line)
        line = line.split('|')[0].strip(' .')
        if line:
            causes.append(line)
        if len(causes) >= max_items:
            break
    return causes

def _sosprint_parse_hypotheses(block: str, max_items: int = 10) -> list:
    """Lignes « - cause | probabilité % | pourquoi / test rapide » → [{'cause', 'pct', 'why'}] (tolérant : champs facultatifs)."""
    out = []
    for line in (block or '').splitlines():
        line = re.sub(r'^[-*•]\s*', '', line.strip())
        line = re.sub(r'^\d+[\.\)]\s*', '', line)
        if not line:
            continue
        parts = [x.strip() for x in line.split('|')]
        cause = parts[0].strip(' .')
        if not cause or cause.upper().startswith(('QUESTION', 'STATUS')):
            continue
        pct, why = None, ''
        for extra in parts[1:]:
            m = re.fullmatch(r'~?\s*(\d{1,3})\s*%?', extra)
            if m and pct is None:
                pct = max(0, min(100, int(m.group(1))))
            elif extra and not why:
                why = extra[:160]
        out.append({'cause': cause[:120], 'pct': pct, 'why': why})
        if len(out) >= max_items:
            break
    return out

def _sosprint_parse_eliminated(block: str) -> list:
    first_line = block.splitlines()[0].strip() if block.strip() else ''
    if not first_line or first_line.strip('. ').lower() in ('none', 'aucun', 'aucune'):
        return []
    return [e.strip(' .') for e in first_line.split(',') if e.strip(' .')]

SOSPRINT_SETTING_FIELDS = {
    'nozzle_temp':         ('Nozzle temperature', '°C', 120, 450),
    'bed_temp':            ('Bed temperature', '°C', 0, 150),
    'layer_height':        ('Layer height', 'mm', 0.04, 1.5),
    'print_speed':         ('Print speed', 'mm/s', 1, 1000),
    'first_layer_speed':   ('First layer speed', 'mm/s', 1, 500),
    'outer_wall_speed':    ('Outer wall speed', 'mm/s', 1, 1000),
    'inner_wall_speed':    ('Inner wall speed', 'mm/s', 1, 1000),
    'infill_speed':        ('Sparse infill speed', 'mm/s', 1, 1000),
    'travel_speed':        ('Travel speed', 'mm/s', 1, 1500),
    'prime_tower_width':   ('Purge / prime tower width', 'mm', 5, 200),
    'retraction_distance': ('Retraction distance', 'mm', 0, 20),
    'retraction_speed':    ('Retraction speed', 'mm/s', 1, 200),
    'fan_speed':           ('Cooling fan speed', '%', 0, 100),
    'infill':              ('Infill density', '%', 0, 100),
}

def _sosprint_clean_settings(raw) -> dict:
    if isinstance(raw, str):
        try:
            raw = json.loads(raw) if raw.strip() else {}
        except Exception:
            return {}
    if not isinstance(raw, dict):
        return {}
    out = {}
    for key, (_label, _unit, low, high) in SOSPRINT_SETTING_FIELDS.items():
        value = raw.get(key)
        if value in (None, ''):
            continue
        try:
            num = float(str(value).replace(',', '.'))
        except (TypeError, ValueError):
            continue
        if not (low <= num <= high):
            continue
        out[key] = int(num) if num == int(num) else round(num, 3)
    notes = re.sub(r'\s+', ' ', str(raw.get('notes') or '')).strip()[:500]
    if notes:
        out['notes'] = notes
    profile_name = re.sub(r'\s+', ' ', str(raw.get('profile_name') or '')).strip()[:120]
    if profile_name:
        out['profile_name'] = profile_name
        profile_slicer = re.sub(r'[^A-Za-z0-9 _.-]+', '', str(raw.get('profile_slicer') or '')).strip()[:40]
        if profile_slicer:
            out['profile_slicer'] = profile_slicer
        state = str(raw.get('profile_state') or '').strip().lower()
        if state in ('unchanged', 'modified'):
            out['profile_state'] = state
            changes = re.sub(r'\s+', ' ', str(raw.get('profile_changes') or '')).strip()[:500]
            if state == 'modified' and changes:
                out['profile_changes'] = changes
    return out

_SPEED_FIELDS = ('print_speed', 'first_layer_speed', 'outer_wall_speed', 'inner_wall_speed', 'infill_speed',
                 'travel_speed', 'retraction_speed')

SOSPRINT_SPEED_RULE_ASK = (
    "No printing speeds were provided. Speeds matter for most failures (stringing, blobs, ringing, layer shifts, "
    "under-extrusion, weak or messy layers, poor first layer, warping): when the problem could be related to speed, "
    "ASK the user for the relevant speeds (print speed, first layer speed, outer wall, travel, retraction) "
    "BEFORE concluding, and never guess them.\n"
)
SOSPRINT_SPEED_RULE_USE = (
    "Take the speeds into account: judge them for this material and printer (flexible filaments and small nozzles need "
    "slow speeds; fast speeds with high temperatures cause stringing and under-extrusion; a fast first layer hurts adhesion; "
    "check the maximum volumetric flow = speed × layer height × line width). If a speed that matters for the problem is "
    "missing, ask for it before concluding.\n"
)

SOSPRINT_MULTICOLOR_RULE = (
    "Multicolor / multi-material prints (AMS, MMU, CFS, toolchanger, several filaments, color changes): if the user mentions "
    "several colors or materials, or a purge / prime / wipe tower, the tower is a prime suspect when it detaches, wobbles, "
    "collapses, falls onto the print, strings, prints badly or when colors mix or blob at changes. In that case check, one "
    "question at a time and only what is not already known: is the tower enabled, its width and position (away from the part, "
    "well inside the bed), its first-layer adhesion (brim, bed temperature, clean plate), purge / flush volumes, tower speed and "
    "layer height, number of color changes and the height of the print (a tall thin tower needs a wider base and slower speed). "
    "If the symptoms hint at multicolor (color bleeding, blobs at changes, a tower) but it is unclear, ask once whether the print "
    "is multicolor. Never assume the print is single-color when the user says otherwise.\n"
)

_GCODE_SCALAR_KEYS = (
    'slicer', 'flavor', 'partial', 'layers', 'print_height_mm', 'estimated_time', 'filament_mm', 'filament_g', 'layer_height', 'first_layer_height',
    'nozzle_temp_first_layer', 'nozzle_temp', 'nozzle_temp_changes', 'bed_temp_first_layer', 'bed_temp', 'chamber_temp', 'fan_first_on_layer',
    'fan_max_pct', 'fan_typical_pct', 'fan_changes', 'first_layer_speed', 'travel_speed', 'flow_mm3_s_peak', 'flow_peak_feature', 'retractions',
    'retraction_mm', 'retraction_speed', 'retractions_per_layer', 'layer_time_min_s', 'layers_under_8s', 'acceleration', 'acceleration_changes',
    'pressure_advance', 'color_changes', 'infill_pct', 'prime_tower_width',
)
_GCODE_DICT_KEYS = ('speed_mm_s', 'speed_max_mm_s', 'flow_mm3_s_avg', 'flow_mm3_s_max', 'commands', 'config')
_GCODE_LIST_KEYS = ('features', 'tools', 'footprint_mm')

_MATERIAL_RANGES = {
    'PLA': ((185, 230), (0, 70)), 'PETG': ((220, 260), (65, 90)), 'ABS': ((230, 270), (85, 115)), 'ASA': ((235, 275), (85, 115)),
    'TPU': ((200, 245), (0, 70)), 'PA': ((240, 295), (60, 100)), 'PC': ((250, 310), (90, 120)),
}


def _sosprint_clean_gcode_analysis(raw):
    if isinstance(raw, str):
        try:
            raw = json.loads(raw) if raw.strip() else {}
        except Exception:
            return {}
    if not isinstance(raw, dict):
        return {}
    out = {}
    for k in _GCODE_SCALAR_KEYS:
        v = raw.get(k)
        if isinstance(v, bool) or (isinstance(v, (int, float)) and abs(v) < 1e9):
            out[k] = v
        elif isinstance(v, str) and v:
            out[k] = v[:80]
    for k in _GCODE_DICT_KEYS:
        v = raw.get(k)
        if isinstance(v, dict):
            out[k] = {str(a)[:40]: (b if isinstance(b, (int, float)) and not isinstance(b, bool) else str(b)[:80]) for a, b in list(v.items())[:60]}
    for k in _GCODE_LIST_KEYS:
        v = raw.get(k)
        if isinstance(v, list):
            out[k] = [x if isinstance(x, (int, float)) else str(x)[:40] for x in v[:12]]
    fname = re.sub(r'[\r\n]+', ' ', str(raw.get('filename') or '')).strip()[:100]
    if fname:
        out['filename'] = fname
    return out if len(out) > 1 or (out and 'filename' not in out) else {}


def _sosprint_gcode_observations(a, material=''):
    obs = []
    mat = ''
    for key in _MATERIAL_RANGES:
        if key.lower() in str(material or '').lower():
            mat = key
            break
    if not mat:
        ft = str((a.get('config') or {}).get('filament_type') or '').upper()
        for key in _MATERIAL_RANGES:
            if key in ft:
                mat = key
                break
    nozzle = a.get('nozzle_temp')
    if mat and nozzle:
        lo, hi = _MATERIAL_RANGES[mat][0]
        if nozzle < lo:
            obs.append(f"nozzle {nozzle:g} °C is BELOW the usual {lo}-{hi} °C range for {mat}")
        elif nozzle > hi:
            obs.append(f"nozzle {nozzle:g} °C is ABOVE the usual {lo}-{hi} °C range for {mat}")
    bed = a.get('bed_temp')
    if mat and bed is not None:
        lo, hi = _MATERIAL_RANGES[mat][1]
        if bed > hi:
            obs.append(f"bed {bed:g} °C is above the usual maximum ({hi} °C) for {mat}")
        elif bed < lo and bed > 0:
            obs.append(f"bed {bed:g} °C is below the usual minimum ({lo} °C) for {mat}")
        elif bed == 0 and lo > 0:
            obs.append(f"bed heater is off in the G-code although {mat} usually needs {lo}-{hi} °C")
    if a.get('nozzle_temp_first_layer') and nozzle and abs(a['nozzle_temp_first_layer'] - nozzle) >= 15:
        obs.append(f"first-layer nozzle {a['nozzle_temp_first_layer']:g} °C differs by {abs(a['nozzle_temp_first_layer'] - nozzle):g} °C from the rest of the print ({nozzle:g} °C)")
    if a.get('nozzle_temp_changes'):
        obs.append(f"the nozzle temperature changes {a['nozzle_temp_changes']} more time(s) during the print")
    fl = a.get('first_layer_speed')
    if fl and fl > 45:
        obs.append(f"first layer printed at about {fl:g} mm/s (fast for adhesion)")
    ff = a.get('fan_first_on_layer')
    if ff is not None and ff <= 1 and mat in ('ABS', 'ASA', 'PC', 'PA', 'PETG'):
        obs.append(f"part-cooling fan already runs from layer {ff} ({mat} usually needs little or no fan, especially on the first layers)")
    if mat in ('ABS', 'ASA', 'PC', 'PA') and (a.get('fan_typical_pct') or 0) > 30:
        obs.append(f"fan typically at {a['fan_typical_pct']:g} % for {mat} (prone to warping and weak layers)")
    if a.get('fan_max_pct') == 0 and mat in ('PLA', 'TPU'):
        obs.append("the part-cooling fan is never switched on (poor overhangs, stringing and heat creep are likely for " + mat + ")")
    peak = a.get('flow_mm3_s_peak')
    if peak and peak > 12:
        obs.append(f"peak volumetric flow {peak:g} mm³/s on '{a.get('flow_peak_feature') or '?'}' (standard hotends top out around 10-15 mm³/s, which can cause under-extrusion)")
    if a.get('layers_under_8s'):
        obs.append(f"{a['layers_under_8s']} layer(s) take under 8 s (minimum {a.get('layer_time_min_s')} s): little time to cool, risk of deformation, blobs and poor overhangs")
    if not a.get('retractions') and a.get('travel_speed'):
        obs.append("no retraction at all although the head makes travel moves (stringing / oozing expected)")
    elif (a.get('retractions_per_layer') or 0) > 40:
        obs.append(f"very many retractions ({a['retractions_per_layer']:g} per layer on average)")
    nozzle_d = _sosprint_first_float((a.get('config') or {}).get('nozzle_diameter'))
    lh = a.get('layer_height')
    if nozzle_d and lh:
        if lh > 0.8 * nozzle_d:
            obs.append(f"layer height {lh:g} mm is above 80 % of the {nozzle_d:g} mm nozzle")
        elif lh < 0.1 * nozzle_d:
            obs.append(f"layer height {lh:g} mm is very small for a {nozzle_d:g} mm nozzle")
    if (a.get('acceleration') or 0) > 6000:
        obs.append(f"acceleration {a['acceleration']:g} mm/s² (ringing / layer shifts risk on a lightweight or loose machine)")
    if a.get('color_changes') or len(a.get('tools') or []) > 1:
        obs.append("multi-material or colour-change print")
    if a.get('partial'):
        obs.append("the file was only partly analysed (very large file): figures cover the beginning of the print")
    return obs


def _sosprint_first_float(value):
    m = re.search(r'-?\d+(?:\.\d+)?', str(value or ''))
    return float(m.group(0)) if m else None


def _sosprint_gcode_block(analysis, material=''):
    a = _sosprint_clean_gcode_analysis(analysis)
    if not a:
        return ""
    def fmt(v):
        return f"{v:g}" if isinstance(v, float) else str(v)
    parts = []
    head = []
    if a.get('slicer'):
        head.append(f"sliced with {a['slicer']}")
    if a.get('filename'):
        head.append(f"file \"{a['filename']}\"")
    if a.get('layers'):
        head.append(f"{a['layers']} layers" + (f", {fmt(a['print_height_mm'])} mm tall" if a.get('print_height_mm') else ""))
    if a.get('estimated_time'):
        head.append(f"estimated time {a['estimated_time']}")
    if a.get('filament_g'):
        head.append(f"about {fmt(a['filament_g'])} g of filament")
    if head:
        parts.append("; ".join(head))
    temps = []
    if a.get('nozzle_temp') is not None:
        temps.append(f"nozzle {fmt(a['nozzle_temp'])} °C" + (f" (first layer {fmt(a['nozzle_temp_first_layer'])} °C)" if a.get('nozzle_temp_first_layer') not in (None, a.get('nozzle_temp')) else ""))
    if a.get('bed_temp') is not None:
        temps.append(f"bed {fmt(a['bed_temp'])} °C" + (f" (first layer {fmt(a['bed_temp_first_layer'])} °C)" if a.get('bed_temp_first_layer') not in (None, a.get('bed_temp')) else ""))
    if a.get('chamber_temp') is not None:
        temps.append(f"chamber {fmt(a['chamber_temp'])} °C")
    if temps:
        parts.append("temperatures: " + ", ".join(temps))
    geo = []
    if a.get('layer_height') is not None:
        geo.append(f"layer height {fmt(a['layer_height'])} mm")
    if a.get('first_layer_height') is not None:
        geo.append(f"first layer {fmt(a['first_layer_height'])} mm")
    if a.get('infill_pct') is not None:
        geo.append(f"infill {fmt(a['infill_pct'])} %")
    if geo:
        parts.append(", ".join(geo))
    sp = a.get('speed_mm_s') or {}
    spd = [f"{k.replace('_', ' ')} {fmt(v)}" for k, v in sp.items()]
    if a.get('first_layer_speed') is not None:
        spd.insert(0, f"first layer {fmt(a['first_layer_speed'])}")
    if a.get('travel_speed') is not None:
        spd.append(f"travel {fmt(a['travel_speed'])}")
    if spd:
        parts.append("average speeds mm/s: " + ", ".join(spd))
    fl = a.get('flow_mm3_s_max') or {}
    if a.get('flow_mm3_s_peak') is not None:
        parts.append("volumetric flow mm³/s: peak " + fmt(a['flow_mm3_s_peak']) + (" (" + ", ".join(f"{k.replace('_', ' ')} max {fmt(v)}" for k, v in fl.items()) + ")" if fl else ""))
    ret = []
    if a.get('retractions') is not None:
        ret.append(f"{a['retractions']} retractions")
    if a.get('retraction_mm') is not None:
        ret.append(f"typically {fmt(a['retraction_mm'])} mm at {fmt(a.get('retraction_speed'))} mm/s")
    if ret:
        parts.append("retraction: " + ", ".join(ret))
    fan = []
    if a.get('fan_first_on_layer') is not None:
        fan.append(f"fan starts at layer {a['fan_first_on_layer']}")
    if a.get('fan_typical_pct') is not None:
        fan.append(f"typically {fmt(a['fan_typical_pct'])} %")
    if a.get('fan_max_pct') is not None:
        fan.append(f"max {fmt(a['fan_max_pct'])} %")
    if fan:
        parts.append("part-cooling fan: " + ", ".join(fan))
    misc = []
    if a.get('acceleration') is not None:
        misc.append(f"acceleration {fmt(a['acceleration'])} mm/s²")
    if a.get('pressure_advance') is not None:
        misc.append(f"pressure/linear advance {fmt(a['pressure_advance'])}")
    cm = a.get('commands') or {}
    if cm.get('G29') or cm.get('bed_mesh') or cm.get('qgl') or cm.get('z_tilt'):
        misc.append("bed levelling / mesh commands present")
    elif cm.get('G28'):
        misc.append("homing but no bed levelling or mesh command in the file")
    if a.get('features'):
        misc.append("line types present: " + ", ".join(a['features']))
    if misc:
        parts.append("; ".join(misc))
    cfg = a.get('config') or {}
    keep = [f"{k}={v}" for k, v in cfg.items() if k in ('filament_type', 'nozzle_diameter', 'filament_settings_id', 'print_settings_id', 'printer_settings_id', 'wall_loops', 'perimeters', 'top_shell_layers', 'bottom_shell_layers', 'seam_position', 'enable_support', 'support_material', 'brim_type', 'enable_arc_fitting', 'filament_flow_ratio', 'max_volumetric_speed', 'filament_max_volumetric_speed', 'slow_down_layer_time', 'z_hop', 'ironing_type')]
    if keep:
        parts.append("slicer settings found in the file: " + "; ".join(keep[:14]))
    obs = _sosprint_gcode_observations(a, material)
    block = ("G-code of the failed print, analysed by Stellio (measured on the real file: these figures are facts about what the printer was told to do, "
             "and are more reliable than settings typed by hand):\n" + "\n".join("- " + p for p in parts) + "\n")
    if obs:
        block += "Points the G-code itself raises (verify against the symptoms, they are leads and not conclusions):\n" + "\n".join("- " + o for o in obs) + "\n"
    block += ("Cross-check the G-code, the typed settings, the printer environment, the photo and every answer: point out any contradiction (for example a typed "
              "setting that differs from the G-code) and give priority to hypotheses supported by several independent sources. Do not ask about a value "
              "already measured in the G-code.\n")
    return block


def _sosprint_conversation_gcode_block(conversation_id, material=''):
    try:
        conv, _msgs = _sosprint_get_conversation(int(conversation_id), session['user_id'])
        if conv and 'gcode_analysis' in conv.keys():
            return _sosprint_gcode_block(conv['gcode_analysis'], material)
    except Exception:
        pass
    return ""



def _sosprint_settings_block(settings) -> str:
    cleaned = _sosprint_clean_settings(settings)
    if not cleaned:
        return SOSPRINT_SPEED_RULE_ASK + SOSPRINT_MULTICOLOR_RULE
    parts = [f"{label}: {cleaned[key]} {unit}" for key, (label, unit, _lo, _hi) in SOSPRINT_SETTING_FIELDS.items() if key in cleaned]
    block = ""
    if cleaned.get('profile_name'):
        slicer_txt = f" ({cleaned['profile_slicer']})" if cleaned.get('profile_slicer') else ""
        block += f"The user printed with the slicer profile \"{cleaned['profile_name']}\"{slicer_txt}. "
        state = cleaned.get('profile_state')
        if state == 'unchanged':
            block += "They confirm they used it unchanged, so the values below are the real print settings.\n"
        elif state == 'modified':
            block += "They changed some settings compared to this profile; the values below are the ones they entered and are the real print settings."
            if cleaned.get('profile_changes'):
                block += f" What they say they changed: \"{cleaned['profile_changes']}\"."
            block += "\n"
        else:
            block += ("They did not say whether they changed anything compared to this profile: the values below come from the profile "
                      "and may differ from what was really used; if it matters, you may ask once whether some settings were modified.\n")
    block += "Print settings used when the print failed (entered by the user, treat them as facts): " + \
            ("; ".join(parts) if parts else "none given besides the remarks below") + ".\n"
    if cleaned.get('notes'):
        block += f"Other settings or remarks from the user: \"{cleaned['notes']}\"\n"
    block += SOSPRINT_SPEED_RULE_USE if any(k in cleaned for k in _SPEED_FIELDS) else SOSPRINT_SPEED_RULE_ASK
    block += SOSPRINT_MULTICOLOR_RULE
    block += (
        "Use these values to target your answer: name the exact slicer setting to change and a concrete value "
        "to try, relative to the current value (for example \"nozzle 215 °C → 205 °C\"); do not suggest changing "
        "a setting that already looks appropriate for this material; do not ask about a setting already given.\n"
    )
    return block

def _sosprint_conversation_settings_block(conversation_id) -> str:
    try:
        conv, _msgs = _sosprint_get_conversation(int(conversation_id), session['user_id'])
        if conv and 'print_settings' in conv.keys():
            return _sosprint_settings_block(conv['print_settings'])
    except Exception:
        pass
    return _sosprint_settings_block({})


_ROUTES = (
)


def init(ns, routes=True):
    """Reçoit les services de main.py (dict des globals) et enregistre les routes Flask."""
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"sosprint_helpers.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL + _OVERRIDABLE:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = g[d](view)
            g['app'].add_url_rule(rule, endpoint=fname, view_func=view, methods=methods)
    return {}
