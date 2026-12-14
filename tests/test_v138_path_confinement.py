import os
import sys

import pytest

import main


@pytest.fixture
def src(tmp_path, monkeypatch):
    root = tmp_path / 'Media'
    root.mkdir()
    (root / 'ok.stl').write_text('x')
    outside = tmp_path / 'secret'
    outside.mkdir()
    (outside / 'cle.txt').write_text('s')
    monkeypatch.setattr(main, '_get_all_source_paths', lambda uid: ([str(root), '//nas/share/3d'], []))
    return root, outside


def test_fichier_dans_la_source(src):
    root, _ = src
    assert main._is_path_within_sources(str(root / 'ok.stl'), 1)


def test_hors_source_et_prefixe_voisin(src, tmp_path):
    root, outside = src
    assert not main._is_path_within_sources(str(outside / 'cle.txt'), 1)
    voisin = tmp_path / 'Media2'
    voisin.mkdir()
    assert not main._is_path_within_sources(str(voisin), 1)


def test_traversee_par_points_points(src):
    root, outside = src
    assert not main._is_path_within_sources(str(root / '..' / 'secret' / 'cle.txt'), 1)


@pytest.mark.skipif(os.name == 'nt', reason='liens symboliques non garantis sous Windows')
def test_lien_symbolique_vers_l_exterieur_refuse(src):
    root, outside = src
    (root / 'lien').symlink_to(outside)
    assert not main._is_path_within_sources(str(root / 'lien' / 'cle.txt'), 1)


@pytest.mark.skipif(os.name == 'nt', reason='liens symboliques non garantis sous Windows')
def test_lien_symbolique_interne_accepte(src):
    root, _ = src
    (root / 'sous').mkdir()
    (root / 'sous' / 'copie.stl').symlink_to(root / 'ok.stl')
    assert main._is_path_within_sources(str(root / 'sous' / 'copie.stl'), 1)


def test_octet_nul_refuse(src):
    root, _ = src
    assert not main._is_path_within_sources(str(root) + '/ok.stl\0/../../etc/passwd', 1)
    assert not main._is_path_within_sources(str(root) + '/../../etc/passwd\0', 1)


def test_chemin_reseau_dans_la_source(src):
    assert main._is_path_within_sources('//nas/share/3d/a/b.stl', 1)
    assert main._is_path_within_sources('\\\\NAS\\Share\\3D\\a\\b.stl', 1)


def test_chemin_reseau_remontee_refusee(src):
    assert not main._is_path_within_sources('//nas/share/3d/../prive/x.stl', 1)
    assert not main._is_path_within_sources('\\\\nas\\share\\3d\\..\\prive\\x.stl', 1)
    assert not main._is_path_within_sources('//nas/share/3dautre/x.stl', 1)


def test_chemin_reseau_n_accepte_pas_un_dossier_local(src):
    assert not main._is_path_within_sources('//autre/share/3d/x.stl', 1)


@pytest.mark.skipif(os.name == 'nt' or sys.platform == 'darwin', reason='systeme de fichiers insensible a la casse')
def test_casse_distincte_refusee_sous_linux(src):
    root, _ = src
    assert not main._is_path_within_sources(str(root).replace('Media', 'MEDIA') + '/ok.stl', 1)


def test_csp_report_only_desactive_par_defaut_et_active_par_variable(monkeypatch):
    monkeypatch.delenv('STELLIO_CSP_REPORT_ONLY', raising=False)
    c = main.app.test_client()
    assert 'Content-Security-Policy-Report-Only' not in c.get('/').headers
    monkeypatch.setenv('STELLIO_CSP_REPORT_ONLY', '1')
    h = main.app.test_client().get('/').headers
    assert 'unsafe-inline' not in h['Content-Security-Policy-Report-Only']
    assert 'report-uri /api/csp-report' in h['Content-Security-Policy-Report-Only']
    assert "'unsafe-inline'" in h['Content-Security-Policy']


def test_csp_report_exige_session_et_limite_le_journal(monkeypatch):
    c = main.app.test_client()
    assert c.post('/api/csp-report', data='{}').status_code == 401
    lignes = []
    monkeypatch.setattr(main.app_logger, 'info', lambda m, *a, **k: lignes.append(m))
    monkeypatch.setitem(main._csp_report_state, 'minute', 0)
    with c.session_transaction() as s:
        s['user_id'] = 1
    for _ in range(40):
        assert c.post('/api/csp-report', data='{"csp-report":{}}', content_type='application/csp-report').status_code == 204
    assert len([x for x in lignes if x.startswith('[CSP-REPORT]')]) == 30


def test_constraints_epingle_toutes_les_dependances():
    import subprocess
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    r = subprocess.run([sys.executable, os.path.join(root, 'tools', 'gen_constraints.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_workflows_securite_et_dependabot_presents():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for rel in ('.github/dependabot.yml', '.github/workflows/security.yml', '.github/workflows/sbom.yml'):
        assert os.path.isfile(os.path.join(root, rel)), rel
    sec = open(os.path.join(root, '.github/workflows/security.yml'), encoding='utf-8').read()
    assert 'pip-audit' in sec and '3.11' in sec
