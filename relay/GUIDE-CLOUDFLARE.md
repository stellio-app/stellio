# Guide complet : pièces jointes (captures et vidéos) des demandes Stellio

Ce guide décrit, dans l'ordre et sans terminal, tout ce qu'il faut pour que **Suggestions & signalements** envoie des captures d'écran et des vidéos qui s'affichent dans l'issue GitHub,
**sans rien ajouter dans les Releases du dépôt `stellio`**. Il est écrit pour la configuration réelle de Stellio :

- les issues sont créées par la **GitHub App « Stellio Feedback »** (auteur `stellio-feedback[bot]`) ;
- le relais est un **Cloudflare Worker** `stellio-issue-relay` (adresse `https://stellio-issue-relay.app-stellio.workers.dev`), sur le compte Cloudflare lié à l'e-mail « App.stellio… » ;
- les fichiers sont rangés dans un **dépôt public dédié** `stellio-app/stellio-media` (une release par mois à l'intérieur de ce dépôt, invisible depuis `stellio`).

Durée : 20 minutes. Rien n'est payant (ni R2, ni carte bancaire).

## Comment ça marche (pour comprendre les erreurs)

1. L'utilisateur ajoute une capture ou une vidéo dans le formulaire. Stellio l'envoie au relais (`/media`).
2. Le relais vérifie le fichier d'après ses premiers octets (PNG, JPEG, GIF, WebP, MP4, MOV, WebM : pas de SVG ni de HTML), puis le dépose, avec le jeton de la GitHub App, dans une release du dépôt
   `stellio-media` (`stellio-media-AAAA-MM`). Il renvoie un identifiant `gh-NNN`.
3. À l'envoi de la demande, le relais relit lui-même les fichiers chez GitHub à partir de ces identifiants (jamais d'adresse fournie par l'expéditeur) et ajoute les liens dans l'issue :
   image affichée pour une capture, lien cliquable pour une vidéo.

Limites : images 8 Mo, vidéos 40 Mo, 5 fichiers par demande. Les fichiers sont **publics** pour qui connaît le lien.

## Vue d'ensemble des étapes

| # | Où | Quoi |
|---|---|---|
| 1 | GitHub | Permission *Contents* de la GitHub App (déjà faite si votre page d'installation affiche « Read and write access to code and issues ») |
| 2 | GitHub | Créer le dépôt public `stellio-media` |
| 3 | GitHub | Installer l'App sur ce dépôt |
| 4 | Cloudflare | Mettre le dernier `worker.js` dans le Worker |
| 5 | Cloudflare | Vérifier les secrets et ajouter la variable `MEDIA_REPO` |
| 6 | Navigateur / Stellio | Vérifier le relais, puis faire un envoi de test |
| 7 | GitHub | Nettoyer l'ancienne release de test dans `stellio` |
| 8 | GitHub (facultatif) | Régler le webhook Discord |
| 9 | Cloudflare + GitHub (conseillé) | Nettoyage automatique des pièces jointes quand une issue est supprimée |

---

## Étape 1 : la permission « Contents » de la GitHub App

1. Page de l'installation : `https://github.com/settings/installations/173546379` (GitHub › Settings › Applications › Installed GitHub Apps › **Configure** à côté de « Stellio Feedback »).
2. Dans **Permissions**, vous devez lire :
   - *Read access to metadata*
   - *Read and write access to **code** and issues*  ← c'est Contents + Issues.
3. Si vous ne lisez que « issues » : cliquez sur **App settings** (à côté de « Developed by stellio-app ») › menu de gauche **Permissions & events** › *Repository permissions* › **Contents** › **Read and write**
   (et **Issues** › *Read and write*) › **Save changes**. Le compte `stellio-app` étant un compte personnel dont vous êtes propriétaire, le changement s'applique **tout de suite** : aucun bandeau d'acceptation n'apparaît.

## Étape 2 : créer le dépôt `stellio-media`

1. GitHub › bouton **+** (en haut) › **New repository**.
2. *Owner* : `stellio-app`. *Repository name* : `stellio-media`. *Description* (libre) : « Pièces jointes des demandes envoyées depuis Stellio ».
3. Visibilité : **Public** (indispensable : sinon les images ne s'affichent pas pour les autres personnes).
4. Cochez **Add a README file** (le dépôt ne doit pas être vide, GitHub a besoin d'une branche pour créer le marqueur de release).
5. **Create repository**.
6. Conseil : dans le README, écrivez une ligne « Ce dépôt ne contient que des pièces jointes, ne pas supprimer ». Vous pouvez aussi, dans *Settings › General*, décocher **Issues**, **Wikis**,
   **Projects** pour qu'il n'y ait aucune activité à surveiller.

## Étape 3 : installer l'App sur le dépôt `stellio-media`

1. Page de l'installation : `https://github.com/settings/installations/173546379`.
2. Section **Repository access** : *Only select repositories* est déjà choisi. Cliquez sur **Select repositories** › tapez `stellio-media` › cliquez dessus pour l'ajouter.
   (Ou choisissez *All repositories* si vous préférez : plus simple, mais l'App aurait accès à tous vos dépôts.)
3. Vérifiez que la liste contient maintenant **`stellio-app/stellio`** et **`stellio-app/stellio-media`**, puis cliquez sur **Save**.

## Étape 4 : mettre le dernier code dans le Worker (Cloudflare)

Connectez-vous au bon compte Cloudflare : celui où le Worker `stellio-issue-relay` existe (e-mail « App.stellio… »). L'adresse `…app-stellio.workers.dev` n'existe pas sur les autres comptes.
Les noms ci-dessous sont ceux de l'interface anglaise ; en français : *Compute* = *Calcul*, *Workers & Pages* = *Workers et Pages*, *Edit code* = *Modifier le code*, *Deploy* = *Déployer*,
*Settings* = *Paramètres*, *Variables and Secrets* = *Variables et secrets*, *Add* = *Ajouter*.

1. **Compute › Workers & Pages** › cliquez sur **stellio-issue-relay**.
2. **Sauvegarde** : cliquez sur **Edit code**, `Ctrl + A`, `Ctrl + C`, collez dans le Bloc-notes et enregistrez sous `relais-avant-media.js`. C'est votre retour arrière.
3. Dans l'éditeur Cloudflare : `Ctrl + A`, Suppr. Ouvrez le fichier `relay/worker.js` de Stellio 1.3.2 / 1.3.1 (ou `relay-worker-github-app.js` livré avec le zip) avec le Bloc-notes, `Ctrl + A`, `Ctrl + C`,
   puis collez dans l'éditeur (`Ctrl + V`).
4. Cliquez sur **Deploy** (en haut à droite) et confirmez. Le nouveau code est actif en quelques secondes.

## Étape 5 : variables et secrets

Worker › **Settings** › **Variables and Secrets**. Vérifiez que ces noms existent (les valeurs des secrets sont masquées, c'est normal) :

| Type | Nom | Rôle | À faire |
|---|---|---|---|
| Text | `GITHUB_REPO` | dépôt des issues | doit valoir `stellio-app/stellio` |
| Secret | `GITHUB_APP_ID` | numéro de l'App | ne pas modifier |
| Secret | `GITHUB_INSTALLATION_ID` | numéro de l'installation (`173546379`) | ne pas modifier |
| Secret | `GITHUB_APP_PRIVATE_KEY` | clé privée de l'App (fichier `.pem`) | ne pas modifier |
| Secret | `MANAGE_SECRET` (ou `HMAC_SECRET`) | signature des liens « Fermer ma demande » | ne pas modifier |
| Secret | `GITHUB_TOKEN` | ancien jeton personnel | peut rester : l'App est utilisée en priorité. Vous pouvez le supprimer |
| **Text** | **`MEDIA_REPO`** | **dépôt des pièces jointes** | **à ajouter : `stellio-app/stellio-media`** |

Pour ajouter `MEDIA_REPO` : **Add** › *Type* **Text** › *Variable name* `MEDIA_REPO` › *Value* `stellio-app/stellio-media` › **Deploy**.

À ne **pas** faire : ajouter `MEDIA_STORAGE` avec la valeur `off` (cela désactive les pièces jointes) ; ajouter un « R2 bucket » (inutile).

## Étape 6 : vérifier

1. Ouvrez dans le navigateur `https://stellio-issue-relay.app-stellio.workers.dev/`. Résultat attendu :
   `{"ok":true,"media":true,"storage":"release",…}`.
   - `{"service":"stellio-issue-relay","ok":true}` : ancien code encore actif, refaites l'étape 4.
   - `"media":false` : `GITHUB_REPO`/`MEDIA_REPO` ou les secrets de l'App manquent, ou `MEDIA_STORAGE` vaut `off`.
2. Fermez **complètement** Stellio puis relancez-le (il garde la réponse du relais en mémoire 10 minutes). Paramètres › **Suggestions & signalements** : plus de message orange, les boutons
   « Capturer la fenêtre » et « Enregistrer une vidéo » sont actifs.
3. Envoi de test :
   - tapez un titre et une description ;
   - faites une capture avec `Win + Maj + S` puis `Ctrl + V` dans le formulaire (ou « Capturer la fenêtre », puis le bouton ✎ pour annoter) ;
   - ajoutez si vous voulez une vidéo : « Enregistrer une vidéo », choisissez la fenêtre **Stellio** (un écran entier est refusé), puis « Arrêter » ;
   - cochez les deux cases et **Envoyer la demande**.
4. Contrôles sur GitHub :
   - l'issue est créée par `stellio-feedback[bot]`, avec une section « Pièces jointes » et l'image affichée ;
   - dans **`stellio-media` › Releases** : une pré-version « Pièces jointes des demandes AAAA-MM » contient les fichiers ;
   - dans **`stellio` › Releases** : **aucune** nouvelle release ;
   - aucune notification « New release published » dans Discord.
5. Vérifiez aussi qu'une demande **sans** pièce jointe se crée toujours et qu'on peut fermer une demande depuis « Mes demandes ».

## Étape 7 : nettoyer l'ancienne release de test (dans `stellio`)

1. Fermez ou supprimez l'issue de test **#23** (et toute autre issue de test qui contient un lien vers une capture) : leurs images disparaîtraient sinon.
2. `stellio` › **Releases** › « Pièces jointes des demandes 2026-12 » › icône **corbeille** › confirmez. Le *tag* `stellio-media-2026-12` peut rester ou être supprimé (Code › Tags).

## Étape 8 (facultatif) : webhook Discord

Maintenant que `stellio` ne reçoit plus de release de pièces jointes, **ne touchez à rien** : les vraies versions continuent d'être annoncées.
Si vous voulez surveiller aussi `stellio-media`, ce n'est pas utile : ne créez pas de webhook dessus.

---

## Étape 9 (conseillé) : nettoyage automatique quand une issue est supprimée

Quand vous **supprimez** une issue (bouton « Delete issue » en bas de la colonne de droite), GitHub peut prévenir le relais, qui supprime alors les fichiers que cette issue citait dans `stellio-media`. Une release mensuelle devenue vide est supprimée aussi (jamais celle du mois en cours). **Fermer** une issue ne supprime rien : une issue rouverte garde ses images.

Seules les issues créées par Stellio sont concernées (elles se terminent par « Envoyé depuis Stellio »), et seuls les fichiers de `stellio-media` nommés comme ceux du relais sont supprimés. Le dépôt `stellio` n'est jamais modifié par ce nettoyage.

**A. Cloudflare : un secret de plus**
1. Choisissez un mot de passe long et aléatoire (30 caractères ou plus, lettres et chiffres) et gardez-le sous la main.
2. Worker `stellio-issue-relay` › **Settings** › **Variables and Secrets** › **Add** › *Type* **Secret** › *Variable name* `WEBHOOK_SECRET` › *Value* : ce mot de passe › **Deploy**.

**B. GitHub : régler le webhook de l'App**
1. GitHub › votre photo › **Settings** › **Developer settings** › **GitHub Apps** › **Edit** à côté de `Stellio Feedback`.
2. Onglet **General**, bloc **Webhook** : cochez **Active** ; *Webhook URL* : `https://stellio-issue-relay.app-stellio.workers.dev/webhook` ; *Secret* : le même mot de passe ; *SSL verification* : laissez « Enable ». Cliquez **Save changes** en bas de page.
3. Menu de gauche **Permissions & events** › section **Subscribe to events** : cochez **Issues** › **Save changes**. (La permission *Issues* de l'App doit être au moins en lecture ; elle est déjà en écriture.)
4. Menu de gauche **Advanced** › **Recent Deliveries** : vous y verrez chaque appel de GitHub. Un « ping » avec une pastille verte et la réponse `{"ok":true,"pong":true}` prouve que le secret est bon. Si la pastille est rouge : 401 = secrets différents (recollez-le des deux côtés) ; 503 = `WEBHOOK_SECRET` absent dans Cloudflare.

**C. Essai**
1. Envoyez une demande de test avec une capture depuis Stellio. Vérifiez que le fichier apparaît dans `stellio-media` › Releases.
2. Dans l'issue créée : **Delete issue**.
3. Rechargez la release : le fichier doit avoir disparu (quelques secondes). Si ce n'est pas le cas, regardez **Recent Deliveries** (réponse de GitHub) et, côté Cloudflare, Worker › **Logs**.

Option : variable Text `MEDIA_CLEAN_ON_CLOSE` = `1` fait aussi le ménage à la **fermeture** d'une issue (déconseillé).

---

## Dépannage : l'erreur affichée dans la console Python de Stellio

Les messages commencent par `[FEEDBACK] Le relais a refusé la pièce jointe (502)` et se terminent par `"step"` et `"why"` :

| Message `why` | Cause | Solution |
|---|---|---|
| `release create 403 Resource not accessible by personal access token` | le relais utilisait le vieux `GITHUB_TOKEN` | déployer le dernier `worker.js` (l'App est prioritaire) ou donner *Contents : Read and write* au jeton |
| `release create 403 Resource not accessible by integration` | l'App n'a pas *Contents : Read and write*, ou n'est pas installée sur `stellio-media` | étapes 1 et 3 |
| `release lookup 404` / `release create 404` | `MEDIA_REPO` mal écrit, dépôt inexistant, privé, ou App non installée dessus | vérifier le nom `stellio-app/stellio-media` et l'étape 3 |
| `release create 422` | le dépôt `stellio-media` est vide (pas de branche) | ajouter un README (étape 2) |
| `app token 401` | `GITHUB_APP_ID` ou `GITHUB_INSTALLATION_ID` faux, clé privée ne correspondant pas à l'App | recréer une clé (page de l'App › *Private keys* › *Generate a private key*) et remplacer `GITHUB_APP_PRIVATE_KEY` |
| `private key must be PEM…` | `GITHUB_APP_PRIVATE_KEY` mal collée (il faut tout le fichier, lignes BEGIN/END comprises) | recoller le contenu complet du `.pem` |
| `app token 404` | `GITHUB_INSTALLATION_ID` incorrect | l'identifiant est le nombre à la fin de l'adresse `…/settings/installations/NNN` |
| `{"error":"media_not_configured"}` ou zone grisée dans Stellio | `media:false` côté relais | étape 6.1 |
| `{"error":"unsupported_type"}` (415) | format non reconnu (SVG, HTML, WebP animé non standard…) | utiliser PNG, JPEG, GIF, WebP, MP4, MOV, WebM |
| `{"error":"too_large"}` (413) | image > 8 Mo ou vidéo > 40 Mo | raccourcir la vidéo (90 s maximum) ou réduire la capture |
| `rate_limited` (429) | trop d'envois d'un coup sur la même adresse | patienter une minute |

Pour voir les journaux du relais : Worker › onglet **Logs** (ou **Observability**) › activez-les, refaites un envoi.

**Retour arrière** : Edit code › `Ctrl + A` › supprimez › collez `relais-avant-media.js` › Deploy. Stellio retombe sur « pièces jointes non activées » mais les demandes simples continuent de fonctionner.

## Maintenance

- **Clé privée** de l'App : à renouveler seulement si elle fuite (page de l'App › Private keys › Generate, puis remplacer le secret, puis supprimer l'ancienne clé).
- **Taille** : 40 Mo par vidéo ; GitHub recommande de ne pas dépasser 1 Go par dépôt, ce qui laisse de la marge. Les release de `stellio-media` peuvent être supprimées une fois les issues closes depuis longtemps.
- **Nettoyage** : avec l'étape 9, supprimer une issue supprime ses fichiers. Sans elle (ou pour les issues supprimées avant), supprimez à la main les releases de `stellio-media` devenues inutiles.
- **Supprimer une pièce jointe publique par erreur** : `stellio-media` › Releases › la release du mois › **Edit** › supprimer le fichier (le lien dans l'issue ne s'affichera plus).
- **Désactiver complètement** les pièces jointes : variable Text `MEDIA_STORAGE` = `off` › Deploy.

## Sécurité et vie privée

- Les captures et vidéos sont publiques et indexables (supprimées avec l'issue si l'étape 9 est faite) : Stellio le rappelle dans le formulaire et propose l'outil **flou** de l'éditeur pour masquer une information (noms de dossiers, adresses IP, e-mails).
- Le relais n'accepte que des images et vidéos reconnues d'après leurs premiers octets, ne reprend dans une issue que des pièces qu'il a lui-même déposées dans `stellio-media`, et échappe les noms de fichiers.
- La clé de l'App ne quitte jamais Cloudflare. Elle n'a de droits que sur les dépôts où l'App est installée.
- Une vidéo ne doit montrer que la fenêtre Stellio : l'enregistrement d'un écran entier est refusé par Stellio. Cette restriction repose sur ce que le navigateur annonce ; elle n'a pas pu être vérifiée sur tous les systèmes.

## Annexe A : si vous n'utilisez pas de GitHub App (jeton personnel)

Remplacez les secrets de l'App par `GITHUB_TOKEN` (jeton « fine-grained » avec **Issues** et **Contents** en *Read and write*, sur `stellio` **et** `stellio-media`) et `HMAC_SECRET`.
Les issues seront alors publiées par votre compte personnel et non par le bot.

## Annexe B : `cloudflared` (tunnel), sans rapport avec le relais

Utile pour ouvrir à distance un Stellio qui tourne chez vous. Cloudflare › **Zero Trust** › **Networks › Tunnels** › **Create a tunnel** (*Cloudflared*), nom libre, copiez la commande d'installation affichée
pour votre système et exécutez-la sur la machine de Stellio ; dans *Public Hostname* : domaine géré par Cloudflare, type HTTP, URL `localhost:PORT`. Protégez l'accès (compte Stellio avec mot de passe ou Cloudflare Access).
Libellés non vérifiés ici.
