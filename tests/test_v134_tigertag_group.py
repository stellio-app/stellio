import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _spool(name, material, color, remaining, uid):
    return {'source_type': 'tigertag', 'source_id': uid, 'name': name, 'vendor': 'eSun', 'material': material, 'color_hex': color,
            'color_name': name, 'remaining_g': remaining, 'capacity_g': 1000, 'source_label': 'TigerTag'}


def test_identical_tigertag_spools_are_grouped_with_plus_badge():
    import _ui_env
    env = _ui_env.start(20)
    try:
        pg = env.page
        data = [_spool('Noir', 'PLA', '#111111', 980, 'A1'), _spool('Rouge', 'PETG', '#cc0000', 500, 'B1'),
                _spool('Noir', 'PLA', '#111111', 420, 'A2'), _spool('Noir', 'PLA', '#111111', 1000, 'A3'),
                _spool('Blanc', 'PLA', '#ffffff', 300, 'C1'), _spool('Blanc', 'PLA', '#ffffff', 900, 'C2')]
        pg.route('**/api/filament/tigertag', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps(data)))
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        try:
            pg.get_by_role('button', name='Yes').click(timeout=3000)
        except Exception:
            pass
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); document.querySelector('.nav-btn[data-page=\"spoolman\"]').click(); }")
        time.sleep(2.5)
        pg.evaluate('() => loadTigerTagSpools()')
        time.sleep(1.5)
        rows = pg.evaluate("() => [...document.querySelectorAll('#tigertag-grid .spool-card')].map(c => [c.querySelector('.spool-name').textContent, (c.querySelector('.spool-dup-badge')||{}).textContent || '', (c.querySelector('.spool-dup-badge')||{}).title || '', c.querySelector('.spool-weight-row span').textContent])")
        assert [r[3].split(' ')[0] for r in rows] == ['420', '300', '500']
        assert [r[:2] for r in rows] == [['Noir', '+2'], ['Blanc', '+1'], ['Rouge', '']]
        assert '3' in rows[0][2] and ' g,' not in rows[0][2]
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()


def test_tigertag_group_keys_in_all_languages():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for lang in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        d = json.load(open(os.path.join(root, 'languages', lang + '.json'), encoding='utf-8'))
        assert '{{count}}' in d['spoolman.identical_spools']
    assert '.spool-dup-badge' in open(os.path.join(root, 'interface', 'style.css'), encoding='utf-8').read()
