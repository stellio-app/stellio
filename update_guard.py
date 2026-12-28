"""Garde-fou des mises à jour de Stellio : sauvegarde avant, vérification après, retour arrière si ça ne démarre pas.

Principe (sans dépendance, importable très tôt par main.py) :
  1. snapshot()     copie les fichiers qui vont être écrasés + la base SQLite dans <données>/update-backups/<horodatage>/
  2. mark_pending() pose update-pending.json (version d'origine, version visée, dossier de sauvegarde)
  3. boot_check()   au démarrage suivant : un démarrage qui ne tient pas 3 minutes est compté ; au 3e, rollback()
  4. confirm()      appelé quand la nouvelle version tourne depuis assez longtemps : le marqueur est supprimé
  5. rollback()     remet les fichiers et la base, écrit update-failed.json (cause lisible) que l'interface affiche
"""
import json
import os
import shutil
import sqlite3
import subprocess
import tempfile
import time

BACKUP_DIR_NAME = 'update-backups'
PENDING_NAME = 'update-pending.json'
FAILED_NAME = 'update-failed.json'
SEEN_NAME = 'update-failed.seen.json'
KEEP_BACKUPS = 3
GRACE_SECONDS = 180
READY_SECONDS = 25
MAX_BOOTS = 3
SKIP_ANYWHERE = {'.git', '__pycache__', '.pytest_cache', 'node_modules'}
SKIP_TOP = {'venv', 'data', 'logs'}

REASONS = ('copy_failed', 'syntax_error', 'boot_failed', 'health_failed', 'install_failed', 'unknown')


def _now():
    return time.time()


def _read_json(path):
    try:
        with open(path, 'r', encoding='utf-8-sig') as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _write_json(path, data):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def backups_root(data_dir):
    return os.path.join(data_dir, BACKUP_DIR_NAME)


def pending_path(data_dir):
    return os.path.join(data_dir, PENDING_NAME)


def failed_path(data_dir):
    return os.path.join(data_dir, FAILED_NAME)


def tail_text(path, max_lines=25, max_chars=3000):
    try:
        with open(path, 'rb') as fh:
            fh.seek(0, os.SEEK_END)
            size = fh.tell()
            fh.seek(max(0, size - 64 * 1024))
            text = fh.read().decode('utf-8', errors='replace')
    except OSError:
        return ''
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    return '\n'.join(lines[-max_lines:])[-max_chars:]


def last_error_lines(log_path, max_lines=12):
    tail = tail_text(log_path, 200, 20000)
    if not tail:
        return ''
    lines = tail.splitlines()
    marks = [i for i, ln in enumerate(lines) if 'Traceback (most recent call last)' in ln]
    if marks:
        return '\n'.join(lines[marks[-1]:][:max_lines + 8])[-2500:]
    errs = [ln for ln in lines if any(k in ln for k in ('ERROR', 'CRITICAL', 'Error', 'Exception', 'ModuleNotFoundError', 'ImportError'))]
    return '\n'.join(errs[-max_lines:])[-2500:]


def backup_database(db_path, dest_dir):
    if not db_path or not os.path.isfile(db_path):
        return None
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, os.path.basename(db_path))
    src = sqlite3.connect(db_path, timeout=30)
    try:
        dst = sqlite3.connect(dest)
        try:
            src.backup(dst)
        finally:
            dst.close()
    finally:
        src.close()
    return dest


def _iter_new_files(new_root):
    for root, dirs, files in os.walk(new_root):
        top = root == new_root
        dirs[:] = [d for d in dirs if d not in SKIP_ANYWHERE and not (top and d in SKIP_TOP)]
        rel_root = os.path.relpath(root, new_root)
        for name in files:
            rel = name if rel_root == '.' else os.path.join(rel_root, name)
            yield rel


def snapshot(app_dir, new_root, data_dir, from_version, to_version, db_path=None):
    """Sauvegarde ce que la mise à jour va écraser (fichiers de app_dir présents dans new_root) et la base de données."""
    stamp = time.strftime('%Y%m%d-%H%M%S')
    backup_dir = os.path.join(backups_root(data_dir), f'{stamp}-{from_version}')
    files_dir = os.path.join(backup_dir, 'files')
    os.makedirs(files_dir, exist_ok=True)
    replaced, created = [], []
    for rel in _iter_new_files(new_root):
        target = os.path.join(app_dir, rel)
        if os.path.isfile(target):
            dest = os.path.join(files_dir, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(target, dest)
            replaced.append(rel)
        else:
            created.append(rel)
    db_copy, db_note = None, ''
    try:
        db_copy = backup_database(db_path, os.path.join(backup_dir, 'db'))
    except Exception as ex:
        db_note = f'base non sauvegardée : {ex}'
    info = {
        'from_version': from_version, 'to_version': to_version, 'backup_dir': backup_dir,
        'app_dir': app_dir, 'replaced': replaced, 'created': created,
        'db_backup': db_copy, 'db_path': db_path, 'db_note': db_note,
        'created_at': _now(), 'boots': 0, 'last_boot': 0,
    }
    _write_json(os.path.join(backup_dir, 'manifest.json'), info)
    _prune(data_dir)
    return info


def _prune(data_dir):
    root = backups_root(data_dir)
    try:
        names = sorted(n for n in os.listdir(root) if os.path.isdir(os.path.join(root, n)))
    except OSError:
        return
    for name in names[:-KEEP_BACKUPS]:
        shutil.rmtree(os.path.join(root, name), ignore_errors=True)


def mark_pending(data_dir, info):
    _write_json(pending_path(data_dir), info)


def precheck_python(app_dir, rel_files):
    """Compile chaque .py copié : une erreur de syntaxe est détectée AVANT de redémarrer sur le nouveau code."""
    errors = []
    for rel in rel_files:
        if not rel.endswith('.py'):
            continue
        path = os.path.join(app_dir, rel)
        try:
            with open(path, 'rb') as fh:
                source = fh.read()
            compile(source, rel, 'exec', dont_inherit=True)
        except SyntaxError as ex:
            errors.append(f'{rel} ligne {ex.lineno} : {ex.msg}')
        except (OSError, ValueError) as ex:
            errors.append(f'{rel} : {ex}')
    return errors


def write_failure(data_dir, reason, detail='', from_version='', to_version='', restored=True, source='app'):
    if reason not in REASONS:
        reason = 'unknown'
    payload = {
        'time': time.strftime('%Y-%m-%d %H:%M:%S'), 'reason': reason, 'detail': str(detail or '')[-3500:],
        'from_version': from_version, 'to_version': to_version, 'restored': bool(restored), 'source': source,
    }
    os.makedirs(data_dir, exist_ok=True)
    _write_json(failed_path(data_dir), payload)
    return payload


def read_failure(data_dir):
    return _read_json(failed_path(data_dir))


def dismiss_failure(data_dir):
    src = failed_path(data_dir)
    if not os.path.isfile(src):
        return False
    try:
        os.replace(src, os.path.join(data_dir, SEEN_NAME))
    except OSError:
        try:
            os.remove(src)
        except OSError:
            return False
    return True


GIT_FALLBACK_PATHS = ('/usr/bin/git', '/usr/local/bin/git', '/bin/git', '/opt/homebrew/bin/git', '/snap/bin/git')


def _git_reset(app_dir, head):
    """Retour arrière d'une installation git : remet le dépôt sur le commit d'avant la mise à jour."""
    git = shutil.which('git') or next((c for c in GIT_FALLBACK_PATHS if os.path.isfile(c) and os.access(c, os.X_OK)), None)
    if not git:
        return False, 'git introuvable'
    env = dict(os.environ)
    env['GIT_TERMINAL_PROMPT'] = '0'
    if not env.get('HOME') or not os.access(env['HOME'], os.W_OK):
        env['HOME'] = tempfile.gettempdir()
    try:
        res = subprocess.run([git, '-c', f'safe.directory={app_dir}', '-C', app_dir, 'reset', '--hard', head],
                             capture_output=True, text=True, timeout=120, env=env)
    except (OSError, subprocess.SubprocessError) as ex:
        return False, str(ex)
    return res.returncode == 0, (res.stderr or res.stdout or '').strip()[-300:]


def rollback(data_dir, reason, detail=''):
    """Remet les fichiers et la base d'avant la mise à jour. Renvoie True si la restauration est complète."""
    pending = _read_json(pending_path(data_dir))
    backup_dir = pending.get('backup_dir')
    app_dir = pending.get('app_dir')
    from_v, to_v = pending.get('from_version', ''), pending.get('to_version', '')
    git_head = pending.get('git_head')
    if not backup_dir or not app_dir or not (git_head or os.path.isdir(os.path.join(backup_dir, 'files'))):
        write_failure(data_dir, reason, (detail + '\n' if detail else '') + 'Aucune sauvegarde exploitable : retour arrière impossible.', from_v, to_v, False)
        return False
    problems = []
    if git_head:
        done, message = _git_reset(app_dir, git_head)
        if not done:
            problems.append(f'git reset : {message}')
    else:
        files_dir = os.path.join(backup_dir, 'files')
        for rel in pending.get('replaced', []):
            try:
                dest = os.path.join(app_dir, rel)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(os.path.join(files_dir, rel), dest)
            except OSError as ex:
                problems.append(f'{rel} : {ex}')
        for rel in pending.get('created', []):
            try:
                os.remove(os.path.join(app_dir, rel))
            except FileNotFoundError:
                pass
            except OSError as ex:
                problems.append(f'{rel} : {ex}')
    db_copy, db_path = pending.get('db_backup'), pending.get('db_path')
    if db_copy and db_path and os.path.isfile(db_copy):
        try:
            if os.path.isfile(db_path):
                shutil.copy2(db_path, f'{db_path}.failed-{time.strftime("%Y%m%d-%H%M%S")}')
            for suffix in ('-wal', '-shm'):
                try:
                    os.remove(db_path + suffix)
                except OSError:
                    pass
            shutil.copy2(db_copy, db_path)
        except OSError as ex:
            problems.append(f'base de données : {ex}')
    try:
        os.remove(pending_path(data_dir))
    except OSError:
        pass
    full = (detail + '\n' if detail else '') + ('\n'.join(problems) if problems else '')
    write_failure(data_dir, reason, full.strip(), from_v, to_v, not problems)
    return not problems


def confirm(data_dir):
    """La nouvelle version a tenu : le marqueur ET la sauvegarde d'avant mise à jour sont supprimés."""
    pending = _read_json(pending_path(data_dir))
    try:
        os.remove(pending_path(data_dir))
    except OSError:
        return False
    backup_dir = pending.get('backup_dir')
    if backup_dir and os.path.dirname(os.path.abspath(backup_dir)) == os.path.abspath(backups_root(data_dir)):
        shutil.rmtree(backup_dir, ignore_errors=True)
    return True


def mark_ready(data_dir):
    """Le démarrage a tenu READY_SECONDS : un prochain lancement, même rapproché, ne compte plus comme un échec."""
    pending = _read_json(pending_path(data_dir))
    if not pending or pending.get('ready'):
        return False
    pending['ready'] = True
    try:
        _write_json(pending_path(data_dir), pending)
    except OSError:
        return False
    return True


def boot_check(data_dir, current_version, log_path=None):
    """À appeler très tôt au démarrage. Renvoie 'none', 'counted', 'confirmed' ou 'rolled_back'."""
    pending = _read_json(pending_path(data_dir))
    if not pending:
        return 'none'
    now = _now()
    last = float(pending.get('last_boot') or 0)
    if pending.get('ready') or (last and now - last >= GRACE_SECONDS):
        confirm(data_dir)
        return 'confirmed'
    boots = int(pending.get('boots') or 0) + 1
    pending['boots'] = boots
    pending['last_boot'] = now
    if boots >= MAX_BOOTS:
        _write_json(pending_path(data_dir), pending)
        detail = last_error_lines(log_path) if log_path else ''
        rollback(data_dir, 'boot_failed', detail or f'{boots} démarrages successifs de la version {current_version} sans y parvenir.')
        return 'rolled_back'
    _write_json(pending_path(data_dir), pending)
    return 'counted'


def pending_info(data_dir):
    return _read_json(pending_path(data_dir))
