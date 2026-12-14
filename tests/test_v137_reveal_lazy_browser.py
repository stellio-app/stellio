import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SETUP = """() => {
  const files = [];
  for (let i = 0; i < 2500; i++) files.push({name: 'm' + i + '.stl', path: '/lib/dossier' + (i % 7) + '/m' + i + '.stl', ext: '.stl', size: 1000 + i, mtime: 1700000000 + i, tags: [], favorite: false, printed: false});
  allFiles = files;
  return files.length;
}"""

GOTO = """async (p) => { await window.goToFileInLibrary(p, p.split('/').pop(), {blink: true}); return true; }"""

CARD = """(p) => !!document.querySelector('.file-card[data-path="' + CSS.escape(p) + '"]')"""


def test_reveal_reaches_files_beyond_the_lazy_render_window():
    import _ui_env
    env = _ui_env.start(37)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(4)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); }")
        assert pg.evaluate(SETUP) == 2500
        for p in ('/lib/dossier0/m0.stl', '/lib/dossier2/m1500.stl', '/lib/dossier0/m2499.stl'):
            pg.evaluate("async (p) => { (" + SETUP + ")(); await window.goToFileInLibrary(p, p.split('/').pop(), {blink: true}); }", p)
            time.sleep(0.6)
            assert pg.evaluate(CARD, p), p
            assert pg.evaluate("(p) => { const c = document.querySelector('.file-card[data-path=\"' + CSS.escape(p) + '\"]'); return !!c && c.classList.contains('file-card--blink'); }", p), p
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
