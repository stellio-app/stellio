import os
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_duplicate_spool_creates_copies_in_browser():
    import _ui_env
    env = _ui_env.start(20)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        try:
            pg.get_by_role('button', name='Yes').click(timeout=3000)
        except Exception:
            pass
        created = pg.evaluate("""async () => (await fetch('/api/filament/manual', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':(document.cookie.match(/stellio_csrf=([^;]*)/)||[])[1]||''}, body: JSON.stringify({name:"PLA Noir", material:'PLA', color_hex:'#111111', remaining_g:420, capacity_g:1000, notes:"l'étagère A"})})).status""")
        assert created == 200
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); document.querySelector('.nav-btn[data-page=\"spoolman\"]').click(); }")
        time.sleep(2.5)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); }")
        pg.evaluate("() => document.getElementById('manual-section').classList.remove('inv-collapsed')")
        pg.evaluate("() => document.querySelectorAll('#manual-grid .spool-material-sep').forEach(b => b.click())")
        btn = pg.locator('button[onclick^="openSpoolInventoryModal(null,"]')
        assert btn.count() == 1
        assert pg.locator('#manual-grid .spool-card-actions .fa-tag').count() == pg.locator('#manual-grid .spool-card-actions').count()
        btn.first.click()
        time.sleep(1)
        fit = pg.evaluate("() => { const m = document.querySelector('#modal-spool-inventory .modal-content'); const b = document.querySelector('#modal-spool-inventory .modal-body'); return {noScroll: m.scrollHeight <= m.clientHeight + 1 && b.scrollHeight <= b.clientHeight + 1, inView: m.getBoundingClientRect().bottom <= window.innerHeight}; }")
        assert fit['noScroll'] and fit['inView'], fit
        assert pg.input_value('#spool-inv-name') == 'PLA Noir'
        assert pg.input_value('#spool-inv-remaining') == '1000'
        assert pg.input_value('#spool-inv-notes') == "l'étagère A"
        pg.fill('#spool-inv-copies', '3')
        pg.locator('#modal-spool-inventory .btn-primary').click()
        time.sleep(2)
        rows = pg.evaluate("async () => (await (await fetch('/api/filament/manual')).json()).map(s => [s.name, s.remaining_g])")
        assert sorted(rows, key=lambda r: r[1]) == [['PLA Noir', 420], ['PLA Noir', 1000], ['PLA Noir', 1000], ['PLA Noir', 1000]]
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
