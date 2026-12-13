"""Stellio — suggestions et signalements envoyés comme issues GitHub

Module séparé de main.py (même schéma que print_session.py) : main.py appelle `feedback.init(globals())` une fois
toutes ses fonctions définies ; init() reçoit les services de main.py puis enregistre les routes.
Généré avec tools/split_module.py ; les tests importent ce module directement avec de faux services.
"""
import datetime
import platform
import re
import requests
import time
import urllib.parse

_REQUIRED = (
    'CURRENT_VERSION',
    'FEEDBACK_LIMITS',
    'FEEDBACK_MIN_SUBMIT_INTERVAL',
    'FEEDBACK_TYPES',
    '_feedback_find',
    '_feedback_last_submit',
    '_feedback_load',
    '_feedback_lock',
    '_feedback_public',
    '_feedback_refresh',
    '_feedback_relay',
    '_feedback_repo',
    '_feedback_save',
    '_feedback_status',
    '_gh_headers',
    'app',
    'app_logger',
    'get_user_lang',
    'jsonify',
    'login_required',
    'request',
)
_OPTIONAL = ()
_OVERRIDABLE = ('datetime', 'platform', 're', 'requests', 'time', )

_MAIN = {}
CURRENT_VERSION = None
FEEDBACK_LIMITS = None
FEEDBACK_MIN_SUBMIT_INTERVAL = None
FEEDBACK_TYPES = None
_feedback_find = None
_feedback_last_submit = None
_feedback_load = None
_feedback_lock = None
_feedback_public = None
_feedback_refresh = None
_feedback_relay = None
_feedback_repo = None
_feedback_save = None
_feedback_status = None
_gh_headers = None
app = None
app_logger = None
get_user_lang = None
jsonify = None
login_required = None
request = None


MEDIA_MAX_IMAGE = 8 * 1024 * 1024
MEDIA_MAX_VIDEO = 40 * 1024 * 1024
MEDIA_MAX_FILES = 5
CODE_MAX_BLOCKS = 3
COMMENT_MAX = 4000
AUTHOR_MARK = '<!-- stellio-author -->'
CODE_MAX_TOTAL = 30000
CODE_MAX_NAME = 60
_CODE_LANG = re.compile(r'^[A-Za-z0-9+#._-]{0,20}$')
_MEDIA_ID = re.compile(r'^(?:[0-9a-f]{32}|gh-\d{1,12})$')
_media_caps_cache = {'at': 0.0, 'url': '', 'caps': None}


def sniff_media(head):
    """Type réel d'un fichier d'après ses premiers octets : (genre, type MIME) ou None. SVG et HTML sont refusés."""
    b = bytes(head[:16])
    if len(b) < 12:
        return None
    if b.startswith(b'\x89PNG\r\n\x1a\n'):
        return 'image', 'image/png'
    if b.startswith(b'\xff\xd8\xff'):
        return 'image', 'image/jpeg'
    if b[:6] in (b'GIF87a', b'GIF89a'):
        return 'image', 'image/gif'
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        return 'image', 'image/webp'
    if b[4:8] == b'ftyp':
        return 'video', 'video/quicktime' if b[8:10] == b'qt' else 'video/mp4'
    if b[:4] == b'\x1a\x45\xdf\xa3':
        return 'video', 'video/webm'
    return None


def media_caps(force=False):
    """Capacités du relais (GET /) : {'media': bool, 'max_image', 'max_video', 'max_files'}. Mémorisé 10 minutes ; un relais ancien ou
    injoignable donne media=False, et le formulaire n'affiche alors pas la zone de pièces jointes."""
    relay = _feedback_relay()
    off = {'media': False, 'max_image': MEDIA_MAX_IMAGE, 'max_video': MEDIA_MAX_VIDEO, 'max_files': MEDIA_MAX_FILES,
           'code': False, 'max_code_total': CODE_MAX_TOTAL, 'max_code_blocks': CODE_MAX_BLOCKS, 'comment': False}
    if not relay:
        return off
    c = _media_caps_cache
    if not force and c['caps'] is not None and c['url'] == relay and time.time() - c['at'] < 600:
        return c['caps']
    caps = off
    try:
        res = requests.get(relay + '/', timeout=6, headers={'User-Agent': f'Stellio-App/{CURRENT_VERSION}'})
        j = res.json() if res.status_code == 200 else {}
        if isinstance(j, dict):
            caps = dict(off)
            if j.get('media') is True:
                caps.update({'media': True,
                             'max_image': min(MEDIA_MAX_IMAGE, int(j.get('max_image') or MEDIA_MAX_IMAGE)),
                             'max_video': min(MEDIA_MAX_VIDEO, int(j.get('max_video') or MEDIA_MAX_VIDEO)),
                             'max_files': min(MEDIA_MAX_FILES, int(j.get('max_files') or MEDIA_MAX_FILES))})
            if j.get('comment') is True:
                caps['comment'] = True
            if j.get('code') is True:
                caps.update({'code': True,
                             'max_code_total': min(CODE_MAX_TOTAL, int(j.get('max_code_total') or CODE_MAX_TOTAL)),
                             'max_code_blocks': min(CODE_MAX_BLOCKS, int(j.get('max_code_blocks') or CODE_MAX_BLOCKS))})
    except Exception as e:
        app_logger.debug(f"[FEEDBACK] Capacités du relais illisibles : {e}")
    c.update({'at': time.time(), 'url': relay, 'caps': caps})
    return caps


def api_feedback_media():
    """Dépose une capture ou une vidéo dans le relais ; renvoie {id, url, kind, name, size} à joindre à la demande."""
    relay = _feedback_relay()
    if not relay:
        return jsonify({"error": "relay_not_configured"}), 503
    caps = media_caps()
    if not caps['media']:
        return jsonify({"error": "media_not_supported"}), 503
    f = request.files.get('file')
    if f is None:
        return jsonify({"error": "no_file"}), 400
    data = f.read(MEDIA_MAX_VIDEO + 1)
    if not data:
        return jsonify({"error": "no_file"}), 400
    if len(data) > caps['max_video']:
        return jsonify({"error": "media_too_large"}), 413
    kind = sniff_media(data)
    if not kind:
        return jsonify({"error": "media_type"}), 415
    if kind[0] == 'image' and len(data) > caps['max_image']:
        return jsonify({"error": "media_too_large"}), 413
    name = re.sub(r'[\x00-\x1f]', '', str(f.filename or 'capture'))[:80] or 'capture'
    try:
        res = requests.post(f"{relay}/media", data=data, timeout=120,
                            headers={'User-Agent': f'Stellio-App/{CURRENT_VERSION}', 'Content-Type': 'application/octet-stream',
                                     'X-Media-Name': urllib.parse.quote(name)})
    except Exception as e:
        app_logger.warning(f"[FEEDBACK] Dépôt de pièce jointe impossible : {e}")
        return jsonify({"error": "relay_unreachable"}), 502
    if res.status_code == 429:
        return jsonify({"error": "too_fast"}), 429
    if res.status_code in (413, 415):
        return jsonify({"error": "media_too_large" if res.status_code == 413 else "media_type"}), res.status_code
    if res.status_code != 201:
        app_logger.warning(f"[FEEDBACK] Le relais a refusé la pièce jointe ({res.status_code}) : {res.text[:200]}")
        return jsonify({"error": "relay_error"}), 502
    j = res.json()
    if not _MEDIA_ID.match(str(j.get('id') or '')):
        return jsonify({"error": "relay_error"}), 502
    return jsonify({"id": j['id'], "url": j.get('url'), "kind": j.get('kind'), "name": j.get('name') or name, "size": j.get('size') or len(data)}), 201


def api_feedback_submit():
    global _feedback_last_submit
    d = request.get_json(silent=True) or {}
    ftype = d.get('type')
    title = re.sub(r'\s+', ' ', str(d.get('title') or '')).strip()
    desc = str(d.get('description') or '').strip()
    L = FEEDBACK_LIMITS
    if ftype not in FEEDBACK_TYPES:
        return jsonify({"error": "invalid_type"}), 400
    if not (L['title_min'] <= len(title) <= L['title_max']):
        return jsonify({"error": "invalid_title"}), 400
    if not (L['desc_min'] <= len(desc) <= L['desc_max']):
        return jsonify({"error": "invalid_description"}), 400
    if d.get('consent') is not True:
        return jsonify({"error": "consent_required"}), 400
    relay = _feedback_relay()
    if not relay:
        return jsonify({"error": "relay_not_configured"}), 503
    media = []
    if d.get('media'):
        raw = d.get('media')
        if not isinstance(raw, list) or len(raw) > MEDIA_MAX_FILES:
            return jsonify({"error": "too_many_media"}), 400
        for m in raw:
            mid = str(m.get('id') or '') if isinstance(m, dict) else ''
            if not _MEDIA_ID.match(mid):
                return jsonify({"error": "invalid_media"}), 400
            media.append({'id': mid})
        if not media_caps()['media']:
            return jsonify({"error": "media_not_supported"}), 503

    code = []
    if d.get('code'):
        raw = d.get('code')
        caps = media_caps()
        if not isinstance(raw, list) or len(raw) > caps['max_code_blocks']:
            return jsonify({"error": "invalid_code"}), 400
        total = 0
        for b in raw:
            content = b.get('content') if isinstance(b, dict) else None
            lang = str(b.get('lang') or '') if isinstance(b, dict) else ''
            if not isinstance(content, str) or not content.strip() or not _CODE_LANG.match(lang):
                return jsonify({"error": "invalid_code"}), 400
            total += len(content)
            if total > caps['max_code_total']:
                return jsonify({"error": "code_too_large"}), 400
            code.append({'name': str(b.get('name') or '')[:CODE_MAX_NAME], 'lang': lang, 'content': content})
        if not caps['code']:
            return jsonify({"error": "code_not_supported"}), 503

    with _feedback_lock:
        if time.time() - _feedback_last_submit < FEEDBACK_MIN_SUBMIT_INTERVAL:
            return jsonify({"error": "too_fast"}), 429
        _feedback_last_submit = time.time()

    include_tech = bool(d.get('include_tech'))
    payload = {'type': ftype, 'title': title, 'description': desc, 'consent': True,
               'include_tech': include_tech, 'website': ''}
    if media:
        payload['media'] = media
    if code:
        payload['code'] = code
    if include_tech:
        try:
            summary = _MAIN.get('_printers_tech_summary')
            printers = summary() if summary else []
        except Exception:
            printers = []
        block = f"\n\n**Imprimantes ({len(printers)})**\n" + ("\n".join(
            f"- {p['type']}" + (f" · {p['model']}" if p.get('model') else '') + (" · connectée" if p.get('connected') else " · hors ligne")
            for p in printers[:20]) if printers else "- aucune")
        room = max(0, FEEDBACK_LIMITS['desc_max'] - len(desc))
        if room >= 40:
            payload['description'] = desc + block[:room].rsplit('\n', 1)[0] if len(block) > room else desc + block
        payload.update({'version': CURRENT_VERSION, 'os': f"{platform.system()} {platform.release()}".strip(),
                        'lang': get_user_lang()})
    try:
        res = requests.post(f"{relay}/issue", json=payload, timeout=25,
                            headers={'User-Agent': f'Stellio-App/{CURRENT_VERSION}'})
    except Exception as e:
        app_logger.warning(f"[FEEDBACK] Relais injoignable : {e}")
        return jsonify({"error": "relay_unreachable"}), 502
    if res.status_code == 429:
        return jsonify({"error": "too_fast"}), 429
    if res.status_code != 201:
        app_logger.warning(f"[FEEDBACK] Le relais a répondu {res.status_code} : {res.text[:200]}")
        return jsonify({"error": "relay_error"}), 502
    issue = res.json()
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    entry = {'number': int(issue['number']), 'title': title, 'type': ftype, 'url': issue.get('url'),
             'manage_token': issue.get('manage_token'), 'created_at': now_iso, 'updated_at': now_iso,
             'state': 'open', 'state_reason': None, 'labels': [], 'comments': 0,
             'seen_status': 'sent', 'seen_comments': 0, 'checked_at': time.time()}
    with _feedback_lock:
        entries = _feedback_load()
        entries.insert(0, entry)
        _feedback_save(entries)
    app_logger.info(f"[FEEDBACK] Demande #{entry['number']} créée ({ftype})")
    return jsonify({"success": True, "request": _feedback_public(entry)}), 201

def api_feedback_requests():
    with _feedback_lock:
        entries = _feedback_load()
        changed, limited = [], False
        if request.args.get('refresh') == '1' and entries:
            changed, limited = _feedback_refresh(entries)
            _feedback_save(entries)
        return jsonify({'requests': [_feedback_public(e) for e in entries], 'changed': changed,
                        'rate_limited': limited}), 200

def api_feedback_detail(number):
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if not e:
            return jsonify({"error": "not_found"}), 404
    body, comments = '', []
    try:
        base = f"https://api.github.com/repos/{_feedback_repo()}/issues/{number}"
        r1 = requests.get(base, headers=_gh_headers(), timeout=10)
        if r1.status_code == 200:
            body = (r1.json().get('body') or '')
            body = body.split('\n---\n')[0].strip()   
        r2 = requests.get(base + '/comments?per_page=50', headers=_gh_headers(), timeout=10)
        if r2.status_code == 200:
            for c in r2.json():
                cbody = c.get('body') or ''
                mine = cbody.startswith(AUTHOR_MARK)
                if mine:
                    parts = cbody.split('\n', 3)
                    cbody = parts[3] if len(parts) == 4 and parts[2] == '' else '\n'.join(parts[1:]).strip()
                comments.append({'author': (c.get('user') or {}).get('login', ''),
                                 'is_team': (not mine) and c.get('author_association') in ('OWNER', 'MEMBER', 'COLLABORATOR'),
                                 'from_you': mine,
                                 'body': cbody, 'created_at': c.get('created_at')})
    except Exception as ex:
        app_logger.debug(f"[FEEDBACK] Détail indisponible (#{number}) : {ex}")
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if e:
            if comments:
                e['comments'] = max(e.get('comments', 0), len(comments))
            e['seen_status'] = _feedback_status(e)
            e['seen_comments'] = e.get('comments', 0)
            _feedback_save(entries)
            return jsonify({'request': _feedback_public(e), 'body': body, 'comments': comments}), 200
    return jsonify({"error": "not_found"}), 404

def api_feedback_close():
    number = (request.get_json(silent=True) or {}).get('number')
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if not e or not e.get('manage_token'):
            return jsonify({"error": "not_found"}), 404
    relay = _feedback_relay()
    if not relay:
        return jsonify({"error": "relay_not_configured"}), 503
    try:
        res = requests.post(f"{relay}/issue/close", json={'number': number, 'manage_token': e['manage_token']},
                            timeout=20, headers={'User-Agent': f'Stellio-App/{CURRENT_VERSION}'})
    except Exception as ex:
        app_logger.warning(f"[FEEDBACK] Fermeture impossible : {ex}")
        return jsonify({"error": "relay_unreachable"}), 502
    if res.status_code != 200:
        return jsonify({"error": "relay_error"}), 502
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if e:
            e.update({'state': 'closed', 'state_reason': 'not_planned', 'closed_by_user': True,
                      'etag': None, 'checked_at': 0, 'seen_status': 'closed_by_you',
                      'seen_comments': e.get('comments', 0) + 1, 'comments': e.get('comments', 0) + 1})
            _feedback_save(entries)
            return jsonify({'request': _feedback_public(e)}), 200
    return jsonify({"error": "not_found"}), 404

def api_feedback_reply():
    d = request.get_json(silent=True) or {}
    number = d.get('number')
    text = str(d.get('body') or '').strip()
    if not text:
        return jsonify({"error": "empty"}), 400
    if len(text) > COMMENT_MAX:
        return jsonify({"error": "too_long"}), 400
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if not e or not e.get('manage_token'):
            return jsonify({"error": "not_found"}), 404
        token = e['manage_token']
    relay = _feedback_relay()
    if not relay:
        return jsonify({"error": "relay_not_configured"}), 503
    if not media_caps()['comment']:
        return jsonify({"error": "reply_not_supported"}), 503
    try:
        res = requests.post(f"{relay}/issue/comment", json={'number': number, 'manage_token': token, 'body': text},
                            timeout=20, headers={'User-Agent': f'Stellio-App/{CURRENT_VERSION}'})
    except Exception as ex:
        app_logger.warning(f"[FEEDBACK] Réponse impossible (#{number}) : {ex}")
        return jsonify({"error": "relay_unreachable"}), 502
    if res.status_code == 429:
        return jsonify({"error": "too_fast"}), 429
    if res.status_code != 201:
        app_logger.warning(f"[FEEDBACK] Le relais a refusé la réponse ({res.status_code}) : {res.text[:200]}")
        return jsonify({"error": "relay_error"}), 502
    with _feedback_lock:
        entries = _feedback_load()
        e = _feedback_find(entries, number)
        if e:
            e['comments'] = e.get('comments', 0) + 1
            e['seen_comments'] = e['comments']
            e['etag'] = None
            e['checked_at'] = 0
            _feedback_save(entries)
    return jsonify({"success": True}), 201


def api_feedback_remove():
    number = (request.get_json(silent=True) or {}).get('number')
    with _feedback_lock:
        entries = [e for e in _feedback_load() if e.get('number') != number]
        _feedback_save(entries)
    return jsonify({"success": True}), 200


_ROUTES = (
    ('/api/feedback/submit', ['POST'], 'api_feedback_submit', ('login_required', )),
    ('/api/feedback/media', ['POST'], 'api_feedback_media', ('login_required', )),
    ('/api/feedback/requests', ['GET'], 'api_feedback_requests', ('login_required', )),
    ('/api/feedback/request/<int:number>', ['GET'], 'api_feedback_detail', ('login_required', )),
    ('/api/feedback/close', ['POST'], 'api_feedback_close', ('login_required', )),
    ('/api/feedback/reply', ['POST'], 'api_feedback_reply', ('login_required', )),
    ('/api/feedback/remove', ['POST'], 'api_feedback_remove', ('login_required', )),
)


def init(ns, routes=True):
    """Reçoit les services de main.py (dict des globals) et enregistre les routes Flask."""
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"feedback.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL + _OVERRIDABLE:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = eval(d, g)(view)
            g['app'].add_url_rule(rule, endpoint=fname, view_func=view, methods=methods)
    return {}
