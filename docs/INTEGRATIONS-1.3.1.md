# Intégrations 1.3.1 : étiquettes QR, commandes en ligne, slicer sans interface, extension, MCP

## Étiquettes QR
- Bobines : bouton **Étiquettes QR** dans Matières (inventaire manuel) → `/api/labels/spools`. Pièces : bouton dans Gestion › Stock de pièces → `/api/labels/parts`.
- Paramètres de l'adresse : `ids=1,2,3` (sinon tout, 500 au plus), `size=50x30|40x30|62x29|70x40|100x50` (mm), `base=http://adresse:5000` (sinon l'adresse utilisée dans le navigateur).
- La page est faite pour être imprimée (Ctrl+P → PDF ou imprimante d'étiquettes). Le QR contient `…/#spool-N` ou `…/#part-N` : scanné, il ouvre Stellio sur Matières ou sur Gestion › Stock.
- Limites : le QR n'ouvre pas la bobine précise, seulement la page ; le téléphone doit joindre l'adresse de Stellio (utilisez `base=` si l'adresse du navigateur est `localhost`). Pas essayé sur une vraie imprimante d'étiquettes.

## Commandes en ligne (WooCommerce, Shopify) — Gestion › Commandes en ligne
- WooCommerce : adresse de la boutique + clé client + secret (API REST v3, en HTTPS). Shopify : nom de la boutique + jeton d'accès (Admin API, droit `read_orders`).
- « Importer les commandes » lit les commandes en cours (WooCommerce : en traitement ou en attente ; Shopify : ouvertes) et crée un **projet** par commande, une seule fois (suivi par identifiant de commande).
- Le secret reste dans la base de Stellio et n'est jamais renvoyé à l'interface. Rien n'est écrit dans la boutique.
- Limites : pas d'import automatique en tâche de fond (bouton manuel) ; les articles ne sont pas encore reliés aux fichiers 3D ni au stock ; **Etsy n'est pas pris en charge** ; essayé uniquement avec de fausses réponses de boutique, pas avec une vraie boutique.

## Slicer sans interface (API, sans écran pour l'instant)
Deux façons, au choix (le service est utilisé quand `machine_id` est donné, ou quand aucun programme local n'est trouvé) :

**A. Service `orcaslicer-headless`, que vous installez et lancez vous-même** (Stellio n'installe rien : pas de mise en place automatique) (projet tiers de Leo Lobato, API REST dans un conteneur Docker, licence AGPL v3 : Stellio ne l'embarque pas, il l'appelle en HTTP). `docker run -d -p 8070:8070 -v ./data:/data ghcr.io/leolobato/orcaslicer-headless:latest`, puis `STELLIO_SLICER_URL=http://adresse:8070` ou `POST /api/slicer/config {"url": "http://adresse:8070"}`.
- `GET /api/slicer/profiles/machines|processes|filaments` (filtre `?machine=<setting_id>`) relaie la liste du service.
- `POST /api/slicer/slice {"path": "/…/piece.stl", "machine_id": "GM014", "process_id": "GP004", "filament_ids": ["GFSA00"]}` : `.3mf` envoyé tel quel ; `.stl` importé, centré et rangé par le service. Le résultat est un `<nom>.gcode.3mf` (G-code dans le 3MF, accepté par les imprimantes Bambu Lab) et l'estimation du service (`estimate`).
- Les `setting_id` sont ceux de ses profils (surtout Bambu Lab, d'après sa documentation). OrcaSlicer 2.3.2 est figé dans son image.

**B. Programme local** (OrcaSlicer, PrusaSlicer ou SuperSlicer installé sur le serveur, en ligne de commande)
- `GET /api/slicer/status` : programme et service détectés. Programme : variable `STELLIO_SLICER_BIN`, réglage `POST /api/slicer/config {"binary": "/chemin"}`, ou `orca-slicer`, `OrcaSlicer`, `prusa-slicer`, `superslicer` dans le PATH.
- `POST /api/slicer/slice {"path": "/…/modele.stl", "settings": ["machine.json", "process.json"], "filaments": ["filament.json"]}` : profils exportés depuis le slicer (`.json` / `.ini`).
- Sans écran : `xvfb-run -a` est ajouté automatiquement s'il est installé.

Dans les deux cas : `202 {"job": "…", "mode": "service|cli"}`, 2 tranchages en même temps au plus, 30 min maximum, modèle obligatoirement dans vos sources ; `GET /api/slicer/jobs`, `GET /api/slicer/jobs/<id>` (état, journal), `GET /api/slicer/jobs/<id>/gcode` (téléchargement).

**Non validé avec le vrai OrcaSlicer ni avec le vrai service** : l'environnement de développement ne peut pas les télécharger. Le mode service suit la description de leur README (routes `/3mf`, `/stl/import`, `/stl/{brouillon}/3mf`, `/slice/v2`, `/3mf/{jeton}`), lue de façon résumée : un champ différent côté service se corrigerait en quelques lignes (`_run_service_job`). Tout est testé avec de faux services/programmes. Pas d'écran « Trancher » ni d'envoi automatique à l'imprimante.

## Extension navigateur « Envoyer vers Stellio »
Dossier `browser-extension/` (voir son README). Un clic envoie l'adresse de l'onglet vers `POST /api/v1/imports` (jeton avec droit écriture). Les liens attendent dans la fenêtre **Télécharger** (bloc « Liens reçus de l'extension ») ; une notification est créée. Rien n'est téléchargé sans votre clic. Non essayée sur les vrais sites ni publiée sur les boutiques. Navigateurs pris en charge : Chrome, Edge, Firefox ; **Safari n'est pas pris en charge**.

## MCP
`tools/stellio_mcp.py` (déjà présent depuis la 1.2.5) gagne `stellio_list_import_links` (lecture) et `stellio_send_model_link` (écriture, `STELLIO_MCP_WRITE=1`). Les routes `/api/v1/imports` apparaissent dans la description OpenAPI.

## Résine : fichiers .goo
Les `.goo` (Elegoo, Anycubic Photon Mono) sont acceptés dans les **Archives G-code** d'un projet ou d'un fichier : puces (résine, nombre de couches, hauteur, durée, masse) et miniature tirée de l'aperçu intégré. `GET /api/projects/gcodes/<id>/preview` renvoie l'aperçu (PNG) et `?layer=N` l'image de la couche N. Le décodeur (`modules/_goo.py`) est documenté dans son en-tête ; il est validé sur **un seul fichier réel** (Elegoo SatelLite, 992 couches de 1920×1080 : chaque couche décode exactement 2 073 600 pixels, somme de contrôle valide partout, volume recalculé à 0,01 % de l'en-tête) et sur des fichiers synthétiques. **Envoi au slicer** : pour un `.goo`, « Envoyer au slicer » utilise Paramètres › Slicer › *Logiciel résine*, sinon le slicer par défaut s'il lit la résine (Lychee, CHITUBOX, Photon Workshop, PreForm, Voxeldance), sinon le premier logiciel résine détecté, sinon l'application associée par le système. Testé avec un faux programme, pas avec un vrai logiciel résine. Non fait : `.ctb`/`.prz`, visionneuse de couches dans l'interface, déduction du flacon.

## Pas fait
Lecture des fichiers de résine `.ctb` / `.prz` et déduction automatique du flacon : aucun lecteur de ces formats dans Stellio (seul `.goo` est lu, voir ci-dessous). Mur de caméras et détection de pannes : non commencé.
