"""Plafonds mémoire du service : suivent la RAM du conteneur (étape 0 du surveillant)."""
import os, re, subprocess, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _step0():
    s = open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
    a = s.index('# 0. Plafonds mémoire')
    b = s.index('# 1. Réseau', a)
    return s[a:b]


def _run(tmp_path, mem_kb, content):
    lim = tmp_path / 'limits.conf'
    lim.write_text(content)
    mi = tmp_path / 'meminfo'
    mi.write_text(f'MemTotal:       {mem_kb} kB\n')
    stub = tmp_path / 'bin'
    stub.mkdir(exist_ok=True)
    sc = stub / 'systemctl'
    sc.write_text('#!/bin/sh\necho "$@" >> "%s"\n' % (tmp_path / 'sc.log'))
    sc.chmod(0o755)
    script = 'SVC=stellio\nlog(){ echo "LOG: $*"; }\n' + _step0()
    r = subprocess.run(['bash', '-c', script], capture_output=True, text=True,
                       env={**os.environ, 'PATH': f'{stub}:{os.environ["PATH"]}',
                            'LIM_FILE': str(lim), 'MEMINFO_FILE': str(mi)})
    assert r.returncode == 0, r.stderr
    return lim.read_text(), r.stdout, (tmp_path / 'sc.log').exists()


def test_auto_limits_follow_ram(tmp_path):
    old = '# stellio-auto-limits\n[Service]\nNice=10\nMemoryHigh=1536M\nMemoryMax=1740M\n'
    txt, out, reloaded = _run(tmp_path, 4096 * 1024, old)
    assert 'MemoryHigh=3072M' in txt and 'MemoryMax=3481M' in txt and 'Nice=10' in txt
    assert reloaded and 'LOG:' in out


def test_legacy_file_without_marker_is_recognised(tmp_path):
    old = '[Service]\nMemoryHigh=1536M\nMemoryMax=1740M\n'
    txt, _, _ = _run(tmp_path, 6144 * 1024, old)
    assert 'MemoryHigh=4608M' in txt and 'MemoryMax=5222M' in txt and '# stellio-auto-limits' in txt


def test_manual_values_untouched(tmp_path):
    old = '[Service]\nMemoryHigh=1000M\nMemoryMax=3000M\n'
    txt, _, reloaded = _run(tmp_path, 4096 * 1024, old)
    assert txt == old and not reloaded


def test_unchanged_ram_does_nothing(tmp_path):
    old = '# stellio-auto-limits\n[Service]\nMemoryHigh=3072M\nMemoryMax=3481M\n'
    txt, out, reloaded = _run(tmp_path, 4096 * 1024, old)
    assert txt == old and not reloaded and out == ''


def test_defaults():
    s = open(os.path.join(ROOT, 'stellio-lxc.sh'), encoding='utf-8').read()
    assert 'RAM="${var_ram:-4096}"' in s and '# stellio-auto-limits' in s
    assert 'MemoryMax=$((MEM_MB * 85 / 100))M' in open(os.path.join(ROOT, 'install-pi.sh'), encoding='utf-8').read()
