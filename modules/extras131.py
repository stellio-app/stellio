"""Stellio 1.3.1 — étiquettes QR (bobines, bacs de pièces), commandes en ligne (WooCommerce / Shopify → projets), slicer sans interface.

Module séparé de main.py : main.py appelle `extras131.init(globals())` après les autres modules. Les routes exigent une session
(login_required) ; les tests importent ce module avec de faux services. Rien n'est envoyé ailleurs que vers l'adresse de boutique
ou le programme de tranchage que l'utilisateur configure lui-même.
"""
import base64
import html as _html
import io
import json
import os
import re
import shutil
import subprocess
import threading
import time
import uuid

from flask import Response, jsonify, request, send_file, session

_REQUIRED = ('app', 'get_db', 'login_required', '_is_path_within_sources', 'DATA_DIR')
_OPTIONAL = ('app_logger', 'BASE_DIR')
BASE_DIR = None
app = get_db = login_required = _is_path_within_sources = DATA_DIR = app_logger = None


def _ensure_tables(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS integration_settings (user_id INTEGER NOT NULL, key TEXT NOT NULL, value TEXT DEFAULT '',
        PRIMARY KEY (user_id, key))""")
    conn.execute("""CREATE TABLE IF NOT EXISTS order_imports (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, source TEXT NOT NULL,
        ext_id TEXT NOT NULL, project_id INTEGER, imported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, UNIQUE (user_id, source, ext_id))""")
    conn.commit()


def _get(conn, uid, key, default=''):
    r = conn.execute("SELECT value FROM integration_settings WHERE user_id = ? AND key = ?", (uid, key)).fetchone()
    return r['value'] if r else default


def _put(conn, uid, key, value):
    conn.execute("INSERT INTO integration_settings (user_id, key, value) VALUES (?,?,?) ON CONFLICT(user_id, key) DO UPDATE SET value = excluded.value",
                 (uid, key, str(value)))


LABEL_SIZES = {'50x30': (50, 30), '40x30': (40, 30), '62x29': (62, 29), '70x40': (70, 40), '100x50': (100, 50)}


def _qr_data_uri(text):
    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=6, border=1)
    qr.add_data(text)
    qr.make(fit=True)
    buf = io.BytesIO()
    qr.make_image(fill_color='black', back_color='white').save(buf, format='PNG')
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def _label_page(title, items, size):
    """items : [{'qr': url, 'lines': [str…], 'color': '#rrggbb' | None}] → page HTML imprimable (Ctrl+P → PDF)."""
    w, h = LABEL_SIZES.get(size, LABEL_SIZES['50x30'])
    cells = []
    for it in items:
        sw = f'<i class="sw" style="background:{_html.escape(it["color"])}"></i>' if it.get('color') and re.match(r'^#[0-9a-fA-F]{3,8}$', it['color']) else ''
        lines = ''.join(f'<div class="l{n}">{sw if n == 0 else ""}{_html.escape(str(t))}</div>' for n, t in enumerate(it['lines']))
        cells.append(f'<div class="lab"><img src="{_qr_data_uri(it["qr"])}" alt="QR"><div class="txt">{lines}</div></div>')
    return ('<!doctype html><html><head><meta charset="utf-8"><title>' + _html.escape(title) + '</title><style>'
            f'@page{{margin:6mm}}body{{margin:0;font:12px system-ui,sans-serif}}.bar{{padding:8px;background:#eef}}'
            f'.sheet{{display:flex;flex-wrap:wrap;gap:2mm}}.lab{{box-sizing:border-box;width:{w}mm;height:{h}mm;border:.2mm dashed #999;display:flex;gap:2mm;padding:1.5mm;align-items:center;overflow:hidden;page-break-inside:avoid}}'
            f'.lab img{{height:{h - 4}mm;width:{h - 4}mm}}.txt{{min-width:0;font-size:{max(7, min(11, h // 3))}px;line-height:1.2}}.l0{{font-weight:700;word-break:break-word}}.sw{{display:inline-block;width:2.5mm;height:2.5mm;border-radius:50%;margin-right:1mm;border:.1mm solid #333}}'
            '@media print{.bar{display:none}.lab{border-color:#ccc}}</style></head><body><div class="bar">'
            f'<b>{_html.escape(title)}</b> — {len(items)} · Ctrl+P (PDF ou imprimante d\'étiquettes) · <button onclick="print()">Imprimer</button></div>'
            '<div class="sheet">' + ''.join(cells) + '</div></body></html>')


def _ids_arg():
    out = []
    for p in (request.args.get('ids') or '').split(','):
        if p.strip().isdigit():
            out.append(int(p))
    return out[:500]


def _base_url():
    return (request.args.get('base') or request.host_url).rstrip('/')


def _label_items(kind, ids, base):
    """Étiquettes (bobines ou pièces) : [{'id', 'qr', 'color', 'lines'}], partagé par la page imprimable et la fenêtre d'édition."""
    conn = get_db()
    try:
        uid = session['user_id']
        if kind == 'parts':
            try:
                q = "SELECT id, name, sku, material, qty FROM parts_stock WHERE user_id = ?"
                args = [uid]
                if ids:
                    q += " AND id IN (%s)" % ','.join('?' * len(ids))
                    args += ids
                rows = conn.execute(q + " ORDER BY id LIMIT 500", args).fetchall()
            except Exception:
                rows = []
            return [{'id': r['id'], 'qr': f"{base}/#part-{r['id']}", 'color': None,
                     'lines': [r['name'], ' '.join(x for x in (r['sku'] or '', r['material'] or '') if x) or f"#{r['id']}"]} for r in rows]
        q = "SELECT id, name, material, color_hex, remaining_g, capacity_g FROM manual_filament_spools WHERE user_id = ?"
        args = [uid]
        if ids:
            q += " AND id IN (%s)" % ','.join('?' * len(ids))
            args += ids
        rows = conn.execute(q + " ORDER BY id LIMIT 500", args).fetchall()
        return [{'id': r['id'], 'qr': f"{base}/#spool-{r['id']}", 'color': r['color_hex'],
                 'lines': [r['name'] or f"#{r['id']}", ' '.join(x for x in (r['material'] or '', f"{int(r['remaining_g'] or 0)}/{int(r['capacity_g'] or 0)} g" if r['capacity_g'] else '') if x)]} for r in rows]
    finally:
        conn.close()


def api_labels_data():
    """Données de la fenêtre « Étiquettes QR » (modifiable et imprimable depuis l'application, sans ouvrir de page dans le navigateur)."""
    kind = 'parts' if request.args.get('kind') == 'parts' else 'spools'
    base = _base_url()
    if not re.match(r'^https?://[^\s]+$', base):
        return jsonify({'error': 'Adresse invalide'}), 400
    items = _label_items(kind, _ids_arg(), base)
    for it in items:
        it['qr_img'] = _qr_data_uri(it['qr'])
    return jsonify({'kind': kind, 'base': base, 'sizes': {k: list(v) for k, v in LABEL_SIZES.items()}, 'items': items})


def api_labels_spools():
    conn = get_db()
    try:
        uid = session['user_id']
        ids = _ids_arg()
        q = "SELECT id, name, material, color_hex, remaining_g, capacity_g FROM manual_filament_spools WHERE user_id = ?"
        args = [uid]
        if ids:
            q += " AND id IN (%s)" % ','.join('?' * len(ids))
            args += ids
        rows = conn.execute(q + " ORDER BY id LIMIT 500", args).fetchall()
    finally:
        conn.close()
    base = _base_url()
    items = [{'qr': f"{base}/#spool-{r['id']}", 'color': r['color_hex'],
              'lines': [r['name'] or f"#{r['id']}", ' '.join(x for x in (r['material'] or '', f"{int(r['remaining_g'] or 0)}/{int(r['capacity_g'] or 0)} g" if r['capacity_g'] else '') if x)]}
             for r in rows]
    return Response(_label_page('Étiquettes bobines', items, request.args.get('size', '50x30')), mimetype='text/html')


def api_labels_parts():
    conn = get_db()
    try:
        uid = session['user_id']
        ids = _ids_arg()
        try:
            q = "SELECT id, name, sku, material, qty FROM parts_stock WHERE user_id = ?"
            args = [uid]
            if ids:
                q += " AND id IN (%s)" % ','.join('?' * len(ids))
                args += ids
            rows = conn.execute(q + " ORDER BY id LIMIT 500", args).fetchall()
        except Exception:
            rows = []
    finally:
        conn.close()
    base = _base_url()
    items = [{'qr': f"{base}/#part-{r['id']}", 'color': None,
              'lines': [r['name'], ' '.join(x for x in (r['sku'] or '', r['material'] or '') if x) or f"#{r['id']}"]} for r in rows]
    return Response(_label_page('Étiquettes pièces', items, request.args.get('size', '50x30')), mimetype='text/html')


def _http_get(url, **kw):
    import requests
    return requests.get(url, timeout=20, **kw)


def _fetch_woocommerce(cfg):
    base = cfg['url'].rstrip('/')
    params = {'per_page': 50, 'status': 'processing,on-hold'}
    kw = {'params': params}
    if base.startswith('https://'):
        kw['auth'] = (cfg['key'], cfg['secret'])
    else:
        params.update(consumer_key=cfg['key'], consumer_secret=cfg['secret'])
    r = _http_get(base + '/wp-json/wc/v3/orders', **kw)
    r.raise_for_status()
    out = []
    for o in r.json():
        b = o.get('billing') or {}
        out.append({'id': str(o.get('id')), 'number': str(o.get('number') or o.get('id')),
                    'customer': (' '.join(x for x in (b.get('first_name'), b.get('last_name')) if x) or b.get('email') or '').strip(),
                    'total': f"{o.get('total', '')} {o.get('currency', '')}".strip(),
                    'items': [{'name': i.get('name') or '', 'qty': int(i.get('quantity') or 1), 'sku': i.get('sku') or ''} for i in (o.get('line_items') or [])]})
    return out


def _fetch_shopify(cfg):
    shop = cfg['url'].strip().replace('https://', '').replace('http://', '').rstrip('/')
    if '.' not in shop:
        shop += '.myshopify.com'
    r = _http_get(f'https://{shop}/admin/api/2024-10/orders.json', params={'status': 'open', 'limit': 50}, headers={'X-Shopify-Access-Token': cfg['secret']})
    r.raise_for_status()
    out = []
    for o in r.json().get('orders', []):
        c = o.get('customer') or {}
        out.append({'id': str(o.get('id')), 'number': str(o.get('name') or o.get('order_number') or o.get('id')),
                    'customer': (' '.join(x for x in (c.get('first_name'), c.get('last_name')) if x) or o.get('email') or '').strip(),
                    'total': f"{o.get('total_price', '')} {o.get('currency', '')}".strip(),
                    'items': [{'name': i.get('name') or i.get('title') or '', 'qty': int(i.get('quantity') or 1), 'sku': i.get('sku') or ''} for i in (o.get('line_items') or [])]})
    return out


SHOPS = {'woocommerce': _fetch_woocommerce, 'shopify': _fetch_shopify}


def _shop_cfg(conn, uid):
    return {'kind': _get(conn, uid, 'shop.kind'), 'url': _get(conn, uid, 'shop.url'), 'key': _get(conn, uid, 'shop.key'), 'secret': _get(conn, uid, 'shop.secret')}


def api_shop_config_get():
    conn = get_db()
    try:
        _ensure_tables(conn)
        c = _shop_cfg(conn, session['user_id'])
        last = _get(conn, session['user_id'], 'shop.last_sync')
        return jsonify({'kind': c['kind'], 'url': c['url'], 'key': c['key'], 'has_secret': bool(c['secret']), 'last_sync': last, 'kinds': list(SHOPS)})
    finally:
        conn.close()


def api_shop_config_set():
    d = request.get_json(silent=True) or {}
    kind = str(d.get('kind') or '')
    url = str(d.get('url') or '').strip()
    if kind not in SHOPS or not re.match(r'^(https?://)?[\w.\-]+(:\d+)?(/[\w.\-/]*)?$', url):
        return jsonify({'error': 'Boutique ou adresse invalide.'}), 400
    if kind == 'woocommerce' and not url.startswith(('http://', 'https://')):
        return jsonify({'error': "L'adresse WooCommerce doit commencer par http:// ou https://"}), 400
    conn = get_db()
    try:
        _ensure_tables(conn)
        uid = session['user_id']
        _put(conn, uid, 'shop.kind', kind)
        _put(conn, uid, 'shop.url', url)
        _put(conn, uid, 'shop.key', str(d.get('key') or '').strip()[:200])
        if d.get('secret'):
            _put(conn, uid, 'shop.secret', str(d['secret']).strip()[:300])
        conn.commit()
        return jsonify({'success': True})
    finally:
        conn.close()


def import_orders(conn, uid, orders, source):
    """Crée un projet par commande jamais importée. Renvoie (nouveaux, déjà vus)."""
    new = seen = 0
    for o in orders:
        if conn.execute("SELECT 1 FROM order_imports WHERE user_id = ? AND source = ? AND ext_id = ?", (uid, source, o['id'])).fetchone():
            seen += 1
            continue
        lines = [f"- {i['qty']} × {i['name']}" + (f" ({i['sku']})" if i['sku'] else '') for i in o['items']]
        desc = f"Commande {source} {o['number']}" + (f" — {o['customer']}" if o['customer'] else '') + (f" — total {o['total']}" if o['total'] else '') + '\n' + '\n'.join(lines)
        name = f"Commande {o['number']}" + (f" — {o['customer']}" if o['customer'] else '')
        cur = conn.execute("INSERT INTO projects (user_id, name, description, status) VALUES (?,?,?,'in_progress')", (uid, name[:120], desc[:2000]))
        conn.execute("INSERT INTO order_imports (user_id, source, ext_id, project_id) VALUES (?,?,?,?)", (uid, source, o['id'], cur.lastrowid))
        new += 1
    conn.commit()
    return new, seen


def api_shop_sync():
    conn = get_db()
    try:
        _ensure_tables(conn)
        uid = session['user_id']
        cfg = _shop_cfg(conn, uid)
        if cfg['kind'] not in SHOPS or not cfg['url'] or not cfg['secret'] and cfg['kind'] == 'shopify' or (cfg['kind'] == 'woocommerce' and not (cfg['key'] and cfg['secret'])):
            return jsonify({'error': 'Boutique non configurée.'}), 400
        try:
            orders = SHOPS[cfg['kind']](cfg)
        except Exception as e:
            return jsonify({'error': f'La boutique a refusé ou ne répond pas : {type(e).__name__}'}), 502
        new, seen = import_orders(conn, uid, orders, cfg['kind'])
        _put(conn, uid, 'shop.last_sync', time.strftime('%Y-%m-%d %H:%M'))
        conn.commit()
        return jsonify({'success': True, 'fetched': len(orders), 'imported': new, 'already': seen})
    finally:
        conn.close()


_CANDIDATES = ('orca-slicer', 'OrcaSlicer', 'prusa-slicer', 'prusa-slicer-console', 'superslicer')
_jobs = {}
_jobs_lock = threading.Lock()


def _svc(method, url, **kw):
    import requests
    return requests.request(method, url, timeout=kw.pop('timeout', 60), **kw)


def service_url(conn=None, uid=None):
    """Service « orcaslicer-headless » (projet tiers, API REST ; conteneur séparé) : STELLIO_SLICER_URL ou réglage."""
    u = os.environ.get('STELLIO_SLICER_URL', '').strip() or (_get(conn, uid, 'slicer.url') if conn is not None else '')
    return u.rstrip('/') if re.match(r'^https?://[\w.\-]+(:\d+)?(/[\w.\-/]*)?$', u or '') else ''


def _run_service_job(job_id, base, model, outdir, machine, process, filaments, timeout):
    """3MF : POST /3mf ; STL : /stl/import puis /stl/{brouillon}/3mf ; puis /slice/v2 et téléchargement de GET /3mf/{jeton de sortie}."""
    j = _jobs[job_id]
    try:
        name = os.path.basename(model)
        with open(model, 'rb') as f:
            if name.lower().endswith('.3mf'):
                r = _svc('POST', base + '/3mf', files={'file': (name, f)})
                r.raise_for_status()
                token = r.json()['token']
            else:
                r = _svc('POST', base + '/stl/import', data={'machine_id': machine, 'process_id': process, 'center': 'true', 'arrange': 'true', 'auto_orient': 'false'},
                         files={'file': (name, f, 'model/stl')})
                r.raise_for_status()
                r2 = _svc('POST', f"{base}/stl/{r.json()['draft_token']}/3mf")
                r2.raise_for_status()
                token = r2.json()['input_token']
        r = _svc('POST', base + '/slice/v2', json={'input_token': token, 'machine_id': machine, 'process_id': process, 'filament_settings_ids': filaments, 'auto_center': True}, timeout=timeout)
        r.raise_for_status()
        body = r.json()
        g = _svc('GET', f"{base}/3mf/{body['output_token']}", timeout=300)
        g.raise_for_status()
        out = os.path.splitext(name)[0] + '.gcode.3mf'
        with open(os.path.join(outdir, out), 'wb') as fo:
            fo.write(g.content)
        j.update(status='done', outputs=[out], estimate=body.get('estimate'), log='')
    except Exception as e:
        j.update(status='failed', log=f'Service de tranchage : {type(e).__name__} {str(getattr(getattr(e, "response", None), "status_code", "") or "")}'.strip())
    j['finished'] = time.time()


def api_slicer_profiles(kind):
    if kind not in ('machines', 'processes', 'filaments'):
        return jsonify({'error': 'Type inconnu.'}), 404
    conn = get_db()
    try:
        _ensure_tables(conn)
        base = service_url(conn, session['user_id'])
    finally:
        conn.close()
    if not base:
        return jsonify({'error': 'Aucun service de tranchage configuré.', 'code': 'no_service'}), 409
    try:
        r = _svc('GET', f'{base}/profiles/{kind}', params={k: v for k, v in request.args.items() if k in ('machine', 'ams_assignable')}, timeout=15)
        r.raise_for_status()
        return jsonify({'profiles': r.json()})
    except Exception as e:
        return jsonify({'error': f'Le service ne répond pas : {type(e).__name__}'}), 502


def find_slicer(conn=None, uid=None):
    path = os.environ.get('STELLIO_SLICER_BIN', '').strip()
    if not path and conn is not None:
        path = _get(conn, uid, 'slicer.bin')
    if path:
        return path if os.path.isfile(path) and os.access(path, os.X_OK) else None
    for n in _CANDIDATES:
        p = shutil.which(n)
        if p:
            return p
    return None


def build_command(binary, model, outdir, settings, filaments):
    """Ligne de commande selon la famille du slicer (OrcaSlicer / Bambu Studio : --slice ; PrusaSlicer / SuperSlicer : --export-gcode)."""
    name = os.path.basename(binary).lower()
    cmd = [binary]
    if 'prusa' in name or 'super' in name:
        for s in settings + filaments:
            cmd += ['--load', s]
        cmd += ['--export-gcode', '--output', os.path.join(outdir, os.path.splitext(os.path.basename(model))[0] + '.gcode'), model]
    else:
        if settings:
            cmd += ['--load-settings', ';'.join(settings)]
        if filaments:
            cmd += ['--load-filaments', ';'.join(filaments)]
        cmd += ['--slice', '0', '--outputdir', outdir, model]
    if not os.environ.get('DISPLAY') and shutil.which('xvfb-run'):
        cmd = ['xvfb-run', '-a'] + cmd
    return cmd


def _run_job(job_id, cmd, outdir, timeout):
    j = _jobs[job_id]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = sorted(f for f in os.listdir(outdir) if f.lower().endswith(('.gcode', '.gcode.3mf', '.bgcode')))
        j.update(status='done' if p.returncode == 0 and out else 'failed', code=p.returncode, outputs=out, log=((p.stdout or '') + (p.stderr or ''))[-3000:])
    except subprocess.TimeoutExpired:
        j.update(status='failed', log='Délai dépassé.')
    except Exception as e:
        j.update(status='failed', log=f'{type(e).__name__}: {e}')
    j['finished'] = time.time()


def api_slicer_status():
    conn = get_db()
    try:
        _ensure_tables(conn)
        b = find_slicer(conn, session['user_id'])
        svc = service_url(conn, session['user_id'])
    finally:
        conn.close()
    ok = None
    if svc:
        try:
            ok = _svc('GET', svc + '/health', timeout=3).status_code == 200
        except Exception:
            ok = False
    return jsonify({'available': bool(b) or ok is True, 'binary': os.path.basename(b) if b else None, 'candidates': list(_CANDIDATES), 'service': svc or None, 'service_ok': ok,
                    'hint': None if (b or ok) else "Installez OrcaSlicer ou PrusaSlicer sur le serveur (STELLIO_SLICER_BIN) ou lancez le service orcaslicer-headless (STELLIO_SLICER_URL)."})


def api_slicer_config_set():
    d = request.get_json(silent=True) or {}
    p = str(d.get('binary') or '').strip()
    if 'binary' in d and p and not (os.path.isfile(p) and os.access(p, os.X_OK)):
        return jsonify({'error': 'Programme introuvable ou non exécutable.'}), 400
    u = str(d.get('url') or '').strip().rstrip('/')
    if u and not re.match(r'^https?://[\w.\-]+(:\d+)?(/[\w.\-/]*)?$', u):
        return jsonify({'error': 'Adresse du service invalide.'}), 400
    conn = get_db()
    try:
        _ensure_tables(conn)
        if 'binary' in d:
            _put(conn, session['user_id'], 'slicer.bin', p)
        if 'url' in d:
            _put(conn, session['user_id'], 'slicer.url', u)
        conn.commit()
    finally:
        conn.close()
    return jsonify({'success': True})


def _profile_paths(vals, uid):
    out = []
    for v in (vals or [])[:6]:
        v = str(v)
        if not v.lower().endswith(('.json', '.ini')) or not os.path.isfile(v):
            raise ValueError(f'Profil introuvable : {os.path.basename(v)}')
        out.append(v)
    return out


def api_slicer_slice():
    d = request.get_json(silent=True) or {}
    uid = session['user_id']
    model = str(d.get('path') or '')
    if not model.lower().endswith(('.stl', '.3mf', '.obj', '.step', '.stp')) or not os.path.isfile(model) or not _is_path_within_sources(model, uid):
        return jsonify({'error': 'Modèle introuvable dans vos sources.'}), 400
    conn = get_db()
    try:
        _ensure_tables(conn)
        b = find_slicer(conn, uid)
        svc = service_url(conn, uid)
    finally:
        conn.close()
    use_service = bool(svc) and (bool(d.get('machine_id')) or not b)
    if use_service:
        machine, process = str(d.get('machine_id') or ''), str(d.get('process_id') or '')
        fils = [str(x) for x in (d.get('filament_ids') or [])][:16]
        if not model.lower().endswith(('.stl', '.3mf')) or not (machine and process and fils):
            return jsonify({'error': 'Service de tranchage : fichier .stl ou .3mf, et machine_id, process_id, filament_ids obligatoires.'}), 400
        settings = filaments = []
    else:
        try:
            settings, filaments = _profile_paths(d.get('settings'), uid), _profile_paths(d.get('filaments'), uid)
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        if not b:
            return jsonify({'error': 'Aucun slicer installé sur ce serveur.', 'code': 'no_slicer'}), 409
    with _jobs_lock:
        if sum(1 for j in _jobs.values() if j['status'] == 'running') >= 2:
            return jsonify({'error': 'Deux tranchages sont déjà en cours.'}), 429
        jid = uuid.uuid4().hex[:12]
        outdir = os.path.join(DATA_DIR, 'slices', jid)
        os.makedirs(outdir, exist_ok=True)
        _jobs[jid] = {'id': jid, 'user_id': uid, 'model': os.path.basename(model), 'status': 'running', 'started': time.time(), 'outputs': [], 'log': '', 'dir': outdir}
        for old in sorted(_jobs, key=lambda k: _jobs[k]['started'])[:-40]:
            _jobs.pop(old, None)
    if use_service:
        threading.Thread(target=_run_service_job, args=(jid, svc, model, outdir, machine, process, fils, int(d.get('timeout') or 1800)), daemon=True).start()
    else:
        threading.Thread(target=_run_job, args=(jid, build_command(b, model, outdir, settings, filaments), outdir, int(d.get('timeout') or 1800)), daemon=True).start()
    return jsonify({'success': True, 'job': jid, 'mode': 'service' if use_service else 'cli'}), 202


def _pub(j):
    return {k: j.get(k) for k in ('id', 'model', 'status', 'outputs', 'log', 'started', 'finished', 'estimate')}


def api_slicer_jobs():
    uid = session['user_id']
    return jsonify({'jobs': [_pub(j) for j in sorted(_jobs.values(), key=lambda x: -x['started']) if j['user_id'] == uid]})


def api_slicer_job(jid):
    j = _jobs.get(jid)
    if not j or j['user_id'] != session['user_id']:
        return jsonify({'error': 'Introuvable.'}), 404
    return jsonify(_pub(j))


def api_slicer_job_gcode(jid):
    j = _jobs.get(jid)
    if not j or j['user_id'] != session['user_id'] or not j['outputs']:
        return jsonify({'error': 'Introuvable.'}), 404
    return send_file(os.path.join(j['dir'], j['outputs'][0]), as_attachment=True, download_name=j['outputs'][0])


def api_imports_list():
    conn = get_db()
    try:
        rows = conn.execute("SELECT id, url, title, source, created_at FROM import_inbox WHERE user_id = ? AND status = 'pending' ORDER BY id DESC LIMIT 100",
                            (session['user_id'],)).fetchall()
        return jsonify({'imports': [dict(r) for r in rows]})
    except Exception:
        return jsonify({'imports': []})
    finally:
        conn.close()


def api_imports_count():
    """Nombre de liens reçus de l'extension en attente (badge du bouton « Télécharger »)."""
    conn = get_db()
    try:
        n = conn.execute("SELECT COUNT(*) FROM import_inbox WHERE user_id = ? AND status = 'pending'", (session['user_id'],)).fetchone()[0]
        return jsonify({'count': n})
    except Exception:
        return jsonify({'count': 0})
    finally:
        conn.close()


def api_imports_dismiss(iid):
    conn = get_db()
    try:
        conn.execute("UPDATE import_inbox SET status = 'done' WHERE id = ? AND user_id = ?", (iid, session['user_id']))
        conn.commit()
        return jsonify({'success': True})
    finally:
        conn.close()


EXT_TOKEN_NAME = 'Extension navigateur (auto)'
_EXT_URLS = {'chrome': 'chrome://extensions', 'edge': 'edge://extensions', 'firefox': 'about:debugging#/runtime/this-firefox'}


def _ext_source_dir():
    base = globals().get('BASE_DIR') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, 'browser-extension')


def _ext_target_dir():
    return os.path.join(DATA_DIR, 'browser-extension')


def _ext_clean_url(raw):
    raw = str(raw or '').strip().rstrip('/')
    return raw if re.match(r'^https?://[^\s/]+$', raw) else ''


_EXT_STORE_HOSTS = {'chrome': ('chromewebstore.google.com', 'chrome.google.com'), 'edge': ('microsoftedge.microsoft.com',), 'firefox': ('addons.mozilla.org',)}


_EXT_DEFAULT_STORE_LINKS = {
    'chrome': 'https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl',
    'edge': 'https://microsoftedge.microsoft.com/addons/detail/envoyer-vers-stellio/cngnabepmcgamldiccmakoflidiigncm',
    'firefox': 'https://addons.mozilla.org/fr/firefox/addon/stellio-app/',
}


def _ext_store_links():
    """Adresses des fiches de l'extension sur les boutiques (browser-extension/store-links.json), à renseigner une fois l'extension acceptée.
    Seules les adresses https:// de la boutique officielle du navigateur sont retenues."""
    try:
        raw = json.load(open(os.path.join(_ext_source_dir(), 'store-links.json'), encoding='utf-8'))
    except (FileNotFoundError, NotADirectoryError):
        raw = _EXT_DEFAULT_STORE_LINKS
    except Exception:
        return {}
    out = {}
    for b, hosts in _EXT_STORE_HOSTS.items():
        u = str(raw.get(b) or '').strip() if isinstance(raw, dict) else ''
        m = re.match(r'^https://([^/\s]+)/\S*$', u)
        if m and m.group(1).lower() in hosts:
            out[b] = u
    return out


def _ext_find_exe_windows(browser):
    """Chemin de l'exécutable du navigateur sous Windows : base de registre (App Paths), puis dossiers usuels."""
    name = {'chrome': 'chrome.exe', 'edge': 'msedge.exe', 'firefox': 'firefox.exe'}[browser]
    try:
        import winreg
        for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            for view in (0, getattr(winreg, 'KEY_WOW64_64KEY', 0), getattr(winreg, 'KEY_WOW64_32KEY', 0)):
                try:
                    with winreg.OpenKey(hive, r'SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\\' + name, 0, winreg.KEY_READ | view) as k:
                        p = os.path.expandvars(str(winreg.QueryValue(k, None) or '').strip().strip('"'))
                        if p and os.path.isfile(p):
                            return p
                except OSError:
                    continue
    except Exception:
        pass
    rel = {'chrome': r'Google\Chrome\Application\chrome.exe', 'edge': r'Microsoft\Edge\Application\msedge.exe', 'firefox': r'Mozilla Firefox\firefox.exe'}[browser]
    for var in ('ProgramFiles', 'ProgramFiles(x86)', 'LocalAppData'):
        base = os.environ.get(var)
        if base and os.path.isfile(os.path.join(base, rel)):
            return os.path.join(base, rel)
    return shutil.which(name) or ''


def _ext_open_browser(browser, url):
    """Ouvre la page des extensions du navigateur choisi (au mieux : renvoie False si impossible)."""
    try:
        if os.name == 'nt':
            exe = _ext_find_exe_windows(browser)
            if not exe:
                return False
            subprocess.Popen([exe, url], creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        elif os.uname().sysname == 'Darwin':
            app_name = {'chrome': 'Google Chrome', 'edge': 'Microsoft Edge', 'firefox': 'Firefox'}[browser]
            subprocess.Popen(['open', '-a', app_name, url])
        else:
            exe = next((e for e in {'chrome': ('google-chrome', 'google-chrome-stable', 'chromium'), 'edge': ('microsoft-edge', 'microsoft-edge-stable'), 'firefox': ('firefox', 'firefox-esr')}[browser] if shutil.which(e)), '')
            if not exe:
                return False
            subprocess.Popen([exe, url])
        return True
    except Exception:
        return False


def _ext_open_folder(path):
    try:
        if os.name == 'nt':
            os.startfile(path)
        elif os.uname().sysname == 'Darwin':
            subprocess.Popen(['open', path])
        else:
            if not shutil.which('xdg-open'):
                return False
            subprocess.Popen(['xdg-open', path])
        return True
    except Exception:
        return False


def _ext_creds_path():
    return os.path.join(DATA_DIR, 'browser_extension_credentials.json')


def _ext_creds_load():
    try:
        d = json.load(open(_ext_creds_path(), encoding='utf-8'))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _ext_creds_save(uid, tok, base_url, browser):
    """Garde l'adresse et le jeton de l'extension pour pouvoir les réafficher dans les Réglages (le jeton n'est sinon stocké que sous forme d'empreinte)."""
    d = _ext_creds_load()
    d[str(uid)] = {'token': tok['token'], 'prefix': tok['prefix'], 'base_url': base_url, 'browser': browser, 'created_at': time.time()}
    path = _ext_creds_path()
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(d, f)
    try:
        os.chmod(tmp, 0o600)
    except OSError:
        pass
    os.replace(tmp, path)


def _ext_owner_only():
    return session.get('role') == 'viewer'


def api_extension_status():
    """État de l'extension pour l'utilisateur : jamais le jeton lui-même."""
    if _ext_owner_only():
        return jsonify({'error': 'Réservé au compte propriétaire.'}), 403
    uid = session['user_id']
    c = _ext_creds_load().get(str(uid))
    if not c:
        return jsonify({'configured': False, 'connected': False})
    conn = get_db()
    try:
        row = conn.execute("SELECT last_used_at, revoked_at FROM api_tokens WHERE user_id = ? AND prefix = ? ORDER BY id DESC LIMIT 1", (uid, c['prefix'])).fetchone()
    finally:
        conn.close()
    if not row or row['revoked_at']:
        return jsonify({'configured': False, 'connected': False})
    return jsonify({'configured': True, 'connected': bool(row['last_used_at']), 'last_used_at': row['last_used_at'], 'prefix': c['prefix'],
                    'base_url': c['base_url'], 'browser': c.get('browser', ''), 'created_at': c.get('created_at')})


def api_extension_reveal():
    """Adresse et jeton à copier dans l'extension (POST : jamais dans un lien ni dans le cache du navigateur)."""
    if _ext_owner_only():
        return jsonify({'error': 'Réservé au compte propriétaire.'}), 403
    c = _ext_creds_load().get(str(session['user_id']))
    if not c:
        return jsonify({'error': "Aucun jeton d'extension : utilisez « Installer l'extension navigateur »."}), 404
    resp = jsonify({'base_url': c['base_url'], 'token': c['token']})
    resp.headers['Cache-Control'] = 'no-store'
    return resp


def api_extension_revoke():
    if _ext_owner_only():
        return jsonify({'error': 'Réservé au compte propriétaire.'}), 403
    uid = session['user_id']
    conn = get_db()
    try:
        conn.execute("UPDATE api_tokens SET revoked_at = ? WHERE user_id = ? AND name = ? AND revoked_at IS NULL", (time.time(), uid, EXT_TOKEN_NAME))
        conn.commit()
    finally:
        conn.close()
    d = _ext_creds_load()
    if d.pop(str(uid), None) is not None:
        with open(_ext_creds_path(), 'w', encoding='utf-8') as f:
            json.dump(d, f)
    return jsonify({'success': True})


def api_extension_setup():
    """Crée un jeton « écriture » réservé à l'extension, prépare un dossier d'extension déjà réglé (adresse + jeton)
    et, depuis le PC qui fait tourner Stellio, ouvre ce dossier et la page des extensions du navigateur.
    Le navigateur impose encore un geste (« Charger l'extension non empaquetée ») : aucune installation silencieuse n'est possible."""
    from modules import public_api
    if session.get('role') == 'viewer':
        return jsonify({'error': 'Réservé au compte propriétaire.'}), 403
    data = request.get_json(silent=True) or {}
    browser = str(data.get('browser') or 'chrome').lower()
    if browser not in _EXT_URLS:
        browser = 'chrome'
    base_url = _ext_clean_url(data.get('base_url')) or request.host_url.rstrip('/')
    src = _ext_source_dir()
    has_source = os.path.isfile(os.path.join(src, 'manifest.json'))
    store_url = _ext_store_links().get(browser)
    if not has_source and not (store_url and not data.get('manual')):
        return jsonify({'error': "Le dossier de l'extension est introuvable dans cette installation."}), 404
    conn = get_db()
    try:
        tok = public_api.create_extension_token(conn, session['user_id'], EXT_TOKEN_NAME)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    finally:
        conn.close()
    try:
        _ext_creds_save(session['user_id'], tok, base_url, browser)
    except OSError:
        pass
    local = (request.remote_addr or '') in ('127.0.0.1', '::1')
    if store_url and not data.get('manual'):
        opened = bool(local and data.get('open', True) and _ext_open_browser(browser, store_url))
        return jsonify({'success': True, 'store': True, 'store_url': store_url, 'browser': browser, 'local': local, 'opened_browser': opened,
                        'base_url': base_url, 'token': tok['token'], 'token_prefix': tok['prefix']})
    dst = _ext_target_dir()
    try:
        shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns('preset.json', 'store-links.json', '__pycache__', '*.pyc'))
        if browser == 'firefox':
            mp = os.path.join(dst, 'manifest.json')
            mf = json.load(open(mp, encoding='utf-8'))
            mf.setdefault('action', {})['default_area'] = 'navbar'
            with open(mp, 'w', encoding='utf-8') as f:
                json.dump(mf, f, ensure_ascii=False, indent=2)
        with open(os.path.join(dst, 'preset.json'), 'w', encoding='utf-8') as f:
            json.dump({'url': base_url, 'token': tok['token']}, f)
        try:
            os.chmod(os.path.join(dst, 'preset.json'), 0o600)
        except OSError:
            pass
    except OSError as e:
        return jsonify({'error': f"Préparation du dossier impossible : {e}"}), 500
    opened_folder = opened_browser = False
    if local and data.get('open', True):
        opened_folder = _ext_open_folder(dst)
        opened_browser = _ext_open_browser(browser, _EXT_URLS[browser])
    return jsonify({'success': True, 'folder': dst if local else '', 'local': local, 'browser': browser, 'extensions_url': _EXT_URLS[browser],
                    'opened_folder': opened_folder, 'opened_browser': opened_browser, 'zip_url': '/api/browser-extension/zip',
                    'token_prefix': tok['prefix'], 'base_url': base_url, 'token': tok['token']})


def api_extension_zip():
    dst = _ext_target_dir()
    if not os.path.isfile(os.path.join(dst, 'preset.json')):
        return jsonify({'error': "Préparez d'abord l'extension (bouton « Installer l'extension »)."}), 404
    import zipfile
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _dirs, files in os.walk(dst):
            for fn in files:
                full = os.path.join(root, fn)
                z.write(full, os.path.join('stellio-extension', os.path.relpath(full, dst)))
    buf.seek(0)
    return send_file(buf, mimetype='application/zip', as_attachment=True, download_name='stellio-extension.zip')


_FS_MODEL_EXT = ('.stl', '.3mf', '.obj', '.step', '.stp', '.ply', '.amf', '.gcode', '.bgcode')


def api_fs_browse():
    """Explorateur de dossiers côté serveur : sert de sélecteur quand la fenêtre native n'existe pas (Linux sans bureau intégré, navigateur,
    conteneur). Liste les sous-dossiers (et, avec files=1, les fichiers de modèles 3D) d'un dossier de la machine qui fait tourner Stellio.
    Réservé aux comptes non invités ; ne lit que les noms, jamais le contenu des fichiers."""
    if session.get('role') == 'viewer':
        return jsonify({'error': 'Réservé au compte propriétaire.'}), 403
    want_files = request.args.get('files') in ('1', 'true')
    hidden = request.args.get('hidden') in ('1', 'true')
    raw = (request.args.get('path') or '').strip()
    home = os.path.expanduser('~')
    shortcuts = [{'name': os.path.basename(home.rstrip('/\\')) or home, 'path': home, 'kind': 'home'}]
    if os.name == 'nt':
        roots = [f'{c}:\\' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if os.path.exists(f'{c}:\\')]
        shortcuts += [{'name': r, 'path': r, 'kind': 'drive'} for r in roots]
    else:
        shortcuts += [{'name': p, 'path': p, 'kind': 'root'} for p in ('/', '/mnt', '/media', '/srv', '/opt') if os.path.isdir(p)]
    if not raw:
        raw = home
    path = os.path.abspath(os.path.expanduser(raw))
    if not os.path.isdir(path):
        return jsonify({'error': 'Dossier introuvable.', 'path': path, 'shortcuts': shortcuts}), 404
    parent = os.path.dirname(path)
    if parent == path:
        parent = ''
    dirs, files, truncated = [], [], False
    try:
        with os.scandir(path) as it:
            for n, e in enumerate(it):
                if n >= 5000:
                    truncated = True
                    break
                name = e.name
                if not hidden and name.startswith('.'):
                    continue
                try:
                    if e.is_dir():
                        dirs.append({'name': name, 'path': os.path.join(path, name)})
                    elif want_files and e.is_file() and name.lower().endswith(_FS_MODEL_EXT):
                        files.append({'name': name, 'path': os.path.join(path, name)})
                except OSError:
                    continue
    except PermissionError:
        return jsonify({'error': "Accès refusé à ce dossier (droits du compte qui lance Stellio).", 'path': path, 'parent': parent, 'shortcuts': shortcuts}), 403
    except OSError as e:
        return jsonify({'error': f'Dossier illisible : {e.strerror or e}', 'path': path, 'parent': parent, 'shortcuts': shortcuts}), 400
    dirs.sort(key=lambda d: d['name'].lower())
    files.sort(key=lambda d: d['name'].lower())
    return jsonify({'path': path, 'parent': parent, 'dirs': dirs, 'files': files, 'truncated': truncated, 'shortcuts': shortcuts, 'sep': os.sep})


_ROUTES = (
    ('/api/fs/browse', ['GET'], 'api_fs_browse', ('login_required', )),
    ('/api/labels/spools', ['GET'], 'api_labels_spools', ('login_required', )),
    ('/api/labels/parts', ['GET'], 'api_labels_parts', ('login_required', )),
    ('/api/labels/data', ['GET'], 'api_labels_data', ('login_required', )),
    ('/api/shop/config', ['GET'], 'api_shop_config_get', ('login_required', )),
    ('/api/shop/config', ['POST'], 'api_shop_config_set', ('login_required', )),
    ('/api/shop/sync', ['POST'], 'api_shop_sync', ('login_required', )),
    ('/api/slicer/status', ['GET'], 'api_slicer_status', ('login_required', )),
    ('/api/slicer/config', ['POST'], 'api_slicer_config_set', ('login_required', )),
    ('/api/slicer/slice', ['POST'], 'api_slicer_slice', ('login_required', )),
    ('/api/slicer/profiles/<kind>', ['GET'], 'api_slicer_profiles', ('login_required', )),
    ('/api/slicer/jobs', ['GET'], 'api_slicer_jobs', ('login_required', )),
    ('/api/slicer/jobs/<jid>', ['GET'], 'api_slicer_job', ('login_required', )),
    ('/api/slicer/jobs/<jid>/gcode', ['GET'], 'api_slicer_job_gcode', ('login_required', )),
    ('/api/imports', ['GET'], 'api_imports_list', ('login_required', )),
    ('/api/imports/count', ['GET'], 'api_imports_count', ('login_required', )),
    ('/api/imports/<int:iid>/dismiss', ['POST'], 'api_imports_dismiss', ('login_required', )),
    ('/api/browser-extension/setup', ['POST'], 'api_extension_setup', ('login_required', )),
    ('/api/browser-extension/zip', ['GET'], 'api_extension_zip', ('login_required', )),
    ('/api/browser-extension/status', ['GET'], 'api_extension_status', ('login_required', )),
    ('/api/browser-extension/reveal', ['POST'], 'api_extension_reveal', ('login_required', )),
    ('/api/browser-extension/revoke', ['POST'], 'api_extension_revoke', ('login_required', )),
)


def init(ns, routes=True):
    g = globals()
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"extras131.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = eval(d, g)(view)
            g['app'].add_url_rule(rule, endpoint=fname, view_func=view, methods=methods)
    return {}
