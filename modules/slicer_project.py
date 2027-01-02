"""Stellio — projet 3MF temporaire pour l'envoi au slicer.

Le slicer ouvre souvent un fichier sans tenir compte des options de ligne de commande (--load-settings, --load-filaments) :
les réglages imprimante, process et filament choisis dans Stellio ne sont alors pas appliqués. Ce module fabrique une COPIE
temporaire du modèle au format 3MF qui embarque ces réglages (Metadata/project_settings.config pour la famille Orca/Bambu,
Metadata/Slic3r_PE.config pour la famille Prusa). Le fichier d'origine n'est jamais modifié ; la copie vit hors des sources
de la bibliothèque et est supprimée automatiquement.
"""
import io
import json
import os
import re
import secrets
import shutil
import tempfile
import threading
import time
import zipfile

from modules._hashing import sha1 as _hl_sha1

try:
    from modules.slicer_schema import LIST_KEYS
    from modules.slicer_defaults import PROCESS_DEFAULTS, MACHINE_DEFAULTS
except ImportError:
    from slicer_schema import LIST_KEYS
    from slicer_defaults import PROCESS_DEFAULTS, MACHINE_DEFAULTS

JSON_CONFIG = 'Metadata/project_settings.config'
INI_CONFIG = 'Metadata/Slic3r_PE.config'
SKIP_JSON_KEYS = {'name', 'from', 'inherits', 'instantiation', 'setting_id', 'filament_id', 'base_id', 'type', 'is_custom_defined', 'version'}
SKIP_INI_KEYS = {'inherits', 'compatible_printers', 'compatible_printers_condition', 'compatible_prints', 'compatible_prints_condition'}
TMP_PREFIX = 'send_'
KEEP_SECONDS = 900
SWEEP_SECONDS = 7200


OPC_SEP = '::'


def _opc_split(path):
    text = str(path)
    low = text.lower()
    i = low.find('.opc' + OPC_SEP)
    if i < 0:
        return None
    return text[:i + 4], text[i + 4 + len(OPC_SEP):]


def _read_json(path):
    parts = _opc_split(path)
    if parts:
        with zipfile.ZipFile(parts[0]) as z:
            if z.getinfo(parts[1]).file_size > 4000000:
                raise ValueError('profil trop volumineux')
            data = json.loads(z.read(parts[1]).decode('utf-8', 'replace'))
        if not isinstance(data, dict):
            raise ValueError('profil JSON inattendu')
        return data
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError('profil JSON inattendu')
    return data


MIN_ZERO_PERCENT_KEYS = ('seam_gap',)
VARIANT_KEYS = {'filament': 'filament_extruder_variant', 'process': 'print_extruder_variant', 'print': 'print_extruder_variant',
                'machine': 'printer_extruder_variant', 'printer': 'printer_extruder_variant'}


def _unquote(v):
    v = v.strip()
    while len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        v = v[1:-1].strip()
    return v


def _split_variants(v):
    if isinstance(v, list):
        return [_unquote(str(x)) for x in v]
    if not isinstance(v, str) or not v.strip():
        return []
    return [_unquote(x) for x in re.findall(r'"[^"]*"|[^;]+', v) if x.strip()]


def _split_plain(v):
    if re.search(r'[\s{}\[\]]', v) or ',' not in v:
        return None
    return [x.strip() for x in v.split(',')]


def normalize_profile(prof, kind):
    """Met un profil au format projet : les profils exportés écrivent les tableaux en texte (« 250,250,250 ») et répètent les valeurs pour chaque variante d'extrudeur ; on garde la première variante."""
    kind = str(kind or '').lower()
    vkey = VARIANT_KEYS.get(kind)
    variants = _split_variants(prof.get(vkey)) if vkey else []
    nvar = len(variants)
    out = {}
    for key, value in prof.items():
        if key == vkey:
            out[key] = variants[:1] or value
            continue
        is_list_key = key in LIST_KEYS or kind == 'filament'
        if isinstance(value, str):
            parts = _split_plain(value) if is_list_key else None
            if parts is not None:
                value = [_unquote(x) for x in parts]
            elif is_list_key and key not in SKIP_JSON_KEYS:
                value = [_unquote(value)]
            elif nvar > 1:
                plain = _split_plain(value)
                if plain is not None and len(plain) == nvar:
                    value = _unquote(plain[0])
        if isinstance(value, list) and nvar > 1 and len(value) == nvar:
            value = value[:1]
        out[key] = value
    return out

MAX_INHERIT_DEPTH = 8
PROFILE_KIND_DIRS = ('process', 'machine', 'filament', 'print', 'printer')


def default_system_roots():
    """Dossiers de profils système des slicers de la famille Orca/Bambu installés à leur emplacement habituel."""
    names = ('OrcaSlicer', 'Orca Slicer', 'BambuStudio', 'Bambu Studio', 'SnapmakerOrca', 'Snapmaker_Orca', 'Snapmaker Orca', 'QIDIStudio', 'QIDI Studio',
             'ElegooSlicer', 'Elegoo Slicer', 'AnycubicSlicerNext', 'Anycubic Slicer Next', 'SovolSlicer', 'Sovol Slicer', 'Orca-Flashforge', 'OrcaFlashforge', 'Orca Flashforge')
    bases = [os.environ.get(v) for v in ('ProgramFiles', 'ProgramFiles(x86)', 'LOCALAPPDATA')]
    out = []
    for base in bases:
        for n in names:
            if base:
                out.append(os.path.join(base, n, 'resources', 'profiles'))
    appdata = [os.environ.get('APPDATA'), os.path.expanduser('~/.config'), os.path.expanduser('~/Library/Application Support')]
    for base in appdata:
        for n in names:
            if base:
                out.append(os.path.join(base, n, 'system'))
    out += ['/Applications/OrcaSlicer.app/Contents/Resources/profiles', '/opt/orcaslicer/resources/profiles', '/usr/share/OrcaSlicer/profiles']
    return [p for p in out if os.path.isdir(p)]


def _profile_roots(path, extra_roots=None):
    roots = []
    parts = os.path.normpath(path).split(os.sep)
    for i, part in enumerate(parts):
        if re.fullmatch(r'user\d*', part.lower()) and i > 0 and i < len(parts) - 1:
            base = os.sep.join(parts[:i]) or os.sep
            roots += [os.path.join(base, 'system'), os.path.join(base, 'user')]
            break
    roots.append(os.path.dirname(os.path.abspath(path)))
    roots += list(extra_roots or [])
    roots += default_system_roots()
    seen, out = set(), []
    for r in roots:
        if r and r not in seen and os.path.isdir(r):
            seen.add(r)
            out.append(r)
    return out


_NAME_RE = re.compile(r'"name"\s*:\s*"((?:[^"\\]|\\.)*)"')
_NAME_INDEX = {}


def _index_opc(path, index):
    """Les profils système récents d'OrcaSlicer sont regroupés dans des archives .opc (ZIP) : indexe leurs profils par nom."""
    if not zipfile.is_zipfile(path):
        return 0
    count = 0
    try:
        with zipfile.ZipFile(path) as z:
            for info in z.infolist():
                if info.is_dir() or not info.filename.lower().endswith('.json') or info.file_size > 4000000:
                    continue
                try:
                    with z.open(info) as fh:
                        head = fh.read(2048).decode('utf-8', 'ignore')
                except (OSError, RuntimeError, zipfile.BadZipFile):
                    continue
                m = _NAME_RE.search(head)
                if m:
                    index.setdefault(m.group(1).strip().lower(), path + OPC_SEP + info.filename)
                    count += 1
    except (OSError, zipfile.BadZipFile):
        return count
    return count


def _name_index(root):
    """Index nom du profil -> fichier pour un dossier de profils système (le nom est lu en tête de chaque fichier JSON)."""
    try:
        stamp = os.stat(root).st_mtime
    except OSError:
        return {}
    cached = _NAME_INDEX.get(root)
    if cached and cached[0] == stamp:
        return cached[1]
    index = {}
    for cur, dirs, files in os.walk(root):
        for fn in files:
            if fn.lower().endswith('.opc'):
                _index_opc(os.path.join(cur, fn), index)
                continue
            if not fn.lower().endswith('.json'):
                continue
            full = os.path.join(cur, fn)
            try:
                with open(full, 'r', encoding='utf-8', errors='ignore') as f:
                    head = f.read(1024)
            except OSError:
                continue
            m = _NAME_RE.search(head)
            if m:
                index.setdefault(m.group(1).strip().lower(), full)
            stem = os.path.splitext(fn)[0]
            vendor_dir = os.path.join(cur, stem)
            if os.path.isdir(vendor_dir):
                try:
                    with open(full, 'r', encoding='utf-8', errors='ignore') as f:
                        listing = json.loads(f.read(4000000))
                except (OSError, ValueError):
                    listing = None
                if isinstance(listing, dict):
                    for lk in ('process_list', 'machine_list', 'filament_list'):
                        for item in listing.get(lk) or []:
                            if isinstance(item, dict) and item.get('name') and item.get('sub_path'):
                                target = os.path.join(vendor_dir, *str(item['sub_path']).replace('\\', '/').split('/'))
                                if os.path.isfile(target):
                                    index.setdefault(str(item['name']).strip().lower(), target)
            elif not m:
                try:
                    if os.path.getsize(full) <= 2000000:
                        with open(full, 'r', encoding='utf-8', errors='ignore') as f:
                            whole = json.loads(f.read())
                        if isinstance(whole, dict) and isinstance(whole.get('name'), str) and whole['name'].strip():
                            index.setdefault(whole['name'].strip().lower(), full)
                except (OSError, ValueError):
                    pass
    _NAME_INDEX[root] = (stamp, index)
    return index


OPC_EXTRACT_MAX = 8 * 1024 * 1024


def _opc_extract(archive, member):
    """Extrait un profil d'une archive .opc (zip des profils système OrcaSlicer récents) dans un cache temporaire et renvoie son chemin."""
    try:
        stamp = '%s|%s' % (os.path.abspath(archive), os.stat(archive).st_mtime_ns)
        folder = os.path.join(tempfile.gettempdir(), 'stellio_opc_cache', _hl_sha1(stamp.encode('utf-8', 'replace')).hexdigest()[:16])
        target = os.path.normpath(os.path.join(folder, *member.split('/')))
        if not target.startswith(os.path.normpath(folder) + os.sep):
            return None
        if not os.path.isfile(target):
            with zipfile.ZipFile(archive) as z:
                info = z.getinfo(member)
                if info.file_size > OPC_EXTRACT_MAX:
                    return None
                data = z.read(member)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'wb') as f:
                f.write(data)
        return target
    except (OSError, KeyError, zipfile.BadZipFile):
        return None


def _find_in_opc(wanted, archives, kind_hint=None):
    found = []
    for archive in archives:
        try:
            with zipfile.ZipFile(archive) as z:
                for member in z.namelist():
                    if member.endswith('/') or member.rsplit('/', 1)[-1].lower() != wanted:
                        continue
                    found.append((archive, member))
        except (OSError, zipfile.BadZipFile):
            continue
    if not found:
        return None
    if kind_hint:
        for archive, member in found:
            parts = member.lower().split('/')
            if len(parts) > 1 and parts[-2] in kind_hint:
                return _opc_extract(archive, member)
    return _opc_extract(*found[0])


def _find_profile(name, roots, kind_hint=None):
    """Retrouve un profil par son nom : d'abord le fichier du même nom (convention des slicers de la famille Orca/Bambu), puis dans les archives .opc des profils système, à défaut le fichier dont le champ « name » correspond."""
    wanted = name.strip().lower() + '.json'
    best = None
    archives = []
    for root in roots:
        for cur, dirs, files in os.walk(root):
            for fn in files:
                low = fn.lower()
                if low == wanted:
                    full = os.path.join(cur, fn)
                    if kind_hint and os.path.basename(cur).lower() in kind_hint:
                        return full
                    best = best or full
                elif low.endswith('.opc'):
                    archives.append(os.path.join(cur, fn))
    if best:
        return best
    in_archive = _find_in_opc(wanted, archives, kind_hint)
    if in_archive:
        return in_archive
    key = name.strip().lower()
    for root in roots:
        found = _name_index(root).get(key)
        if found:
            return found
    return None


KIND_BY_DIR = {'process': 'process', 'print': 'process', 'machine': 'machine', 'printer': 'machine', 'filament': 'filament'}


def infer_kind(prof, path=None):
    """Type d'un profil (process, machine, filament) : champ « type », à défaut dossier d'origine, à défaut clés caractéristiques (les profils utilisateur d'OrcaSlicer n'ont pas de champ « type »)."""
    t = str(prof.get('type') or '').strip().lower()
    if t in KIND_BY_DIR:
        return KIND_BY_DIR[t]
    if path:
        d = os.path.basename(os.path.dirname(os.path.abspath(path))).lower()
        if d in KIND_BY_DIR:
            return KIND_BY_DIR[d]
    if any(k in prof for k in ('filament_type', 'filament_colour', 'filament_settings_id', 'nozzle_temperature')):
        return 'filament'
    if any(k in prof for k in ('printable_area', 'bed_shape', 'printer_model', 'printer_settings_id', 'machine_max_acceleration_x', 'gcode_flavor', 'retract_length', 'retraction_length')):
        return 'machine'
    return 'process'


def flatten_json(path, roots=None, depth=0, notes=None):
    """Profil complet : applique la chaîne « inherits » (profil utilisateur -> profil système -> profil commun) ; un profil
    utilisateur ne contient que les écarts, sans le parent le slicer remplit les clés manquantes par des zéros."""
    prof = _read_json(path)
    if depth == 0:
        flat = _flatten_raw(path, prof, roots, 0, notes)
        kind = infer_kind(flat, path)
        flat = normalize_profile(flat, kind)
        flat['type'] = kind
        return flat
    return _flatten_raw(path, prof, roots, depth, notes)


def describe_missing_parent(name, roots):
    """Diagnostic d'un profil parent introuvable : état de chaque dossier parcouru et fichiers dont le nom ressemble."""
    words = [w for w in re.split(r'[^a-z0-9]+', str(name).lower()) if len(w) >= 5 and not w.isdigit() and w not in ('standard', 'nozzle')]
    token = max(words, key=len) if words else str(name).lower()[:8]
    lines = []
    similar = []
    for root in roots or []:
        total = 0
        try:
            top = sorted(os.listdir(root))[:10]
        except OSError:
            lines.append("%s : illisible" % root)
            continue
        for cur, dirs, files in os.walk(root):
            for fn in files:
                if not fn.lower().endswith('.json'):
                    continue
                total += 1
                if token in fn.lower() or token in cur.lower():
                    if len(similar) < 12:
                        similar.append(os.path.join(cur, fn))
        opcs = []
        for cur, dirs, files in os.walk(root):
            for fn in files:
                if fn.lower().endswith('.opc'):
                    full = os.path.join(cur, fn)
                    probe = {}
                    opcs.append("%s=%s/%d" % (fn, 'zip' if zipfile.is_zipfile(full) else 'non-zip', _index_opc(full, probe)))
        lines.append("%s : %d profils JSON, archives .opc : %s, contenu : %s" % (root, total, ', '.join(opcs[:8]) or 'aucune', ', '.join(top)))
    out = "diagnostic du profil parent « %s » (mot recherché : %s) — " % (name, token)
    out += ' | '.join(lines)[:900]
    out += " — fichiers au nom proche : %s" % (' ; '.join(similar) if similar else 'aucun')
    return out


def _flatten_raw(path, prof, roots, depth, notes=None):
    parent_name = str(prof.get('inherits') or '').strip()
    own = {k: v for k, v in prof.items() if k != 'inherits'}
    if not parent_name or depth >= MAX_INHERIT_DEPTH:
        return own
    kind = str(prof.get('type') or '').lower()
    hint = PROFILE_KIND_DIRS
    search = roots if roots is not None else _profile_roots(path)
    parent_path = _find_profile(parent_name, search, hint)
    if not parent_path or os.path.abspath(parent_path) == os.path.abspath(path):
        if notes is not None:
            where = ' ; '.join(search)[:260] if search else 'aucun dossier de profils trouvé'
            notes.append("profil parent introuvable : « %s » (requis par « %s »), dossiers parcourus : %s" % (parent_name, prof.get('name') or os.path.basename(path), where))
            notes.append(describe_missing_parent(parent_name, search))
        return own
    try:
        base = _flatten_raw(parent_path, _read_json(parent_path), roots, depth + 1, notes)
    except (OSError, ValueError):
        return own
    base.update(own)
    return base


def _sanitize(cfg):
    for key in MIN_ZERO_PERCENT_KEYS:
        v = cfg.get(key)
        if isinstance(v, str) and re.fullmatch(r'\s*-[0-9.]+\s*%?\s*', v):
            cfg[key] = '0%' if v.strip().endswith('%') else '0'
    return cfg


def _count_filaments(cfg):
    for key in ('filament_colour', 'filament_type', 'filament_settings_id'):
        v = cfg.get(key)
        if isinstance(v, list) and v:
            return len(v)
    return 1


def _broadcast(value, n):
    if not isinstance(value, list):
        return value
    if not value:
        return [''] * n
    return [value[i] if i < len(value) else value[-1] for i in range(n)]


def _machine_fallback(cfg, settings_paths, roots_for):
    """Sans profil imprimante rattaché, reprend l'imprimante citée par « compatible_printers » du profil de réglages."""
    current = str(cfg.get('printer_settings_id') or '').strip()
    if current:
        wanted = None
        for path in settings_paths or []:
            try:
                prof = _read_json(path)
            except (OSError, ValueError):
                continue
            if infer_kind(prof, path) == 'machine':
                return cfg
            names = prof.get('compatible_printers')
            if wanted is None and isinstance(names, list) and names:
                wanted = [str(x).strip() for x in names if str(x).strip()]
        if not wanted or current in wanted:
            return cfg
        base_current = re.sub(r'\(.*\)\s*$', '', current).strip()
        if base_current in wanted:
            return cfg
    for path in settings_paths or []:
        try:
            prof = _read_json(path)
        except (OSError, ValueError):
            continue
        if infer_kind(prof, path) == 'machine':
            return cfg
    for path in settings_paths or []:
        try:
            prof = flatten_json(path, roots_for(path))
        except (OSError, ValueError):
            continue
        names = prof.get('compatible_printers')
        if not isinstance(names, list) or not names:
            continue
        name = str(names[0]).strip()
        if not name:
            continue
        found = _find_profile(name, roots_for(path), ('machine', 'printer'))
        if found:
            try:
                for key, value in flatten_json(found, roots_for(found)).items():
                    if key not in SKIP_JSON_KEYS:
                        cfg[key] = value
            except (OSError, ValueError):
                pass
        cfg['printer_settings_id'] = name
        return cfg
    return cfg


def merge_json_settings(cfg, settings_paths, filament_paths, extra_roots=None, notes=None):
    """Fusionne profils imprimante/process (clés telles quelles) et filament (valeurs répétées pour chaque filament du projet).
    Chaque profil est d'abord complété par ses parents (« inherits »)."""
    cfg = dict(cfg or {})
    roots_for = lambda p: _profile_roots(p, extra_roots)
    cfg = _machine_fallback(cfg, settings_paths, roots_for)
    has_machine = any(str(cfg.get(k) or '').strip() for k in ('printer_settings_id', 'nozzle_diameter'))
    for path in settings_paths or []:
        prof = flatten_json(path, roots_for(path), 0, notes)
        kind0 = prof.get('type')
        if kind0 == 'machine':
            has_machine = True
        if kind0 == 'process' and 'line_width' not in prof:
            for key, value in PROCESS_DEFAULTS.items():
                if key not in cfg:
                    cfg[key] = value
            if notes is not None:
                notes.append("réglages de base de secours appliqués (le profil parent n'a pas fourni les valeurs de procédé)")
        elif kind0 == 'machine':
            for key, value in MACHINE_DEFAULTS.items():
                if key not in prof:
                    cfg.setdefault(key, value)
        for key, value in prof.items():
            if key in SKIP_JSON_KEYS or key == 'compatible_printers':
                continue
            cfg[key] = value
        name = str(prof.get('name') or '').strip()
        if name:
            if kind0 == 'machine':
                cfg['printer_settings_id'] = name
            elif kind0 == 'process':
                cfg['print_settings_id'] = name
    if not has_machine:
        for key, value in MACHINE_DEFAULTS.items():
            cfg.setdefault(key, value)
        if notes is not None:
            notes.append("aucun profil imprimante trouvé : imprimante générique (buse 0,4 mm) ; importez le profil de votre imprimante dans Stellio")
    if filament_paths:
        n = _count_filaments(cfg)
        prof = flatten_json(filament_paths[0], roots_for(filament_paths[0]), 0, notes)
        dflt = prof.get('default_filament_colour')
        if 'filament_colour' not in prof and isinstance(dflt, (str, list)) and dflt:
            prof['filament_colour'] = [dflt] if isinstance(dflt, str) else dflt
        for key, value in prof.items():
            if key in SKIP_JSON_KEYS or key == 'compatible_printers':
                continue
            if key == 'filament_colour' and n > 1:
                continue
            cfg[key] = _broadcast(value, n)
        name = str(prof.get('name') or '').strip()
        if name:
            cfg['filament_settings_id'] = [name] * n
    return _sanitize(cfg)


def _parse_ini_pairs(text):
    pairs = {}
    for line in text.splitlines():
        s = line.strip()
        if s.startswith(';'):
            s = s[1:].strip()
        if not s or s.startswith('#') or s.startswith('['):
            continue
        if '=' not in s:
            continue
        k, v = s.split('=', 1)
        k, v = k.strip(), v.strip()
        if re.fullmatch(r'[A-Za-z0-9_]+', k):
            pairs[k] = v
    return pairs


def merge_ini_settings(existing_text, ini_paths):
    pairs = _parse_ini_pairs(existing_text or '')
    for path in ini_paths or []:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            text = f.read()
        for k, v in _parse_ini_pairs(text).items():
            if k not in SKIP_INI_KEYS:
                pairs[k] = v
    return pairs


def _write_zip(out_path, entries):
    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED) as z:
        names = sorted(entries, key=lambda n: (n != '[Content_Types].xml', n))
        for name in names:
            z.writestr(name, entries[name])


BAMBU_NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
            'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
            'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
BAMBU_APP = 'BambuStudio-02.06.00.51'
REL_MODEL = 'http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel'
REL_NS = 'http://schemas.openxmlformats.org/package/2006/relationships'


def _xml(text):
    return (str(text).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;'))


def _bed_center(cfg):
    area = cfg.get('printable_area')
    if isinstance(area, str):
        area = [x for x in area.split(',') if x.strip()]
    pts = []
    for item in area or []:
        m = re.fullmatch(r'\s*(-?[0-9.]+)\s*x\s*(-?[0-9.]+)\s*', str(item))
        if m:
            pts.append((float(m.group(1)), float(m.group(2))))
    if not pts:
        return 0.0, 0.0
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0


def bambu_project_entries(vertices, faces, name, cfg):
    """Projet 3MF au format Bambu Studio / OrcaSlicer (objet, plateau, réglages) pour un maillage seul : l'objet est posé au centre du plateau."""
    import numpy as np
    v = np.asarray(vertices, dtype=float)
    f = np.asarray(faces, dtype=int)
    lo, hi = v.min(axis=0), v.max(axis=0)
    mid = (lo + hi) / 2.0
    v = v - mid
    bx, by = _bed_center(cfg)
    tx, ty, tz = bx, by, float(hi[2] - lo[2]) / 2.0
    label = _xml(re.sub(r'[\r\n]+', ' ', name) or 'modele')
    vx = '\n'.join('     <vertex x="%.6g" y="%.6g" z="%.6g"/>' % (a, b, c) for a, b, c in v.tolist())
    tr = '\n'.join('     <triangle v1="%d" v2="%d" v3="%d"/>' % (a, b, c) for a, b, c in f.tolist())
    obj_path = '3D/Objects/%s_1.model' % re.sub(r'[^A-Za-z0-9._-]+', '_', name or 'modele')
    obj_model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n'
                 ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
                 '  <object id="1" p:UUID="00010000-81cb-4c03-9d28-80fed5dfa1dc" type="model">\n   <mesh>\n    <vertices>\n%s\n    </vertices>\n'
                 '    <triangles>\n%s\n    </triangles>\n   </mesh>\n  </object>\n </resources>\n <build/>\n</model>\n') % (BAMBU_NS, vx, tr)
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n'
             ' <metadata name="Application">%s</metadata>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
             ' <metadata name="Title">%s</metadata>\n <resources>\n'
             '  <object id="2" p:UUID="00000001-61cb-4c03-9d28-80fed5dfa1dc" type="model">\n   <components>\n'
             '    <component p:path="/%s" objectid="1" p:UUID="00010000-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
             '   </components>\n  </object>\n </resources>\n <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n'
             '  <item objectid="2" p:UUID="00000002-b1ec-4553-aec9-835e5b724bb4" transform="1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f" printable="1"/>\n'
             ' </build>\n</model>\n') % (BAMBU_NS, BAMBU_APP, label, obj_path, tx, ty, tz)
    settings = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <object id="2">\n'
                '    <metadata key="name" value="%s"/>\n    <metadata key="extruder" value="1"/>\n'
                '    <part id="1" subtype="normal_part">\n      <metadata key="name" value="%s"/>\n'
                '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                '      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                '      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                '    </part>\n  </object>\n  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value=""/>\n'
                '    <metadata key="locked" value="false"/>\n    <model_instance>\n      <metadata key="object_id" value="2"/>\n'
                '      <metadata key="instance_id" value="0"/>\n      <metadata key="identify_id" value="101"/>\n    </model_instance>\n  </plate>\n'
                '  <assemble>\n   <assemble_item object_id="2" instance_id="0" transform="1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f" offset="0 0 0" />\n'
                '  </assemble>\n</config>\n') % (label, label, tx, ty, tz)
    return {
        '[Content_Types].xml': ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
                                ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
                                ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
                                ' <Default Extension="png" ContentType="image/png"/>\n <Default Extension="gcode" ContentType="text/x.gcode"/>\n</Types>\n').encode('utf-8'),
        '_rels/.rels': ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="%s">\n <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="%s"/>\n</Relationships>\n' % (REL_NS, REL_MODEL)).encode('utf-8'),
        '3D/3dmodel.model': model.encode('utf-8'),
        '3D/_rels/3dmodel.model.rels': ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="%s">\n <Relationship Target="/%s" Id="rel-1" Type="%s"/>\n</Relationships>\n' % (REL_NS, _xml(obj_path), REL_MODEL)).encode('utf-8'),
        obj_path: obj_model.encode('utf-8'),
        'Metadata/model_settings.config': settings.encode('utf-8'),
        'Metadata/slice_info.config': b'<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <header>\n    <header_item key="X-BBL-Client-Type" value="slicer"/>\n    <header_item key="X-BBL-Client-Version" value="02.06.00.51"/>\n  </header>\n</config>\n',
        'Metadata/custom_gcode_per_layer.xml': b'<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n<mode value="SingleExtruder"/>\n</plate>\n</custom_gcodes_per_layer>\n',
        'Metadata/filament_sequence.json': b'{"plate_1":{"nozzle_sequence":[],"optimal_assignment":[],"sequence":[]}}',
    }


def build_project_3mf(src_path, out_dir, family_kind, settings_paths, filament_paths, mesh_to_3mf=None, extra_roots=None, notes=None, mesh_loader=None, base_cfg=None):
    """Écrit out_dir/<nom du modèle>.3mf avec les réglages embarqués et renvoie son chemin.

    family_kind : 'json' (Orca, Bambu, dérivés) ou 'ini' (PrusaSlicer, SuperSlicer).
    mesh_to_3mf : fonction(src_path) -> octets 3MF, utilisée quand la source n'est pas déjà un 3MF.
    """
    if family_kind not in ('json', 'ini'):
        raise ValueError('famille non gérée')
    entries = {}
    bambu_pending = None
    if os.path.splitext(src_path)[1].lower() != '.3mf' and family_kind == 'json' and mesh_loader is not None:
        bambu_pending = mesh_loader(src_path)
    elif os.path.splitext(src_path)[1].lower() == '.3mf':
        with zipfile.ZipFile(src_path) as z:
            for info in z.infolist():
                if not info.filename.endswith('/'):
                    entries[info.filename] = z.read(info.filename)
    else:
        if mesh_to_3mf is None:
            raise ValueError('conversion en 3MF indisponible')
        with zipfile.ZipFile(io.BytesIO(mesh_to_3mf(src_path))) as z:
            for info in z.infolist():
                if not info.filename.endswith('/'):
                    entries[info.filename] = z.read(info.filename)
    if family_kind == 'json':
        cfg = {}
        raw = entries.get(JSON_CONFIG)
        if raw:
            try:
                loaded = json.loads(raw.decode('utf-8'))
                if isinstance(loaded, dict):
                    cfg = loaded
            except ValueError:
                cfg = {}
        if isinstance(base_cfg, dict) and base_cfg:
            cfg = dict(base_cfg)
        if isinstance(base_cfg, dict) and base_cfg and not settings_paths and not filament_paths:
            merged = dict(base_cfg)
        else:
            merged = merge_json_settings(cfg, settings_paths, filament_paths, extra_roots, notes)
        if bambu_pending is not None:
            base_name = os.path.splitext(os.path.basename(src_path))[0]
            entries.update(bambu_project_entries(bambu_pending[0], bambu_pending[1], base_name, merged))
        entries[JSON_CONFIG] = json.dumps(merged, ensure_ascii=False, indent=4).encode('utf-8')
        drop = []
        if settings_paths or base_cfg:
            drop += ['machine', 'process']
        if filament_paths or base_cfg:
            drop.append('filament')
        for name in list(entries):
            if drop and re.fullmatch(r'Metadata/(%s)_settings_\d+\.config' % '|'.join(drop), name, re.I):
                del entries[name]
    else:
        existing = entries.get(INI_CONFIG, b'').decode('utf-8', 'replace')
        pairs = merge_ini_settings(existing, list(settings_paths or []) + list(filament_paths or []))
        body = '\n'.join('; %s = %s' % (k, pairs[k]) for k in sorted(pairs)) + '\n'
        entries[INI_CONFIG] = body.encode('utf-8')
    folder = os.path.join(out_dir, TMP_PREFIX + secrets.token_hex(6))
    os.makedirs(folder, exist_ok=True)
    base = re.sub(r'[\\/:*?"<>|]+', '_', os.path.splitext(os.path.basename(src_path))[0]) or 'modele'
    out_path = os.path.join(folder, base + '.3mf')
    _write_zip(out_path, entries)
    return out_path


def remove_temp(path):
    """Supprime le fichier temporaire et son dossier (uniquement s'il porte le préfixe d'envoi)."""
    folder = os.path.dirname(path)
    if os.path.basename(folder).startswith(TMP_PREFIX):
        shutil.rmtree(folder, ignore_errors=True)


def schedule_removal(path, delay=KEEP_SECONDS):
    t = threading.Timer(delay, remove_temp, args=(path,))
    t.daemon = True
    t.start()
    return t


def sweep(out_dir, max_age=SWEEP_SECONDS):
    """Supprime les dossiers d'envoi oubliés (arrêt de Stellio avant l'échéance du minuteur)."""
    removed = 0
    try:
        names = os.listdir(out_dir)
    except OSError:
        return 0
    limit = time.time() - max_age
    for name in names:
        full = os.path.join(out_dir, name)
        if name.startswith(TMP_PREFIX) and os.path.isdir(full):
            try:
                if os.path.getmtime(full) < limit:
                    shutil.rmtree(full, ignore_errors=True)
                    removed += 1
            except OSError:
                pass
    return removed
