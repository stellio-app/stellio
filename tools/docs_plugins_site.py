import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import docs_plugins_content as C  # noqa: E402
import docs_plugins_tr  # noqa: E402
from docs_plugins_extra import EXTRA  # noqa: E402

SHOTS = os.environ.get('STELLIO_DOC_SHOTS', os.path.join(HERE, 'docs_plugins_shots'))
META = json.load(open(os.path.join(HERE, 'docs_plugins_meta.json'), encoding='utf-8'))
INDEX = 'Plugin-Index'
PART = {
    'fr': ('Application', 'Plugins'), 'en': ('Application', 'Plugins'), 'de': ('Anwendung', 'Plugins'),
    'es': ('Aplicación', 'Plugins'), 'pt': ('Aplicação', 'Plugins'), 'it': ('Applicazione', 'Plugin'),
    'zh': ('应用', '插件'), 'ja': ('アプリ', 'プラグイン'),
}
OVERVIEW = {'fr': 'Vue d\'ensemble', 'en': 'Overview', 'de': 'Übersicht', 'es': 'Resumen', 'pt': 'Visão geral',
            'it': 'Panoramica', 'zh': '概览', 'ja': '概要'}


def e(s):
    return html.escape(s, quote=False)


def para(s):
    return s if '<code>' in s else e(s)


def slug(pid):
    return 'Plugin-' + pid


def group_keys():
    return ['pl_' + cid for cid, _t, _d in C.CATEGORIES]


def group_slugs():
    out = [('pl_over', [INDEX])]
    for cid, _t, _d in C.CATEGORIES:
        out.append(('pl_' + cid, [slug(k) for k, v in C.PLUGINS.items() if v['cat'] == cid]))
    return out


def all_slugs():
    return [s for _k, g in group_slugs() for s in g]


def group_title(L, key):
    if key == 'pl_over':
        return OVERVIEW[L]
    return docs_plugins_tr.CATS[L][key[3:]][0]


def merged(pid, L):
    p = dict(C.PLUGINS[pid])
    if L != 'fr':
        p.update(docs_plugins_tr.TR[L].get(pid, {}))
    add = EXTRA.get(pid, {}).get(L)
    if add and p.get('sections'):
        t, items = p['sections'][0]
        p['sections'] = [(t, list(items) + list(add))] + list(p['sections'][1:])
    return p


def pname(pid, L):
    p = C.PLUGINS[pid]
    if p.get('name_override'):
        return p['name_override']
    n = META.get(pid, {}).get('names', {})
    return n.get(L) or n.get('en') or n.get('fr') or pid


def icon(p):
    return f'<i class="fa-solid {p["icon"]}"></i>'


def title_of(sl, L):
    if sl == INDEX:
        return docs_plugins_tr.UI[L]['idx_h1']
    return pname(sl[len('Plugin-'):], L)


def _shots(pid, L):
    d = os.path.join(SHOTS, L, pid)
    return sorted(f for f in os.listdir(d) if f.startswith('shot') and f.endswith('.png')) if os.path.isdir(d) else []


def logo_path(pid):
    p = os.path.join(SHOTS, 'logos', pid + '.png')
    return p if os.path.isfile(p) else None


def index_body(L, base):
    U = docs_plugins_tr.UI[L]
    h = [f'<p class="pl-lead">{e(U["idx_lead"])}</p>']
    toc = []
    for n, (cid, _t, _d) in enumerate(C.CATEGORIES):
        ctitle, cdesc = docs_plugins_tr.CATS[L][cid]
        ident = f'c{n}'
        toc.append((2, ident, ctitle))
        h.append(f'<h2 id="{ident}">{e(ctitle)}</h2><p>{e(cdesc)}</p><div class="pl-grid">')
        for k, v in C.PLUGINS.items():
            if v['cat'] != cid:
                continue
            m = merged(k, L)
            h.append(f'<a class="pl-card" href="{base}{L}/{slug(k)}/"><strong>{icon(v)} {e(pname(k, L))}</strong><span>{e(m["summary"])}</span></a>')
        h.append('</div>')
    return ''.join(h), toc


def plugin_body(pid, L, base, used):
    p = merged(pid, L)
    U = docs_plugins_tr.UI[L]
    name = pname(pid, L)
    badges = [U['b_catalog'] if p['kind'] in ('catalogue', 'guide') else U['b_builtin']]
    if p.get('server'):
        badges.append(U['b_server'])
    if p.get('default_on'):
        badges.append(U['b_default'])
    v = META.get(pid, {}).get('version')
    if v:
        badges.append('v' + v)
    if logo_path(pid):
        used['logos'].add(pid)
        hero = f'<img src="{base}assets/img/plugins/{pid}.png" alt="">'
    else:
        hero = f'<div class="pl-ico">{icon(p)}</div>'
    h = [f'<div class="pl-hero">{hero}<div class="pl-badges">{"".join(f"<span>{e(b)}</span>" for b in badges)}</div></div>',
         f'<p class="pl-lead">{e(p["summary"])}</p>',
         f'<div class="pl-box"><b>{e(U["where"])}</b>{e(p["where"])}</div>']
    toc = []
    n = [0]

    def h2(text):
        n[0] += 1
        ident = f's{n[0]}'
        toc.append((2, ident, text))
        return f'<h2 id="{ident}">{e(text)}</h2>'
    if p.get('needs'):
        h.append(f'<div class="pl-box"><b>{e(U["needs"])}</b>{e(p["needs"])}</div>')
    for t in p.get('intro', []):
        h.append(f'<p>{para(t)}</p>')
    h.append(h2(U['steps']) + '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in p['steps']) + '</ol>')
    for title, items in p.get('sections', []):
        h.append(h2(title))
        h.append(f'<p>{para(items[0])}</p>' if len(items) == 1 else '<ul>' + ''.join(f'<li>{para(i)}</li>' for i in items) + '</ul>')
    if p.get('settings'):
        h.append(h2(U['settings']) + '<div class="tbl"><table>' + ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in p['settings']) + '</table></div>')
    shots = _shots(pid, L)
    if shots:
        h.append(h2(U['shots']) + '<div class="pl-shots">' + ''.join(
            f'<a href="{base}assets/img/{L}/plugins/{pid}/{x}" target="_blank" rel="noopener"><img src="{base}assets/img/{L}/plugins/{pid}/{x}" alt="{html.escape(name, quote=True)}" loading="lazy"></a>'
            for x in shots) + '</div>')
        used['shots'].update((L, pid, x) for x in shots)
    if p.get('notes'):
        h.append(h2(U['notes']) + '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in p['notes']) + '</ul>')
    rel = [r[len('catalogue-'):] if r.startswith('catalogue-') else r for r in p.get('related', [])]
    rel = [r for r in rel if r in C.PLUGINS]
    if rel:
        cards = ''.join(f'<a class="pl-card" href="{base}{L}/{slug(r)}/"><strong>{e(pname(r, L))}</strong><span>{e(merged(r, L)["summary"])}</span></a>' for r in rel)
        h.append(h2(U['see_also']) + f'<div class="pl-grid">{cards}</div>')
    return ''.join(h), toc


def body_for(sl, L, base, used):
    if sl == INDEX:
        return index_body(L, base)
    return plugin_body(sl[len('Plugin-'):], L, base, used)


def summary_for(sl, L):
    if sl == INDEX:
        return docs_plugins_tr.UI[L]['idx_lead']
    return merged(sl[len('Plugin-'):], L)['summary']


CSS = r"""
.pl-lead{font-size:1.1rem;color:var(--mut);margin:0 0 18px}
.pl-hero{display:flex;gap:16px;align-items:center;margin-bottom:12px}
.pl-hero img,.pl-ico{width:64px;height:64px;border-radius:14px;background:var(--code);object-fit:contain;flex:none}
.pl-ico{display:flex;align-items:center;justify-content:center;font-size:28px;color:var(--acc)}
.pl-badges{display:flex;gap:8px;flex-wrap:wrap}.pl-badges span{font-size:12.5px;padding:2px 10px;border-radius:99px;background:var(--accbg);color:var(--acc);font-weight:600}
.pl-box{background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:12px 0}
.pl-box b{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);margin-bottom:3px}
.pl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin:12px 0}
.pl-card{display:flex;flex-direction:column;gap:6px;border:1px solid var(--line);border-radius:12px;padding:13px 15px;color:var(--fg)}
.pl-card:hover{border-color:var(--acc);text-decoration:none}.pl-card span{color:var(--mut);font-size:14px}
.pl-shots{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.pl-shots img{width:100%;border:1px solid var(--line);border-radius:10px}
.part{margin:14px 10px 4px;font-size:11.5px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut);font-weight:800}
.part:first-child{margin-top:0}
"""
