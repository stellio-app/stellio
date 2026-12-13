import os
import shutil
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(name):
    return open(os.path.join(ROOT, name), encoding='utf-8').read()


def test_scripts_parse_and_wrapper_fixes_ownership():
    for n in ('install-pi.sh', 'stellio-lxc.sh'):
        assert subprocess.run(['bash', '-n', os.path.join(ROOT, n)]).returncode == 0, n
    lxc = _read('stellio-lxc.sh')
    assert lxc.index('chown -R stellio:stellio /home/stellio/stellio') < lxc.index("exec su - stellio -c 'bash ~/stellio/install-pi.sh'")


def test_install_script_repairs_foreign_owned_repo(tmp_path):
    src = _read('install-pi.sh')
    start = src.index('    foreign=$(find')
    end = src.index('    STEP="récupération du code"')
    block = src[start:end]
    repo = tmp_path / 'stellio'
    (repo / 'sub').mkdir(parents=True)
    (repo / 'sub' / 'f.py').write_text('x')
    bindir = tmp_path / 'bin'
    bindir.mkdir()
    log = tmp_path / 'sudo.log'
    (bindir / 'sudo').write_text('#!/bin/bash\necho "$@" >> ' + str(log) + '\n')
    (bindir / 'sudo').chmod(0o755)
    fake_id = bindir / 'id'
    fake_id.write_text('#!/bin/bash\n[ "$1" = "-un" ] && echo daemon || echo daemon\n')
    fake_id.chmod(0o755)
    script = 'warn(){ echo "WARN $*"; }; err(){ echo "ERR $*"; }\nSTELLIO_DIR="%s"\n%s\necho done' % (repo, block)
    env = dict(os.environ, PATH=str(bindir) + os.pathsep + os.environ['PATH'])
    r = subprocess.run(['bash', '-c', script], capture_output=True, text=True, env=env)
    assert r.returncode == 0 and 'WARN' in r.stdout and 'done' in r.stdout
    assert 'chown -R daemon:daemon %s' % repo in log.read_text()
    log.unlink()
    me = subprocess.run(['id', '-un'], capture_output=True, text=True, env=os.environ).stdout.strip()
    fake_id.write_text('#!/bin/bash\n[ "$1" = "-un" ] && echo %s || echo %s\n' % (me, me))
    r2 = subprocess.run(['bash', '-c', script], capture_output=True, text=True, env=env)
    assert 'WARN' not in r2.stdout and not log.exists()
