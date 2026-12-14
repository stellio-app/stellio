"""Stellio — Bibliothèque SVG

Les fichiers .svg des sources (dossiers, partages réseau, fichiers ajoutés un par un) sont recensés à part des modèles 3D : ils ne passent
jamais par l'analyse de la bibliothèque 3D. La bibliothèque n'existe que si le plugin « SVG to 3D » (svg-print) est installé et activé.
Favoris, étiquettes, renommage et suppression réutilisent les routes existantes (/api/favorites, /api/files/tags, /api/files/rename, /api/files/delete).
init() reçoit les services de main.py puis enregistre les routes.
"""
import json
import os
import threading
import time

from modules._hashing import sha1 as _hl_sha1

_REQUIRED = (
    'app',
    'app_logger',
    'get_db',
    'jsonify',
    'login_required',
    'request',
    'session',
)
_OPTIONAL = ('smbclient', '_smb_kwargs_for_path')
_OVERRIDABLE = ('json', 'os', 'threading', 'time')

_MAIN = {}
app = None
app_logger = None
get_db = None
jsonify = None
login_required = None
request = None
session = None
smbclient = None
_smb_kwargs_for_path = None

PLUGIN_ID = 'svg-print'
MAX_BYTES = 6 * 1024 * 1024
MAX_FILES = 50000
MAX_DEPTH = 40
TTL_SECONDS = 300
MISS_RESCAN_SECONDS = 3
SKIP_DIRS = ('#recycle', '#snapshot', '$recycle.bin', 'system volume information')
SVG_CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; sandbox"

_INDEX = {}
_LOCK = threading.Lock()


def _norm(path):
    return str(path or '').replace('\\', '/')


def _is_unc(path):
    return _norm(path).startswith('//')


def _plugin_ready():
    try:
        from modules import plugin_host
        return bool(plugin_host.is_enabled(PLUGIN_ID))
    except Exception:
        return False


def _skip_dir(name):
    return name.startswith(('.', '@')) or name.lower() in SKIP_DIRS


def _entry(path, name, source, folder, size, mtime):
    return {'path': _norm(path), 'name': name, 'source': source, 'folder': folder, 'size': int(size or 0), 'mtime': int(mtime or 0)}


def _scan_local(src):
    base = src['path']
    out = []
    if not base or not os.path.isdir(base):
        return out
    for root, dirs, names in os.walk(base):
        dirs[:] = [d for d in dirs if not _skip_dir(d)]
        rel = os.path.relpath(root, base)
        folder = '' if rel == '.' else _norm(rel)
        for n in names:
            if n.startswith('.') or not n.lower().endswith('.svg'):
                continue
            full = os.path.join(root, n)
            try:
                st = os.stat(full)
            except OSError:
                continue
            out.append(_entry(full, n, src['name'], folder, st.st_size, st.st_mtime))
            if len(out) >= MAX_FILES:
                return out
    return out


def _scan_single(src):
    p = src['path'] or ''
    if not p.lower().endswith('.svg') or not os.path.isfile(p):
        return []
    st = os.stat(p)
    return [_entry(p, os.path.basename(p), src['name'], '', st.st_size, st.st_mtime)]


def _smb_kwargs(src):
    cfg = {}
    try:
        cfg = json.loads(src.get('config') or '{}')
    except Exception:
        cfg = {}
    kw = {'connection_timeout': 8}
    if cfg.get('username'):
        kw['username'] = cfg['username']
    if cfg.get('password'):
        kw['password'] = cfg['password']
    return kw


def _scan_smb(src):
    out = []
    if smbclient is None:
        return out
    base = _norm(src['path']).rstrip('/')
    kw = _smb_kwargs(src)

    def walk(path, rel, depth):
        if depth > MAX_DEPTH or len(out) >= MAX_FILES:
            return
        for e in smbclient.scandir(path, **kw):
            n = e.name
            if n.startswith(('.', '$', '@')):
                continue
            full = path + '/' + n
            if e.is_dir():
                if not _skip_dir(n):
                    walk(full, (rel + '/' + n) if rel else n, depth + 1)
            elif n.lower().endswith('.svg'):
                st = e.stat()
                out.append(_entry(full, n, src['name'], rel, st.st_size, getattr(st, 'st_mtime', 0)))

    walk(base, '', 0)
    return out


def scan_sources(sources):
    """Liste triée des SVG de toutes les sources. Une source injoignable est ignorée sans empêcher les autres."""
    seen, out = set(), []
    for src in sources:
        try:
            kind = src.get('type')
            if kind in ('folder', 'nfs'):
                found = _scan_local(src)
            elif kind == 'file':
                found = _scan_single(src)
            elif kind == 'smb':
                found = _scan_smb(src)
            else:
                found = []
        except Exception as e:
            if app_logger:
                app_logger.warning(f"[SVG] Source « {src.get('name')} » ignorée : {e}")
            continue
        for f in found:
            if f['path'] not in seen:
                seen.add(f['path'])
                out.append(f)
    out.sort(key=lambda f: (f['source'].lower(), f['folder'].lower(), f['name'].lower()))
    return out


def _load_sources(uid):
    conn = get_db()
    try:
        rows = conn.execute("SELECT id, name, type, path, config FROM sources WHERE user_id = ?", (uid,)).fetchall()
    finally:
        conn.close()
    return [{'id': r['id'], 'name': r['name'], 'type': r['type'], 'path': r['path'], 'config': r['config']} for r in rows]


def _signature(sources):
    raw = json.dumps([(s['id'], s['type'], s['path']) for s in sources], sort_keys=True)
    return _hl_sha1(raw.encode('utf-8')).hexdigest()


def _refresh(uid, sources, sig):
    files = scan_sources(sources)
    with _LOCK:
        _INDEX[uid] = {'sig': sig, 'ts': time.time(), 'files': files, 'by_path': {f['path']: f for f in files}, 'scanning': False}


def get_index(uid, force=False, wait=False):
    """Index du compte. Un nouveau scan démarre (en arrière-plan sauf wait=True) s'il manque, s'il est périmé ou si les sources ont changé."""
    sources = _load_sources(uid)
    sig = _signature(sources)
    start = False
    with _LOCK:
        idx = _INDEX.get(uid)
        if idx is not None and idx['sig'] != sig:
            idx = None
        stale = idx is None or force or time.time() - idx['ts'] > TTL_SECONDS
        if stale and not (idx and idx['scanning']):
            if idx is None:
                idx = {'sig': sig, 'ts': 0, 'files': [], 'by_path': {}, 'scanning': True}
                _INDEX[uid] = idx
            else:
                idx['scanning'] = True
            start = True
        current = idx
    if start:
        if wait:
            _refresh(uid, sources, sig)
        else:
            threading.Thread(target=_safe_refresh, args=(uid, sources, sig), daemon=True).start()
    with _LOCK:
        return dict(_INDEX.get(uid) or current)


def _safe_refresh(uid, sources, sig):
    try:
        _refresh(uid, sources, sig)
    except Exception as e:
        app_logger.warning(f"[SVG] Analyse impossible : {e}")
        with _LOCK:
            if uid in _INDEX:
                _INDEX[uid]['scanning'] = False


def _annotate(uid, files, chunk=900):
    conn = get_db()
    try:
        favs = {r['file_path'] for r in conn.execute("SELECT file_path FROM favorites WHERE user_id = ?", (uid,)).fetchall()}
        tags = {}
        paths = [f['path'] for f in files]
        for i in range(0, len(paths), chunk):
            part = paths[i:i + chunk]
            ph = ','.join('?' * len(part))
            for r in conn.execute(f"SELECT ft.file_path, t.name, t.color FROM file_tags ft JOIN tags t ON ft.tag_id = t.id WHERE ft.file_path IN ({ph})", part).fetchall():
                tags.setdefault(r['file_path'], []).append({'name': r['name'], 'color': r['color']})
    finally:
        conn.close()
    return [dict(f, favorite=f['path'] in favs, tags=tags.get(f['path'], [])) for f in files]


def _missing_plugin():
    return jsonify({'error': "La bibliothèque SVG demande le plugin « SVG to 3D » installé et activé.", 'code': 'svg_plugin_missing'}), 403


def api_svg_library_status():
    if not _plugin_ready():
        return jsonify({'available': False, 'plugin': False, 'count': 0, 'scanning': False})
    idx = get_index(session['user_id'])
    n = len(idx['files'])
    return jsonify({'available': n > 0, 'plugin': True, 'count': n, 'scanning': bool(idx['scanning'])})


def api_svg_library_list():
    if not _plugin_ready():
        return _missing_plugin()
    idx = get_index(session['user_id'], force=request.args.get('refresh') == '1')
    present = [f for f in idx['files'] if _is_unc(f['path']) or os.path.isfile(f['path'])]
    files = _annotate(session['user_id'], present)
    return jsonify({'files': files, 'count': len(files), 'scanning': bool(idx['scanning']), 'sources': sorted({f['source'] for f in files})})


def api_svg_library_refresh():
    if not _plugin_ready():
        return _missing_plugin()
    idx = get_index(session['user_id'], force=True)
    return jsonify({'scanning': bool(idx['scanning'])})


def _read_svg(path):
    """(entrée, octets) d'un SVG de l'index, ou (None, motif). Un chemin hors de l'index n'est jamais lu."""
    uid = session['user_id']
    idx = get_index(uid)
    f = idx['by_path'].get(_norm(path))
    if f is None and time.time() - idx['ts'] > MISS_RESCAN_SECONDS:
        idx = get_index(uid, force=True, wait=True)
        f = idx['by_path'].get(_norm(path))
    if f is None:
        return None, 'introuvable'
    try:
        if _is_unc(f['path']):
            kw = _smb_kwargs_for_path(session['user_id'], f['path']) if _smb_kwargs_for_path else None
            if kw is None or smbclient is None:
                return None, 'source réseau introuvable'
            with smbclient.open_file(f['path'], mode='rb', **kw) as fh:
                data = fh.read(MAX_BYTES + 1)
        else:
            with open(f['path'], 'rb') as fh:
                data = fh.read(MAX_BYTES + 1)
    except OSError:
        return None, 'illisible'
    if len(data) > MAX_BYTES:
        return None, 'trop gros'
    return f, data


def api_svg_library_raw():
    if not _plugin_ready():
        return _missing_plugin()
    f, data = _read_svg(request.args.get('path'))
    if f is None:
        return jsonify({'error': 'Fichier SVG ' + data}), 404
    resp = app.response_class(data, mimetype='image/svg+xml')
    resp.headers['Content-Security-Policy'] = SVG_CSP
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['Cache-Control'] = 'private, max-age=300'
    return resp


def api_svg_library_content():
    if not _plugin_ready():
        return _missing_plugin()
    f, data = _read_svg(request.args.get('path'))
    if f is None:
        return jsonify({'error': 'Fichier SVG ' + data}), 404
    return jsonify({'name': f['name'], 'path': f['path'], 'size': f['size'], 'svg': data.decode('utf-8', 'replace')})


_ROUTES = (
    ('/api/svg-library/status', ['GET'], 'api_svg_library_status', ('login_required', )),
    ('/api/svg-library', ['GET'], 'api_svg_library_list', ('login_required', )),
    ('/api/svg-library/refresh', ['POST'], 'api_svg_library_refresh', ('login_required', )),
    ('/api/svg-library/raw', ['GET'], 'api_svg_library_raw', ('login_required', )),
    ('/api/svg-library/content', ['GET'], 'api_svg_library_content', ('login_required', )),
)


def init(ns, routes=True):
    """Reçoit les services de main.py (dict des globals) et enregistre les routes Flask."""
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"svg_library.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL + _OVERRIDABLE:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = g[d](view)
            g['app'].add_url_rule(rule, endpoint='svg_library_' + fname, view_func=view, methods=methods)
    return {}
