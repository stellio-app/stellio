#!/usr/bin/env python3
"""Stellio — serveur MCP (Model Context Protocol) officiel, v1.2.5.

Permet à un assistant compatible MCP (Claude Desktop, Claude Code, Cursor, etc.) de consulter VOTRE Stellio : fichiers, imprimantes,
tâches, matières, historique, projets. Il n'ajoute aucune route à Stellio : il parle à l'API publique /api/v1 avec un jeton que
vous créez (Réglages › Jetons d'accès) et ne peut donc rien faire de plus que ce jeton.

  · Lecture seule par défaut. Les outils d'écriture (créer / modifier une tâche ou une bobine) n'apparaissent que si
    STELLIO_MCP_WRITE=1 ET si le jeton a le droit « write ».
  · Aucune dépendance : Python 3.8+ et sa bibliothèque standard. Transport : stdio (un message JSON par ligne).
  · Aucune donnée n'est envoyée ailleurs que vers l'adresse STELLIO_URL que vous indiquez.

Configuration (variables d'environnement)
  STELLIO_URL    adresse de votre Stellio, ex. http://192.168.1.20:5000   (obligatoire)
  STELLIO_TOKEN  jeton d'accès « stl_… »                                    (obligatoire)
  STELLIO_MCP_WRITE=1   active les outils d'écriture                        (facultatif)

Exemple (Claude Desktop, claude_desktop_config.json)
  {"mcpServers": {"stellio": {"command": "python3", "args": ["/chemin/vers/tools/stellio_mcp.py"],
                              "env": {"STELLIO_URL": "http://192.168.1.20:5000", "STELLIO_TOKEN": "stl_..."}}}}
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

SERVER_NAME = 'stellio'
SERVER_VERSION = '1.3.1'
PROTOCOL_VERSION = '2024-11-05'
HTTP_TIMEOUT = 20
MAX_TEXT = 60000        # taille maximale d'une réponse renvoyée à l'assistant (évite d'inonder son contexte)


def _obj(props=None, required=None):
    d = {'type': 'object', 'properties': props or {}}
    if required:
        d['required'] = required
    return d


_INT = {'type': 'integer'}
_STR = {'type': 'string'}

# nom, description, méthode, chemin ({id} remplacé), schéma d'entrée, écriture ?
TOOLS = (
    ('stellio_me', "Identité et droit du jeton utilisé (lecture ou écriture) et version de Stellio.", 'GET', '/api/v1/me', _obj(), False),
    ('stellio_search_files', "Cherche des fichiers 3D de la bibliothèque (nom contenant le texte, extension, pagination).", 'GET', '/api/v1/files',
     _obj({'q': {'type': 'string', 'description': 'Texte contenu dans le nom'}, 'type': {'type': 'string', 'description': 'Extension : stl, 3mf, gcode…'},
           'limit': {'type': 'integer', 'description': '1 à 500, défaut 100'}, 'offset': {'type': 'integer', 'description': 'Décalage'}}), False),
    ('stellio_list_printers', "Liste les imprimantes (nom, modèle, connectée ou non, heures d'impression).", 'GET', '/api/v1/printers', _obj(), False),
    ('stellio_printer_status', "État d'impression d'une imprimante (progression, températures…).", 'GET', '/api/v1/printers/{id}/status',
     _obj({'id': _INT}, ['id']), False),
    ('stellio_list_tasks', "Tâches / commandes d'impression, filtrables par statut (queued, printing, done, cancelled).", 'GET', '/api/v1/tasks',
     _obj({'status': {'type': 'string', 'description': 'queued, printing, done ou cancelled'}}), False),
    ('stellio_get_task', "Détail d'une tâche.", 'GET', '/api/v1/tasks/{id}', _obj({'id': _INT}, ['id']), False),
    ('stellio_list_materials', "Bobines de matière : reste et capacité en grammes.", 'GET', '/api/v1/materials', _obj(), False),
    ('stellio_print_history', "Historique d'impression (résultat success, failed ou partial ; imprimante).", 'GET', '/api/v1/history',
     _obj({'result': {'type': 'string', 'description': 'success, failed ou partial'}, 'printer_id': _INT, 'limit': {'type': 'integer', 'description': '1 à 500'}}), False),
    ('stellio_list_projects', "Projets et avancement.", 'GET', '/api/v1/projects', _obj(), False),
    ('stellio_get_project', "Un projet et ses pièces.", 'GET', '/api/v1/projects/{id}', _obj({'id': _INT}, ['id']), False),
    ('stellio_list_import_links', "Liens de modèles reçus (extension navigateur, assistant) et pas encore importés.", 'GET', '/api/v1/imports', _obj(), False),
    # --- écriture : seulement avec STELLIO_MCP_WRITE=1 ---
    ('stellio_send_model_link', "Envoie l'adresse d'un modèle (Printables, MakerWorld…) dans la boîte de réception de Stellio ; rien n'est téléchargé, l'utilisateur lance l'import (écriture).",
     'POST', '/api/v1/imports', _obj({'url': _STR, 'title': _STR}, ['url']), True),
    ('stellio_create_task', "Crée une tâche d'impression (écriture).", 'POST', '/api/v1/tasks',
     _obj({'part': _STR, 'quantity': _INT, 'client': _STR, 'due_date': {'type': 'string', 'description': 'AAAA-MM-JJ'}, 'material': _STR, 'printer_id': _INT,
           'est_hours': {'type': 'number'}}, ['part']), True),
    ('stellio_update_task', "Met à jour une tâche : quantité faite, rebuts, statut, échéance (écriture).", 'PATCH', '/api/v1/tasks/{id}',
     _obj({'id': _INT, 'qty_done': _INT, 'scrap': _INT, 'status': {'type': 'string', 'description': 'queued, printing, done ou cancelled'}, 'due_date': _STR}, ['id']), True),
    ('stellio_update_material', "Met à jour une bobine : grammes restants, nom, couleur (écriture).", 'PATCH', '/api/v1/materials/{id}',
     _obj({'id': _INT, 'remaining_g': {'type': 'number'}, 'name': _STR, 'color_hex': _STR, 'capacity_g': {'type': 'number'}}, ['id']), True),
)


def write_enabled():
    return os.environ.get('STELLIO_MCP_WRITE', '').strip() == '1'


def visible_tools():
    return [t for t in TOOLS if write_enabled() or not t[5]]


def tool_list():
    return [{'name': n, 'description': d, 'inputSchema': schema} for n, d, _m, _p, schema, _w in visible_tools()]


def base_url():
    u = (os.environ.get('STELLIO_URL') or '').strip().rstrip('/')
    if not u:
        raise RuntimeError("STELLIO_URL n'est pas défini (adresse de votre Stellio, ex. http://192.168.1.20:5000).")
    if not (u.startswith('http://') or u.startswith('https://')):
        raise RuntimeError('STELLIO_URL doit commencer par http:// ou https://')
    return u


def token():
    t = (os.environ.get('STELLIO_TOKEN') or '').strip()
    if not t:
        raise RuntimeError("STELLIO_TOKEN n'est pas défini (créez un jeton dans Stellio : Réglages › Jetons d'accès).")
    return t


def build_request(spec, args):
    """Traduit un appel d'outil en (méthode, URL, corps). Fonction pure, testée sans réseau."""
    _n, _d, method, path, _schema, _w = spec
    args = dict(args or {})
    if '{id}' in path:
        try:
            ident = int(args.pop('id'))
        except (KeyError, TypeError, ValueError):
            raise ValueError("L'argument « id » (entier) est obligatoire.")
        path = path.replace('{id}', str(ident))
    url = base_url() + path
    body = None
    if method == 'GET':
        q = {k: v for k, v in args.items() if v not in (None, '')}
        if q:
            url += '?' + urllib.parse.urlencode(q)
    else:
        body = json.dumps({k: v for k, v in args.items() if v is not None}).encode('utf-8')
    return method, url, body


def _hint(code, detail):
    """Explication claire d'un refus : jeton sans droit d'écriture, ressource hors de sa portée, jeton invalide ou révoqué."""
    d = (detail or '').lower()
    if code == 401:
        return '\n→ Jeton refusé : vérifiez STELLIO_TOKEN (il commence par « stl_ » ; il a peut-être été révoqué).'
    if code == 403 and 'forbidden_scope' in d:
        return '\n→ Ce jeton n\'a pas accès à cette ressource : créez-en un avec cette portée (Réglages › API).'
    if code == 403:
        return '\n→ Ce jeton est en lecture seule : l\'écriture demande un jeton avec le droit « write » (Réglages › API).'
    return ''


def call_api(spec, args):
    method, url, body = build_request(spec, args)
    req = urllib.request.Request(url, data=body, method=method, headers={'Authorization': 'Bearer ' + token(), 'Accept': 'application/json',
                                                                          'Content-Type': 'application/json', 'User-Agent': 'stellio-mcp/' + SERVER_VERSION})
    try:
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
            raw = r.read(8 * 1024 * 1024)
    except urllib.error.HTTPError as e:
        detail = ''
        try:
            detail = e.read(2000).decode('utf-8', 'replace')
        except Exception:
            pass
        raise RuntimeError('Stellio a répondu HTTP %s. %s%s' % (e.code, detail.strip()[:500], _hint(e.code, detail)))
    except urllib.error.URLError as e:
        raise RuntimeError('Stellio est injoignable (%s).' % (e.reason,))
    text = raw.decode('utf-8', 'replace')
    try:
        text = json.dumps(json.loads(text), ensure_ascii=False, indent=1)
    except ValueError:
        pass
    if len(text) > MAX_TEXT:
        text = text[:MAX_TEXT] + '\n… (réponse tronquée : utilisez limit / offset ou affinez la recherche)'
    return text


def handle(msg):
    """Traite un message JSON-RPC ; renvoie la réponse (dict) ou None pour une notification."""
    mid = msg.get('id')
    method = msg.get('method')
    if mid is None:                      # notification (notifications/initialized, …) : pas de réponse
        return None

    def ok(result):
        return {'jsonrpc': '2.0', 'id': mid, 'result': result}

    def err(code, message):
        return {'jsonrpc': '2.0', 'id': mid, 'error': {'code': code, 'message': message}}

    if method == 'initialize':
        return ok({'protocolVersion': PROTOCOL_VERSION, 'capabilities': {'tools': {}},
                   'serverInfo': {'name': SERVER_NAME, 'version': SERVER_VERSION},
                   'instructions': "Serveur Stellio : consultation de la bibliothèque 3D, des imprimantes, des tâches, des matières et de l'historique."})
    if method == 'ping':
        return ok({})
    if method == 'tools/list':
        return ok({'tools': tool_list()})
    if method == 'tools/call':
        params = msg.get('params') or {}
        name = params.get('name')
        spec = next((t for t in visible_tools() if t[0] == name), None)
        if spec is None:
            return err(-32602, 'Outil inconnu ou désactivé : %s' % name)
        try:
            return ok({'content': [{'type': 'text', 'text': call_api(spec, params.get('arguments') or {})}], 'isError': False})
        except Exception as e:           # erreur d'outil : renvoyée à l'assistant, pas une erreur de protocole
            return ok({'content': [{'type': 'text', 'text': str(e)}], 'isError': True})
    return err(-32601, 'Méthode non prise en charge : %s' % method)


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            sys.stdout.write(json.dumps({'jsonrpc': '2.0', 'id': None, 'error': {'code': -32700, 'message': 'JSON invalide'}}) + '\n')
            sys.stdout.flush()
            continue
        resp = handle(msg) if isinstance(msg, dict) else None
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + '\n')
            sys.stdout.flush()


if __name__ == '__main__':
    main()
