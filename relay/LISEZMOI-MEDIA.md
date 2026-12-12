# Issues Stellio : captures d'écran et vidéos

Le relais (`worker.js`) crée les issues GitHub pour Stellio. Il reçoit aussi des **captures d'écran (PNG, JPEG, GIF, WebP, 8 Mo max)
et des vidéos (MP4, WebM, MOV, 40 Mo max)**, au plus 5 par demande. GitHub n'offre aucune API officielle pour « joindre » un fichier
à une issue : le fichier est donc hébergé, et l'issue contient un lien (image affichée, ou lien de la vidéo).

## Deux façons d'héberger (le relais choisit tout seul)

1. **Release GitHub (par défaut, rien à activer chez Cloudflare)** : chaque mois le relais crée une release `stellio-media-AAAA-MM`
   (marquée « pré-version », sans effet sur vos vraies versions) et y dépose les fichiers comme pièces jointes de la release.
   Condition : l'accès GitHub du relais (**GitHub App** ou jeton personnel) doit avoir **Contents : Read and write** en plus de **Issues : Read and write**
   (pour une GitHub App : réglages de l'App, puis accepter la nouvelle permission sur la page d'installation ; voir `GUIDE-CLOUDFLARE.md`). Le dépôt doit être **public** pour que les liens s'ouvrent pour tout le monde.
2. **Cloudflare R2 (option)** : si le bucket `MEDIA` est relié dans `wrangler.toml`, il est utilisé à la place (voir `GUIDE-CLOUDFLARE.md`).

Pour ne pas polluer les releases ni les notifications du dépôt principal, définissez `MEDIA_REPO` = un dépôt public dédié (ex. `stellio-app/stellio-media`) où l'App est installée
(voir `GUIDE-CLOUDFLARE.md`, étape 1 bis).

Pour tout désactiver : `MEDIA_STORAGE = "off"` dans `[vars]` de `wrangler.toml`.

## Mise en place avec les releases GitHub

1. Jeton GitHub : ajoutez la permission *Contents : Read and write* (voir `GUIDE-CLOUDFLARE.md`, étape 3) puis `npx wrangler secret put GITHUB_TOKEN`.
2. Depuis `relay/` : `npx wrangler deploy`.
3. Vérification : `curl https://stellio-issue-relay.app-stellio.workers.dev/` doit répondre `{"ok":true,"media":true,"storage":"release",...}`.
   Tant que `media` vaut `false` (ancien relais ou `MEDIA_STORAGE="off"`), Stellio affiche la zone de pièces jointes grisée avec une explication.

## Ce qu'il faut savoir

- **Tout est public** : les liens sont dans une issue publique. Stellio le rappelle et propose le flou pour masquer une information.
- Les fichiers sont reconnus d'après leurs premiers octets : SVG, HTML et tout autre type sont refusés. Avec les releases, seules les pièces
  nommées `<32 caractères>.png/jpg/gif/webp/mp4/mov/webm` déposées par le relais sont reprises dans une issue.
- **Nettoyage automatique** : si le secret `WEBHOOK_SECRET` et le webhook de la GitHub App (URL `<relais>/webhook`, événement *Issues*) sont réglés, supprimer une issue supprime ses fichiers (voir GUIDE-CLOUDFLARE.md, étape 9). Sans cela, rien n'est supprimé automatiquement.
- Une release GitHub accepte 1000 pièces : une nouvelle release est créée chaque mois.
- Pour supprimer un fichier : page de la release sur GitHub › supprimer la pièce (ou `gh release delete-asset stellio-media-AAAA-MM <nom>`).
  Avec R2 : `npx wrangler r2 object delete stellio-issue-media/<identifiant>`.
- La limite par adresse IP est de 15 requêtes par minute (`wrangler.toml`), chaque fichier est une requête.
- Non vérifié ici : le déploiement réel, l'affichage des images de release dans une issue GitHub (attendu normal pour un dépôt public),
  et les droits exacts demandés par GitHub pour créer une release avec un jeton fin.

## Code joint (v1.3.5)

Le relais accepte un champ facultatif `code` dans `POST /issue` : jusqu'à 3 extraits `{name, lang, content}`, 30 000 caractères au total. Le contenu est recopié tel quel dans un bloc `<details>` (clôture de backticks plus longue que ceux du code, aucune neutralisation des `@`). `GET /` annonce `code: true`. **Redéployer le worker** (`relay/worker.js`) pour activer le bouton « Ajouter du code » dans Stellio ; tant qu'il n'est pas à jour, le bouton reste masqué.
