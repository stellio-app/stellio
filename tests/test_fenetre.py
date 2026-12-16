import ast, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ["fr", "en", "de", "es", "pt", "it", "zh", "ja"]


def test_fenetre_integree_repli_explique():
    import ast
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    tree = ast.parse(src)
    names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    assert {'_webview2_runtime_version', '_tell_window_fallback'} <= names
    assert 'os._exit(0)\n                _tell_window_fallback()' in src
    d = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == '_WINDOW_FALLBACK_TEXT')
    assert {k.value for k in d.value.keys} == set(LANGS)
    p = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "_WINDOW_FALLBACK_PRESENT")
    assert {k.value for k in p.value.keys} == set(LANGS)


def test_fenetre_de_secours_mode_application():
    src = (pathlib.Path(__file__).resolve().parent.parent / 'main.py').read_text(encoding='utf-8')
    assert 'def _open_app_window_fallback(' in src and 'def _find_chromium_app_browser(' in src
    assert '--app={url}' in src and "'appwin'" in src
    i = src.index('if _open_app_window_fallback(')
    assert 'os._exit(0)' in src[i:i + 600] and 'webbrowser.open' in src[i:i + 900]


import re


def test_sosprint_questions_sans_limite():
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    helpers = (ROOT / 'modules' / 'sosprint_helpers.py').read_text(encoding='utf-8')
    assert 'SOSPRINT_SOFT_QUESTIONS' not in src and 'SOSPRINT_SOFT_QUESTIONS' not in helpers
    assert re.search(r'SOSPRINT_HARD_MAX_QUESTIONS = (\d+)', helpers) and int(re.search(r'SOSPRINT_HARD_MAX_QUESTIONS = (\d+)', helpers).group(1)) >= 500
    assert 'NEW_CAUSES:' in src and 'failed_attempts' in src
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert js.count('failed_attempts: sosprintFailedAttempts') == 3 and 'sosprintFailedAttempts += 1' in js


def test_sosprint_vitesses_profil_et_prompt():
    import json as _json
    root = pathlib.Path(__file__).resolve().parent.parent
    helpers = (root / 'modules' / 'sosprint_helpers.py').read_text(encoding='utf-8')
    imp = (root / 'modules' / 'slicer_import.py').read_text(encoding='utf-8')
    js = (root / 'interface' / 'script.js').read_text(encoding='utf-8')
    html = (root / 'interface' / 'index.html').read_text(encoding='utf-8')
    new = ('outer_wall_speed', 'inner_wall_speed', 'infill_speed', 'travel_speed')
    for k in new:
        assert f"'{k}'" in helpers and f'"{k}"' in imp and f"'{k}'" in js and f'id="sosprint-set-{k}"' in html
        for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
            assert f'sosprint.set_{k}' in _json.loads((root / 'languages' / f'{l}.json').read_text(encoding='utf-8'))
    assert 'speeds_v' in imp and 'SOSPRINT_SPEED_RULE_ASK' in helpers and 'SOSPRINT_SPEED_RULE_USE' in helpers


def test_sosprint_bloc_reglages_vitesses():
    import importlib
    h = importlib.import_module('modules.sosprint_helpers')
    vide = h._sosprint_settings_block({})
    assert 'ASK the user' in vide
    avec = h._sosprint_settings_block({'print_speed': 80, 'travel_speed': 200, 'outer_wall_speed': 40})
    assert 'Travel speed: 200 mm/s' in avec and 'Outer wall speed: 40 mm/s' in avec and 'Take the speeds into account' in avec
    sans = h._sosprint_settings_block({'nozzle_temp': 210})
    assert 'ASK the user' in sans


def test_sosprint_multicolore_tour_de_purge():
    import importlib, json as _json
    root = pathlib.Path(__file__).resolve().parent.parent
    h = importlib.import_module('modules.sosprint_helpers')
    for s in ({}, {'print_speed': 60}):
        b = h._sosprint_settings_block(s)
        assert 'purge / prime / wipe tower' in b and 'multicolor' in b.lower()
    assert 'Purge / prime tower width: 35 mm' in h._sosprint_settings_block({'prime_tower_width': 35})
    assert 'id="sosprint-set-prime_tower_width"' in (root / 'interface' / 'index.html').read_text(encoding='utf-8')
    assert "'prime_tower_width'" in (root / 'interface' / 'script.js').read_text(encoding='utf-8')
    for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        assert 'sosprint.set_prime_tower_width' in _json.loads((root / 'languages' / f'{l}.json').read_text(encoding='utf-8'))


def test_sosprint_hypotheses_avec_probabilite():
    import importlib
    root = pathlib.Path(__file__).resolve().parent.parent
    h = importlib.import_module('modules.sosprint_helpers')
    bloc = "- Buse trop basse | 55 % | Vérifier le Z-offset\n- Plateau sale | 30 | Nettoyer à l'IPA\n2. Humidité | ~15% |\n- Sans détail"
    hyp = h._sosprint_parse_hypotheses(bloc)
    assert [x['cause'] for x in hyp] == ['Buse trop basse', 'Plateau sale', 'Humidité', 'Sans détail']
    assert [x['pct'] for x in hyp] == [55, 30, 15, None] and hyp[0]['why'] == 'Vérifier le Z-offset'
    assert h._sosprint_parse_causes(bloc)[0] == 'Buse trop basse'
    src = (root / 'main.py').read_text(encoding='utf-8')
    assert src.count('"hypotheses": hypotheses') == 3 and 'LIKELIHOOD:' in src
    js = (root / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert js.count('mergeSosprintHypotheses(data);') == 4 and 'sosprint-pct' in js
    assert '.sosprint-pct' in (root / 'interface' / 'style.css').read_text(encoding='utf-8')


def test_sosprint_avertissement_ia_pas_fiable():
    import json as _json
    root = pathlib.Path(__file__).resolve().parent.parent
    html = (root / 'interface' / 'index.html').read_text(encoding='utf-8')
    assert html.count('data-i18n="sosprint.ai_warning"') == 2
    for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        assert _json.loads((root / 'languages' / f'{l}.json').read_text(encoding='utf-8')).get('sosprint.ai_warning')
        assert '⚠️' in (root / 'docs' / 'wiki' / 'src' / f'{l}.md').read_text(encoding='utf-8')
    assert '.sosprint-ai-warning' in (root / 'interface' / 'style.css').read_text(encoding='utf-8')


def test_avertissement_ia_pas_fiable():
    root = pathlib.Path(__file__).resolve().parent.parent
    html = (root / 'interface' / 'index.html').read_text(encoding='utf-8')
    assert html.count('data-i18n="sosprint.ai_warning"') == 2
    for f in ['README.md'] + [f'docs/readme/README_{l}.md' for l in ('fr', 'de', 'es', 'pt', 'it', 'zh', 'ja')]:
        txt = (root / f).read_text(encoding='utf-8').split('### 🤖', 1)[1][:700]
        assert '⚠️' in txt, f
    for l in ('fr', 'en', 'de', 'es', 'pt', 'it', 'zh', 'ja'):
        wiki = (root / 'docs' / 'wiki' / 'src' / f'{l}.md').read_text(encoding='utf-8')
        assert wiki.count('> ⚠️') >= 2, l


def _load_sosprint_env(db):
    import sqlite3, threading, logging, datetime
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    tree = ast.parse(src)
    want = {'_sosprint_status_with_timeout', '_sosprint_printer_env_block'}
    nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in want]
    nodes += [n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == '_SOSPRINT_CFG_SKIP']
    mod = ast.Module(body=nodes, type_ignores=[])
    ns = {'threading': threading, 'app_logger': logging.getLogger('t'), 'get_db': lambda: db, 'json': __import__('json'),
          'parse_printer_config': lambda r: dict(r, config={'model': 'Ender 3', 'api_key': 'x', 'port': '7125', 'nozzle_diameter': '0.4'}),
          '_serialize_maintenance_task': lambda t, h: {'name': t['name'], 'due': True, 'hours_since_reset': 300.0, 'interval_hours': 200, 'days_since_reset': None, 'interval_days': None},
          '_printer_status_cached': lambda p, ttl=5.0: {'status': 'idle', 'temps': {'extruder': {'current': 24, 'target': 0}, 'bed': {'current': 23, 'target': 0}}, 'ams': [{'id': '0', 'material': 'PLA', 'remaining_g': 410}]}}
    exec(compile(mod, 'main_part', 'exec'), ns)
    return ns


def test_sosprint_environnement_imprimante():
    import sqlite3
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.executescript("""
    CREATE TABLE printers (id INTEGER PRIMARY KEY, user_id INT, name TEXT, type TEXT, ip TEXT, api_key TEXT, config TEXT, brand TEXT, total_print_hours REAL);
    CREATE TABLE printer_maintenance_tasks (id INTEGER PRIMARY KEY, printer_id INT, user_id INT, name TEXT, interval_hours REAL, interval_days REAL, hours_at_last_reset REAL, last_reset_at TEXT);
    CREATE TABLE printer_parts (id INTEGER PRIMARY KEY, user_id INT, printer_id INT, name TEXT, category TEXT, stock_qty INT, notes TEXT);
    CREATE TABLE print_jobs (id INTEGER PRIMARY KEY, user_id INT, printer_id INT, part TEXT, material TEXT, status TEXT, scrap INT, quantity INT, qty_done INT, created_at TEXT);
    CREATE TABLE spool_drying_log (id INTEGER PRIMARY KEY, user_id INT, material TEXT, source_label TEXT, kind TEXT, event_at TEXT, temp_c REAL, duration_h REAL, humidity_pct REAL);
    INSERT INTO printers VALUES (1, 7, 'Ender', 'klipper', '1.2.3.4', 'SECRET', '{}', 'Creality', 812.0);
    INSERT INTO printer_maintenance_tasks VALUES (1, 1, 7, 'Nozzle', 200, NULL, 0, '2026-01-01');
    INSERT INTO print_jobs VALUES (1, 7, 1, 'piece', 'PETG', 'done', 2, 5, 3, datetime('now'));
    """)
    ns = _load_sosprint_env(db)
    out = ns['_sosprint_printer_env_block'](1, 7, 'PETG')
    assert 'Creality' in out and '812 h' in out and 'OVERDUE' in out and 'Nozzle' in out
    assert 'model=Ender 3' in out and 'nozzle_diameter=0.4' in out and 'SECRET' not in out and 'api_key' not in out and '7125' in out
    assert '2 scrapped' in out and 'No drying or storage-humidity record exists for PETG' in out
    assert 'Live state right now: idle' in out and '410 g left' in out
    assert ns['_sosprint_printer_env_block'](9, 7, 'PETG') == '' and ns['_sosprint_printer_env_block'](None, 7) == ''
    assert ns['_sosprint_printer_env_block'](1, 8, 'PETG') == ''


def test_sosprint_questions_jamais_repetees():
    import importlib
    h = importlib.import_module('modules.sosprint_helpers')
    asked = ["Le filament a-t-il été séché avant l'impression ?", "Quelle est la température de la buse ?"]
    assert h._sosprint_is_repeat("Avez-vous séché le filament avant d'imprimer ?", asked)
    assert h._sosprint_is_repeat("Quelle température de buse utilisez-vous ?", asked)
    assert not h._sosprint_is_repeat("Le plateau est-il propre ?", asked)
    assert not h._sosprint_is_repeat("La buse est-elle bouchée ?", asked)
    assert h._sosprint_clean_question('1) "Is the bed clean? And the nozzle?"') == 'Is the bed clean?'
    assert 'ONE question' in h.SOSPRINT_QUESTION_RULES and 'Never ask the same thing twice' in h.SOSPRINT_QUESTION_RULES


def test_sosprint_boucle_anti_repetition_dans_la_route():
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    a = src.index('def api_ollama_sos_print_next_question')
    body = src[a:src.index('def _prepare_sosprint_photo_b64')]
    for needle in ('_sosprint_asked_questions(qa_history', '_sosprint_is_repeat(q_try, asked_all + rejected)', 'asked_block', 'SOSPRINT_QUESTION_RULES',
                   "replace('STATUS: QUESTION', 'STATUS: DONE'", 'not _sosprint_is_repeat(question, asked_all)'):
        assert needle in body


def _synthetic_gcode():
    import math
    out = ['; generated by OrcaSlicer 2.1.1', 'M140 S60', 'M190 S60', 'M109 S215', 'G90', 'M83', 'G28', 'G29']
    x = y = 0.0
    for layer in range(12):
        out += [';LAYER_CHANGE', f'G1 Z{0.2 + 0.2 * layer:.2f} F600']
        if layer == 1:
            out.append('M106 S255')
        for feat, speed, k in (('Outer wall', 60, 0.04), ('Sparse infill', 150, 0.045)):
            out.append(f';TYPE:{feat}')
            for px, py in ((50, 50), (100, 50), (100, 100), (50, 100), (50, 50)):
                d = math.hypot(px - x, py - y)
                out.append(f'G1 X{px} Y{py} E{d * k:.4f} F{speed * 60}')
                x, y = px, py
        out += ['G1 E-0.8 F1800', 'G1 X20 Y20 F9000', 'G1 E0.8 F1800']
        x = y = 20.0
    out += ['M107', '; filament_type = PETG', '; filament_diameter = 1.75']
    return '\n'.join(out).encode()


def test_gcode_diag_mesures_reelles():
    import importlib, io
    g = importlib.import_module('modules._gcode_diag')
    a = g.analyze_gcode(io.BytesIO(_synthetic_gcode()))
    assert a['layers'] == 12 and a['slicer'].startswith('OrcaSlicer') and a['nozzle_temp'] == 215 and a['bed_temp'] == 60
    assert a['layer_height'] == 0.2 and a['first_layer_height'] == 0.2
    assert a['speed_mm_s']['outer_wall'] == 60 and a['speed_mm_s']['infill'] == 150
    assert a['flow_mm3_s_peak'] == 16.2 and a['flow_peak_feature'] == 'Sparse infill'
    assert a['fan_first_on_layer'] == 1 and a['fan_max_pct'] == 100
    assert a['retractions'] == 12 and a['retraction_mm'] == 0.8 and a['retraction_speed'] == 30
    s = g.settings_from_analysis(a)
    assert s['nozzle_temp'] == 215 and s['retraction_distance'] == 0.8 and s['fan_speed'] == 100
    assert g.analyze_gcode(io.BytesIO(b'hello\nworld\n'))['layers'] == 0


def test_gcode_bloc_diagnostic_et_observations():
    import importlib, io
    g = importlib.import_module('modules._gcode_diag')
    h = importlib.import_module('modules.sosprint_helpers')
    a = h._sosprint_clean_gcode_analysis(dict(g.analyze_gcode(io.BytesIO(_synthetic_gcode())), filename='x.gcode', evil='<script>'))
    assert 'evil' not in a and a['filename'] == 'x.gcode'
    block = h._sosprint_gcode_block(a, 'PETG')
    assert 'measured on the real file' in block and 'peak 16.2' in block and 'retraction' in block and 'Cross-check' in block
    assert 'peak volumetric flow 16.2' in block
    assert h._sosprint_gcode_block({}, 'PLA') == '' and h._sosprint_gcode_block('pas du json', 'PLA') == ''
    chaud = dict(a, nozzle_temp=300)
    assert 'ABOVE the usual' in h._sosprint_gcode_block(chaud, 'PETG')


def test_gcode_route_et_prompts_branches():
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    assert "'/api/sos-print/gcode/analyze'" in src and 'gcode_analysis TEXT' in src
    for fn in ('api_ollama_sos_print_questions', 'api_ollama_sos_print_next_question', 'api_ollama_sos_print'):
        a = src.index(f'def {fn}(')
        assert '{gcode_block}' in src[a:a + 14000], fn
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert 'gcode_analysis: sosprintGcodeAnalysis' in js and 'setSosprintGcode(conv.gcode_analysis)' in js
    html = (ROOT / 'interface' / 'index.html').read_text(encoding='utf-8')
    assert 'id="sosprint-gcode-input"' in html
    import json as _j
    for l in LANGS:
        d = _j.loads((ROOT / 'languages' / f'{l}.json').read_text(encoding='utf-8'))
        assert all(f'sosprint.gcode_{k}' in d for k in ('label', 'add', 'hint', 'analyzing', 'error', 'remove', 'partial', 's_layers', 's_nozzle', 's_bed', 's_flow', 's_fan', 's_retract'))


def _run_next_question(qa_history, replies, failed_attempts=0):
    import ast, logging, json as _j, importlib
    from flask import Flask, request, session, jsonify
    h = importlib.import_module('modules.sosprint_helpers')
    tree = ast.parse((ROOT / 'main.py').read_text(encoding='utf-8'))
    node = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'api_ollama_sos_print_next_question'][0]
    node.decorator_list = []
    calls = []
    it = iter(replies)

    def call_ai(prompt, system=None, num_predict=0, temperature=0):
        calls.append(prompt)
        return next(it), 'stub'

    class AIDisabledError(Exception):
        pass
    ns = dict(request=request, session=session, jsonify=jsonify, json=_j, _call_ai=call_ai, get_user_lang=lambda: 'fr', LANG_NAMES={'fr': 'français'},
              _material_ref_block=lambda m: '', _sosprint_conversation_settings_block=lambda c: '', _sosprint_settings_block=lambda s: '',
              _sosprint_add_message=lambda *a, **k: None, _sosprint_touch_conversation=lambda *a, **k: None, _sosprint_get_conversation=lambda *a: (None, []),
              app_logger=logging.getLogger('x'), AIDisabledError=AIDisabledError, SOSPRINT_HARD_MAX_QUESTIONS=1000, _sosprint_printer_env_block=lambda *a: '',
              _sosprint_conversation_gcode_block=lambda *a: '', SOSPRINT_QUESTION_RULES=h.SOSPRINT_QUESTION_RULES)
    for name in ('_sosprint_section', '_sosprint_parse_hypotheses', '_sosprint_parse_eliminated', '_sosprint_asked_questions', '_sosprint_clean_question', '_sosprint_is_repeat'):
        ns[name] = getattr(h, name)
    exec(compile(ast.Module(body=[node], type_ignores=[]), 'm', 'exec'), ns)
    app = Flask('t')
    app.secret_key = 'x'
    with app.test_request_context('/', method='POST', json={'material': 'PLA', 'description': 'stringing', 'candidate_causes': ['Humidité', 'Buse'],
                                                            'qa_history': qa_history, 'failed_attempts': failed_attempts}):
        session['user_id'] = 1
        r = ns['api_ollama_sos_print_next_question']()
        r = r[0] if isinstance(r, tuple) else r
        return r.get_json(), calls


_QA = [{'question': f'Question {c} sur un sujet {c}unique ?', 'answer': 'oui'} for c in ('alpha', 'bravo', 'charlie', 'delta', 'echo', 'foxtrot', 'golf')]
_Q_REPLY = "STATUS: QUESTION\nELIMINATED: none\nNEW_CAUSES: none\nLIKELIHOOD:\n- Humidité | {p} | sécher\n- Buse | 20 | bouchon\nQUESTION: Le plateau est-il parfaitement propre ?"
_D_REPLY = "STATUS: DONE\nELIMINATED: none\nLIKELIHOOD:\n- Humidité | 70 | sécher le filament\n- Buse | 20 | bouchon"


def test_sosprint_propose_une_solution_apres_plusieurs_questions():
    r, calls = _run_next_question(_QA[:4], [_D_REPLY])
    assert r['status'] == 'done' and len(calls) == 1 and 'conclude now with STATUS: DONE' in calls[0]
    assert r['hypotheses'][0]['cause'] == 'Humidité'
    r, calls = _run_next_question(_QA[:4], [_Q_REPLY.format(p=30)])
    assert r['status'] == 'done' and len(calls) == 1
    r, calls = _run_next_question(_QA[:3], [_Q_REPLY.format(p=70), _D_REPLY])
    assert r['status'] == 'done' and len(calls) == 2 and 'already clearly leads' in calls[1]
    r, calls = _run_next_question(_QA[:3], [_Q_REPLY.format(p=40)])
    assert r['status'] == 'question' and len(calls) == 1
    r, calls = _run_next_question(_QA[:1], [_Q_REPLY.format(p=80)])
    assert r['status'] == 'question' and len(calls) == 1
    r, calls = _run_next_question(_QA[:5], [_Q_REPLY.format(p=40)], failed_attempts=1)
    assert r['status'] == 'question' and 'Do NOT conclude' in calls[0]
    r, calls = _run_next_question(_QA[:7], [_D_REPLY], failed_attempts=1)
    assert r['status'] == 'done' and 'already tried 1 fix' in calls[0]


def test_metadonnees_chemin_complet():
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert 'meta-path-toggle' in js and 'meta-path-copy' in js and 'class="meta-path-short" title="${escapeHtml(f.path)}"' in js
    import json as _j
    for l in LANGS:
        d = _j.loads((ROOT / 'languages' / f'{l}.json').read_text(encoding='utf-8'))
        assert all(f'modal.metadata_{k}' in d for k in ('show_path', 'hide_path', 'copy_path', 'path_copied'))


def test_sosprint_machine_fermee_sans_questions_ambiantes():
    import sys
    sys.path.insert(0, str(ROOT))
    from modules.sosprint_helpers import _sosprint_enclosure_state as st, _sosprint_is_env_question as env
    assert st('Ma X1C', 'Bambu Lab', {}) == 'closed'
    assert st('Voron 2.4', '', {}) == 'closed'
    assert st('Ender 3', 'Creality', {}) == ''
    assert st('Ender 3', '', {}, chamber_sensor=True) == 'closed'
    assert st('Ender 3', '', {'enclosure': 'oui'}) == 'closed'
    assert st('X1C', '', {'enclosed': False}) == 'open'
    for q in ("Quelle est la température ambiante de la pièce ?", "Y a-t-il des courants d'air près de l'imprimante ?",
              "Is there a draft near the printer?", "Was ist die Raumtemperatur?", "Le caisson de l'imprimante est-il fermé ?"):
        assert env(q), q
    for q in ("La buse a-t-elle été changée récemment ?", "Le filament a-t-il été séché ?", "Le plateau est-il propre ?"):
        assert not env(q), q
    src = (ROOT / 'main.py').read_text(encoding='utf-8')
    assert src.count("enclosed_machine and _sosprint_is_env_question") >= 2 and "NEVER ask about them" in src


def test_case_machine_fermee_dans_le_formulaire_imprimante():
    import sys, json as _j
    sys.path.insert(0, str(ROOT))
    from modules.print_session import _v104_apply_config
    assert _v104_apply_config({}, {'enclosed': True}) == {'enclosed': True}
    assert 'enclosed' not in _v104_apply_config({'enclosed': True}, {})
    html = (ROOT / 'interface' / 'index.html').read_text(encoding='utf-8')
    js = (ROOT / 'interface' / 'script.js').read_text(encoding='utf-8')
    assert 'id="printer-enclosed"' in html and 'config.enclosed = true' in js and 'cfg.enclosed' in js
    for l in LANGS:
        d = _j.loads((ROOT / 'languages' / f'{l}.json').read_text(encoding='utf-8'))
        assert 'printers.enclosed_label' in d and 'printers.enclosed_hint' in d
    from modules.sosprint_helpers import _sosprint_enclosure_state as st
    assert st('Machine', '', {'enclosed': True}) == 'closed'


def test_formulaire_imprimante_en_colonnes_sans_defilement():
    css = (ROOT / 'interface' / 'style.css').read_text(encoding='utf-8')
    assert '#modal-add-printer #add-printer-form' in css and 'repeat(3, minmax(0, 1fr))' in css
    assert '@media (max-width: 560px)' in css


def test_sosprint_indique_ou_cocher_machine_fermee():
    import json as _j
    html = (ROOT / 'interface' / 'index.html').read_text(encoding='utf-8')
    assert 'data-i18n="sosprint.printer_enclosed_hint"' in html
    for l in LANGS:
        d = _j.loads((ROOT / 'languages' / f'{l}.json').read_text(encoding='utf-8'))
        assert 'sosprint.printer_enclosed_hint' in d
