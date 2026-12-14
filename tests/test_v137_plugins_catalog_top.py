import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SETUP = """() => {
  const sb = document.querySelector('.sidebar');
  sb.dataset.cat = 'plugins';
  const box = document.getElementById('reorderable-nav-items');
  const list = document.getElementById('plugin-nav-list');
  list.innerHTML = '<div class="plugin-nav-sub" data-cat="plugins">Installés</div>' + [1,2,3,4,5,6].map(i => '<button type="button" class="nav-btn" data-cat="plugins" data-plugin-ui="p' + i + '"><span>P' + i + '</span></button>').join('');
  box.appendChild(document.getElementById('plugins-btn'));
  const btn = document.getElementById('plugins-btn');
  const first = list.querySelector('[data-plugin-ui]');
  const cs = getComputedStyle(btn);
  return {btnTop: btn.getBoundingClientRect().top, firstTop: first.getBoundingClientRect().top, order: cs.order, position: cs.position};
}"""


def test_catalog_button_is_first_and_sticky_in_plugins_panel():
    import _ui_env
    env = _ui_env.start(38)
    try:
        pg = env.page
        pg.goto(f'http://127.0.0.1:{env.port}/')
        time.sleep(4)
        r = pg.evaluate(SETUP)
        assert r['order'] == '-1'
        assert r['position'] == 'sticky'
        assert not [l for l in env.logs if l.startswith('PAGEERROR')]
    finally:
        env.close()
