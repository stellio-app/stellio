"""1.5.2 — garde de sortie des plugins dans un vrai Chromium (si disponible) : pas de fenêtre sans modification, fenêtre Oui / Non / Rester avec modifications,
enregistrement par l'hôte puis réouverture depuis le panneau du plugin. Les appels réseau sont simulés dans la page."""
import json, os
import pytest
sync_api = pytest.importorskip('playwright.sync_api')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = open(os.path.join(ROOT, 'interface', 'suite.js'), encoding='utf-8').read()
PLUGIN = """<div class="card" id="pj_card" style="display:none"></div><input id="wall" value="2"><script>
window.stellio.projects.mount({has:()=>true,summary:()=>'essai'});
</script>"""
STUB = """
window.API=''; window.IS_VIEWER=false; window.__saves=[]; window.__store=[];
const PHTML=%s;
window.fetch=async(url,opt)=>{
  const body=opt&&opt.body?JSON.parse(opt.body):null, u=url.split('?')[0]; let res={};
  if(u==='/api/plugins') res={plugins:[{id:'demo',name:'Démo',enabled:true,version:'1',ui:{icon:'fa-key',title:'Démo'},permissions:['ui','api:read','api:write']}]};
  else if(u==='/api/plugins/demo/ui') return {ok:true,status:200,text:async()=>PHTML,json:async()=>({})};
  else if(u==='/api/plugin-projects/demo') res={saved:window.__store.map(x=>x.meta),history:[]};
  else if(u==='/api/plugin-projects/demo/save'){const id=body.id||'a1b2c3d4e5f6';const meta={id,kind:body.kind,name:body.name,summary:body.summary,saved_at:1};window.__saves.push(body);window.__store=[{meta,state:body.state}];res={ok:true,id,meta}}
  else if(u==='/api/plugin-projects/demo/load') res={ok:true,meta:window.__store[0].meta,state:window.__store[0].state};
  return {ok:true,status:200,json:async()=>res,text:async()=>JSON.stringify(res)};
};
""" % json.dumps(PLUGIN)


@pytest.fixture(scope='module')
def page():
    try:
        pw = sync_api.sync_playwright().start()
        br = pw.chromium.launch(args=['--no-sandbox'])
    except Exception as e:
        pytest.skip(f'Chromium indisponible : {e}')
    pg = br.new_page()
    pg.set_content('<html><body><div id="plugin-nav-list"></div><button class="nav-btn active" id="other">Autre</button><div id="page-plugin-view" class="page"><div id="pv-msg" hidden></div><iframe id="pv-frame" sandbox="allow-scripts"></iframe></div></body></html>')
    pg.add_script_tag(content=STUB)
    pg.add_script_tag(content=JS)
    yield pg
    br.close(); pw.stop()


def _open(pg):
    pg.evaluate('StellioSuite._refreshPluginNav()')
    pg.wait_for_selector('[data-plugin-ui]')
    pg.click('[data-plugin-ui]')
    pg.wait_for_timeout(1500)
    pg.wait_for_timeout(2500)


def _change(pg, v):
    pg.frames[-1].evaluate("v=>{const e=document.getElementById('wall');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}", v)


def test_sans_modification_pas_de_fenetre(page):
    _open(page)
    page.click('#other')
    page.wait_for_timeout(600)
    assert page.locator('button:has-text("Oui")').count() == 0


def test_rester_non_puis_oui_et_reouverture(page):
    _open(page)
    _change(page, '9')
    page.click('#other'); page.wait_for_timeout(700)
    assert page.locator('text=Enregistrer votre travail').count() == 1
    page.click('button:has-text("Rester")'); page.wait_for_timeout(200)
    assert page.evaluate('window.__saves.length') == 0
    page.click('#other'); page.wait_for_timeout(700)
    page.click('button:has-text("Non")'); page.wait_for_timeout(300)
    assert page.evaluate('window.__saves.length') == 0 and page.locator('text=Enregistrer votre travail').count() == 0
    _open(page)
    _change(page, '7')
    page.click('#other'); page.wait_for_timeout(700)
    page.fill('input[maxlength="80"]', 'Mon essai')
    page.click('button:has-text("Oui")'); page.wait_for_timeout(600)
    saves = page.evaluate('window.__saves')
    assert len(saves) == 1 and saves[0]['kind'] == 'saved' and saves[0]['name'] == 'Mon essai' and saves[0]['state']['dom']['wall'] == '7'
    _open(page)
    fr = page.frames[-1]
    assert 'Mon essai' in fr.evaluate("document.getElementById('pj_card').innerText")
    fr.evaluate("document.querySelector('#pj_card .pj_r button[data-a=open]').click()")
    page.wait_for_timeout(800)
    assert fr.evaluate("document.getElementById('wall').value") == '7'
