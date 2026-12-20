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
import threading
import time
import zipfile

JSON_CONFIG = 'Metadata/project_settings.config'
INI_CONFIG = 'Metadata/Slic3r_PE.config'
SKIP_JSON_KEYS = {'name', 'from', 'inherits', 'instantiation', 'setting_id', 'filament_id', 'base_id', 'type', 'is_custom_defined'}
SKIP_INI_KEYS = {'inherits', 'compatible_printers', 'compatible_printers_condition', 'compatible_prints', 'compatible_prints_condition'}
TMP_PREFIX = 'send_'
KEEP_SECONDS = 900
SWEEP_SECONDS = 7200


def _read_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError('profil JSON inattendu')
    return data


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


def merge_json_settings(cfg, settings_paths, filament_paths):
    """Fusionne profils imprimante/process (clés telles quelles) et filament (valeurs répétées pour chaque filament du projet)."""
    cfg = dict(cfg or {})
    for path in settings_paths or []:
        prof = _read_json(path)
        for key, value in prof.items():
            if key in SKIP_JSON_KEYS:
                continue
            cfg[key] = value
        name = str(prof.get('name') or '').strip()
        kind = str(prof.get('type') or '').lower()
        if name:
            if kind in ('machine', 'printer'):
                cfg['printer_settings_id'] = name
            elif kind in ('process', 'print'):
                cfg['print_settings_id'] = name
    if filament_paths:
        n = _count_filaments(cfg)
        prof = _read_json(filament_paths[0])
        for key, value in prof.items():
            if key in SKIP_JSON_KEYS:
                continue
            if key == 'filament_colour' and n > 1:
                continue
            cfg[key] = _broadcast(value, n)
        name = str(prof.get('name') or '').strip()
        if name:
            cfg['filament_settings_id'] = [name] * n
    return cfg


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


def build_project_3mf(src_path, out_dir, family_kind, settings_paths, filament_paths, mesh_to_3mf=None):
    """Écrit out_dir/<nom du modèle>.3mf avec les réglages embarqués et renvoie son chemin.

    family_kind : 'json' (Orca, Bambu, dérivés) ou 'ini' (PrusaSlicer, SuperSlicer).
    mesh_to_3mf : fonction(src_path) -> octets 3MF, utilisée quand la source n'est pas déjà un 3MF.
    """
    if family_kind not in ('json', 'ini'):
        raise ValueError('famille non gérée')
    entries = {}
    if os.path.splitext(src_path)[1].lower() == '.3mf':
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
        merged = merge_json_settings(cfg, settings_paths, filament_paths)
        entries[JSON_CONFIG] = json.dumps(merged, ensure_ascii=False, indent=4).encode('utf-8')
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
