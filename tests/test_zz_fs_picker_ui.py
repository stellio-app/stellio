"""Explorateur de dossiers intégré, côté navigateur (fichier séparé et nommé pour passer en dernier : un navigateur de test change la base ouverte)."""
def test_native_picker_failure_opens_builtin_explorer_in_browser():
    """Le serveur répond 501 (pas de fenêtre native) : l'explorateur de Stellio s'ouvre, et la réponse réécrite alimente l'appel d'origine."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        pg.route('**/api/picker/folder', lambda r: r.fulfill(status=501, json={'error': "Le sélecteur n'est disponible que dans l'application de bureau"}))
        pg.route('**/api/picker/file', lambda r: r.fulfill(status=501, json={'error': 'x'}))

        def fake(route):
            from urllib.parse import urlparse, parse_qs
            q = parse_qs(urlparse(route.request.url).query)
            p = (q.get('path') or [''])[0]
            sc = [{'name': 'home', 'path': '/home/xavier', 'kind': 'home'}]
            if p in ('', '/home/xavier'):
                return route.fulfill(json={'path': '/home/xavier', 'parent': '/home', 'shortcuts': sc, 'files': [],
                                           'dirs': [{'name': 'Impression', 'path': '/home/xavier/Impression'}]})
            return route.fulfill(json={'path': '/home/xavier/Impression', 'parent': '/home/xavier', 'shortcuts': sc,
                                       'dirs': [], 'files': [{'name': 'a.stl', 'path': '/home/xavier/Impression/a.stl'}, {'name': 'b.3mf', 'path': '/home/xavier/Impression/b.3mf'}]})
        pg.route('**/api/fs/browse**', fake)
        pg.evaluate("() => { window.__r = null; fetch('/api/picker/folder', {method: 'POST'}).then(async r => { window.__r = {s: r.status, j: await r.json()}; }); }")
        pg.wait_for_selector('#stellio-fs-picker input[type=text]', timeout=8000)
        pg.wait_for_function("() => document.body.innerText.includes('Impression')", timeout=5000)
        pg.get_by_text('Impression', exact=True).click()
        pg.wait_for_function("() => document.querySelector('#stellio-fs-picker input[type=text]').value === '/home/xavier/Impression'", timeout=5000)
        pg.click('#stellio-fs-picker [data-fs=ok]')
        pg.wait_for_function("() => window.__r !== null", timeout=5000)
        assert pg.evaluate("() => window.__r") == {'s': 200, 'j': {'path': '/home/xavier/Impression'}}
        # fichiers : sélection multiple, chemins renvoyés tels que l'attend /api/picker/file
        pg.evaluate("() => { window.__f = null; fetch('/api/picker/file', {method: 'POST'}).then(async r => { window.__f = await r.json(); }); }")
        pg.wait_for_selector('#stellio-fs-picker', timeout=8000)
        pg.get_by_text('Impression', exact=True).click()
        pg.wait_for_function("() => document.querySelector('#stellio-fs-picker').innerText.includes('a.stl')", timeout=5000)
        pg.locator('#stellio-fs-picker input[type=checkbox]').nth(0).check()
        pg.locator('#stellio-fs-picker input[type=checkbox]').nth(1).check()
        pg.click('#stellio-fs-picker [data-fs=ok]')
        pg.wait_for_function("() => window.__f !== null", timeout=5000)
        assert pg.evaluate("() => window.__f") == {'paths': ['/home/xavier/Impression/a.stl', '/home/xavier/Impression/b.3mf']}
        # annulation : même réponse que la fenêtre native (400 « Annulé »)
        pg.evaluate("() => { window.__c = null; fetch('/api/picker/folder', {method: 'POST'}).then(async r => { window.__c = r.status; }); }")
        pg.wait_for_selector('#stellio-fs-picker', timeout=8000)
        pg.keyboard.press('Escape')
        pg.wait_for_function("() => window.__c !== null", timeout=5000)
        assert pg.evaluate("() => window.__c") == 400
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_feedback_form_attachments_in_browser():
    """Formulaire « Suggestions & signalements » : joindre captures et vidéos (choix, collage, retrait), dépôt puis envoi avec les identifiants."""
    import json as _json
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        uploads, submits = [], []
        pg.route('**/api/feedback/config**', lambda r: r.fulfill(json={'relay_configured': True, 'repo': 'o/r', 'version': '1', 'media_enabled': True,
                                                                      'media_limits': {'image': 8388608, 'video': 41943040, 'files': 5}}))

        def media(route):
            n = len(uploads) + 1
            uploads.append(route.request.headers.get('content-type', ''))
            route.fulfill(status=201, json={'id': f'{n:032x}', 'url': f'https://relay.test/m/{n:032x}', 'kind': 'image', 'name': 'x', 'size': 1})
        pg.route('**/api/feedback/media', media)

        def submit(route):
            submits.append(_json.loads(route.request.post_data))
            route.fulfill(status=201, json={'success': True, 'request': {'number': 41, 'title': 't', 'type': 'bug', 'status': 'sent', 'comments': 0, 'unread': False}})
        pg.route('**/api/feedback/submit', submit)
        pg.route('**/api/feedback/requests**', lambda r: r.fulfill(json={'requests': [], 'rate_limited': False}))
        pg.evaluate("() => { document.querySelectorAll('.modal').forEach(m => { if (m.id !== 'modal-feedback') m.classList.add('hidden'); }); openFeedbackModal('new'); }")
        pg.wait_for_function("() => !document.getElementById('feedback-media-field').classList.contains('hidden')", timeout=8000)
        png = b'\x89PNG\r\n\x1a\n' + b'\x00' * 32
        mp4 = b'\x00\x00\x00\x18ftypisom' + b'\x00' * 32
        pg.set_input_files('#feedback-media-input', [
            {'name': 'ecran.png', 'mimeType': 'image/png', 'buffer': png},
            {'name': 'clip.mp4', 'mimeType': 'video/mp4', 'buffer': mp4},
            {'name': 'notes.txt', 'mimeType': 'text/plain', 'buffer': b'x' * 20},
        ])
        pg.wait_for_function("() => document.querySelectorAll('#feedback-media-list .fb-media-item').length === 2", timeout=5000)
        assert pg.inner_text('#feedback-media-count') == '2/5' and pg.is_visible('#feedback-error')   # le .txt est refusé avec un message
        # collage (Ctrl+V d'une capture d'écran)
        pg.evaluate("""() => { const dt = new DataTransfer(); dt.items.add(new File([new Uint8Array([0x89,0x50,0x4e,0x47,0x0d,0x0a,0x1a,0x0a,0,0,0,0])], 'image.png', {type: 'image/png'}));
            document.getElementById('modal-feedback').dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""")
        pg.wait_for_function("() => document.querySelectorAll('#feedback-media-list .fb-media-item').length === 3", timeout=5000)
        pg.click('#feedback-media-list .fb-media-item:nth-child(2) .fb-media-remove')        # retire la vidéo
        pg.wait_for_function("() => document.querySelectorAll('#feedback-media-list .fb-media-item').length === 2", timeout=5000)
        pg.fill('#feedback-title', 'Un titre de test')
        pg.fill('#feedback-desc', 'Une description suffisamment longue')
        pg.check('#feedback-consent')
        pg.click('#feedback-submit-btn')
        pg.wait_for_function("() => document.querySelectorAll('#feedback-media-list .fb-media-item').length === 0", timeout=8000)
        assert len(uploads) == 2 and all('multipart/form-data' in u for u in uploads)
        assert submits and submits[0]['media'] == [{'id': f'{1:032x}'}, {'id': f'{2:032x}'}] and submits[0]['consent'] is True
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
        # relais sans pièces jointes : la zone reste cachée
        pg.unroute('**/api/feedback/config**')
        pg.route('**/api/feedback/config**', lambda r: r.fulfill(json={'relay_configured': True, 'repo': 'o/r', 'version': '1', 'media_enabled': False}))
        pg.evaluate("() => { closeModal('modal-feedback'); openFeedbackModal('new'); }")
        pg.wait_for_selector('#feedback-media-off:not(.hidden)', timeout=8000)
    finally:
        env.close()


def _open_feedback(pg):
    pg.route('**/api/feedback/config**', lambda r: r.fulfill(json={'relay_configured': True, 'repo': 'o/r', 'version': '1', 'media_enabled': True,
                                                                  'media_limits': {'image': 8388608, 'video': 41943040, 'files': 5}}))
    pg.evaluate("() => { document.querySelectorAll('.modal').forEach(m => { if (m.id !== 'modal-feedback') m.classList.add('hidden'); }); openFeedbackModal('new'); }")
    pg.wait_for_function("() => !document.getElementById('feedback-media-field').classList.contains('hidden')", timeout=8000)


_FAKE_DISPLAY = """() => {
    navigator.mediaDevices.getDisplayMedia = async () => {
        const c = document.createElement('canvas'); c.width = 320; c.height = 180; const x = c.getContext('2d');
        const paint = () => { x.fillStyle = '#' + Math.floor(Math.random() * 0xffffff).toString(16).padStart(6, '0'); x.fillRect(0, 0, 320, 180); };
        paint(); setInterval(paint, 60); return c.captureStream(15);
    };
}"""


def test_feedback_capture_window_annotate_and_attach_in_browser():
    """Capture de la fenêtre (html2canvas) → éditeur : flèche, flou, étape, annuler → l'image annotée est jointe en PNG."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        _open_feedback(pg)
        pg.click('#fb-cap-window')
        pg.wait_for_selector('#fb-capture-pill', timeout=5000)
        assert pg.evaluate("() => document.getElementById('modal-feedback').style.display") == 'none'          # le formulaire s'efface pour naviguer
        pg.click('#fb-capture-pill button >> nth=0')
        pg.wait_for_selector('#fb-annot-canvas', timeout=40000)
        info = pg.evaluate("() => { const c = document.getElementById('fb-annot-canvas'); const r = c.getBoundingClientRect(); return {w: c.width, h: c.height, x: r.left, y: r.top, rw: r.width, rh: r.height}; }")
        assert info['w'] > 300 and info['h'] > 200
        cx, cy = info['x'] + info['rw'] / 2, info['y'] + info['rh'] / 2
        pg.mouse.move(cx - 120, cy); pg.mouse.down(); pg.mouse.move(cx, cy, steps=4); pg.mouse.move(cx + 120, cy, steps=4); pg.mouse.up()     # flèche rouge
        assert pg.evaluate("() => document.getElementById('fb-annot-canvas').dataset.shapes") == '1'
        px = pg.evaluate("""([cx, cy]) => { const c = document.getElementById('fb-annot-canvas'), r = c.getBoundingClientRect(); const d = c.getContext('2d').getImageData(Math.round((cx - r.left) * c.width / r.width), Math.round((cy - r.top) * c.height / r.height), 1, 1).data; return [d[0], d[1], d[2]]; }""", [cx - 40, cy])
        assert px[0] > 200 and px[1] < 120 and px[2] < 120, px                                                   # le trait est bien rouge (#ef4444)
        pg.click('#fb-annot [data-tool=blur]')
        pg.mouse.move(cx - 80, cy - 90); pg.mouse.down(); pg.mouse.move(cx + 40, cy - 40, steps=4); pg.mouse.up()
        pg.click('#fb-annot [data-tool=step]'); pg.mouse.click(cx + 150, cy + 60)
        assert pg.evaluate("() => document.getElementById('fb-annot-canvas').dataset.shapes") == '3'
        pg.keyboard.press('Control+z')
        assert pg.evaluate("() => document.getElementById('fb-annot-canvas').dataset.shapes") == '2'
        pg.click('#fb-annot [data-fs=annot-ok]')
        pg.wait_for_function("() => document.querySelectorAll('#feedback-media-list .fb-media-item').length === 1", timeout=8000)
        assert pg.evaluate("() => document.getElementById('modal-feedback').style.display") == ''             # le formulaire est revenu
        head = pg.evaluate("async () => { const f = _fbMedia.files[0].file; return {n: f.name, t: f.type, s: f.size, b: Array.from(new Uint8Array(await f.slice(0, 8).arrayBuffer()))}; }")
        assert head['n'].startswith('capture-') and head['t'] == 'image/png' and head['b'] == [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a] and head['s'] > 1000
        assert pg.is_visible('#feedback-media-list .fb-media-edit')                                           # on peut ré-annoter une image jointe
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_feedback_video_recording_only_stellio_window_in_browser():
    """Enregistrement vidéo (faux flux d'écran) : pas de bouton « Capturer l'écran » ; une fenêtre est acceptée, un écran entier est refusé."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        pg.evaluate(_FAKE_DISPLAY)
        _open_feedback(pg)
        assert not pg.query_selector('#fb-cap-screen')
        # écran entier : refusé, rien n'est enregistré
        pg.evaluate("""() => { const real = navigator.mediaDevices.getDisplayMedia; window.__opts = null;
            navigator.mediaDevices.getDisplayMedia = async (o) => { window.__opts = o; const s = await real(o); const t = s.getVideoTracks()[0]; const gs = t.getSettings.bind(t); t.getSettings = () => ({...gs(), displaySurface: 'monitor'}); return s; }; }""")
        pg.click('#fb-cap-record')
        pg.wait_for_function("() => window.__opts !== null", timeout=5000)
        opts = pg.evaluate("() => window.__opts")
        assert opts['video']['displaySurface'] == 'window' and opts['monitorTypeSurfaces'] == 'exclude'
        pg.wait_for_timeout(500)
        assert not pg.query_selector('#fb-capture-pill') and pg.evaluate("() => _fbMedia.files.length") == 0
        # fenêtre : acceptée
        pg.evaluate("""() => { const real = navigator.mediaDevices.getDisplayMedia; navigator.mediaDevices.getDisplayMedia = async (o) => { const s = await real(o); const t = s.getVideoTracks()[0]; const gs = t.getSettings.bind(t); t.getSettings = () => ({...gs(), displaySurface: 'window'}); return s; }; }""")
        pg.click('#fb-cap-record')
        pg.wait_for_selector('#fb-capture-pill', timeout=5000)
        pg.wait_for_timeout(2500)
        pg.click('#fb-capture-pill button')
        pg.wait_for_function("() => _fbMedia.files.length === 1", timeout=10000)
        v = pg.evaluate("async () => { const f = _fbMedia.files[0].file; return {k: _fbMedia.files[0].kind, n: f.name, t: f.type, s: f.size, b: Array.from(new Uint8Array(await f.slice(0, 4).arrayBuffer()))}; }")
        assert v['k'] == 'video' and v['t'] == 'video/webm' and v['n'].startswith('enregistrement-') and v['s'] > 500 and v['b'] == [0x1a, 0x45, 0xdf, 0xa3], v
        assert pg.evaluate("() => document.getElementById('modal-feedback').style.display") == '' and not pg.query_selector('#fb-capture-pill')
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_feedback_media_zone_visible_but_disabled_when_relay_lacks_media():
    """Relais sans stockage média : la zone reste visible, grisée, avec l'explication (au lieu de disparaître sans rien dire)."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        pg.route('**/api/feedback/config**', lambda r: r.fulfill(json={'relay_configured': True, 'repo': 'o/r', 'version': '1', 'media_enabled': False}))
        pg.evaluate("() => { document.querySelectorAll('.modal').forEach(m => { if (m.id !== 'modal-feedback') m.classList.add('hidden'); }); openFeedbackModal('new'); }")
        pg.wait_for_selector('#feedback-media-off:not(.hidden)', timeout=8000)
        assert pg.is_visible('#fb-cap-window') and pg.is_disabled('#fb-cap-window') and pg.is_disabled('#fb-cap-record')
    finally:
        env.close()


def test_feedback_window_capture_keeps_object_fit_contain_proportions():
    """Un logo large dans une case carrée avec object-fit: contain ne doit pas sortir étiré dans la capture de la fenêtre."""
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        _open_feedback(pg)
        pg.evaluate("""() => {
            const c = document.createElement('canvas'); c.width = 200; c.height = 50; const x = c.getContext('2d');
            x.fillStyle = '#ff0000'; x.fillRect(0, 0, 200, 50);
            const i = document.createElement('img'); i.id = 'fit-test'; i.src = c.toDataURL('image/png');
            i.style.cssText = 'position:fixed;left:20px;top:20px;width:128px;height:128px;object-fit:contain;z-index:99999;background:#00ff00;';
            document.body.appendChild(i);
            return new Promise(r => i.complete ? r() : (i.onload = r));
        }""")
        pg.evaluate("() => { const m = document.getElementById('modal-feedback'); m.classList.add('hidden'); }")
        pg.evaluate("() => document.getElementById('modal-feedback').style.display = 'none'")
        pg.evaluate("() => { document.getElementById('fb-cap-window'); }")
        # on déclenche la capture comme le fait le bouton (le formulaire est déjà masqué)
        pg.evaluate("() => { document.getElementById('modal-feedback').style.display = ''; document.getElementById('modal-feedback').classList.remove('hidden'); }")
        pg.click('#fb-cap-window')
        pg.wait_for_selector('#fb-capture-pill', timeout=5000)
        pg.click('#fb-capture-pill button >> nth=0')
        pg.wait_for_selector('#fb-annot-canvas', timeout=40000)
        px = pg.evaluate("""() => { const c = document.getElementById('fb-annot-canvas'), k = c.width / innerWidth, g = c.getContext('2d');
            const at = (x, y) => Array.from(g.getImageData(Math.round(x * k), Math.round(y * k), 1, 1).data).slice(0, 3);
            return { top: at(20 + 64, 20 + 10), mid: at(20 + 64, 20 + 64), bottom: at(20 + 64, 20 + 118) }; }""")
        assert px['mid'][0] > 200 and px['mid'][1] < 80, px                # le logo (rouge) est au milieu, à sa vraie proportion 4:1 (32 px de haut)
        for k in ('top', 'bottom'):                                         # en haut et en bas de la case : pas de rouge, donc pas d'étirement
            assert not (px[k][0] > 200 and px[k][1] < 80), px
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_makerworld_page_with_several_profiles_asks_which_to_download():
    """Adresse MakerWorld sans profil précis et page à plusieurs profils : une liste à cocher s'affiche, seul le choix est envoyé ; Annuler n'envoie rien."""
    import json as _json
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        posts = []
        pg.route('**/api/download/preview', lambda r: r.fulfill(json={'choices': [{'id': '1', 'n': 1, 'title': 'PLA 0.2'}, {'id': '2', 'n': 2, 'title': 'PETG'}, {'id': '3', 'n': 3, 'title': ''}], 'param': 'profile_ids'}))
        pg.route('**/api/download', lambda r: (posts.append(_json.loads(r.request.post_data)), r.fulfill(json={'success': True, 'filename': 'a.3mf', 'size': 4}))[1] if r.request.method == 'POST' else r.continue_())
        def pick_source():
            pg.wait_for_function("() => document.querySelectorAll('#download-source option').length > 1", timeout=8000)
            pg.evaluate("() => { const s = document.getElementById('download-source'); s.selectedIndex = 1; }")
        pg.evaluate("() => openDownloadModal()")
        pg.fill('#download-url', 'https://makerworld.com/en/models/123-boite')
        pick_source()
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        pg.wait_for_selector('#modal-dl-choose', timeout=8000)
        rows = pg.locator('#modal-dl-choose input[type=checkbox]')
        assert rows.count() == 3 and rows.nth(0).is_checked() and not rows.nth(1).is_checked()
        txt = pg.inner_text('#modal-dl-choose')
        assert 'PETG' in txt and txt.count('Profile 3') == 1 and 'Profile 2' in txt and not any(k in txt for k in ('dlchoose.', 'undefined'))
        # annuler : rien n'est envoyé, l'adresse reste dans le formulaire
        pg.click('#modal-dl-choose [data-dlc=cancel] >> nth=1')
        pg.wait_for_function("() => !document.getElementById('modal-dl-choose')", timeout=3000)
        pg.wait_for_timeout(600)
        assert posts == [] and pg.input_value('#download-url').endswith('123-boite')
        # tout décocher : le bouton est grisé ; puis cocher les profils 2 et 3
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        pg.wait_for_selector('#modal-dl-choose', timeout=8000)
        pg.click('#modal-dl-choose [data-dlc=none]')
        assert pg.is_disabled('#modal-dl-choose [data-dlc=ok]')
        pg.locator('#modal-dl-choose input[type=checkbox]').nth(1).check()
        pg.locator('#modal-dl-choose input[type=checkbox]').nth(2).check()
        assert '(2)' in pg.inner_text('#modal-dl-choose [data-dlc=ok]')
        pg.click('#modal-dl-choose [data-dlc=ok]')
        pg.wait_for_function("() => !document.getElementById('modal-dl-choose')", timeout=3000)
        pg.wait_for_function("() => true")
        for _ in range(40):
            if posts: break
            pg.wait_for_timeout(100)
        assert len(posts) == 1 and posts[0]['profile_ids'] == ['2', '3'] and posts[0]['url'].endswith('123-boite'), posts
        # adresse qui vise déjà un profil, ou autre site : aucune liste, envoi direct sans profile_ids
        posts.clear()
        pg.wait_for_timeout(700)
        pg.unroute('**/api/download/preview')
        pg.route('**/api/download/preview', lambda r: r.fulfill(json={'choices': []}))
        pg.evaluate("() => openDownloadModal()")
        pg.fill('#download-url', 'https://makerworld.com/en/models/123#profileId-2')
        pick_source()
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        for _ in range(40):
            if posts: break
            pg.wait_for_timeout(100)
        assert len(posts) == 1 and 'profile_ids' not in posts[0] and not pg.query_selector('#modal-dl-choose'), posts
        # autre site : liste de fichiers avec tailles et cases décochées par le serveur (formats en double) ; le champ envoyé est file_ids
        posts.clear()
        previews = []
        pg.unroute('**/api/download/preview')
        pg.route('**/api/download/preview', lambda r: (previews.append(r.request.post_data), r.fulfill(json={'param': 'file_ids', 'choices': [
            {'id': 'stl:10', 'n': 1, 'title': 'Boite.stl', 'size': 2097152, 'checked': False}, {'id': 'other:20', 'n': 2, 'title': 'Boite.3mf', 'size': 4096, 'checked': True},
            {'id': 'stl:11', 'n': 3, 'title': 'Couvercle.stl', 'size': 0, 'checked': True}]}))[1])
        pg.wait_for_timeout(700)
        pg.evaluate("() => openDownloadModal()")
        pg.fill('#download-url', 'https://www.printables.com/model/1-boite')
        pick_source()
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        pg.wait_for_selector('#modal-dl-choose', timeout=8000)
        boxes = pg.locator('#modal-dl-choose input[type=checkbox]')
        assert [boxes.nth(i).is_checked() for i in range(3)] == [False, True, True]
        txt = pg.inner_text('#modal-dl-choose')
        assert 'Boite.3mf' in txt and '2' in txt and 'MB' in txt.replace('Mo', 'MB'), txt
        pg.click('#modal-dl-choose [data-dlc=ok]')
        for _ in range(40):
            if posts: break
            pg.wait_for_timeout(100)
        assert len(posts) == 1 and posts[0]['file_ids'] == ['other:20', 'stl:11'] and 'profile_ids' not in posts[0], posts
        # lien direct vers un fichier : l'aperçu n'est même pas demandé
        posts.clear(); previews.clear()
        pg.unroute('**/api/download/preview')
        pg.route('**/api/download/preview', lambda r: (previews.append(r.request.post_data), r.fulfill(json={'choices': []}))[1])
        pg.wait_for_timeout(700)
        pg.evaluate("() => openDownloadModal()")
        pg.fill('#download-url', 'https://example.com/files/piece.stl')
        pick_source()
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        for _ in range(40):
            if posts: break
            pg.wait_for_timeout(100)
        assert len(posts) == 1 and 'file_ids' not in posts[0] and not pg.query_selector('#modal-dl-choose'), (posts, previews)
        # fichier déjà présent dans le dossier : avertissement, décoché ; rien n'est envoyé tant qu'on ne coche pas
        posts.clear()
        pg.unroute('**/api/download/preview')
        pg.route('**/api/download/preview', lambda r: r.fulfill(json={'param': 'file_ids', 'choices': [{'id': 'direct', 'n': 1, 'title': 'piece.stl', 'size': 0, 'checked': False, 'exists': True}]}))
        pg.wait_for_timeout(700)
        pg.evaluate("() => openDownloadModal()")
        pg.fill('#download-url', 'https://example.com/files/piece.stl')
        pick_source()
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        pg.wait_for_selector('#modal-dl-choose', timeout=8000)
        txt = pg.inner_text('#modal-dl-choose')
        assert 'piece.stl' in txt and ('Already in the folder' in txt or 'Déjà présent' in txt) and 'File already exists' in txt, txt
        assert pg.is_hidden('#modal-dl-choose [data-dlc=all]') and pg.is_disabled('#modal-dl-choose [data-dlc=ok]')
        pg.click('#modal-dl-choose [data-dlc=cancel] >> nth=1')
        pg.wait_for_timeout(600)
        assert posts == []
        pg.evaluate("() => document.getElementById('download-form').requestSubmit()")
        pg.wait_for_selector('#modal-dl-choose', timeout=8000)
        pg.locator('#modal-dl-choose input[type=checkbox]').check()
        pg.click('#modal-dl-choose [data-dlc=ok]')
        for _ in range(40):
            if posts: break
            pg.wait_for_timeout(100)
        assert len(posts) == 1 and posts[0]['file_ids'] == ['direct'], posts
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()


def test_dashboard_trash_widget_has_empty_trash_button():
    """Widget « Corbeille » du tableau de bord : bouton « Vider la corbeille » (confirmation, puis suppression définitive de tout)."""
    import json as _json
    import _ui_env as U
    env = U.start(10)
    try:
        U.open_library(env)
        pg = env.page
        state = {'items': [{'key': 'a', 'label': 'Ford Mustang.stl', 'kind': 'file', 'days_left': 30}, {'key': 'b', 'label': 'Dragon.3mf', 'kind': 'file', 'days_left': 15}]}
        purges = []
        pg.route('**/api/trash/items', lambda r: r.fulfill(json={'items': state['items']}))
        pg.route('**/api/trash/purge', lambda r: (purges.append(_json.loads(r.request.post_data)), state.update(items=[]), r.fulfill(json={'ok': True}))[2])
        pg.evaluate("() => document.querySelector('.nav-btn[data-page=\"dashboard\"]').click()")
        pg.wait_for_selector('#page-dashboard.active', timeout=15000)
        pg.evaluate("() => { document.getElementById('modal-whats-new')?.remove(); }")
        pg.evaluate("() => { const w = document.getElementById('dashboard-widget-trash'); if (w) { w.style.display = ''; w.classList.remove('hidden', 'dashboard-widget-hidden-flag', 'dashboard-widget-collapsed'); } }")
        pg.evaluate("() => _loadDashboardTrash()")
        pg.wait_for_selector('#dashboard-trash-body .dashboard-trash-empty', timeout=8000)
        assert pg.is_visible('#dashboard-trash-body .dashboard-trash-open') and pg.is_visible('#dashboard-trash-body .dashboard-trash-empty')
        # annuler la confirmation : rien n'est supprimé
        pg.click('#dashboard-trash-body .dashboard-trash-empty')
        pg.click('#confirm-dialog-cancel')
        pg.wait_for_timeout(400)
        assert purges == []
        # confirmer : purge de tout, le widget affiche « corbeille vide »
        pg.click('#dashboard-trash-body .dashboard-trash-empty')
        pg.click('#confirm-dialog-ok')
        pg.wait_for_function("() => !document.querySelector('#dashboard-trash-body .dashboard-trash-empty')", timeout=8000)
        assert purges == [{'all': True}]
        assert not [l for l in env.logs if 'PAGEERROR' in l], env.logs
    finally:
        env.close()
