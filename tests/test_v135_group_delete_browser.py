import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CREATE = """async () => { let ok = 0; for (let i = 0; i < 3; i++) { const r = await fetch('/api/filament/manual', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':(document.cookie.match(/stellio_csrf=([^;]*)/)||[])[1]||''}, body: JSON.stringify({name:'PLA Noir', material:'PLA', color_hex:'#111111', remaining_g:1000, capacity_g:1000})}); if (r.status === 200) ok++; } return ok; }"""


def test_group_popup_can_delete_spools():
    import _ui_env
    from modules import trash_core
    trash_core._trash_table_ready = False
    env = _ui_env.start(22)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        assert pg.evaluate(CREATE) == 3
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); document.querySelector('.nav-btn[data-page=\"spoolman\"]').click(); }")
        time.sleep(2.5)
        pg.evaluate("() => document.querySelectorAll('#manual-grid .spool-material-sep').forEach(b => b.click())")
        pg.evaluate("() => document.querySelector('#manual-grid [data-spool-group]').click()")
        time.sleep(0.5)
        assert pg.locator('#modal-spool-group .spool-group-row').count() == 3
        pg.locator('#modal-spool-group .spool-group-row .fa-trash').first.click()
        time.sleep(0.5)
        pg.locator('#confirm-dialog-ok').click()
        time.sleep(1.5)
        assert pg.locator('#modal-spool-group .spool-group-row').count() == 2
        pg.locator('#modal-spool-group .spool-group-row .fa-trash').first.click()
        time.sleep(0.5)
        pg.locator('#confirm-dialog-ok').click()
        time.sleep(1.5)
        assert pg.locator('#modal-spool-group').count() == 0
        assert pg.locator('#manual-grid .spool-card').count() == 1
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
