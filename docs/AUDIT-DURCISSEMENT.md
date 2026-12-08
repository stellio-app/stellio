# Durcissement suite à l'audit La Moulinette AI (01/12/2026)

Scan local en lecture seule (bandit + detect-secrets) du dépôt `stellio`.

| Constat | Action |
|---|---|
| 7 alertes bandit HIGH : MD5/SHA1 (B324) et `extractall` (B202) | MD5/SHA1 passent par `modules/_hashing.py` (`usedforsecurity=False`, repli Python 3.8) ; `extractall` annoté `nosec B202` (chemins/membres déjà validés par `safe_extract_*`). Résultat : 0 alerte HIGH |
| 9 alertes B314 (XML) | Le repli sans defusedxml refuse désormais DTD/entités avant analyse ; `defusedxml` reste dans requirements.txt |
| « Chaîne ressemblant à un secret » | detect-secrets ne trouve rien. Candidats probables (faux positifs) : préfixes `stl_` et `whsec_`, empreintes SHA-256 de vérification. Non confirmé : le rapport ne localise pas la chaîne |
| Jeton en clair en mémoire | `DESKTOP_APP_TOKEN` : aléatoire par processus, jamais écrit sur disque, comparé en temps constant. Non modifié |

Limites : les 152 alertes MEDIUM restantes (SQL construit par f-string avec colonnes fixes, `eval` de décorateurs internes, `urlopen`) n'ont pas été auditées une à une.
