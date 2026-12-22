"""Stellio — Réparation de maillage et convertisseur de formats 3D

Module séparé de main.py (même schéma que print_session.py) : main.py appelle `file_convert.init(globals())` une fois
toutes ses fonctions définies ; init() reçoit les services de main.py puis enregistre les routes.
Généré avec tools/split_module.py ; les tests importent ce module directement avec de faux services.
"""
import hashlib
import numpy as np

def _hl_md5(data=b''):
    try:
        return hashlib.md5(data, usedforsecurity=False)
    except TypeError:
        return hashlib.md5(data)  # nosec B324

import os
import shutil
import threading
import time
import uuid

_REQUIRED = (
    'CONVERT_SOURCE_FORMATS',
    '_load_mesh_for_conversion',
    'FuturesTimeoutError',
    'HAS_PYMESHFIX',
    'SUPPORTED_EXTENSIONS',
    'THUMBNAILS_DIR',
    'ThreadPoolExecutor',
    '_JobCancelled',
    '_convert_jobs',
    '_is_path_within_sources',
    '_journal_convert_results',
    '_purge_split_jobs',
    '_queue_thumb_task',
    '_split_jobs_lock',
    'app',
    'app_logger',
    'get_integrity_timeout',
    'invalidate_cache',
    'jsonify',
    'load_3mf_mesh',
    'load_model_mesh',
    'login_required',
    'mark_repair_attempted',
    'request',
    'session',
    'trimesh',
)
_OPTIONAL = ('pymeshfix', '_build_3mf_with_settings', )
_OVERRIDABLE = ('hashlib', 'os', 'shutil', 'threading', 'time', 'uuid', )

_MAIN = {}
pymeshfix = None
_build_3mf_with_settings = None
FuturesTimeoutError = None
HAS_PYMESHFIX = None
SUPPORTED_EXTENSIONS = None
CONVERT_SOURCE_FORMATS = None
_load_mesh_for_conversion = None
THUMBNAILS_DIR = None
ThreadPoolExecutor = None
_JobCancelled = None
_convert_jobs = None
_is_path_within_sources = None
_journal_convert_results = None
_purge_split_jobs = None
_queue_thumb_task = None
_split_jobs_lock = None
app = None
app_logger = None
get_integrity_timeout = None
invalidate_cache = None
jsonify = None
load_3mf_mesh = None
load_model_mesh = None
login_required = None
mark_repair_attempted = None
request = None
session = None
trimesh = None


_REPAIR_PRINTER_KEYS = ('printer_model', 'printer_settings_id', 'printer_variant', 'nozzle_diameter', 'curr_bed_type', 'printer_technology', 'printable_area')


def _repair_paint_code(state):
    if state < 3:
        return '%X' % (state << 2)
    return '%XC' % (state - 3)


def _repair_source_settings(path):
    """Réglages d'imprimante et couleurs de filaments du 3MF d'origine ({} si absents)."""
    import json
    import zipfile
    try:
        with zipfile.ZipFile(path) as zf:
            name = next((n for n in zf.namelist() if n.lower().endswith('project_settings.config')), None)
            if not name:
                return {}
            data = json.loads(zf.read(name).decode('utf-8', 'ignore'))
        out = {k: data[k] for k in _REPAIR_PRINTER_KEYS if k in data}
        for k in ('filament_colour', 'filament_type'):
            if k in data:
                out[k] = data[k]
        return out
    except Exception:
        return {}


def _transfer_face_rgb(src_v, src_f, src_rgb, v, f):
    """Couleur de chaque face réparée = couleur de la face d'origine dont le centre est le plus proche."""
    from scipy.spatial import cKDTree
    sc = np.asarray(src_v, dtype=float)[np.asarray(src_f)].mean(axis=1)
    dc = np.asarray(v, dtype=float)[np.asarray(f)].mean(axis=1)
    _d, idx = cKDTree(sc).query(dc)
    return np.asarray(src_rgb)[idx]


def _write_repaired_3mf(out_path, v, f, rgb, name, settings):
    """3MF d'un seul objet, un triangle par ligne ; si `rgb` est fourni : attribut paint_color par face et couleurs de filaments (16 au plus)."""
    import io
    import json
    import zipfile
    from xml.sax.saxutils import quoteattr
    v = np.asarray(v, dtype=float)
    f = np.asarray(f, dtype=np.int64).reshape(-1, 3)
    palette, states = [], None
    if rgb is not None and len(rgb) == len(f):
        arr = np.asarray(rgb, dtype=np.int64)[:, :3]
        uniq, inv, cnt = np.unique(arr, axis=0, return_inverse=True, return_counts=True)
        order = np.argsort(-cnt)
        palette = [tuple(int(x) for x in uniq[i]) for i in order[:16]]
        if len(palette) > 1:
            pal = np.asarray(palette, dtype=np.int64)
            d = ((uniq[:, None, :] - pal[None, :, :]) ** 2).sum(axis=2)
            states = (d.argmin(axis=1) + 1)[np.asarray(inv).reshape(-1)]
    verts = ''.join(f'<vertex x="{x:.6f}" y="{y:.6f}" z="{z:.6f}"/>' for x, y, z in v.tolist())
    if states is None:
        tris = '\n'.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f.tolist())
    else:
        tris = '\n'.join((f'<triangle v1="{a}" v2="{b}" v3="{c}" paint_color="{_repair_paint_code(s)}"/>' if s >= 2 else f'<triangle v1="{a}" v2="{b}" v3="{c}"/>')
                          for (a, b, c), s in zip(f.tolist(), states.tolist()))
    nm = quoteattr(name)
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
             'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" requiredextensions="">\n'
             '<metadata name="Application">Stellio</metadata>\n<metadata name="BambuStudio:3mfVersion">1</metadata>\n'
             f'<resources><object id="1" name={nm} type="model"><mesh><vertices>{verts}</vertices><triangles>{tris}</triangles></mesh></object></resources>\n'
             '<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 0 0 0" printable="1"/></build>\n</model>')
    config = ('<?xml version="1.0" encoding="UTF-8"?>\n<config><object id="1"><metadata key="name" value=' + nm + '/><metadata key="extruder" value="1"/></object>'
              '<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value=""/><metadata key="locked" value="false"/>'
              '<model_instance><metadata key="object_id" value="1"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="1"/></model_instance></plate></config>')
    content_types = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                     '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                     '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                     '<Default Extension="config" ContentType="text/xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    proj = {'from': 'project'}
    proj.update({k: val for k, val in (settings or {}).items() if k in _REPAIR_PRINTER_KEYS})
    if palette:
        proj['filament_colour'] = ['#%02X%02X%02X' % c for c in palette]
        proj['filament_type'] = ['PLA'] * len(palette)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('[Content_Types].xml', content_types)
        zf.writestr('_rels/.rels', rels)
        zf.writestr('3D/3dmodel.model', model)
        zf.writestr('Metadata/model_settings.config', config)
        zf.writestr('Metadata/project_settings.config', json.dumps(proj, indent=2))
    tmp = out_path + '.tmp'
    with open(tmp, 'wb') as fh:
        fh.write(buf.getvalue())
    os.replace(tmp, out_path)


def api_repair_file():
    data = request.json
    file_path = data.get('path')
    if not file_path or not os.path.exists(file_path):
        return jsonify({"error": "Fichier non trouvé"}), 404
    if not _is_path_within_sources(file_path, session['user_id']):
        app_logger.warning(f"[SECURITY] Tentative de réparation hors sources: {file_path}")
        return jsonify({"error": "Ce fichier n'appartient à aucune source configurée"}), 403

    def _load_mesh_to_repair():
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.3mf':
            return load_3mf_mesh(file_path, None, True, None)
        else:
            return load_model_mesh(file_path, ext)

    try:
        ext = os.path.splitext(file_path)[1].lower()
        load_timeout = get_integrity_timeout(file_path)
        _load_pool = ThreadPoolExecutor(max_workers=1)
        try:
            _load_future = _load_pool.submit(_load_mesh_to_repair)
            try:
                mesh = _load_future.result(timeout=load_timeout)
            except FuturesTimeoutError:
                return jsonify({"error": f"Délai dépassé lors de la lecture du fichier (>{load_timeout:.0f}s). "
                                          f"Le fichier semble valide mais le partage réseau est trop lent — "
                                          f"réessayez, ou copiez-le en local avant de le réparer."}), 504
        finally:
            _load_pool.shutdown(wait=False)

        src_rgb = None
        if isinstance(mesh, trimesh.Scene):
            geoms = [m for m in mesh.geometry.values() if hasattr(m, 'vertices') and len(m.vertices) > 0]
            if not geoms: return jsonify({"error": "Maillage vide"}), 400
            cols = [(getattr(m, 'metadata', None) or {}).get('stellio_face_rgb') for m in geoms]
            if all(c is not None and len(c) == len(m.faces) for c, m in zip(cols, geoms)):
                src_rgb = np.vstack(cols)
            mesh = trimesh.util.concatenate(geoms)
        else:
            src_rgb = (getattr(mesh, 'metadata', None) or {}).get('stellio_face_rgb')
            if src_rgb is not None and len(src_rgb) != len(mesh.faces):
                src_rgb = None
        src_v, src_f = np.asarray(mesh.vertices).copy(), np.asarray(mesh.faces).copy()

        def _winding_ok(m):
            try:
                return bool(m.is_winding_consistent)
            except Exception:
                return True

        was_watertight_initially = mesh.is_watertight
        before_stats = {
            "triangle_count": len(mesh.faces),
            "vertex_count": len(mesh.vertices),
            "watertight": was_watertight_initially,
            "file_size": os.path.getsize(file_path),
        }
        if was_watertight_initially and _winding_ok(mesh):
            return jsonify({"success": True, "message": "Déjà valide (watertight)"})

        backup_path = file_path + ".bak"
        if not os.path.exists(backup_path):
            shutil.copy2(file_path, backup_path)

        if was_watertight_initially:
            trimesh.repair.fix_winding(mesh)
            trimesh.repair.fix_normals(mesh, multibody=True)
        else:
            _repair_mesh_inplace(mesh)
            if not mesh.is_watertight:
                trimesh.repair.fix_winding(mesh)
                trimesh.repair.fill_holes(mesh)
                trimesh.repair.fix_normals(mesh)

            if not mesh.is_watertight and HAS_PYMESHFIX:
                try:
                    fixer = pymeshfix.MeshFix(mesh.vertices.copy(), mesh.faces.copy())
                    try:
                        fixer.repair(verbose=False)
                    except TypeError:
                        fixer.repair()
                    fx_v = getattr(fixer, 'v', None)
                    fx_f = getattr(fixer, 'f', None)
                    if fx_v is None:
                        fx_v, fx_f = getattr(fixer, 'points', None), getattr(fixer, 'faces', None)
                    if fx_v is not None and len(fx_v) > 0:
                        mesh = trimesh.Trimesh(vertices=np.asarray(fx_v), faces=np.asarray(fx_f).reshape(-1, 3), process=True)
                except Exception as e:
                    app_logger.warning(f"[Repair] Passe pymeshfix échouée pour {file_path}: {e}")

        still_broken = not (mesh.is_watertight and _winding_ok(mesh))
        after_stats = {
            "triangle_count": len(mesh.faces),
            "vertex_count": len(mesh.vertices),
            "watertight": mesh.is_watertight,
        }

        mark_repair_attempted(file_path)

        if ext in ['.stl', '.obj']:
            mesh.export(file_path, file_type=ext[1:])
        elif ext == '.3mf':
            new_rgb = None
            if src_rgb is not None:
                new_rgb = _transfer_face_rgb(src_v, src_f, src_rgb, mesh.vertices, mesh.faces)
            _write_repaired_3mf(file_path, mesh.vertices, mesh.faces, new_rgb, os.path.splitext(os.path.basename(file_path))[0], _repair_source_settings(backup_path))
        else:
            out_path = os.path.splitext(file_path)[0] + "_repaired.stl"
            mesh.export(out_path, file_type='stl')
            invalidate_cache()
            after_stats["file_size"] = os.path.getsize(out_path)
            if still_broken:
                return jsonify({
                    "success": True, "partial": True, "watertight": False,
                    "message": "Exporté en STL, mais le maillage présente encore des problèmes non résolus automatiquement (géométrie complexe non-manifold)",
                    "new_path": out_path, "before": before_stats, "after": after_stats,
                })
            return jsonify({"success": True, "watertight": True, "message": "Exporté en STL réparé (format original non supporté)", "new_path": out_path, "before": before_stats, "after": after_stats})

        invalidate_cache()
        after_stats["file_size"] = os.path.getsize(file_path)

        if still_broken:
            return jsonify({
                "success": True, "partial": True, "watertight": False,
                "message": "Réparation partielle : le maillage a été nettoyé mais présente encore des problèmes non résolus automatiquement (trous complexes ou géométrie non-manifold). Une sauvegarde a été conservée (.bak).",
                "before": before_stats, "after": after_stats,
            })

        return jsonify({"success": True, "watertight": True, "message": "Réparé avec succès", "before": before_stats, "after": after_stats})

    except Exception as e:
        if type(e).__name__ == 'ModelTooLargeError':
            app_logger.info(f"[Repair] Refusé : {e}")
            low = file_path.lower().endswith('.stl')
            return jsonify({"error": str(e) + (" Créez d'abord une version allégée du fichier." if low else ''), "code": "model_too_large", "lightenable": low}), 413
        app_logger.error(f"[Repair] Erreur: {e}")
        return jsonify({"error": f"Échec: {str(e)}"}), 500



CONVERT_TARGET_FORMATS = {
    'stl': ('stl', 'stl'), 'stl_ascii': ('stl_ascii', 'stl'), 'obj': ('obj', 'obj'), '3mf': ('3mf', '3mf'),
    'ply': ('ply', 'ply'), 'off': ('off', 'off'), 'glb': ('glb', 'glb'),
    'step': ('step', 'step'), 'stp': ('step', 'stp'),
}
STEP_EXTS = ('step', 'stp')


def _step_text(value, limit=60):
    """Chaîne ASCII sûre pour un champ STEP (apostrophes doublées, caractères non ASCII remplacés)."""
    txt = ''.join(c if 32 <= ord(c) < 127 else '_' for c in str(value))[:limit]
    return txt.replace("'", "''")


STEP_MAX_FACES = 200000


def _write_step_faceted(mesh, out_path, name):
    """Écrit un maillage en STEP (ISO 10303-21, AP214) : chaque triangle devient une face plane (ADVANCED_FACE + PLANE) d'un solide fermé
    (MANIFOLD_SOLID_BREP), avec des arêtes partagées entre faces voisines, comme le lit n'importe quel logiciel de CAO.
    Ce n'est PAS un solide paramétrique : pas de cylindres, de congés ni de cotes, seulement des facettes. Utilisable pour
    l'échange, la mesure et l'impression ; la modification de fonctions, elle, n'est pas possible."""
    import datetime
    verts = np.asarray(mesh.vertices, dtype=float)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    tri = verts[faces]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    area2 = np.linalg.norm(n, axis=1)
    keep = area2 > 1e-12
    faces, tri, n, area2 = faces[keep], tri[keep], n[keep], area2[keep]
    nf = len(faces)
    if nf == 0:
        raise ValueError("Maillage vide : rien à écrire en STEP")
    if nf > STEP_MAX_FACES:
        raise ValueError(f"Trop de facettes pour un STEP ({nf:,}; maximum {STEP_MAX_FACES:,}). Allégez d'abord le modèle.".replace(',', ' '))
    n = n / area2[:, None]
    ref = tri[:, 1] - tri[:, 0]
    ref = ref / np.linalg.norm(ref, axis=1)[:, None]

    used = np.unique(faces)
    vid = {int(v): i for i, v in enumerate(used.tolist())}
    nm = _step_text(name)
    stamp = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    nid = [100]

    def new_id():
        nid[0] += 1
        return nid[0] - 1

    def f(x):
        return f"{x:.6f}"

    def vec3(a):
        return f"({f(a[0])},{f(a[1])},{f(a[2])})"

    out = []
    pt_id, vx_id = {}, {}
    for v in used.tolist():
        p, q = new_id(), new_id()
        pt_id[v], vx_id[v] = p, q
        out.append(f"#{p}=CARTESIAN_POINT('',{vec3(verts[v])});\n#{q}=VERTEX_POINT('',#{p});\n")
    edges = {}

    def edge_for(a, b):
        key = (a, b) if a < b else (b, a)
        e = edges.get(key)
        if e is None:
            d = verts[key[1]] - verts[key[0]]
            ln = float(np.linalg.norm(d))
            dd, vv, ll, ec = new_id(), new_id(), new_id(), new_id()
            u = d / ln if ln > 0 else np.array([1.0, 0.0, 0.0])
            out.append(f"#{dd}=DIRECTION('',{vec3(u)});\n#{vv}=VECTOR('',#{dd},{f(ln)});\n"
                       f"#{ll}=LINE('',#{pt_id[key[0]]},#{vv});\n"
                       f"#{ec}=EDGE_CURVE('',#{vx_id[key[0]]},#{vx_id[key[1]]},#{ll},.T.);\n")
            e = edges[key] = ec
        return e, (a < b)

    face_ids = []
    for i in range(nf):
        a, b, c = (int(x) for x in faces[i])
        ents = []
        for (p, q) in ((a, b), (b, c), (c, a)):
            ec, fwd = edge_for(p, q)
            oe = new_id()
            out.append(f"#{oe}=ORIENTED_EDGE('',*,*,#{ec},{'.T.' if fwd else '.F.'});\n")
            ents.append(oe)
        dn, dr, ax, pl, lp, bd, fc = (new_id() for _ in range(7))
        out.append(f"#{dn}=DIRECTION('',{vec3(n[i])});\n#{dr}=DIRECTION('',{vec3(ref[i])});\n"
                   f"#{ax}=AXIS2_PLACEMENT_3D('',#{pt_id[a]},#{dn},#{dr});\n#{pl}=PLANE('',#{ax});\n"
                   f"#{lp}=EDGE_LOOP('',(" + ','.join(f"#{e}" for e in ents) + "));\n"
                   f"#{bd}=FACE_OUTER_BOUND('',#{lp},.T.);\n#{fc}=ADVANCED_FACE('',(#{bd}),#{pl},.T.);\n")
        face_ids.append(fc)
    shell, brep = new_id(), new_id()
    out.append(f"#{shell}=CLOSED_SHELL('',(" + ','.join(f"#{x}" for x in face_ids) + "));\n"
               f"#{brep}=MANIFOLD_SOLID_BREP('{nm}',#{shell});\n")

    with open(out_path, 'w', encoding='ascii', newline='\n') as o:
        o.write("ISO-10303-21;\nHEADER;\n")
        o.write("FILE_DESCRIPTION(('Stellio : maillage exporte en solide a facettes'),'2;1');\n")
        o.write(f"FILE_NAME('{nm}.step','{stamp}',('Stellio'),(''),'Stellio','Stellio','');\n")
        o.write("FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n")
        o.write("#1=APPLICATION_CONTEXT('core data for automotive mechanical design processes');\n")
        o.write("#2=APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#1);\n")
        o.write("#3=MECHANICAL_CONTEXT('none',#1,'mechanical');\n")
        o.write(f"#4=PRODUCT('{nm}','{nm}','',(#3));\n")
        o.write("#5=PRODUCT_RELATED_PRODUCT_CATEGORY('part','',(#4));\n")
        o.write("#6=PRODUCT_DEFINITION_FORMATION('','',#4);\n")
        o.write("#7=PRODUCT_DEFINITION_CONTEXT('part definition',#1,'design');\n")
        o.write("#8=PRODUCT_DEFINITION('design','',#6,#7);\n")
        o.write("#9=PRODUCT_DEFINITION_SHAPE('','',#8);\n")
        o.write("#10=SHAPE_DEFINITION_REPRESENTATION(#9,#11);\n")
        o.write(f"#11=ADVANCED_BREP_SHAPE_REPRESENTATION('',(#12,#{brep}),#20);\n")
        o.write("#12=AXIS2_PLACEMENT_3D('',#13,#14,#15);\n")
        o.write("#13=CARTESIAN_POINT('',(0.,0.,0.));\n#14=DIRECTION('',(0.,0.,1.));\n#15=DIRECTION('',(1.,0.,0.));\n")
        o.write("#20=(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#21)) GLOBAL_UNIT_ASSIGNED_CONTEXT((#22,#23,#24)) REPRESENTATION_CONTEXT('Stellio','3D'));\n")
        o.write("#21=UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-05),#22,'distance_accuracy_value','');\n")
        o.write("#22=(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.));\n")
        o.write("#23=(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.));\n")
        o.write("#24=(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT());\n")
        for k in range(0, len(out), 5000):
            o.write(''.join(out[k:k + 5000]))
        o.write("ENDSEC;\nEND-ISO-10303-21;\n")


CONVERT_UNIT_TO_MM = {
    'mm': 1.0,
    'cm': 10.0,
    'm': 1000.0,
    'in': 25.4,
    'ft': 304.8,
}

def _repair_mesh_inplace(mesh):
    repaired = {'normals': False, 'holes_filled': False, 'cleaned': False}
    try:
        mesh.merge_vertices()
    except Exception:
        pass
    try:
        trimesh.repair.fix_normals(mesh, multibody=True)
        repaired['normals'] = True
    except Exception:
        pass
    try:
        was_watertight = mesh.is_watertight
        trimesh.repair.fill_holes(mesh)
        repaired['holes_filled'] = (not was_watertight) and mesh.is_watertight
    except Exception:
        pass
    try:
        mesh.update_faces(mesh.nondegenerate_faces())
        mesh.update_faces(mesh.unique_faces())
        repaired['cleaned'] = True
    except Exception:
        pass
    return repaired


def _clean_embed(raw, user_id):
    """Réglages à embarquer dans un 3MF (imprimante, profil de réglages, matière, couleur) ; None si non demandés."""
    import re
    if not isinstance(raw, dict) or not raw.get('enabled'):
        return None
    colour = str(raw.get('filament_colour') or '').strip()
    return {
        'user_id': user_id,
        'printer_id': raw.get('printer_id') or None,
        'process_profile_id': str(raw.get('process_profile_id') or '').strip()[:120] or None,
        'material_type': str(raw.get('material_type') or '').strip()[:40] or None,
        'printer_profile_id': str(raw.get('printer_profile_id') or '').strip()[:120] or None,
        'template_path': str(raw.get('template_path') or '').strip()[:1024] or None,
        'filament_profile_id': str(raw.get('filament_profile_id') or '').strip()[:120] or None,
        'filament_colour': colour if re.fullmatch(r'#[0-9a-fA-F]{6}', colour) else None,
    }


def _export_3mf_with_settings(mesh, out_path, base_name, embed):
    """3MF avec les profils de Stellio embarqués ; à défaut de profil exploitable, 3MF classique et motif renvoyé."""
    import re
    import tempfile
    if _build_3mf_with_settings is None:
        mesh.export(out_path, file_type='3mf')
        return False, "fonction indisponible"
    tmp_dir = tempfile.mkdtemp(prefix='conv3mf_')
    try:
        stl_path = os.path.join(tmp_dir, (re.sub(r'[\\/:*?"<>|]+', '_', base_name) or 'modele') + '.stl')
        mesh.export(stl_path, file_type='stl')
        res = _build_3mf_with_settings(stl_path, out_path, embed['user_id'], printer_id=embed['printer_id'],
                                       process_profile_id=embed['process_profile_id'], material_type=embed['material_type'],
                                       filament_colour=embed['filament_colour'], printer_profile_id=embed.get('printer_profile_id'),
                                       filament_profile_id=embed.get('filament_profile_id'), template_path=embed.get('template_path'))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
    if res.get('ok'):
        return True, res.get('note') or ''
    mesh.export(out_path, file_type='3mf')
    return False, res.get('note') or ''


def _convert_single_file(file_path, target_format, delete_original, repair=False, source_unit='mm', embed=None):
    target_format = (target_format or '').lower().lstrip('.')
    if target_format not in CONVERT_TARGET_FORMATS:
        return {"success": False, "path": file_path, "error": "Format de sortie non supporté"}

    if not file_path or not os.path.exists(file_path):
        return {"success": False, "path": file_path, "error": "Fichier non trouvé"}

    src_ext = os.path.splitext(file_path)[1].lower().lstrip('.')
    if src_ext not in CONVERT_SOURCE_FORMATS:
        return {"success": False, "path": file_path, "error": "Format d'entrée non supporté"}
    export_type, target_ext = CONVERT_TARGET_FORMATS[target_format]
    if src_ext == target_ext and target_format != 'stl_ascii':
        return {"success": False, "path": file_path, "error": "Le fichier est déjà dans ce format"}
    if src_ext in STEP_EXTS and target_ext in STEP_EXTS:
        return {"success": False, "path": file_path, "error": "Le fichier est déjà au format STEP (renommez simplement l'extension)"}

    try:
        mesh = _load_mesh_for_conversion(file_path)

        repaired_info = None
        if repair:
            repaired_info = _repair_mesh_inplace(mesh)

        scale_factor = CONVERT_UNIT_TO_MM.get((source_unit or 'mm').lower(), 1.0)
        if scale_factor != 1.0:
            mesh.apply_scale(scale_factor)

        base_dir = os.path.dirname(file_path)
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        out_path = os.path.join(base_dir, f"{base_name}.{target_ext}")

        counter = 1
        while os.path.exists(out_path):
            out_path = os.path.join(base_dir, f"{base_name} ({counter}).{target_ext}")
            counter += 1

        settings_applied, settings_note = None, ''
        if export_type == 'step':
            _write_step_faceted(mesh, out_path, base_name)
        elif target_format == '3mf' and embed:
            settings_applied, settings_note = _export_3mf_with_settings(mesh, out_path, base_name, embed)
        else:
            mesh.export(out_path, file_type=export_type)

        original_size = os.path.getsize(file_path)
        new_size = os.path.getsize(out_path) if os.path.exists(out_path) else 0
        size_reduction_pct = round((1 - new_size / original_size) * 100, 1) if original_size > 0 else 0

        deleted_original = False
        if delete_original:
            try:
                os.remove(file_path)
                deleted_original = True
                normalized_old = file_path.replace('\\', '/')
                old_thumb = os.path.join(THUMBNAILS_DIR, _hl_md5(normalized_old.encode()).hexdigest() + '.webp')
                if os.path.exists(old_thumb):
                    os.remove(old_thumb)
            except Exception as e:
                app_logger.warning(f"[Convert] Suppression de l'original impossible pour {os.path.basename(file_path)}: {e}")

        invalidate_cache()

        normalized_new = out_path.replace('\\', '/')
        new_thumb_path = os.path.join(THUMBNAILS_DIR, _hl_md5(normalized_new.encode()).hexdigest() + '.webp')
        _queue_thumb_task(out_path, new_thumb_path, priority='high')

        app_logger.info(
            f"[CONVERT] {os.path.basename(file_path)} → {os.path.basename(out_path)} "
            f"(original {'supprimé' if deleted_original else 'conservé'}"
            f"{', réparé' if repair else ''}"
            f"{f', échelle x{scale_factor}' if scale_factor != 1.0 else ''})"
        )
        return {
            "success": True, "path": file_path, "new_path": out_path,
            "deleted_original": deleted_original,
            "original_size": original_size, "new_size": new_size,
            "size_reduction_pct": size_reduction_pct,
            "repaired": repaired_info,
            "settings_applied": settings_applied, "settings_note": settings_note,
        }

    except Exception as e:
        app_logger.error(f"[Convert] Erreur pour {os.path.basename(file_path)}: {e}")
        return {"success": False, "path": file_path, "error": f"Échec de la conversion : {str(e)}"}

def api_convert_file():
    data = request.json or {}
    file_path = data.get('path')
    target_format = data.get('target_format')
    delete_original = bool(data.get('delete_original', False))
    repair = bool(data.get('repair', False))
    source_unit = data.get('source_unit', 'mm')
    embed = _clean_embed(data.get('embed_settings'), session['user_id'])

    if not file_path or not _is_path_within_sources(file_path, session['user_id']):
        app_logger.warning(f"[SECURITY] Tentative de conversion hors sources: {file_path}")
        return jsonify({"error": "Ce fichier n'appartient à aucune source configurée"}), 403

    result = _convert_single_file(file_path, target_format, delete_original, repair=repair, source_unit=source_unit, embed=embed)
    if result.get('success'):
        return jsonify(result)
    return jsonify({"error": result.get('error', 'Échec de la conversion')}), 400

def api_convert_file_batch():
    data = request.json or {}
    paths = data.get('paths')
    target_format = data.get('target_format')
    delete_original = bool(data.get('delete_original', False))
    repair = bool(data.get('repair', False))
    source_unit = data.get('source_unit', 'mm')
    embed = _clean_embed(data.get('embed_settings'), session['user_id'])

    if not paths or not isinstance(paths, list):
        return jsonify({"error": "Liste de chemins requise"}), 400

    for p in paths:
        if not _is_path_within_sources(p, session['user_id']):
            app_logger.warning(f"[SECURITY] Tentative de conversion batch hors sources: {p}")
            return jsonify({"error": "Un ou plusieurs fichiers n'appartiennent à aucune source configurée"}), 403

    if data.get('async'):
        _purge_split_jobs()
        job_id = uuid.uuid4().hex
        job = {'state': 'running', 'user_id': session['user_id'], 'done': 0, 'current': 1, 'total': len(paths),
               'results': [], 'converted': 0, 'error': None, 'finished': None}
        with _split_jobs_lock:
            _convert_jobs[job_id] = job

        def _run_convert_job():
            try:
                for idx, p in enumerate(paths, start=1):
                    with _split_jobs_lock:
                        if job.get('cancel'):
                            raise _JobCancelled()
                        job['current'] = idx
                    r = _convert_single_file(p, target_format, delete_original, repair=repair, source_unit=source_unit, embed=embed)
                    _journal_convert_results([r], user_id=job['user_id'])
                    with _split_jobs_lock:
                        job['results'].append(r)
                        job['done'] = idx
                        if r.get('success'):
                            job['converted'] += 1
                app_logger.info(f"[CONVERT-BATCH] {job['converted']}/{len(paths)} fichier(s) converti(s) avec succès")
                with _split_jobs_lock:
                    job['state'] = 'done'
            except _JobCancelled:
                app_logger.info(f"[CONVERT-BATCH] Annulée par l'utilisateur après {job['done']}/{len(paths)} fichier(s)")
                with _split_jobs_lock:
                    job['state'] = 'cancelled'
            except Exception as e:
                app_logger.error(f"[CONVERT-BATCH] {e}")
                with _split_jobs_lock:
                    job['state'] = 'error'
                    job['error'] = "Une erreur interne est survenue lors de la conversion"
            finally:
                with _split_jobs_lock:
                    job['finished'] = time.time()

        threading.Thread(target=_run_convert_job, daemon=True, name='convert-batch').start()
        return jsonify({"job_id": job_id, "total": len(paths)}), 202

    results = [_convert_single_file(p, target_format, delete_original, repair=repair, source_unit=source_unit, embed=embed) for p in paths]
    _journal_convert_results(results)
    succeeded = sum(1 for r in results if r.get('success'))
    app_logger.info(f"[CONVERT-BATCH] {succeeded}/{len(results)} fichier(s) converti(s) avec succès")
    return jsonify({"success": True, "results": results, "converted": succeeded, "total": len(results)})

def api_convert_file_batch_status(job_id):
    with _split_jobs_lock:
        job = _convert_jobs.get(job_id)
        if not job or job.get('user_id') != session['user_id']:
            return jsonify({"error": "Tâche introuvable"}), 404
        out = {k: job.get(k) for k in ('state', 'done', 'current', 'total', 'converted', 'error')}
        if job.get('state') != 'running':
            out['results'] = list(job.get('results') or [])
    return jsonify(out)

def api_convert_file_batch_cancel(job_id):
    """Arrête la conversion en lot après le fichier en cours ; les fichiers déjà convertis restent."""
    with _split_jobs_lock:
        job = _convert_jobs.get(job_id)
        if not job or job.get('user_id') != session['user_id']:
            return jsonify({"error": "Tâche introuvable"}), 404
        if job.get('state') == 'running':
            job['cancel'] = True
    return jsonify({"success": True})


_ROUTES = (
    ('/api/files/repair', ['POST'], 'api_repair_file', ('login_required', )),
    ('/api/files/convert', ['POST'], 'api_convert_file', ('login_required', )),
    ('/api/files/convert-batch', ['POST'], 'api_convert_file_batch', ('login_required', )),
    ('/api/files/convert-batch/<job_id>', ['GET'], 'api_convert_file_batch_status', ('login_required', )),
    ('/api/files/convert-batch/<job_id>/cancel', ['POST'], 'api_convert_file_batch_cancel', ('login_required', )),
)


def init(ns, routes=True):
    """Reçoit les services de main.py (dict des globals) et enregistre les routes Flask."""
    g = globals()
    g['_MAIN'] = ns
    missing = [n for n in _REQUIRED if n not in ns]
    if missing:
        raise RuntimeError(f"file_convert.init : services manquants : {missing}")
    for n in _REQUIRED + _OPTIONAL + _OVERRIDABLE:
        if n in ns:
            g[n] = ns[n]
    if routes:
        for rule, methods, fname, decos in _ROUTES:
            view = g[fname]
            for d in reversed(decos):
                view = eval(d, g)(view)
            g['app'].add_url_rule(rule, endpoint=fname, view_func=view, methods=methods)
    return {}
