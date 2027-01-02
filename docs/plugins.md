# Plugins Stellio (1.1.7)

Un plugin réagit à des évènements : `print.finished`, `print.failed`, `order.late`, `printer.overload`.

## Structure
Une archive `.zip` (2 Mo max, 100 fichiers max) contenant `plugin.json` et un script Python :

```json
{ "id": "mon-plugin", "name": "Mon plugin", "version": "1.0.0", "api": 1,
  "entry": "main.py", "events": ["print.failed"], "permissions": ["events", "api:read"] }
```

Champ facultatif `homepage` (1.3.8) : adresse **https** d'une page de documentation ; la carte du plugin installé affiche alors un bouton « Docs » (adresse refusée si elle n'est pas en https).

Journal des modifications (1.5.1) : un fichier facultatif `changelog.json` à côté de `plugin.json`, liste de `{"version": "1.0.1", "items": {"fr": ["…"], "en": ["…"]}}` (langues `fr en de es pt it zh ja`, version la plus récente en premier, 256 Ko maximum). À la première ouverture du plugin après sa mise à jour, Stellio affiche une fenêtre avec les entrées plus récentes que la dernière version vue (dans la langue de l'interface, sinon en anglais, sinon en français ; la dernière version vue est mémorisée dans le navigateur) ; le bouton « Nouveautés » d'un plugin installé affiche tout l'historique (`GET /api/plugins/<id>/changelog`, paramètre facultatif `since`).

Le script reçoit l'évènement en JSON sur son entrée standard. Aide : `sdk/python/stellio_sdk.py` (`plugin_event()`, `plugin_config()`, `from_env()`). Exemple prêt à zipper : `sdk/examples/hello-plugin/`.

## Permissions
`events` (recevoir les évènements) · `api:read` / `api:write` (Stellio fournit `STELLIO_API_URL` et le jeton saisi dans la configuration du plugin) · `network` (information). L'activation exige d'accepter les permissions ; un plugin est **désactivé à l'installation**.

## Isolation — ce qu'elle est et n'est pas
Processus séparé, dossier de travail = celui du plugin, environnement nettoyé (aucune variable ni secret de Stellio), 10 s maximum, 512 Mo de mémoire (POSIX), sortie tronquée, aucun accès à la base de Stellio. Réservé au compte propriétaire ; menu **Plugins › Catalogue** (page dédiée), avec le journal des exécutions.

**Restrictions du noyau (1.1.8) — réelles sous Linux seulement.**

| | Linux (noyau ≥ 5.13) | Linux sans Landlock | Windows / macOS |
|---|---|---|---|
| Fichiers | lecture seule du système et du dossier du plugin, écriture uniquement dans `data/` (variable `STELLIO_PLUGIN_DATA`) ; le reste du disque et les données de Stellio sont inaccessibles ; le code du plugin ne peut plus se modifier | non restreints | non restreints |
| Réseau | sans permission `network` ni `api:*` : création de sockets Internet refusée (seccomp) | idem | non restreint |

Un plugin autorisé à utiliser le réseau n'est **pas** limité à certains sites. Là où le noyau n'applique rien, les permissions restent **déclaratives** (audit + acceptation) et la page Plugins l'affiche. `STELLIO_PLUGIN_SANDBOX=off` désactive les restrictions (dépannage). Les plugins qui écrivaient à la racine de leur dossier doivent écrire dans `data/`. N'installez que du code que vous avez lu.

## Signature et audit (1.1.8)
* **Signature Ed25519.** Le catalogue (`catalog.json.sig`, sur les octets exacts du fichier) et chaque plugin (`signature` dans l'entrée du catalogue : `stellio-plugin-v1\n<id>\n<version>\n<sha256>`) peuvent être signés. Clés de confiance : `OFFICIAL_PUBLIC_KEYS` (modules/plugin_security.py), `STELLIO_PLUGIN_PUBKEYS` (hex, séparées par des virgules) ou `<données>/plugins/trusted_keys.json`. **Sans clé configurée rien n'est exigé** (l'empreinte SHA-256 reste la seule protection ; la page l'indique). Avec une clé : signature invalide = refus ; catalogue ou plugin officiel non signé = refus ; mise à jour non signée d'un plugin signé = refus ; clé différente de celle de la version installée = refus sauf confirmation explicite. Une signature prouve l'origine de l'archive, pas l'innocuité du code.
* **Outil de l'éditeur** : `python tools/plugin_sign.py keygen|plugin|catalog|verify` (la clé privée ne quitte jamais la machine de l'éditeur).
* **Audit automatique** avant installation (analyse statique, le code n'est pas exécuté) : réseau non déclaré, lancement de processus, code dynamique (`eval`, `exec`, `__import__`, `ctypes`…), binaires, lecture hors du dossier, pages HTML chargeant du contenu externe. Les constats **bloquants** refusent l'installation sauf acceptation explicite du risque (ou signature d'une clé de confiance). Un audit peut rater du code obfusqué : c'est un filet, pas une preuve. Résultat visible par plugin (`Signé` / `Non signé`, `Audit : …`).


## Plugins signés à code intégré (1.2.0)
Un plugin du catalogue peut déclarer `host` dans `plugin.json` (`"host": {"modules": ["mon_module"]}`) : ses modules Python s'exécutent alors **dans le processus de Stellio**, avec ses droits (routes, tâches de fond), comme les plugins intégrés. C'est la seule façon d'écrire des fichiers ou d'ajouter des routes ; c'est donc très encadré :
* **Signature obligatoire.** L'installation est refusée si l'archive n'est pas signée par une clé de confiance, ou si **aucune** clé de confiance n'est configurée (`OFFICIAL_PUBLIC_KEYS`, `STELLIO_PLUGIN_PUBKEYS` ou `trusted_keys.json`). « Accepter le risque » ne contourne pas cette règle.
* **Revérification permanente.** L'archive signée est conservée (`<données>/plugins/.host-proofs/`) ; à chaque lecture et juste avant de charger le code, Stellio revérifie la signature, l'empreinte et que le dossier du plugin est **exactement** le contenu de l'archive. Un fichier modifié, ajouté ou supprimé, une clé retirée ou une preuve absente : le plugin n'est ni listé ni chargé.
* **Jamais d'activation automatique.** `default_on` et `migrate` du manifeste sont ignorés ; l'activation se fait dans Plugins (effective au redémarrage, comme les plugins intégrés), puis le plugin s'ajoute à l'installation entière.
* **Pas d'identifiant intégré.** Un plugin ne peut pas remplacer un plugin livré avec Stellio.
* **Écrire depuis la page du plugin.** La page (`ui`, cadre isolé) peut appeler `window.stellio.api(chemin, 'json', {method: 'POST', body: {...}})` **uniquement** vers `/api/x/<id>/…` (l'espace de routes du plugin) et avec la permission `api:write`. Les routes du plugin se déclarent dans son `init(globals())`.
Les plugins à code intégré sont distribués séparément de Stellio (catalogue de plugins) : Stellio n'en contient aucun et fonctionne sans eux.
## Mises à jour
Réinstaller une archive d'un plugin déjà présent la **met à jour** :
* version plus récente → mise à jour ; même version → réinstallation ; version plus ancienne → refus (`409`) sauf case « autoriser le retour en arrière » ;
* la **configuration est conservée** (jeton compris) ;
* si la nouvelle version demande des **permissions supplémentaires**, le plugin est **désactivé** et il faut les accepter à nouveau ;
* le remplacement est atomique : si le déplacement échoue, l'ancienne version reste en place.
Les versions se comparent par leurs nombres (`1.10` > `1.9`) ; les pré-versions (`-beta`) ne sont pas distinguées.

## Catalogue
**Plugins › Catalogue** affiche un catalogue public sous forme de cartes (logo, description, auteur, lien vers la page du plugin). Par défaut c'est le fichier `catalog.json` du dépôt `stellio-app/stellio-plugins` ; on peut le remplacer (section « Source du catalogue » de la page, ou variable d'environnement `STELLIO_PLUGINS_CATALOG`, adresse **https**). Les plugins eux-mêmes sont hébergés sur le GitHub de leurs auteurs. Guide complet pour créer et diffuser un plugin : page **Plugins** du wiki.
```json
{ "plugins": [ { "id": "meteo", "name": "Météo", "version": "1.1",
                 "description": {"fr": "…", "en": "…"}, "author": "…",
                 "url": "https://exemple.org/meteo-1.1.zip", "sha256": "<64 caractères hexadécimaux>", "permissions": ["events"],
                 "logo": "https://exemple.org/logo.png", "homepage": "https://exemple.org/meteo" } ] }
```
* `description` : texte simple ou un texte par langue (langue de l'interface, sinon anglais, sinon français). `logo` : https, PNG/JPEG/WebP, 200 Ko maximum (le SVG est refusé) ; il est servi par Stellio, le navigateur ne contacte pas l'hébergeur. `homepage` : lien https facultatif.
* Stellio indique, pour chaque entrée, la version installée et si une mise à jour existe.
* L'adresse du zip vient **du catalogue relu par le serveur**, jamais du navigateur ; l'empreinte **SHA-256 est obligatoire** : une entrée sans empreinte est ignorée, une empreinte différente refuse l'installation.
* Seules les adresses https publiques sont acceptées (localhost, réseaux privés, lien-local, identifiants dans l'URL refusés ; les redirections sont revérifiées). Archive : 2 Mo maximum.
* L'empreinte prouve que le fichier est celui annoncé par le catalogue, **pas que le code est sûr** : le catalogue est une source de confiance que vous choisissez.


## Plugin avec une page (permission `ui`)
Un plugin peut afficher sa propre page : il apparaît dans le menu **Plugins** de la barre latérale (liste « Installés », sous « Catalogue »). Manifeste : `"permissions": ["ui", …], "ui": {"title": "…", "icon": "fa-layer-group", "entry": "viewer.html"}`.
* **Un seul fichier HTML autonome** (CSS/JS dedans, images en `data:`), 1 Mo maximum ; sans évènement, pas de script Python (`entry` facultatif).
* Affichée dans un `<iframe sandbox="allow-scripts">` (origine opaque : ni cookies, ni stockage, ni accès au DOM de Stellio) avec une politique CSP qui interdit tout réseau (`connect-src 'none'`). Le plugin doit être **activé** ; le fichier est servi par `GET /api/plugins/<id>/ui`.
* Données : `window.stellio.api(chemin[, 'json'|'text'|'arraybuffer'])` (promesse). Lecture seule (GET `/api/…`), permission `api:read` obligatoire ; refus pour `/api/plugins`, `/api/auth`, `/api/settings`, `/api/accounts`, `/api/security`, `/api/sessions`, `/api/guests`, `/api/backup`, `/api/audit`, `/api/diagnostic`, `/api/update`, `/api/smtp`, `/api/mqtt`, `/api/push`, `/api/users`, `/api/tokens`. La page reçoit le thème (`--st-bg`, `--st-panel`, `--st-card`, `--st-text`, `--st-muted`, `--st-border`, `--st-accent`, `--st-success`, `--st-warning`, `--st-danger`), `window.stellio.lang` et l'évènement `stellio-ready`.
* Modèles et historique (1.5.2) : `window.stellio.projects.mount({has, extra, pre, apply, after, summary, skip})` affiche dans `<div id="pj_card">` le panneau « Modèles et historique » (enregistrer, rouvrir, modifier, supprimer ; 30 derniers fichiers créés) et active la fenêtre « Enregistrer ? Oui / Non / Rester » quand l'utilisateur quitte le plugin avec des modifications non enregistrées. Les états sont stockés par utilisateur dans `DATA_DIR/plugin-projects/<id>/` (hors bibliothèque) par `/api/plugin-projects/<id>` ; permissions `api:read` et `api:write`. `mount` renvoie `{push()}` à appeler quand un fichier vient d'être créé (historique).
* Les plugins à page sont distribués via le catalogue ; rien n'est embarqué dans Stellio.

## Plugins intégrés (1.1.7)
Plusieurs fonctions de Stellio sont livrées comme **plugins intégrés** (dossier `bundled_plugins/<id>/` de l'application) : `administration` (actif d'office), `bigprint`, `resin`, `usb-printers`, `timelapse`, `file-tools`, `plate-studio`, `push-notify`, `webhooks`, `digest`, `mqtt`, `obico`, `sharing`, `spoolman`, `ai-assistant`, `ai-ollama`, `ai-openai`, `ai-anthropic`, `ai-gemini`, `stellio-pro`. Ils font partie de l'application (signés avec elle) mais ne se chargent, avec leurs routes, leurs tâches de fond et leurs dépendances, que lorsqu'ils sont **activés** (**Plugins › Plugins intégrés** ; l'activation s'applique au redémarrage). Désactiver un plugin ne supprime aucun réglage.
* **Migration invisible** : au premier démarrage en 1.1.7 d'une installation existante, chaque plugin dont l'usage est reconnu (réglage renseigné, table remplie, dossier non vide, imprimante d'un type géré) est activé automatiquement ; les réglages restent à leur place, rien à ressaisir. Les outils sans réglage (BigPrint, outils de fichiers, atelier plateau) sont conservés. Une installation neuve n'en active aucun. L'état est dans `<données>/plugins/.host.json`.
* **Stellio Pro** (`stellio-pro`) regroupe toute la partie commerciale et financière : clients, devis et portail de devis, factures, commandes et suivi, export comptable (ZIP), tarif d'énergie, planning de production (coûts, marge, rentabilité), besoins en matière et stock de pièces. Il ajoute les pages (Gestion, Planning), les boutons de devis et les réglages associés ; sans lui, ils n'apparaissent pas. Le coût d'impression par tirage reste dans le cœur.
* **Édition serveur uniquement** : `push-notify` (notifications push externes), `webhooks`, `mqtt`, `digest` et les IA cloud sont masqués et désactivés sous Windows (`"server_only": true` dans le manifeste, vérifié par l'hôte de plugins).
* **IA** (OpenAI, Anthropic et Gemini sont réservés à l'édition serveur : sous Windows seul Ollama, local, est proposé) : un plugin par fournisseur (`ai-ollama`, `ai-openai`, `ai-anthropic`, `ai-gemini`) et `ai-assistant`, qui active toutes les fonctions IA (étiquetage, assistant de bibliothèque, recherche par photo, atelier FAB). **Partage & synchro** (`sharing`) : liens de partage, instances distantes, synchronisation, communauté. **Spoolman** (`spoolman`) : la section Spoolman de l'inventaire des filaments.
* Ils s'exécutent **dans le processus de Stellio** (contrairement aux plugins tiers, isolés) : seuls ceux livrés avec l'application sont admis. Un manifeste d'archive qui déclare `host`, ou qui reprend l'identifiant d'un plugin intégré, est refusé.
* Manifeste : `"host": {"modules": [...], "migrate": {...}}` ; chaque module expose `init(globals())` et, facultativement, `autostart()` (tâches de fond). Variable d'environnement `STELLIO_ENABLE_PLUGINS` (`all` ou une liste d'identifiants) : active des plugins pour les tests et la démo.
* L'interface masque les menus et sections d'un plugin désactivé (attribut `data-host-plugin="<id>"`).


## Plugin du catalogue : SVG to 3D (`svg-print`, 1.0.2)
Plugin signé à code intégré (`host`, voir plus haut) publié dans `stellio-app/stellio-plugins` ; permissions `ui`, `api:read`, `api:write` ; module hôte `svg_print`, routes `/api/x/svg-print/…`.
* Transforme un dessin SVG en **STL** ou **3MF** imprimable : extrusion, plaque avec relief (rectangle, ronde ou contour, trou de suspension facultatif) ou pochoir.
* La pièce **garde la taille native du SVG** (limite 2000 mm) ; seule l'épaisseur se règle. Le **dossier de destination est obligatoire** (choisi parmi les sources) et le chemin complet du fichier créé est affiché à la fin.
* **Image vers SVG, porte-clés et fond (1.0.2)** : une image PNG, JPG, WebP, BMP ou GIF déposée dans le plugin est vectorisée localement (`POST /api/x/svg-print/trace` : `image` en base64, `threshold` 0 = automatique d'Otsu, `invert`, `smooth`, `min_speck`, `width_mm`) ; le SVG obtenu suit ensuite le même chemin que n'importe quel SVG. Pas de réseau, 12 Mo et 1400 px de côté maximum.
* **Porte-clés et fond (1.0.2)** : `ring` (+ `ring_od`, `ring_id`, `ring_x`, `ring_y` en mm depuis le coin haut-gauche de la pièce, Y vers le bas) ajoute un anneau fondu dans la pièce dont le trou traverse tout ; `backing_mm` ajoute en mode extrusion un fond de l'épaisseur voulue (la pièce est alors générée comme « plaque + relief »).
* Le texte doit être converti en chemins ; couleurs, dégradés et images intégrées sont ignorés.
* **Bibliothèque SVG (Stellio ≥ 1.3.7)** : le bouton « Choisir dans la bibliothèque SVG » du plugin lit `GET /api/svg-library` et `GET /api/svg-library/content?path=`. Le menu Bibliothèque SVG de Stellio n'existe que si le plugin est **activé** et qu'au moins un SVG est trouvé dans les sources ; « Ouvrir dans SVG to 3D » transmet le fichier au plugin (`window.stellio.open`).
* Installation : aucun redémarrage ; l'activation charge le plugin à chaud (un redémarrage n'est demandé que pour la mise à jour d'un plugin déjà chargé).

## Créer et publier un plugin (v1.2.4)
1. `python tools/plugin_new.py new mon-plugin` (ou `--kind page`) — squelette avec README, licence MIT et workflow de release.
2. Développez, puis `python tools/plugin_new.py pack mon-plugin` : manifeste contrôlé, archive `.zip` (≤ 2 Mo, ≤ 100 fichiers), SHA-256, entrée de catalogue.
3. Installez l'archive depuis Plugins › Catalogue pour la tester.
4. Poussez sur GitHub et créez le tag `v<version>` : le workflow publie l'archive.
5. Ouvrez une Pull Request sur le catalogue (voir `sdk/plugins-registry/README.md`).
Exemple de connecteur comptable : `sdk/examples/accounting-export`.
