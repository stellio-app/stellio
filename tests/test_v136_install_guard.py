import os
import sqlite3
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _funcs():
    src = open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
    start = src.index('UPDATING=false')
    end = src.index('trap guard_exit EXIT')
    return src[start:end]


def _git(repo, *a):
    return subprocess.run(['git', '-C', str(repo), '-c', 'user.name=t', '-c', 'user.email=t@t', *a], capture_output=True, text=True, check=True).stdout.strip()


def _setup(tmp_path):
    repo, data, bindir = tmp_path / 'stellio', tmp_path / 'data', tmp_path / 'bin'
    repo.mkdir(), data.mkdir(), bindir.mkdir()
    _git(repo, 'init', '-q')
    (repo / 'main.py').write_text('CURRENT_VERSION = "1.0.0"\n')
    (repo / 'requirements.txt').write_text('')
    _git(repo, 'add', '-A'), _git(repo, 'commit', '-qm', 'v1')
    old = _git(repo, 'rev-parse', 'HEAD')
    (repo / 'main.py').write_text('CURRENT_VERSION = "2.0.0"\nraise SystemExit(1)\n')
    (repo / 'extra.py').write_text('x')
    _git(repo, 'add', '-A'), _git(repo, 'commit', '-qm', 'v2')
    c = sqlite3.connect(data / 'stellio.db')
    c.execute('create table t (v text)'), c.execute("insert into t values ('avant')"), c.commit(), c.close()
    log = tmp_path / 'calls.log'
    for name, body in {
        'sudo': 'exec "$@"',
        'systemctl': 'echo "systemctl $*" >> %s\n[ "$1" = "is-active" ] && exit ${FAKE_ACTIVE:-0}\nexit 0' % log,
        'curl': 'exit ${FAKE_CURL:-0}',
        'journalctl': 'printf "INFO demarrage\\nTraceback (most recent call last):\\n  File \\"main.py\\", line 2\\nModuleNotFoundError: No module named \'zzz\'\\n"',
    }.items():
        (bindir / name).write_text('#!/bin/bash\n' + body + '\n')
        (bindir / name).chmod(0o755)
    return repo, data, bindir, old, log


def _run(tmp_path, body, env_extra=None):
    repo, data, bindir, old, log = _setup(tmp_path)
    script = (
        'set -e\nsleep() { :; }\nwarn(){ echo "WARN $*"; }; err(){ echo "ERR $*"; }; info(){ echo "INFO $*"; }; ok(){ echo "OK $*"; }; bold(){ echo "$*"; }\n'
        f'STELLIO_DIR="{repo}"; STELLIO_DATA_DIR="{data}"; SERVICE_NAME=stellio; STELLIO_PORT=5000\n'
        + _funcs() + f'\ncd "{repo}"\nPREV_COMMIT="{old}"; PREV_VERSION=1.0.0; NEW_VERSION=2.0.0\n' + body
    )
    env = dict(os.environ, PATH=str(bindir) + os.pathsep + os.environ['PATH'], **(env_extra or {}))
    r = subprocess.run(['bash', '-c', script], capture_output=True, text=True, env=env)
    return r, repo, data, old, log


def test_script_parses_and_documents_exit_codes():
    src = open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
    assert subprocess.run(['bash', '-n', os.path.join(ROOT, 'install-pi.sh')]).returncode == 0
    assert 'exit 3' in src and 'exit 4' in src and 'backup_before_update' in src and 'drop_backup_after_success' in src
    assert src.index('if ! backup_before_update; then') < src.index('git reset --hard "$TARGET"')


def test_backup_then_rollback_restores_code_database_and_writes_cause(tmp_path):
    body = (
        'backup_before_update\n'
        'python3 - "$STELLIO_DATA_DIR/stellio.db" <<\'PY\'\nimport sqlite3,sys\nc=sqlite3.connect(sys.argv[1]);c.execute("update t set v=\'apres\'");c.commit()\nPY\n'
        'rollback_update health_failed "$(extract_cause)"\necho "RC=$?"\n'
    )
    r, repo, data, old, log = _run(tmp_path, body)
    assert 'RC=0' in r.stdout, r.stdout + r.stderr
    assert _git(repo, 'rev-parse', 'HEAD') == old and 'CURRENT_VERSION = "1.0.0"' in (repo / 'main.py').read_text() and not (repo / 'extra.py').exists()
    c = sqlite3.connect(data / 'stellio.db')
    assert c.execute('select v from t').fetchone()[0] == 'avant'
    c.close()
    assert [f for f in os.listdir(data) if f.startswith('stellio.db.failed-')]
    import json
    f = json.load(open(data / 'update-failed.json', encoding='utf-8'))
    assert f['reason'] == 'health_failed' and f['restored'] is True and f['from_version'] == '1.0.0' and f['to_version'] == '2.0.0' and f['source'] == 'install-pi'
    assert "ModuleNotFoundError: No module named 'zzz'" in f['detail']
    calls = log.read_text()
    assert 'systemctl stop stellio' in calls and 'systemctl start stellio' in calls
    assert 'Cause de l' in r.stdout and 'ModuleNotFoundError' in r.stdout


def test_wait_healthy_fails_when_the_service_does_not_answer_then_backup_is_kept(tmp_path):
    body = 'backup_before_update\nif wait_healthy 30; then echo HEALTHY; else echo UNHEALTHY; fi\n'
    r, repo, data, old, log = _run(tmp_path, body, {'FAKE_CURL': '22'})
    assert 'UNHEALTHY' in r.stdout and os.path.isdir(data / 'update-backups')
    r2, *_ = _run(tmp_path / 'b' if (tmp_path / 'b').mkdir() is None else tmp_path, 'backup_before_update\nif wait_healthy 30; then echo HEALTHY; fi\n')
    assert 'HEALTHY' in r2.stdout


def test_successful_update_deletes_the_backup(tmp_path):
    body = 'backup_before_update\ntest -d "$GUARD_BACKUP" && echo AVANT\ndrop_backup_after_success\ntest -d "$GUARD_BACKUP" || echo APRES\n'
    r, repo, data, old, log = _run(tmp_path, body)
    assert 'AVANT' in r.stdout and 'APRES' in r.stdout
    assert not [d for d in os.listdir(data / 'update-backups')]


def test_old_git_backups_are_pruned_to_three(tmp_path):
    repo, data, bindir, old, log = _setup(tmp_path)
    for i in range(5):
        os.makedirs(data / 'update-backups' / f'2026010{i}-000000-1.0.{i}-git')
    script = (
        'set -e\nsleep() { :; }\nwarn(){ :; }; err(){ :; }; info(){ :; }; ok(){ :; }; bold(){ :; }\n'
        f'STELLIO_DIR="{repo}"; STELLIO_DATA_DIR="{data}"; SERVICE_NAME=stellio; STELLIO_PORT=5000\n'
        + _funcs() + f'\ncd "{repo}"\nPREV_COMMIT="{old}"; PREV_VERSION=1.0.0\nbackup_before_update\n'
    )
    r = subprocess.run(['bash', '-c', script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert len(os.listdir(data / 'update-backups')) == 3
