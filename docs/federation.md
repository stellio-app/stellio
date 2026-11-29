# Fédération minimale entre instances (v1.2.4)

Objectif : permettre à des instances Stellio **publiques** de se montrer mutuellement une sélection de modèles, en lecture seule.

## Ce qui est partagé
| Champ | Partagé ? |
|---|---|
| Nom du fichier (sans dossier) | oui |
| Type, taille, date de modification | oui |
| Identifiant | oui — hachage opaque, ne révèle ni chemin ni nom complet |
| Miniature | seulement si « Inclure les miniatures » est coché |
| Fichier 3D / G-code | **jamais** (aucune route de téléchargement) |
| Chemin sur le disque, comptes, imprimantes, coûts | **jamais** |

Le partage est **désactivé par défaut** et se fait **fichier par fichier** (page `interface/federation.html`, lien dans Plugins).

## Format du flux (`GET /api/federation/feed`)
```json
{ "payload": { "version": 1, "instance": "Atelier", "stellio": "1.2.4", "generated": 1790000000, "thumbnails": false,
               "items": [ { "id": "…24 hex…", "name": "support.stl", "type": "stl", "size": 123456, "modified": 1789000000 } ] },
  "pubkey": "<Ed25519 public, base64>", "sig": "<signature base64 de payload en JSON canonique (clés triées, sans espaces)>" }
```
Le flux n'est servi que si le partage est activé (sinon 404). La clé est créée au premier usage, dans `data/federation.json` (droits 0600).

## Suivre une instance
`POST /api/federation/follow {"url": "https://autre.exemple"}` (administrateur). Le flux est téléchargé, sa signature vérifiée, la clé publique **mémorisée au premier contact**. Si la clé change plus tard, le flux est refusé : supprimez puis rajoutez le suivi après avoir vérifié l'empreinte auprès de l'autre administrateur.

## Protections contre le SSRF et les abus
- http(s) uniquement, `https` obligatoire sauf réseau local autorisé explicitement (`STELLIO_FEDERATION_ALLOW_PRIVATE=1`).
- Pas d'identifiants dans l'URL ; résolution DNS vérifiée à chaque requête : **une seule adresse privée, locale, link-local, réservée ou multicast parmi les réponses suffit à refuser**.
- Aucune redirection suivie, 8 s, 1 Mo (flux) / 2 Mo (miniature), types d'image vérifiés, 20 suivis maximum, 2000 éléments maximum.
- Les miniatures distantes sont relayées par votre serveur (le navigateur ne contacte jamais l'autre instance).
- Les champs reçus sont tronqués et typés ; le navigateur les affiche en texte (jamais en HTML).

## Retrait
Le flux est calculé à chaque requête : un fichier retiré du partage disparaît immédiatement du flux ; les suiveurs ne le voient plus à leur prochain rafraîchissement (cache mémoire de 5 minutes, rien n'est stocké sur disque). Il n'existe pas de copie à révoquer puisque aucun fichier n'est transmis.

## Hors périmètre (volontairement)
ActivityPub / Fediverse, téléchargement de fichiers entre instances, notation/commentaires, découverte automatique d'instances, relais. À étudier seulement si l'usage le justifie.
