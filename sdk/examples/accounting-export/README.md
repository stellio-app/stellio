# Export comptable CSV (exemple de connecteur)

Plugin de référence pour relier Stellio à un logiciel de comptabilité / ERP : à chaque `print.finished` ou `print.failed`, une ligne est ajoutée à `prints.csv` (dossier de données du plugin).

Colonnes : `date, evenement, imprimante, fichier, duree_min, cout_machine, devise`.
Configuration (JSON) : `{"separator": ";", "hourly_rate": 1.5, "currency": "EUR"}`.

Pour aller plus loin (envoyer vers un ERP en ligne) : ajoutez la permission `network`, lisez l'URL et la clé dans `STELLIO_PLUGIN_CONFIG`, et envoyez la ligne avec `urllib.request`. Aucune donnée ne doit partir sans que l'utilisateur ait saisi cette configuration.

Copiez ce dossier, changez `id`, `name`, la logique de `main.py`, puis suivez le guide : `python tools/plugin_new.py pack <dossier>`.
