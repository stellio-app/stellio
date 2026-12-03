"""Stellio 1.2.9 : liste de fichiers mémoïsée (mesurée), contrôle des propositions de plugins, outils de signature."""
import hashlib
import io
import json
import os
import subprocess
import sys
import time
import zipfile

import pytest
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
LANGS = ['fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja']


def _read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


# ── contrôle des propositions ──
BODY = '\n'.join(['### Plugin', '- Name: Mon plugin', '- Id: `mon-plugin`', '- Repository: https://github.com/auteur/mon-plugin', '- Author: @auteur',
                  '- License: MIT', '- Tested with Stellio: 1.2.9', '- Permissions: ui, api:read', '- Screenshot: -', '', '### Description',
                  'Un plugin de démonstration qui affiche des statistiques.', '', '### Commitments', '- [x] Public source code, not obfuscated',
                  '- [x] Every permission is necessary and explained in the README', '- [x] I am the author or allowed to publish it under this license',
                  '- [x] Tested in Stellio', '', '_Sent from Stellio (Plugins › Suggest a plugin)._'])
MAN = {'id': 'mon-plugin', 'version': '1.0.0', 'permissions': ['ui', 'api:read'], 'license': 'MIT'}
README = ('# Mon plugin\n' + 'Explications. ' * 30 + '\n`ui` : affiche une page. `api:read` : lit les fichiers.').encode()


def _fetch(files):
    def f(url):
        name = url.rsplit('/', 1)[1]
        if name not in files:
            raise OSError('404')
        return files[name]
    return f


def test_proposal_ok_offline_and_online():
    import validate_plugin_proposal as v
    assert v.validate(BODY, offline=True)[0]
    ok, md = v.validate(BODY, fetch=_fetch({'plugin.json': json.dumps(MAN).encode(), 'README.md': README, 'LICENSE': b'MIT'}))
    assert ok, md


@pytest.mark.parametrize('mut, needle', [
    (lambda b: b.replace('`mon-plugin`', '`Mon Plugin!`'), 'Identifiant invalide'),
    (lambda b: b.replace('https://github.com/auteur/mon-plugin', 'https://evil.example/x/y'), 'adresse du dépôt'),
    (lambda b: b.replace('- [x] Tested in Stellio', '- [ ] Tested in Stellio'), 'Engagement non coché'),
    (lambda b: b.replace('ui, api:read', 'ui, root'), 'Permission inconnue'),
    (lambda b: b.replace('1.2.9', 'dernière'), 'Version de Stellio'),
    (lambda b: b.replace('Un plugin de démonstration qui affiche des statistiques.', 'court'), 'description'),
])
def test_proposal_field_errors(mut, needle):
    import validate_plugin_proposal as v
    ok, md = v.validate(mut(BODY), offline=True)
    assert not ok and needle in md


def test_proposal_repo_errors_and_injection_safe():
    import validate_plugin_proposal as v
    full = {'plugin.json': json.dumps(MAN).encode(), 'README.md': README, 'LICENSE': b'MIT'}
    for patch, needle in [({'plugin.json': json.dumps(dict(MAN, id='autre')).encode()}, "diffère"),
                          ({'plugin.json': json.dumps(dict(MAN, permissions=['ui'])).encode()}, 'ne correspondent pas'),
                          ({'plugin.json': b'{pas du json'}, 'JSON valide'),
                          ({'README.md': b'court'}, 'README'),
                          ({'LICENSE': None}, 'LICENSE')]:
        files = dict(full, **patch)
        files = {k: x for k, x in files.items() if x is not None}
        ok, md = v.validate(BODY, fetch=_fetch(files))
        assert not ok and needle in md, (needle, md)
    # un corps hostile ne provoque ni exception ni appel réseau
    evil = '- Id: `../../x`\n- Repository: https://github.com/a/b/../../../etc\n' + '<script>alert(1)</script>' * 2000
    calls = []
    ok, md = v.validate(evil, fetch=lambda u: calls.append(u))
    assert not ok and not calls
    # l'hôte de récupération est fixe
    with pytest.raises(ValueError):
        v._default_fetch('https://example.com/plugin.json')


def test_proposal_matches_what_the_app_generates():
    """Le corps de l'application (suite.js) doit rester lisible par le validateur : mêmes clés et mêmes engagements."""
    js = _read('interface/suite.js')
    for k in ('Name', 'Id', 'Repository', 'Author', 'License', 'Tested with Stellio', 'Permissions', 'Screenshot'):
        assert f'- {k}: ' in js
    import validate_plugin_proposal as v
    for c in v.COMMITMENTS:
        assert c in js


def test_workflows_are_valid_and_safe():
    tpl = os.path.join(ROOT, '.github', 'plugin-repo-templates')
    for n in ('validate-proposal.yml', 'sign-plugins.yml'):
        d = yaml.safe_load(open(os.path.join(tpl, n), encoding='utf-8'))
        assert d['jobs'] and 'permissions' in d
    vp = _read('.github/plugin-repo-templates/validate-proposal.yml')
    assert 'ISSUE_BODY: ${{ github.event.issue.body }}' in vp
    run_blocks = [l for l in vp.splitlines() if 'run:' in l or l.strip().startswith(('python3', 'printf', 'gh '))]
    assert not any('github.event.issue' in l for l in run_blocks)       # jamais interpolé dans un script
    assert 'secrets.STELLIO_PLUGIN_KEY' in _read('.github/plugin-repo-templates/sign-plugins.yml')
    main_wf = yaml.safe_load(_read('.github/workflows/build-and-sign.yml'))
    assert main_wf['jobs']['release']
    txt = _read('.github/workflows/build-and-sign.yml')
    assert 'tools/sign_windows.ps1' in txt and 'SHA256SUMS.txt' in txt and 'secrets.WINDOWS_CERTIFICATE' in txt


# ── signature ──
def test_plugin_sign_batch_and_env_key(tmp_path):
    pytest.importorskip('cryptography')
    key = tmp_path / 'k.key'
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'plugin_sign.py'), 'keygen', str(key)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    pub = [l for l in r.stdout.splitlines() if l.startswith('Clé publique')][0].split(':')[1].strip()
    d = tmp_path / 'dist'
    d.mkdir()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        z.writestr('plugin.json', json.dumps(MAN))
    (d / 'mon-plugin-1.0.0.zip').write_bytes(buf.getvalue())
    env = dict(os.environ, STELLIO_PLUGIN_KEY=key.read_text().strip())
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'plugin_sign.py'), 'batch', 'env', str(d)], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr
    sig = json.loads((d / 'mon-plugin-1.0.0.zip.sig.json').read_text())
    assert sig['sha256'] == hashlib.sha256(buf.getvalue()).hexdigest() and sig['id'] == 'mon-plugin'
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'plugin_sign.py'), 'verify', pub, str(d / 'mon-plugin-1.0.0.zip'), sig['signature']], capture_output=True, text=True)
    assert r.returncode == 0 and 'VALIDE' in r.stdout
    # sans variable : refus net, rien d'écrit
    env2 = {k: x for k, x in os.environ.items() if k != 'STELLIO_PLUGIN_KEY'}
    (d / 'mon-plugin-1.0.0.zip.sig.json').unlink()
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'plugin_sign.py'), 'batch', 'env', str(d)], capture_output=True, text=True, env=env2)
    assert r.returncode != 0 and not (d / 'mon-plugin-1.0.0.zip.sig.json').exists()


def test_signing_docs_and_script_noop_without_secret():
    assert 'WINDOWS_CERTIFICATE' in _read('docs/SIGNING.md') and 'STELLIO_PLUGIN_KEY' in _read('docs/SIGNING.md')
    ps = _read('tools/sign_windows.ps1')
    assert 'exit 0' in ps and 'Remove-Item $pfx' in ps


# ── liste de fichiers ──
def _boot():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    return boot_main()


def _entry(i, base, size):
    return {'name': 'Modèle %03d.stl' % i, 'path': '%s/Modèle %03d.stl' % (base, i), 'extension': '.stl', 'size': size, 'source': 'library', 'subdir': '',
            'date_added': '2026-01-01 10:00:00', 'mtime': 1767000000 + i, 'has_thumb': False, 'has_metadata': False, 'multi_plate': False, 'plate_count': 1}


def test_listing_memo_is_invalidated_and_never_leaks(tmp_path):
    ns = _boot()
    app = ns['app']
    app.config['PROPAGATE_EXCEPTIONS'] = False
    conn = ns['get_db']()
    try:
        row = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()
        uid = row['id'] if row else 1
        conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'm129', 'folder', ?)", (uid, '/m129/lib'))
        conn.commit()
    finally:
        conn.close()
    base = '/m129/lib'
    cf = ns['CACHE_FILE']

    def write(entries):
        with open(cf, 'w', encoding='utf-8') as f:
            json.dump({'timestamp': time.time(), 'files': entries}, f, ensure_ascii=False)
    write([_entry(i, base, 1000 + i) for i in range(30)])
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'] = uid
        s['role'] = 'admin'
    a = c.get('/api/files')
    assert a.status_code == 200
    first = a.get_json()
    assert len(first) >= 30 or len(first.get('files', [])) >= 30
    # 2e lecture identique (mémo) ; la pagination est cohérente avec la liste complète
    assert c.get('/api/files').get_json() == first
    full = first if isinstance(first, list) else first['files']
    page = c.get('/api/files?limit=10&offset=5').get_json()
    assert page['total'] == len(full) and page['files'] == full[5:15]
    # un tag posé n'est pas conservé dans l'index mémorisé : la requête suivante repart de l'index
    assert getattr(ns['_read_cache_for_listing'], '__name__', '') == '_read_cache_for_listing'
    snap = ns['_read_cache_for_listing']()
    snap['files'][0]['zzz'] = 1
    assert 'zzz' not in ns['_read_cache_for_listing']()['files'][0]
    # le fichier d'index change (même nombre d'entrées, taille différente) : la liste suit
    write([_entry(i, base, 5000 + i) for i in range(30)])
    new = c.get('/api/files').get_json()
    new = new if isinstance(new, list) else new['files']
    assert {f['size'] for f in new if f.get('source') == 'library'} >= {5000}
    assert not any(f.get('size') == 1000 for f in new)
    # index supprimé ou illisible : pas d'erreur 500
    open(cf, 'w').write('{pas du json')
    assert c.get('/api/files').status_code in (200, 204)


def test_bench_tool_runs_small():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'bench_library.py'), '300', '--json'], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-500:]
    d = json.loads(r.stdout[r.stdout.index('[\n'):])
    d = d[0] if isinstance(d, list) else d
    assert d['files'] == 300 and d['full_ms'] > 0 and d['page1_ms'] > 0


def test_version_129():
    assert 'CURRENT_VERSION = "1.2.9"' in _read('main.py')
    for p in ('changelog.json', 'languages/changelog.json'):
        d = json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
        assert d[0]['version'] == '1.2.9' and set(d[0]['items']) == set(LANGS) and len({len(v) for v in d[0]['items'].values()}) == 1
    assert "versionName '1.2.9'" in _read('apk-src/app/build.gradle') and 'versionCode 129' in _read('apk-src/app/build.gradle')
    assert os.path.exists(os.path.join(ROOT, 'RELEASE-1.2.9.md'))
    for l in ['README.md'] + [f'docs/readme/README_{x}.md' for x in LANGS if x != 'en']:
        assert '1.2.9' in _read(l)
