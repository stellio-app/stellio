# Architecture du dépôt Stellio

## Structure actuelle (1.0.5 : dossiers `modules/`, `interface/`, `packaging/`, `release-notes/`)

```
stellio/
├── main.py                  Noyau Flask : base de données, authentification, bibliothèque, imprimantes, IA, démarrage
├── check_deps.py            Vérification et réparation des dépendances (importé par main.py)
├── requirements.txt         Dépendances Python
├── modules/                 Fonctions séparées de main.py (une fonction = un fichier)
│   ├── __init__.py            liste ALL des modules
│   ├── print_session.py       prise connectée, consommation réelle, photo de fin, surveillance IA
│   ├── plugin_host.py  print_events.py                              (1.1.7 : chargeur des plugins intégrés, surveillance des impressions)
│   ├── production_flow.py  plugin_security.py                       (1.1.8 : production assistée, signatures / audit / bac à sable des plugins)
│   ├── share_link.py  order_tracking.py
│   ├── auto_backup_routes.py  feedback.py  remote_instances.py  slicer_profiles.py
│   ├── clients.py  trash_routes.py  tigertag.py  sosprint_helpers.py
│   └── quote_portal.py  accounting_zip.py  parts_stock.py  printer_dispatch.py
│       filament_weighing.py  profile_share.py        (v1.0.6, écran « Gestion »)
│       openprinttag.py  open_filament_db.py                     (v1.0.8, étiquettes NFC + catalogue)
│       model_versions.py  collections_sets.py  energy_tariff.py  (v1.1.3)
│       printers_extra.py  failure_stats.py
├── bundled_plugins/         Plugins intégrés (1.1.7) : <id>/plugin.json + modules, chargés seulement s'ils sont activés
│   └── bigprint · resin · usb-printers · timelapse · file-tools · plate-studio · push-notify · webhooks · digest · mqtt · obico
│       sharing · spoolman · ai-assistant · ai-ollama · ai-openai · ai-anthropic · ai-gemini · stellio-pro
├── interface/               Interface (JavaScript pur, sans compilation)
│   ├── index.html  script.js  style.css  suite.js
│   ├── management.js          écran « Gestion » (v1.0.6)
│   ├── v113.js                versions, collections, causes d'échec, tarif, Obico (v1.1.3)
│   └── sw.js                  service worker (servi à /sw.js)
├── packaging/               Empaquetage de l'application de bureau
│   ├── launcher.py            lanceur (PyInstaller)
│   ├── stellio-setup.iss      installateur Windows (Inno Setup)
│   └── entitlements.plist     droits macOS (signature)
├── languages/               Traductions (8 langues) et changelog.json
├── assets/                  Images, icônes, polices (vendor/)
├── tests/                   Tests pytest
├── tools/                   split_module.py, range.py, smoke_boot.py, stellio_manager.bat (lancement de test sous Windows)
├── release-notes/           notes.txt (texte de la release, remplacé à chaque version)
├── docs/                    ARCHITECTURE.md, DEMO.md, captures d'écran
├── i18n/                    scripts de traduction
├── apk/  relay/             application Android compagnon, relais
├── install-pi.sh            installation Raspberry Pi / Linux (adresse publiée, voir ci-dessous)
├── stellio-lxc.sh           installation Proxmox LXC (adresse publiée, voir ci-dessous)
├── llms.txt  README*.md  LICENSE  CODE_SIGNING_POLICY.md  (CODEMAP.md, RELEASE.md, THIRD_PARTY_LICENSES.md, routes.json : dans docs/)
└── .github/workflows/       build-and-sign.yml (compilation, signature, release)
```

Restent à la racine, volontairement : `install-pi.sh` et `stellio-lxc.sh` (leurs adresses `raw.githubusercontent.com/.../main/…` sont publiées dans les README et
utilisées par les conteneurs déjà installés : leur commande `update-stellio` lance `~/stellio/install-pi.sh`), `requirements.txt`, `LICENSE`,
`CODE_SIGNING_POLICY.md` (lu par GitHub et par SignPath) et `check_deps.py` (importé par main.py, le lanceur et le workflow).

Règle d'un module : il déclare les services qu'il utilise de main.py (`_REQUIRED`), ses routes (`_ROUTES`) et une fonction `init(globals())`
appelée par main.py. Créer un module : `python tools/split_module.py <nom> <ligne_début> <ligne_fin> "<description>"`
(les bornes se trouvent avec `python tools/range.py <première_fonction> <dernière_fonction>`).
Contrôle complet avant publication : `python -m pytest tests -q` puis `python tools/smoke_boot.py main.py docs/routes.json`.

## Étapes suivantes proposées (non faites)

| Étape | Déplacement | Ce qu'il faut modifier | Risque |
|---|---|---|---|
| B | `stellio-setup.iss`, `entitlements.plist`, `stellio_manager.bat`, `install-pi.sh`, `stellio-lxc.sh` vers `packaging/` | workflow, scripts d'installation (adresse du script publiée dans les README) | Moyen |

Remarque : l'application sert son dossier comme fichiers statiques ; depuis la 1.0.5 un filtre (`_block_source_files`) renvoie 404 pour `.py`, `.sh`, `.yml`, `.db`…,
`/modules/`, `/tests/` et `/tools/`. Les adresses `/script.js` et `/style.css` sont servies depuis `interface/` : elles ne changent pas.
