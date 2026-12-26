"""Nettoyage des chemins de partages réseau (SMB) : séparateurs en double saisis dans l'hôte ou le partage, et réparation des sources déjà enregistrées ainsi."""
import re

_SEP = re.compile(r'[\\/]+')
_PATH_COLUMNS = ('file_path', 'from_path', 'to_path')


def clean_part(value):
    """Hôte ou partage saisi par l'utilisateur, sans séparateur en tête, en queue ni en double."""
    return '\\'.join(x for x in _SEP.split(str(value or '').strip()) if x)


def clean_unc(path):
    """\\\\hôte\\partage[\\dossier] avec un seul séparateur partout ; un chemin qui n'est pas réseau est rendu tel quel."""
    p = str(path or '').strip()
    if not p.startswith(('\\\\', '//')):
        return p
    parts = [x for x in _SEP.split(p) if x]
    return '\\\\' + '\\'.join(parts) if parts else p


def _path_columns(conn):
    out = []
    for (table,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
        if table == 'sources':
            continue
        for col in conn.execute(f'PRAGMA table_info("{table}")').fetchall():
            if col[1] in _PATH_COLUMNS:
                out.append((table, col[1]))
    return out


def remap_prefix(conn, old, new):
    """Remplace le début `old` par `new` dans tous les chemins de fichiers enregistrés (étiquettes, favoris, historique, notes…). Renvoie le nombre de lignes changées."""
    n = 0
    variants = [(old, new), (old.replace('/', '\\'), new.replace('/', '\\'))]
    for table, col in _path_columns(conn):
        for o, nw in variants:
            cur = conn.execute(
                f'UPDATE OR IGNORE "{table}" SET "{col}" = ? || substr("{col}", ?) WHERE substr("{col}", 1, ?) = ? AND (length("{col}") = ? OR substr("{col}", ?, 1) IN (\'/\', \'\\\'))',
                (nw, len(o) + 1, len(o), o, len(o), len(o) + 1))
            n += max(cur.rowcount, 0)
    return n


def repair_sources(conn):
    """Remet au propre les sources SMB dont le chemin contient des séparateurs en double et fait suivre les chemins de fichiers. Renvoie la liste (ancien, nouveau)."""
    changed = []
    rows = conn.execute("SELECT id, path FROM sources WHERE type = 'smb'").fetchall()
    for r in rows:
        old = r[1]
        new = clean_unc(old)
        if not old or new == old:
            continue
        conn.execute("UPDATE sources SET path = ? WHERE id = ?", (new, r[0]))
        remap_prefix(conn, old.replace('\\', '/'), new.replace('\\', '/'))
        changed.append((old, new))
    if changed:
        conn.commit()
    return changed
