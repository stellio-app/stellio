"""Dernières miniatures générées (fonction pure, v1.1.4 / publiée en 1.2.6).

`recent_items(thumbs, files, limit=10, hidden=None)` :
- `thumbs` : paires (nom de fichier de miniature, date de génération) ; le nom est « <md5 du chemin>.<ext> » ;
- `files` : fichiers de la bibliothèque (dict avec `path`, `name`, `has_thumb`, `thumb_fallback`) ;
- renvoie au plus `limit` fichiers, du plus récent au plus ancien, avec `generated_at`.
Ignore : miniatures orphelines, extensions autres que webp/png/jpg, fichiers sans miniature ou avec miniature de
remplacement, fichiers masqués (`hidden(chemin)` vrai). Un fichier n'apparaît qu'une fois (miniature la plus récente).
"""
import hashlib
from modules._hashing import md5 as _hl_md5, sha1 as _hl_sha1

_REQUIRED = ()
_ROUTES = []   # fonction pure : aucune route pour l'instant (le widget « Dernières miniatures » l'appellera depuis main.py)

_EXTS = ('.webp', '.png', '.jpg')


def _key(path):
    return _hl_md5(str(path).replace('\\', '/').encode()).hexdigest()


def recent_items(thumbs, files, limit=10, hidden=None):
    if not thumbs or not files:
        return []
    by_key = {}
    for f in files:
        p = f.get('path')
        if not p or not f.get('has_thumb') or f.get('thumb_fallback'):
            continue
        if hidden is not None and hidden(p):
            continue
        by_key[_key(p)] = f
    best = {}
    for name, ts in thumbs:
        stem, dot, ext = str(name).rpartition('.')
        if not dot or ('.' + ext.lower()) not in _EXTS or stem not in by_key:
            continue
        if stem not in best or ts > best[stem]:
            best[stem] = ts
    out = []
    for stem, ts in sorted(best.items(), key=lambda kv: kv[1], reverse=True)[:max(0, int(limit))]:
        f = by_key[stem]
        out.append({'path': f['path'], 'name': f.get('name') or str(f['path']).replace('\\', '/').rsplit('/', 1)[-1],
                    'size': f.get('size'), 'generated_at': ts})
    return out


def init(ns, routes=True):
    """Même schéma que les autres modules (branchement par main.py). Rien à brancher : fonction pure."""
    if not ns:
        raise RuntimeError('thumb_recent.init : services manquants')
    return {}
