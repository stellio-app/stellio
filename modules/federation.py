"""Stellio — fédération minimale entre instances publiques (v1.2.4).

Principes (volontairement étroits)
  · Désactivée par défaut. Rien n'est publié tant que l'administrateur n'a pas activé le partage ET choisi, fichier par fichier, ce qui est partagé.
  · Le flux public `/api/federation/feed` est en LECTURE SEULE et ne contient que : identifiant opaque (hachage, jamais le chemin), nom du fichier
    sans dossier, type, taille, date, et (si l'option est cochée) l'adresse d'une miniature. Jamais le fichier lui-même : pas de téléchargement.
  · Le flux est signé (Ed25519, clé propre à l'instance, créée au premier usage). Un suivi mémorise la clé publique vue au premier contact
    (confiance au premier usage) ; si la clé change, le flux est refusé jusqu'à ce que l'utilisateur supprime puis rajoute le suivi.
  · Retrait : le flux est calculé à chaque requête ; un fichier retiré du partage disparaît au prochain rafraîchissement. Un suiveur ne
    stocke rien durablement (cache mémoire de 5 minutes) : il n'y a rien à « retirer » chez lui.
  · Suivre un flux distant = requête HTTP sortante : adresses privées/locales refusées (STELLIO_FEDERATION_ALLOW_PRIVATE=1 pour un réseau
    domestique), pas de redirection, 1 Mo maximum, 8 s maximum, résolution DNS vérifiée à chaque appel.
  · Pas de compatibilité ActivityPub à ce stade (voir docs).

Module séparé de main.py : main.py appelle `federation.init(globals())`. Les fonctions pures sont testées sans serveur.
"""
import base64
import hashlib
import ipaddress
import json
import os
import socket
import threading
import time
from urllib.parse import urlparse

FEED_VERSION = 1
MAX_FEED_BYTES = 1024 * 1024
MAX_ITEMS = 2000
MAX_FOLLOWS = 20
FETCH_TIMEOUT = 8
CACHE_SECONDS = 300
_REQUIRED = ('app', 'app_logger', 'jsonify', 'login_required', 'request', 'session', 'DATA_DIR')
_OPTIONAL = ('_read_cache_json_safe', '_thumb_base_path', 'CURRENT_VERSION', 'send_file')

_MAIN = {}
app = app_logger = jsonify = login_required = request = session = None
DATA_DIR = ''
_read_cache_json_safe = _thumb_base_path = send_file = None
CURRENT_VERSION = ''
_lock = threading.Lock()
_remote_cache = {}


# ───────────────────────── Fonctions pures ─────────────────────────
def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


def item_id(path):
    """Identifiant opaque : ne révèle ni le dossier ni le nom complet."""
    return hashlib.sha256(('stellio-fed:' + str(path).replace('\\', '/')).encode('utf-8')).hexdigest()[:24]


def new_keypair():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization as S
    k = Ed25519PrivateKey.generate()
    priv = k.private_bytes(S.Encoding.Raw, S.PrivateFormat.Raw, S.NoEncryption())
    pub = k.public_key().public_bytes(S.Encoding.Raw, S.PublicFormat.Raw)
    return base64.b64encode(priv).decode(), base64.b64encode(pub).decode()


def sign_payload(payload, priv_b64, pub_b64):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    k = Ed25519PrivateKey.from_private_bytes(base64.b64decode(priv_b64))
    return {'payload': payload, 'pubkey': pub_b64, 'sig': base64.b64encode(k.sign(canonical(payload))).decode()}


def verify_feed(doc, pinned_pubkey=None):
    """Renvoie (payload, pubkey) si la signature est bonne (et la clé conforme à celle mémorisée), sinon lève ValueError."""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    from cryptography.exceptions import InvalidSignature
    if not isinstance(doc, dict) or not all(k in doc for k in ('payload', 'pubkey', 'sig')) or not isinstance(doc['payload'], dict):
        raise ValueError('flux mal formé')
    if pinned_pubkey and doc['pubkey'] != pinned_pubkey:
        raise ValueError('la clé de signature de cette instance a changé')
    try:
        Ed25519PublicKey.from_public_bytes(base64.b64decode(doc['pubkey'])).verify(base64.b64decode(doc['sig']), canonical(doc['payload']))
    except (InvalidSignature, ValueError, TypeError):
        raise ValueError('signature invalide')
    if doc['payload'].get('version') != FEED_VERSION:
        raise ValueError('version de flux non prise en charge')
    return doc['payload'], doc['pubkey']


def _is_blocked_ip(ip):
    return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified


def check_public_url(url, allow_private=False, resolver=None):
    """Valide une adresse de flux. Renvoie l'URL nettoyée ou lève ValueError (schéma, identifiants, adresse locale)."""
    p = urlparse(str(url or '').strip())
    if p.scheme not in ('http', 'https') or not p.hostname:
        raise ValueError('adresse http(s) attendue')
    if p.username or p.password:
        raise ValueError("pas d'identifiants dans l'adresse")
    if p.scheme == 'http' and not allow_private:
        # le HTTP en clair n'est accepté que pour un réseau local explicitement autorisé
        raise ValueError('https obligatoire')
    try:
        infos = (resolver or socket.getaddrinfo)(p.hostname, p.port or (443 if p.scheme == 'https' else 80))
        ips = [ipaddress.ip_address(i[4][0]) for i in infos]
    except (OSError, ValueError):
        raise ValueError('hôte introuvable')
    if not ips:
        raise ValueError('hôte introuvable')
    if not allow_private and any(_is_blocked_ip(ip) for ip in ips):
        raise ValueError('adresse locale ou privée refusée')
    return p.geturl()


def build_feed(files, shared_ids, name, instance_version, share_thumbs, base_thumb_url='/api/federation/thumb/'):
    """Éléments du flux à partir de la liste de fichiers du cache et des chemins partagés. Fonction pure."""
    wanted = set(shared_ids)
    items = []
    for f in files:
        path = f.get('path') or ''
        if path not in wanted:
            continue
        it = {'id': item_id(path), 'name': os.path.basename(path.replace('\\', '/')), 'type': (f.get('type') or os.path.splitext(path)[1].lstrip('.')).lower(),
              'size': f.get('size'), 'modified': f.get('mtime')}
        if share_thumbs and f.get('has_thumb'):
            it['thumb'] = base_thumb_url + it['id']
        items.append(it)
        if len(items) >= MAX_ITEMS:
            break
    return {'version': FEED_VERSION, 'instance': str(name or 'Stellio')[:60], 'stellio': instance_version, 'generated': int(time.time()),
            'thumbnails': bool(share_thumbs), 'items': items}


# ───────────────────────── Stockage ─────────────────────────
def _store_path():
    return os.path.join(DATA_DIR, 'federation.json')


def load_store():
    try:
        with open(_store_path(), 'r', encoding='utf-8') as f:
            d = json.load(f)
    except Exception:
        d = {}
    d.setdefault('enabled', False)
    d.setdefault('name', 'Stellio')
    d.setdefault('share_thumbs', False)
    d.setdefault('shared', [])
    d.setdefault('follows', [])
    return d


def save_store(d):
    tmp = _store_path() + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    os.replace(tmp, _store_path())
    try:
        os.chmod(_store_path(), 0o600)
    except Exception:
        pass


def _ensure_keys(d):
    if not d.get('priv'):
        d['priv'], d['pub'] = new_keypair()
        save_store(d)
    return d


def _allow_private():
    return os.environ.get('STELLIO_FEDERATION_ALLOW_PRIVATE') == '1'


def fetch_remote(url, pinned=None):
    """Télécharge et vérifie un flux distant. Lève ValueError avec un message court."""
    import requests
    clean = check_public_url(url, _allow_private())
    try:
        r = requests.get(clean, timeout=FETCH_TIMEOUT, allow_redirects=False, stream=True, headers={'Accept': 'application/json', 'User-Agent': 'Stellio-federation'})
    except requests.RequestException:
        raise ValueError('instance injoignable')
    try:
        if r.status_code != 200:
            raise ValueError('réponse HTTP %s (partage désactivé ou redirection refusée)' % r.status_code)
        raw = r.raw.read(MAX_FEED_BYTES + 1, decode_content=True)
        if len(raw) > MAX_FEED_BYTES:
            raise ValueError('flux trop volumineux')
        try:
            doc = json.loads(raw.decode('utf-8'))
        except Exception:
            raise ValueError('flux illisible')
    finally:
        r.close()
    payload, pub = verify_feed(doc, pinned)
    items = [i for i in payload.get('items', []) if isinstance(i, dict)][:MAX_ITEMS]
    safe = []
    for i in items:
        safe.append({'id': str(i.get('id', ''))[:48], 'name': str(i.get('name', ''))[:200], 'type': str(i.get('type', ''))[:12],
                     'size': i.get('size') if isinstance(i.get('size'), (int, float)) else None,
                     'modified': i.get('modified') if isinstance(i.get('modified'), (int, float)) else None,
                     'thumb': bool(i.get('thumb'))})
    return {'instance': str(payload.get('instance', ''))[:60], 'stellio': str(payload.get('stellio', ''))[:20], 'generated': payload.get('generated'),
            'items': safe}, pub


# ───────────────────────── Routes ─────────────────────────
def _admin():
    return 'user_id' in session and session.get('role') != 'viewer'


def _feed_url_of(url):
    u = str(url or '').strip().rstrip('/')
    return u if u.endswith('/api/federation/feed') else u + '/api/federation/feed'


def api_feed():
    d = load_store()
    if not d['enabled']:
        return jsonify({'error': 'not found'}), 404
    d = _ensure_keys(d)
    data = _read_cache_json_safe() if _read_cache_json_safe else None
    files = (data or {}).get('files', [])
    payload = build_feed(files, d['shared'], d['name'], CURRENT_VERSION, d['share_thumbs'])
    resp = jsonify(sign_payload(payload, d['priv'], d['pub']))
    resp.headers['Cache-Control'] = 'public, max-age=60'
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp


def api_thumb(tid):
    d = load_store()
    if not (d['enabled'] and d['share_thumbs']) or not _thumb_base_path:
        return jsonify({'error': 'not found'}), 404
    for p in d['shared']:
        if item_id(p) == tid:
            base = _thumb_base_path(p)
            for ext, mime in (('.webp', 'image/webp'), ('.png', 'image/png'), ('.jpg', 'image/jpeg')):
                if os.path.exists(base + ext):
                    return send_file(base + ext, mimetype=mime, max_age=300)
    return jsonify({'error': 'not found'}), 404


def api_settings():
    if not _admin():
        return jsonify({'error': 'accès refusé'}), 403
    d = load_store()
    if request.method == 'POST':
        b = request.get_json(silent=True) or {}
        if 'enabled' in b:
            d['enabled'] = bool(b['enabled'])
        if 'share_thumbs' in b:
            d['share_thumbs'] = bool(b['share_thumbs'])
        if 'name' in b:
            d['name'] = str(b['name']).strip()[:60] or 'Stellio'
        if isinstance(b.get('shared'), list):
            d['shared'] = [str(p) for p in b['shared']][:MAX_ITEMS]
        if d['enabled']:
            _ensure_keys(d)
        save_store(d)
    return jsonify({'enabled': d['enabled'], 'name': d['name'], 'share_thumbs': d['share_thumbs'], 'shared_count': len(d['shared']), 'shared': d['shared'],
                    'pubkey': d.get('pub'), 'follows': [{'url': f['url'], 'name': f.get('name', '')} for f in d['follows']],
                    'allow_private': _allow_private()})


def api_shareable():
    """Fichiers locaux avec leur état de partage (pour la page de choix)."""
    if not _admin():
        return jsonify({'error': 'accès refusé'}), 403
    d = load_store()
    sel = set(d['shared'])
    q = (request.args.get('q') or '').strip().lower()
    data = _read_cache_json_safe() if _read_cache_json_safe else None
    out = []
    for f in (data or {}).get('files', []):
        p = f.get('path') or ''
        n = os.path.basename(p.replace('\\', '/'))
        if q and q not in n.lower():
            continue
        out.append({'path': p, 'name': n, 'shared': p in sel})
        if len(out) >= 300:
            break
    return jsonify({'files': out})


def api_follow():
    if not _admin():
        return jsonify({'error': 'accès refusé'}), 403
    d = load_store()
    if request.method == 'DELETE':
        u = _feed_url_of((request.get_json(silent=True) or {}).get('url'))
        d['follows'] = [f for f in d['follows'] if f['url'] != u]
        save_store(d)
        return jsonify({'ok': True})
    url = _feed_url_of((request.get_json(silent=True) or {}).get('url'))
    if len(d['follows']) >= MAX_FOLLOWS:
        return jsonify({'error': 'trop de suivis'}), 400
    if any(f['url'] == url for f in d['follows']):
        return jsonify({'error': 'déjà suivi'}), 400
    try:
        feed, pub = fetch_remote(url)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    d['follows'].append({'url': url, 'name': feed['instance'], 'pubkey': pub})
    save_store(d)
    return jsonify({'ok': True, 'name': feed['instance'], 'count': len(feed['items'])})


def api_remote():
    if not _admin():
        return jsonify({'error': 'accès refusé'}), 403
    url = _feed_url_of(request.args.get('url'))
    d = load_store()
    f = next((x for x in d['follows'] if x['url'] == url), None)
    if not f:
        return jsonify({'error': 'instance non suivie'}), 404
    now = time.time()
    with _lock:
        hit = _remote_cache.get(url)
    if hit and now - hit[0] < CACHE_SECONDS and not request.args.get('refresh'):
        return jsonify(hit[1])
    try:
        feed, _ = fetch_remote(url, f.get('pubkey'))
    except ValueError as e:
        return jsonify({'error': str(e)}), 502
    base = url[:-len('/api/federation/feed')]
    for i in feed['items']:
        i['thumb_url'] = ('/api/federation/remote-thumb?u=%s&i=%s' % (base, i['id'])) if i.pop('thumb') else None
    with _lock:
        _remote_cache[url] = (now, feed)
    return jsonify(feed)


def api_remote_thumb():
    """Les miniatures distantes passent par ce serveur : le navigateur ne contacte jamais l'autre instance directement (adresse IP non divulguée)."""
    if not _admin():
        return jsonify({'error': 'accès refusé'}), 403
    import requests
    base = str(request.args.get('u') or '').rstrip('/')
    tid = str(request.args.get('i') or '')
    d = load_store()
    if not tid.isalnum() or not any(f['url'] == base + '/api/federation/feed' for f in d['follows']):
        return jsonify({'error': 'instance non suivie'}), 404
    try:
        url = check_public_url(base + '/api/federation/thumb/' + tid, _allow_private())
        r = requests.get(url, timeout=FETCH_TIMEOUT, allow_redirects=False, stream=True)
        if r.status_code != 200 or r.headers.get('Content-Type', '').split(';')[0] not in ('image/webp', 'image/png', 'image/jpeg'):
            return jsonify({'error': 'miniature indisponible'}), 404
        raw = r.raw.read(2 * 1024 * 1024 + 1, decode_content=True)
        if len(raw) > 2 * 1024 * 1024:
            return jsonify({'error': 'trop volumineuse'}), 404
        resp = app.response_class(raw, mimetype=r.headers['Content-Type'].split(';')[0])
        resp.headers['Cache-Control'] = 'private, max-age=300'
        resp.headers['Content-Security-Policy'] = "default-src 'none'"
        return resp
    except (ValueError, requests.RequestException):
        return jsonify({'error': 'miniature indisponible'}), 404


_ROUTES = [
    ('/api/federation/feed', ['GET'], 'api_feed', []),
    ('/api/federation/thumb/<tid>', ['GET'], 'api_thumb', []),
    ('/api/federation/settings', ['GET', 'POST'], 'api_settings', []),
    ('/api/federation/shareable', ['GET'], 'api_shareable', []),
    ('/api/federation/follow', ['POST', 'DELETE'], 'api_follow', []),
    ('/api/federation/remote', ['GET'], 'api_remote', []),
    ('/api/federation/remote-thumb', ['GET'], 'api_remote_thumb', []),
]


def init(ns, routes=True):
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError('federation.init : services manquants : %s' % missing)
    for n in _REQUIRED + _OPTIONAL:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            g['app'].add_url_rule(rule, endpoint=fname, view_func=g[fname], methods=methods)
    return {}
