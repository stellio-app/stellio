#!/usr/bin/env python3
"""Mesures de démarrage et de poids de l'interface (1.2.8) — à relancer avant/après une optimisation.

Usage : python tools/bench_startup.py [--json]
Mesure : temps de démarrage de main.py (1er lancement froid puis chaud, sans vérification réseau), mémoire résidente, temps
de compilation JavaScript (si Node est installé) et poids brut / compressé de l'interface. Aucune écriture hors dossier temporaire."""
import gzip
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(ROOT, 'interface')

BOOT = r'''
import os, sys, time, resource
sys.path[:0] = [os.path.join(%(root)r, 'tests'), %(root)r]
t = time.time()
from conftest import boot_main
boot_main()
print('%%.2f %%d' %% (time.time() - t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024))
'''


def boot(clear_pyc):
    if clear_pyc:
        for d, _dirs, files in os.walk(ROOT):
            if '__pycache__' in d:
                shutil.rmtree(d, ignore_errors=True)
    env = dict(os.environ, STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')
    out = subprocess.run([sys.executable, '-c', BOOT % {'root': ROOT}], capture_output=True, text=True, env=env, timeout=300, cwd=ROOT)
    last = (out.stdout.strip().splitlines() or [''])[-1].split()
    if len(last) != 2:
        raise SystemExit('Démarrage impossible : ' + out.stderr[-400:])
    return float(last[0]), int(last[1])


def js_compile(path):
    node = shutil.which('node')
    if not node:
        return None
    code = "const fs=require('fs'),vm=require('vm');const s=fs.readFileSync(process.argv[1],'utf8');const t=process.hrtime.bigint();new vm.Script(s);console.log(Number(process.hrtime.bigint()-t)/1e6)"
    r = subprocess.run([node, '-e', code, path], capture_output=True, text=True, timeout=60)
    try:
        return round(float(r.stdout.strip()), 1)
    except ValueError:
        return None


def sizes():
    out = {}
    for name in ('script.js', 'suite.js', 'v113.js', 'management.js', 'style.css', 'index.html'):
        p = os.path.join(UI, name)
        if os.path.exists(p):
            raw = open(p, 'rb').read()
            out[name] = {'raw_kb': round(len(raw) / 1024), 'gzip_kb': round(len(gzip.compress(raw, 6)) / 1024), 'js_compile_ms': js_compile(p) if name.endswith('.js') else None}
    return out


def main():
    cold = boot(True)
    warm = boot(False)
    res = {'boot_cold_s': cold[0], 'boot_warm_s': warm[0], 'rss_mb': warm[1], 'interface': sizes()}
    if '--json' in sys.argv:
        print(json.dumps(res, indent=2))
        return
    print('Démarrage à froid : %.1f s | à chaud : %.1f s | mémoire : %d Mo' % (cold[0], warm[0], warm[1]))
    for k, v in res['interface'].items():
        print('  %-14s %6d Ko  (gzip %5d Ko)%s' % (k, v['raw_kb'], v['gzip_kb'], '' if v['js_compile_ms'] is None else '  compilation JS %.0f ms' % v['js_compile_ms']))


if __name__ == '__main__':
    main()
