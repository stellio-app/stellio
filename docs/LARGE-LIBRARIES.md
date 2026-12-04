# Very large libraries / Très grosses bibliothèques (1.3.0)

## English
Above **30,000 files** the Library grid is paged: the interface asks the server for the first 300 files, then 500 more each time you scroll near the bottom. Sorting (name, size, date) and search (name or path) are done by the server. Features that need the whole library (type / size / weight / status / tag filters, favorites view, sorting by folder or tag, AI search, "add to project") trigger **one** full load, then everything works as before until the page is reloaded.

- Threshold: `localStorage['stellio-paged-threshold']` in the browser (default 30000; `0` = never paged). Below the threshold nothing changes.
- Not covered in paged mode: tag names in search, tag counts in the sidebar, smart-collection chips and the command palette's file search (loaded files only).
- Server: `GET /api/files?limit=&offset=&q=&sort=` (`sort` = `name|size|date|folder` + `-asc|-desc`), `GET /api/files/summary`, `POST /api/files/lookup {"paths":[…≤500]}`.
- Measure: `python tools/bench_library.py 100000` (server) ; real-browser figures in the 1.3.0 changelog.

## Français
Au-delà de **30 000 fichiers**, la grille de la Bibliothèque est paginée : l'interface demande 300 fichiers, puis 500 de plus à chaque fois que vous approchez du bas. Le tri (nom, taille, date) et la recherche (nom ou chemin) sont faits par le serveur. Les fonctions qui exigent toute la bibliothèque (filtres de type / taille / poids / statut / étiquette, vue favoris, tri par dossier ou étiquette, recherche IA, « ajouter à un projet ») déclenchent **un** chargement complet, puis tout fonctionne comme avant jusqu'au rechargement de la page.

- Seuil : `localStorage['stellio-paged-threshold']` dans le navigateur (30000 par défaut ; `0` = jamais paginé). Sous le seuil, rien ne change.
- Non couvert en mode paginé : noms d'étiquettes dans la recherche, compteurs d'étiquettes du menu, pastilles de collections intelligentes, recherche de fichiers de la palette de commandes (fichiers chargés seulement).
- Serveur : `GET /api/files?limit=&offset=&q=&sort=`, `GET /api/files/summary`, `POST /api/files/lookup`.
