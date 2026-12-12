import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _spool(i, material):
    return {'source_type': 'tigertag', 'source_id': f'U{i}', 'name': f'Couleur {i}', 'vendor': 'eSun', 'material': material,
            'color_hex': '#%02x%02x%02x' % (i * 9 % 256, i * 17 % 256, i * 5 % 256), 'color_name': f'Couleur {i}',
            'remaining_g': 100 + i, 'capacity_g': 1000, 'source_label': 'TigerTag'}


def test_material_sections_limit_three_rows_scroll_and_collapse():
    import _ui_env
    env = _ui_env.start(21)
    try:
        pg = env.page
        data = [_spool(i, 'PLA') for i in range(40)] + [_spool(100 + i, 'ABS') for i in range(2)]
        pg.route('**/api/filament/tigertag', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps(data)))
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); document.querySelector('.nav-btn[data-page=\"spoolman\"]').click(); }")
        time.sleep(2.5)
        pg.evaluate('() => loadTigerTagSpools()')
        time.sleep(1.5)
        pg.evaluate("() => { for (let e = document.getElementById('tigertag-grid'); e && e !== document.body; e = e.parentElement) { e.classList.remove('hidden'); e.classList.remove('inv-collapsed'); if (getComputedStyle(e).display === 'none') e.style.display = 'block'; } }")
        time.sleep(0.8)
        all_collapsed = "() => [...document.querySelectorAll('#tigertag-grid .spool-material-section')].every(s => s.classList.contains('collapsed'))"
        assert pg.evaluate(all_collapsed)
        pg.evaluate("() => document.querySelectorAll('#tigertag-grid .spool-material-sep').forEach(b => b.click())")
        time.sleep(0.4)
        info = pg.evaluate("""() => [...document.querySelectorAll('#tigertag-grid .spool-material-section')].map(s => {
            const b = s.querySelector('.spool-material-body');
            return [s.querySelector('.spool-material-sep-name').textContent, b.classList.contains('limited'), b.scrollHeight > b.clientHeight, b.children.length, getComputedStyle(b).display];
        })""")
        assert [i[0] for i in info] == ['PLA', 'ABS']
        assert info[0][1] and info[0][2] and info[0][3] == 40 and info[0][4] == 'grid', info
        assert not info[1][1]
        pg.evaluate("() => document.querySelector('#tigertag-grid .spool-material-sep').click()")
        assert pg.evaluate("() => getComputedStyle(document.querySelector('#tigertag-grid .spool-material-body')).display") == 'none'
        pg.evaluate("() => document.querySelector('#tigertag-grid .spool-material-sep').click()")
        pg.evaluate("() => document.querySelector('.nav-btn[data-page=\"library\"]').click()")
        pg.evaluate('() => loadTigerTagSpools()')
        time.sleep(1.2)
        assert pg.evaluate(all_collapsed)
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
