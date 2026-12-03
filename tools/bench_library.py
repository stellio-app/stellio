#!/usr/bin/env python3
"""Banc d'essai d'une grosse bibliothèque (1.2.9) : écrit un cache synthétique de N fichiers puis mesure les routes de liste.

Usage : python tools/bench_library.py [N ...]      (défaut : 20000 100000)   |   --json pour une sortie lisible par un script
Aucun vrai fichier n'est créé : seul un cache d'index synthétique est écrit dans un dossier de données temporaire.
Mesure, pour chaque taille : taille du cache sur disque, GET /api/files (complet, 1re page, page profonde, recherche), GET
/api/files/changes et la mémoire résidente maximale du processus."""
import json
import os
import resource
import statistics
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'tests'), ROOT]


def timed(fn, n=5):
    xs = []
    for _ in range(n):
        t = time.perf_counter()
        r = fn()
        xs.append((time.perf_counter() - t) * 1000)
    return round(statistics.median(xs), 1), r


def run(n):
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1', STELLIO_PLUGIN_NO_BUILTIN_KEY='1')
    from conftest import boot_main
    data = tempfile.mkdtemp()
    ns = boot_main(data_dir=data, skip_on_error=False)
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    try:
        conn.execute("INSERT OR IGNORE INTO users (id, username, password_hash, role) VALUES (1, 'bench', 'x', 'admin')") if False else None
        uid = conn.execute("SELECT id FROM users ORDER BY id LIMIT 1").fetchone()
        uid = uid['id'] if uid else 1
        base = '/bench/library'
        conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'bench', 'folder', ?)", (uid, base))
        conn.commit()
    finally:
        conn.close()
    exts = ['.stl', '.3mf', '.obj', '.gcode']
    files = []
    for i in range(n):
        d = 'Collection %03d/Sous-dossier %02d' % (i % 500, i % 37)
        files.append({'name': 'Modèle %06d.%s' % (i, exts[i % 4][1:]), 'path': '%s/%s/Modèle %06d%s' % (base, d, i, exts[i % 4]),
                      'extension': exts[i % 4], 'size': 1000000 + i * 37, 'source': 'library', 'subdir': d,
                      'date_added': '2026-01-%02d 10:00:00' % (1 + i % 28), 'mtime': 1767000000 + i, 'has_thumb': False,
                      'has_metadata': False, 'multi_plate': False, 'plate_count': 1})
    with open(ns['CACHE_FILE'], 'w', encoding='utf-8') as f:
        json.dump({'timestamp': time.time(), 'files': files}, f, ensure_ascii=False)
    cache_mb = round(os.path.getsize(ns['CACHE_FILE']) / 1048576, 1)
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = uid
        s['role'] = 'admin'
    res = {'files': n, 'cache_mb': cache_mb}
    ms, r = timed(lambda: c.get('/api/files'))
    assert r.status_code == 200, r.status_code
    res['full_ms'], res['full_kb'] = ms, round(len(r.data) / 1024)
    ms, r = timed(lambda: c.get('/api/files?limit=300&offset=0'))
    res['page1_ms'], res['page1_kb'] = ms, round(len(r.data) / 1024)
    res['page_deep_ms'], _ = timed(lambda: c.get('/api/files?limit=300&offset=%d' % max(0, n - 300)))
    res['search_ms'], _ = timed(lambda: c.get('/api/files?limit=50&q=modele+00012'))
    res['changes_ms'], _ = timed(lambda: c.get('/api/files/changes'))
    res['rss_mb'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    return res


def main():
    sizes = [int(x) for x in sys.argv[1:] if x.isdigit()] or [20000, 100000]
    out = []
    for n in sizes:
        out.append(run(n))
    if '--json' in sys.argv:
        print(json.dumps(out, indent=2))
        return
    for r in out:
        print('%7d fichiers | cache %6.1f Mo | liste complète %7.1f ms (%d Ko) | page 1 %6.1f ms (%d Ko) | page profonde %6.1f ms | recherche %6.1f ms | changes %5.1f ms | mémoire max %d Mo'
              % (r['files'], r['cache_mb'], r['full_ms'], r['full_kb'], r['page1_ms'], r['page1_kb'], r['page_deep_ms'], r['search_ms'], r['changes_ms'], r['rss_mb']))


if __name__ == '__main__':
    main()
