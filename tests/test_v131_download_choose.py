"""MakerWorld : une page à plusieurs profils ne télécharge plus tout d'un coup ; on liste les profils, l'utilisateur choisit, seuls les profils choisis sont téléchargés."""
import io
import os
import tempfile

import pytest

import conftest


class _Resp:
    def __init__(self, data=None, status=200):
        self._d, self.status_code, self.ok, self.text, self.headers = data, status, status < 400, '', {}

    def json(self):
        return self._d

    def raise_for_status(self):
        if not self.ok:
            raise RuntimeError(self.status_code)


def _boot(monkeypatch):
    monkeypatch.setenv('STELLIO_NO_AUTO_INSTALL', '1')
    monkeypatch.setenv('STELLIO_PLUGIN_NO_BUILTIN_KEY', '1')
    ns = conftest.boot_main(data_dir=tempfile.mkdtemp())
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
    conn.commit()
    uid = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()['id']
    conn.close()
    ns['_makerworld_save_token'](uid, 'a@b.c', 'tok')
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    c.get('/api/auth/me')
    ck = c.get_cookie('stellio_csrf')
    c.environ_base['HTTP_X_CSRF_TOKEN'] = ck.value if ck else ''
    calls = []

    def fake_get(url, **kw):
        calls.append(url)
        if '/design-service/design/123' in url and not url.endswith('/stl'):
            return _Resp({'title': 'Boîte', 'modelId': 'm1', 'instances': [
                {'id': 1, 'profileId': 11, 'title': 'PLA 0.2'}, {'id': 2, 'profileId': 22, 'title': 'PETG'}, {'id': 3, 'profileId': 33, 'title': 'Grande'}]})
        if '/iot-service/api/user/profile/' in url:
            pid = url.rsplit('/', 1)[1]
            return _Resp({'url': f'https://cdn.test/f{pid}.3mf'})
        return _Resp({}, 404)
    monkeypatch.setattr(ns['requests'], 'get', fake_get)
    return ns, c, calls


def test_preview_lists_profiles_only_when_several_and_none_targeted(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    r = c.post('/api/download/preview', json={'url': 'https://makerworld.com/en/models/123-boite'}).get_json()
    assert [x['id'] for x in r['choices']] == ['1', '2', '3'] and r['choices'][1]['title'] == 'PETG' and r['choices'][2]['n'] == 3
    assert r['param'] == 'profile_ids' and [x['checked'] for x in r['choices']] == [True, False, False]
    assert not [u for u in calls if 'iot-service' in u], 'l\'aperçu ne télécharge rien'
    assert c.post('/api/download/preview', json={'url': 'https://makerworld.com/en/models/123#profileId-2'}).get_json() == {'choices': []}   # profil déjà visé
    assert c.post('/api/download/preview', json={'url': 'https://www.printables.com/model/1-x'}).get_json() == {'choices': []}
    assert c.post('/api/download/preview', json={'url': ''}).get_json() == {'choices': []}


def test_only_chosen_profiles_are_fetched_and_named_by_their_number(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    f = ns['makerworld_get_model_files']
    calls.clear()
    files = f('123', 'tok', profile_ids=['2', '3'], diag={})
    assert [x['url'] for x in files] == ['https://cdn.test/f22.3mf', 'https://cdn.test/f33.3mf']
    assert [x['name'] for x in files] == ['Boîte_2.3mf', 'Boîte_3.3mf']
    one = f('123', 'tok', profile_ids=['2'], diag={})
    assert [x['name'] for x in one] == ['Boîte_2.3mf']                    # numéro du profil sur la page, pas « 1 »
    assert not any('/profile/11' in u for u in calls), 'le profil 1 n\'a pas été choisi : il ne doit pas être demandé'
    assert f('123', 'tok', profile_ids=['999'], diag={}) == []             # choix inconnu : rien du tout (et non « tout »)
    assert len(f('123', 'tok', diag={})) == 3                              # sans choix : comportement d'avant


def test_download_route_passes_the_choice(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    import urllib.request as ur
    asked = []

    class _R(io.BytesIO):
        headers = {'Content-Length': '4'}

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False
    monkeypatch.setattr(ur, 'urlopen', lambda req, timeout=0: (asked.append(req.full_url), _R(b'3MF!'))[1])
    d = tempfile.mkdtemp()
    conn = ns['get_db']()
    uid = conn.execute('SELECT id FROM users').fetchone()['id']
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 's', 'folder', ?)", (uid, d))
    conn.commit()
    sid = conn.execute('SELECT id FROM sources').fetchone()['id']
    conn.close()
    r = c.post('/api/download', json={'url': 'https://makerworld.com/en/models/123', 'target_source_id': sid, 'download_id': 1, 'profile_ids': ['3', 'abc', '../x']})
    assert r.status_code == 200, r.get_json()
    assert asked == ['https://cdn.test/f33.3mf']
    assert sorted(os.listdir(d)) == ['Boîte_3.3mf']


# ── autres sites : même liste à cocher, formats en double décochés, plus d'écrasement ──
class _Stream(_Resp):
    def __init__(self, data=b'DATA', status=200):
        super().__init__(None, status)
        self._b, self.headers = data, {'Content-Length': str(len(data))}

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def iter_content(self, chunk_size=0):
        yield self._b

    def raise_for_status(self):
        pass


def _boot_sites(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    posts, gets = [], []
    stls = [{'id': '10', 'name': 'Boite.stl', 'fileSize': 2048}, {'id': '11', 'name': 'Couvercle.stl', 'fileSize': 1024}]
    others = [{'id': '20', 'name': 'Boite.3mf', 'fileSize': 4096}, {'id': '21', 'name': 'Boite.step', 'fileSize': 9000}, {'id': '22', 'name': 'notice.pdf', 'fileSize': 5}]

    def fake_post(url, **kw):
        op = (kw.get('json') or {}).get('operationName')
        posts.append(op)
        if op == 'ModelFiles':
            return _Resp({'data': {'model': {'id': '1', 'stls': stls, 'otherFiles': others}}})
        if op == 'GetDownloadLink':
            return _Resp({'data': {'getDownloadLink': {'ok': True, 'output': {'link': 'https://files.test/' + kw['json']['variables']['id']}}}})
        return _Resp({}, 404)
    monkeypatch.setattr(ns['requests'], 'post', fake_post)
    inner = ns['requests'].get

    def get2(url, **kw):
        if url.startswith('https://files.test/') or url.startswith('https://tv.test/'):
            gets.append(url)
            return _Stream()
        if 'api.thingiverse.com/things/77/files' in url:
            return _Resp([{'id': 1, 'name': 'a.stl', 'size': 10, 'download_url': 'https://tv.test/1'}, {'id': 2, 'name': 'a.3mf', 'size': 20, 'download_url': 'https://tv.test/2'},
                          {'id': 3, 'name': 'b.stl', 'size': 30, 'download_url': 'https://tv.test/3'}, {'id': 4, 'name': 'readme.txt', 'size': 1, 'download_url': 'https://tv.test/4'}])
        return inner(url, **kw)
    monkeypatch.setattr(ns['requests'], 'get', get2)
    return ns, c, posts, gets


def _source(ns):
    d = tempfile.mkdtemp()
    conn = ns['get_db']()
    uid = conn.execute('SELECT id FROM users').fetchone()['id']
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 's', 'folder', ?)", (uid, d))
    conn.commit()
    sid = conn.execute('SELECT id FROM sources').fetchone()['id']
    conn.close()
    return d, sid


def test_printables_preview_unchecks_duplicate_formats_and_download_takes_only_the_choice(monkeypatch):
    ns, c, posts, gets = _boot_sites(monkeypatch)
    r = c.post('/api/download/preview', json={'url': 'https://www.printables.com/model/1-boite'}).get_json()
    assert r['param'] == 'file_ids'
    by = {x['title']: x for x in r['choices']}
    assert set(by) == {'Boite.stl', 'Couvercle.stl', 'Boite.3mf', 'Boite.step'}                      # le PDF (non 3D) n'est pas proposé
    assert by['Boite.3mf']['checked'] and not by['Boite.stl']['checked'] and not by['Boite.step']['checked'] and by['Couvercle.stl']['checked']
    assert by['Boite.3mf']['size'] == 4096
    assert not any(op == 'GetDownloadLink' for op in posts), "l'aperçu ne télécharge rien"
    d, sid = _source(ns)
    ids = [by['Boite.3mf']['id'], by['Couvercle.stl']['id'], 'bogus!']
    r = c.post('/api/download', json={'url': 'https://www.printables.com/model/1-boite', 'target_source_id': sid, 'download_id': 1, 'file_ids': ids})
    assert r.status_code == 200, r.get_json()
    assert sorted(os.listdir(d)) == ['Boite.3mf', 'Couvercle.stl'] and sorted(gets) == ['https://files.test/11', 'https://files.test/20']
    # même page téléchargée une seconde fois : rien n'est écrasé
    r = c.post('/api/download', json={'url': 'https://www.printables.com/model/1-boite', 'target_source_id': sid, 'download_id': 2, 'file_ids': ids})
    assert r.status_code == 200
    assert sorted(os.listdir(d)) == ['Boite.3mf', 'Boite_2.3mf', 'Couvercle.stl', 'Couvercle_2.stl']
    # choix qui ne correspond à rien : erreur claire, et surtout pas « tout télécharger »
    n_before = len(gets)
    r = c.post('/api/download', json={'url': 'https://www.printables.com/model/1-boite', 'target_source_id': sid, 'download_id': 3, 'file_ids': ['stl:999']})
    assert r.status_code == 404 and len(gets) == n_before


def test_thingiverse_with_account_lists_files_and_downloads_only_the_choice(monkeypatch):
    ns, c, posts, gets = _boot_sites(monkeypatch)
    conn = ns['get_db']()
    uid = conn.execute('SELECT id FROM users').fetchone()['id']
    conn.execute("INSERT INTO account_credentials (user_id, platform, api_key) VALUES (?, 'thingiverse', ?)", (uid, ns['encrypt_password']('tvtoken')))
    conn.commit()
    conn.close()
    r = c.post('/api/download/preview', json={'url': 'https://www.thingiverse.com/thing:77'}).get_json()
    assert r['param'] == 'file_ids' and [x['title'] for x in r['choices']] == ['a.stl', 'a.3mf', 'b.stl']
    assert [x['checked'] for x in r['choices']] == [False, True, True]                              # a.3mf préféré à a.stl
    d, sid = _source(ns)
    r = c.post('/api/download', json={'url': 'https://www.thingiverse.com/thing:77', 'target_source_id': sid, 'download_id': 1, 'file_ids': ['t3']})
    assert r.status_code == 200, r.get_json()
    assert os.listdir(d) == ['b.stl'] and gets == ['https://tv.test/3']
    # sans compte : pas de liste (Thingiverse renvoie alors l'archive complète de la page)
    conn = ns['get_db']()
    conn.execute("DELETE FROM account_credentials WHERE platform = 'thingiverse'")
    conn.commit()
    conn.close()
    assert c.post('/api/download/preview', json={'url': 'https://www.thingiverse.com/thing:77'}).get_json() == {'choices': []}


def test_preview_nothing_to_choose_for_single_file_direct_links_and_other_sites(monkeypatch):
    ns, c, posts, gets = _boot_sites(monkeypatch)
    for u in ('https://www.printables.com/model/1-boite/file.stl', 'https://example.com/page', 'ftp://x/y', 'https://www.nexprint.com/models/G123'):
        assert c.post('/api/download/preview', json={'url': u}).get_json() == {'choices': []}, u


def test_default_check_logic_unit(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    ch = ns['_dl_choices'](ns['_dl_tag']([{'name': 'A.STL'}, {'name': 'a.3mf'}, {'name': 'a.step'}, {'name': 'B.stl'}, {'name': 'all.zip'}, {'name': 'a.zip'}]))
    assert [x['checked'] for x in ch] == [False, True, False, True, True, True]
    assert len({x['id'] for x in ch}) == 6
    assert ns['_dl_choices'](ns['_dl_tag']([{'name': 'x.stl', 'size': 'bad'}]))[0]['size'] == 0


def test_existing_file_names_are_flagged_and_unchecked(monkeypatch):
    ns, c, posts, gets = _boot_sites(monkeypatch)
    d, sid = _source(ns)
    open(os.path.join(d, 'Boite.3mf'), 'wb').write(b'x')
    open(os.path.join(d, 'COUVERCLE.stl'), 'wb').write(b'x')                       # casse différente : même nom pour Windows et macOS
    body = {'url': 'https://www.printables.com/model/1-boite', 'target_source_id': sid}
    r = c.post('/api/download/preview', json=body).get_json()
    by = {x['title']: x for x in r['choices']}
    assert by['Boite.3mf']['exists'] and by['Couvercle.stl']['exists'] and not by['Boite.step']['exists']
    assert not by['Boite.3mf']['checked'] and not by['Couvercle.stl']['checked']
    # sous-dossier de destination : on regarde dans le bon dossier
    os.makedirs(os.path.join(d, 'Sous'))
    r = c.post('/api/download/preview', json={**body, 'target_subfolder': 'Sous'}).get_json()
    assert not any(x['exists'] for x in r['choices'])
    # lien direct : une seule entrée, listée seulement si le fichier existe déjà
    direct = {'url': 'https://example.com/files/Boite.3mf', 'target_source_id': sid}
    r = c.post('/api/download/preview', json=direct).get_json()
    assert r['param'] == 'file_ids' and len(r['choices']) == 1 and r['choices'][0]['exists'] and not r['choices'][0]['checked']
    assert c.post('/api/download/preview', json={**direct, 'url': 'https://example.com/files/Neuf.3mf'}).get_json() == {'choices': []}
    assert c.post('/api/download/preview', json={**direct, 'target_subfolder': 'Sous'}).get_json() == {'choices': []}
    assert c.post('/api/download/preview', json={**direct, 'target_subfolder': '../x'}).get_json() == {'choices': []}        # chemin refusé : rien de lu


def test_makerworld_existing_profile_name_is_flagged_even_for_one_profile(monkeypatch):
    ns, c, calls = _boot(monkeypatch)
    d, sid = _source(ns)
    open(os.path.join(d, 'Boîte_2.3mf'), 'wb').write(b'x')
    r = c.post('/api/download/preview', json={'url': 'https://makerworld.com/en/models/123', 'target_source_id': sid}).get_json()
    assert [x['exists'] for x in r['choices']] == [False, True, False] and [x['checked'] for x in r['choices']] == [True, False, False]
    # profil visé par l'adresse : avertissement seulement si « Boîte.3mf » (sans numéro) existe
    u = {'url': 'https://makerworld.com/en/models/123#profileId-2', 'target_source_id': sid}
    assert c.post('/api/download/preview', json=u).get_json() == {'choices': []}
    open(os.path.join(d, 'Boîte.3mf'), 'wb').write(b'x')
    r = c.post('/api/download/preview', json=u).get_json()
    assert len(r['choices']) == 1 and r['choices'][0]['exists'] and r['param'] == 'profile_ids'


def test_direct_link_download_never_overwrites(monkeypatch):
    ns, c, posts, gets = _boot_sites(monkeypatch)
    d, sid = _source(ns)
    inner = ns['requests'].get

    def get3(url, **kw):
        if url.startswith('https://example.com/files/'):
            r = _Stream(b'D' * 200)
            r.url = url
            return r
        return inner(url, **kw)
    monkeypatch.setattr(ns['requests'], 'get', get3)
    open(os.path.join(d, 'piece.stl'), 'wb').write(b'ancien')
    r = c.post('/api/download', json={'url': 'https://example.com/files/piece.stl', 'target_source_id': sid, 'download_id': 1})
    assert r.status_code == 200, r.get_json()
    assert sorted(os.listdir(d)) == ['piece.stl', 'piece_2.stl'] and open(os.path.join(d, 'piece.stl'), 'rb').read() == b'ancien'
