import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_sections_start_collapsed_and_collapse_again_when_leaving_page():
    import _ui_env
    env = _ui_env.start(23)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(3)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); localStorage.setItem('stellio_inv_collapsed', '{}'); }")
        pg.reload()
        time.sleep(3)
        pg.evaluate("() => { const m = document.getElementById('modal-whats-new'); if (m) m.remove(); document.querySelector('.nav-btn[data-page=\"spoolman\"]').click(); }")
        time.sleep(1.5)
        state = "() => [...document.querySelectorAll('.inv-section')].map(s => s.classList.contains('inv-collapsed'))"
        first = pg.evaluate(state)
        assert first and all(first)
        pg.evaluate("() => document.querySelectorAll('.inv-section').forEach(s => s.classList.remove('inv-collapsed'))")
        pg.evaluate("() => { localStorage.setItem('stellio-library-folders-open', '{\"a\":true}'); localStorage.setItem('stellio_acct_open', '{\"likes:x\":true}'); }")
        pg.evaluate("() => document.querySelector('.nav-btn[data-page=\"library\"]').click()")
        time.sleep(0.5)
        assert all(pg.evaluate(state))
        assert pg.evaluate("() => [localStorage.getItem('stellio-library-folders-open'), localStorage.getItem('stellio_acct_open')]") == [None, None]
        pg.evaluate("() => document.querySelector('.nav-btn[data-page=\"spoolman\"]').click()")
        time.sleep(0.5)
        assert all(pg.evaluate(state))
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
