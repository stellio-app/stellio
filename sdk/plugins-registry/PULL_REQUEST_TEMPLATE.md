## Ajout / mise à jour d'un plugin au catalogue

- **Plugin** : `<id>` — version `<x.y.z>`
- **Dépôt du code** : <lien>
- **Archive (release)** : <lien https direct vers le .zip>
- **SHA-256** : `<empreinte>` (affichée par `python tools/plugin_new.py pack` ou par le workflow de release)

### Contrôles
- [ ] `python tools/plugin_new.py pack <dossier>` réussit (manifeste valable, archive ≤ 2 Mo)
- [ ] L'`id`, la `version` et les `permissions` de l'entrée correspondent à `plugin.json`
- [ ] Chaque permission demandée est justifiée dans le README du plugin
- [ ] Licence présente (MIT, Apache-2.0, GPL, …) et code lisible (pas de code obfusqué ni de téléchargement de code à l'exécution)
- [ ] Aucune donnée n'est envoyée hors de la machine sans configuration explicite de l'utilisateur
- [ ] Logo : https, PNG/JPEG/WebP, 200 Ko max (optionnel)

### Ce que fait le plugin (2-3 lignes)

