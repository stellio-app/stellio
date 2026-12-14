# API publique Stellio — `/api/v1` (1.1.7)

Spécification machine : `GET /api/v1/openapi.json` ; page lisible : `GET /api/v1/docs`.

## Authentification
Jeton créé dans **Paramètres › Jetons d'API** (affiché une seule fois), envoyé en `Authorization: Bearer stl_…`.
* **Droit** : `read` (lecture seule) ou `write` (lecture + création/mise à jour de tâches, bobines et projets).
* **Portée** : liste de ressources parmi `files`, `printers`, `tasks`, `materials`, `history`, `projects`. Liste vide = tout. Hors portée → `403` avec `code: forbidden_scope`.
* 20 jetons actifs au maximum ; un jeton révoqué cesse de fonctionner immédiatement.

## Routes
| Méthode | Route | Droit | Ressource |
|---|---|---|---|
| GET | `/api/v1/me` | read | — |
| GET | `/api/v1/files` (`q`, `type`, `limit`, `offset`) | read | files |
| GET | `/api/v1/printers`, `/printers/{id}/status` | read | printers |
| GET / POST / PATCH | `/api/v1/tasks`, `/tasks/{id}` | read / write | tasks |
| GET / POST / PATCH | `/api/v1/materials`, `/materials/{id}` | read / write | materials |
| GET | `/api/v1/history` (`result`, `printer_id`, `limit`) | read | history |
| GET / POST / PATCH | `/api/v1/projects`, `/projects/{id}` | read / write | projects |

### Écritures (droit `write`)
| Route | Corps JSON | Notes |
|---|---|---|
| `POST /api/v1/materials` | `name` (obligatoire), `material`, `color_hex` (`#rrggbb`), `capacity_g`, `remaining_g` | Crée une bobine « source : API ». |
| `PATCH /api/v1/materials/{id}` | `remaining_g`, `capacity_g`, `name`, `color_hex` | Valeurs plafonnées ; une bobine d'un autre compte donne `404`. |
| `POST /api/v1/projects` | `name` (obligatoire), `description`, `status` (`in_progress`, `done`, `paused`) | |
| `PATCH /api/v1/projects/{id}` | `name`, `description`, `status` | |

Pas de suppression par l'API : supprimer reste une action de l'interface. Un jeton limité aux ressources `tasks` ne peut pas écrire les bobines (`403 forbidden_scope`).

## Journal d'audit
Chaque appel d'écriture (interface, API, pair) est journalisé : acteur, action, cible, adresse IP, origine distante. Consultable dans l'Atelier avancé › Journal d'audit, exportable : `GET /api/audit/export.csv`. Réservé au propriétaire.

## SDK
* Python (bibliothèque standard seulement) : `sdk/python/stellio_sdk.py`

```python
from stellio_sdk import Stellio
s = Stellio("http://localhost:5000", "stl_votre_jeton")
for m in s.materials(): print(m)
```
* JavaScript (Node 18+ / navigateur) : `sdk/js/stellio-sdk.mjs`

```js
import { Stellio } from './stellio-sdk.mjs';
const s = new Stellio('http://localhost:5000', 'stl_votre_jeton');
console.log(await s.history({ result: 'failed' }));
```
Écritures : `createTask`, `updateTask`, `createMaterial`, `updateMaterial`, `createProject`, `updateProject` (Python : `create_task`, `update_task`, `create_material`, `update_material`, `create_project`, `update_project`).

## Serveur MCP (1.2.5)

`tools/stellio_mcp.py` expose ces routes à un assistant MCP (protocole 2024-11-05, stdio, sans dépendance). Variables : `STELLIO_URL`, `STELLIO_TOKEN` (jeton `stl_…`), `STELLIO_MCP_WRITE=1` (facultatif, active `stellio_create_task`, `stellio_update_task`, `stellio_update_material`). Outils en lecture : `stellio_me`, `stellio_search_files`, `stellio_list_printers`, `stellio_printer_status`, `stellio_list_tasks`, `stellio_get_task`, `stellio_list_materials`, `stellio_print_history`, `stellio_list_projects`, `stellio_get_project`.

Exemple (Claude Desktop, `claude_desktop_config.json`) :

```json
{"mcpServers": {"stellio": {"command": "python", "args": ["/chemin/vers/stellio/tools/stellio_mcp.py"],
  "env": {"STELLIO_URL": "http://192.168.1.20:5000", "STELLIO_TOKEN": "stl_..."}}}}
```

**Jeton recommandé (1.2.7).** Créez dans Réglages › API un jeton en **lecture seule** (droit `read`) limité aux ressources utiles (portée : `files`, `printers`, `tasks`, `materials`, `history`, `projects`). Pour l'écriture, il faut à la fois `STELLIO_MCP_WRITE=1` et un jeton avec le droit `write` : un jeton en lecture seule reçoit un refus que le serveur explique à l'assistant (jeton invalide ou révoqué, lecture seule, ressource hors portée). Si un jeton fuit, révoquez-le dans la même page.

## Routes internes de la bibliothèque SVG (1.3.7)
Hors API publique `/api/v1` (session de l'application, pas de jeton) ; réponse `403 svg_plugin_missing` si le plugin **SVG to 3D** n'est pas activé.
| Méthode | Route | Rôle |
|---|---|---|
| GET | `/api/svg-library/status` | `available` (au moins un SVG), `plugin`, `count`, `scanning` |
| GET | `/api/svg-library` | liste des SVG des sources, avec favori et étiquettes |
| POST | `/api/svg-library/refresh` | relance l'analyse des sources |
| GET | `/api/svg-library/raw?path=` | le SVG en `image/svg+xml` (CSP stricte, `sandbox`) ; chemins indexés uniquement |
| GET | `/api/svg-library/content?path=` | `{name, path, size, svg}` (6 Mo maximum) |
Favoris, étiquettes, renommage et suppression réutilisent `/api/favorites`, `/api/files/tags`, `/api/files/rename` et `/api/files/delete`.
