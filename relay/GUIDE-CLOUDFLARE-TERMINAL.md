# Guide Cloudflare en lignes de commande (version avec terminal ; la version interface web est `GUIDE-CLOUDFLARE.md`)

Ce guide met en place le **relais** : un petit programme (Cloudflare Worker) qui crée les issues GitHub à la place des utilisateurs
(sans compte GitHub chez eux) et qui range les **captures d'écran et vidéos** comme pièces d'une release GitHub de votre dépôt (ou, en option, dans un stockage **R2**).
Tout se fait depuis le dossier `relay/` du projet. Durée : environ 20 minutes la première fois.

> Ne pas confondre avec **`cloudflared`** (le tunnel Cloudflare, qui expose un service local sur Internet) : ce guide n'en a pas
> besoin. Une section à la fin explique comment l'utiliser si vous voulez ouvrir votre Stellio à distance.

> **Relais déjà déployé auparavant** (adresse `stellio-issue-relay.app-stellio.workers.dev`) : les secrets existent déjà. Il suffit de : (a) ajouter la permission *Contents : Read and write* au jeton GitHub (étape 3) puis `npx wrangler secret put GITHUB_TOKEN` ; (b) `npx wrangler deploy` (étape 6) ; (c) vérifier (étape 7). **R2 n'est plus nécessaire** : l'étape 5 est facultative.

## À lire d'abord : quel type d'accès GitHub utilise votre relais ?

Dans Cloudflare › votre Worker › **Paramètres › Variables et secrets**, regardez les **noms** des secrets (les valeurs sont masquées) :

- **`GITHUB_APP_ID`, `GITHUB_INSTALLATION_ID`, `GITHUB_APP_PRIVATE_KEY`** (+ `MANAGE_SECRET`) : le relais utilise une **GitHub App** (les issues sont publiées par
  `votre-app[bot]`, par exemple `stellio-feedback[bot]`). C'est le cas de Stellio. Le `worker.js` fourni gère ce mode **et** les secrets inchangés.
  Il n'y a rien à créer : voir « Mise à jour d'un relais GitHub App » ci-dessous.
- **`GITHUB_TOKEN`** (+ `HMAC_SECRET`) : jeton personnel, voir les parties A à C.

### Mise à jour d'un relais GitHub App (pour ajouter les captures et vidéos)

1. **Sauvegarde** : Worker › **Modifier le code** › `Ctrl + A`, `Ctrl + C`, collez dans un fichier `relais-ancien.js` que vous gardez. En cas de souci, il suffit de le recoller et de déployer.
2. **Permission de l'App** : GitHub › votre organisation/compte › **Settings › Developer settings › GitHub Apps › Stellio Feedback › Permissions & events**.
   Repository permissions › **Contents** : *Read and write* (en plus de **Issues** : *Read and write*) › **Save changes**.
3. **Accepter la permission** : GitHub › Settings › **Applications › Installed GitHub Apps** (ou l'organisation › Settings › GitHub Apps) › **Configure** à côté de
   « Stellio Feedback » › un bandeau propose d'**accepter les nouvelles permissions** › acceptez. Sans cela, GitHub refuse le dépôt des fichiers.
4. **Clé privée** : `GITHUB_APP_PRIVATE_KEY` peut commencer par `-----BEGIN RSA PRIVATE KEY-----` (fichier `.pem` de GitHub) ou `-----BEGIN PRIVATE KEY-----` : les deux sont acceptés.
5. **Nouveau code** : Worker › **Modifier le code** › `Ctrl + A` › supprimez › collez le contenu de `relay/worker.js` › **Déployer**.
6. Les secrets existants ne changent pas. Si votre secret de signature s'appelle `MANAGE_SECRET`, il est utilisé tel quel ; sinon `HMAC_SECRET`.
   **Si vos anciens liens de gestion cessent de fonctionner** (bouton « Fermer ma demande » dans « Mes demandes »), c'est que votre relais signait autrement :
   remettez l'ancien code et dites-le moi.
7. **Vérifier** : ouvrez l'adresse du relais dans le navigateur : `"media":true,"storage":"release"`. Puis envoyez une demande de test avec une capture.

> Limite par adresse : votre `wrangler.toml` actuel autorise 5 demandes par minute. Chaque capture compte pour une demande (une issue avec 3 captures = 4). Celui du dossier
> `relay/` autorise 15 par minute ; si vous déployez avec le terminal, prenez-le.

---

## 0. Ce qu'il vous faut

- Un compte Cloudflare gratuit : https://dash.cloudflare.com/sign-up
- Node.js 18 ou plus récent (https://nodejs.org) : `node -v` doit répondre un numéro de version.
- Un compte GitHub avec le dépôt où les issues doivent arriver.
- Un terminal ouvert dans le dossier `relay/` de Stellio.

## 1. Se connecter à Cloudflare depuis le terminal

```
npx wrangler login
```
Une page s'ouvre dans le navigateur : cliquez sur « Allow ». Vérification : `npx wrangler whoami` affiche votre compte.
Notez le nom de votre « sous-domaine workers.dev » (Cloudflare › Workers & Pages › onglet Overview, ou il vous est demandé
au premier déploiement). Il fait partie de l'adresse finale : `https://stellio-issue-relay.<votre-sous-domaine>.workers.dev`.

## 2. Vérifier `wrangler.toml`

- `name = "stellio-issue-relay"` : nom du Worker (fait partie de l'adresse).
- `GITHUB_REPO = "stellio-app/stellio"` : **remplacez par `votre-compte/votre-dépôt`** (celui qui recevra les issues).
- Bloc `[[r2_buckets]]` : relie le bucket `stellio-issue-media`. Supprimez-le seulement si vous ne voulez pas de pièces jointes.

## 3. Créer le jeton GitHub (secret `GITHUB_TOKEN`)

1. GitHub › Settings › Developer settings › Personal access tokens › **Fine-grained tokens** › Generate new token.
2. « Repository access » : *Only select repositories* → votre dépôt.
3. « Permissions › Repository permissions » : **Issues : Read and write** et, pour les captures/vidéos hébergées dans une release, **Contents : Read and write** (rien d'autre).
4. Choisissez une expiration (par exemple 1 an) et notez la date : il faudra le renouveler.
5. Copiez le jeton (il commence par `github_pat_`), il ne sera plus affiché.

## 4. Enregistrer les deux secrets

```
npx wrangler secret put GITHUB_TOKEN
npx wrangler secret put HMAC_SECRET
```
- `GITHUB_TOKEN` : collez le jeton de l'étape 3.
- `HMAC_SECRET` : une longue chaîne aléatoire, par exemple générée avec `openssl rand -hex 32` (ou `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`).
  Elle sert à signer les liens de suivi des demandes ; **gardez-la** : si elle change, les utilisateurs ne retrouvent plus leurs anciennes demandes.

Les secrets restent chez Cloudflare, jamais dans le dépôt Git.

## 5. (Facultatif) Héberger les captures/vidéos dans Cloudflare R2 au lieu des releases GitHub

Par défaut, les fichiers vont dans une release GitHub du dépôt (rien à faire). Pour utiliser R2 à la place, il faut aussi retirer les `#` du bloc `[[r2_buckets]]` de `wrangler.toml`.


1. Cloudflare › **R2 Object Storage** › « Purchase R2 / Get started » : activez R2. Cloudflare peut demander un moyen de paiement
   même pour l'offre gratuite (10 Go de stockage inclus et pas de frais de sortie d'après leur page tarifs : vérifiez-la, elle peut changer).
2. Créez le bucket :
   ```
   npx wrangler r2 bucket create stellio-issue-media
   ```
3. Conseil : dans Cloudflare › R2 › votre bucket › Settings, ajoutez une **règle de cycle de vie** (« Object lifecycle rules ») qui
   supprime les objets après par exemple 180 jours, pour que le stockage ne grossisse pas indéfiniment.

## 6. Déployer

```
npx wrangler deploy
```
La dernière ligne affiche l'adresse du relais. Si elle diffère de `https://stellio-issue-relay.app-stellio.workers.dev`, il faut la
reporter dans Stellio (constante `FEEDBACK_RELAY_URL` dans `main.py`) et refaire une version.

## 7. Vérifier

```
curl https://stellio-issue-relay.<votre-sous-domaine>.workers.dev/
```
Réponse attendue : `{"ok":true,"media":true,"storage":"release",...}` (ou `"r2"`).
- `media:false` : le jeton ou `GITHUB_REPO` manquent, `MEDIA_STORAGE = "off"`, ou ancien relais → refaire `npx wrangler deploy`.
- Erreur « github_error » à l'envoi d'une capture : le jeton n'a pas *Contents : Read and write*, ou le dépôt n'est pas celui de `GITHUB_REPO`.
- Erreur 1042 / page Cloudflare : le Worker n'est pas déployé ou l'adresse est fausse.

Test réel : dans Stellio › Paramètres › Suggestions & signalements, envoyez une demande de test avec une capture, puis
vérifiez l'issue sur GitHub (le lien de l'image doit s'ouvrir). Fermez ensuite l'issue de test.
Stellio met la réponse du relais en cache 10 minutes : si le formulaire affiche encore « pièces jointes non activées », attendez ou redémarrez Stellio.

## 8. Maintenance

| Besoin | Commande |
|---|---|
| Voir les journaux en direct | `npx wrangler tail` |
| Changer un secret | `npx wrangler secret put GITHUB_TOKEN` puis `npx wrangler deploy` inutile (effet immédiat) |
| Supprimer un fichier | `npx wrangler r2 object delete stellio-issue-media/<identifiant>` |
| Lister les fichiers | `npx wrangler r2 object list stellio-issue-media` (selon la version de wrangler ; sinon tableau de bord R2) |
| Mettre à jour le relais | modifier `worker.js` puis `npx wrangler deploy` |
| Renouveler le jeton GitHub | créer un nouveau jeton, `secret put GITHUB_TOKEN` |

## 9. Problèmes fréquents

- **401/403 de GitHub dans `wrangler tail`** : jeton expiré, ou sans la permission « Issues : Read and write », ou dépôt non sélectionné.
- **404 de GitHub** : `GITHUB_REPO` est faux (vérifiez `compte/dépôt`) ou le jeton ne voit pas ce dépôt privé.
- **429 « trop de demandes »** : limite de 15 requêtes par minute et par adresse (`wrangler.toml`), chaque fichier compte pour une requête.
- **« R2 not enabled »/erreur de bucket au déploiement** : le bucket n'existe pas encore ou R2 n'est pas activé sur le compte.
- **La vidéo ne se lit pas dans GitHub** : GitHub n'intègre pas les vidéos hébergées ailleurs ; le lien s'ouvre dans le navigateur, c'est normal.
- **Syntaxe `[[unsafe.bindings]]` (limiteur)** : si wrangler la refuse après une mise à jour, voir « Workers Rate Limiting » dans la documentation Cloudflare.

## 10. Sécurité et vie privée

- Les captures et vidéos sont **publiques** pour qui connaît le lien ; Stellio l'indique et propose le flou pour masquer une information.
- Le jeton GitHub n'a que le droit sur les issues d'un seul dépôt : s'il fuite, révoquez-le dans GitHub et recréez-le.
- Seuls les formats image/vidéo reconnus par leurs premiers octets sont acceptés ; HTML et SVG sont refusés.

## Annexe : `cloudflared` (tunnel) pour accéder à Stellio à distance

Sans rapport avec le relais. Utile pour ouvrir un Stellio qui tourne chez vous (LXC, Raspberry Pi…) sans rediriger de port.
1. Installer : https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/ (paquet `cloudflared` pour Debian/Ubuntu, Windows, macOS).
2. Test rapide sans compte ni domaine (adresse temporaire en `trycloudflare.com`) :
   ```
   cloudflared tunnel --url http://localhost:5000
   ```
   (remplacez 5000 par le port de votre Stellio). L'adresse affichée est publique : **créez d'abord un compte Stellio protégé par mot de passe**.
3. Tunnel permanent (nécessite un domaine géré par Cloudflare) :
   ```
   cloudflared tunnel login
   cloudflared tunnel create stellio
   cloudflared tunnel route dns stellio stellio.votre-domaine.fr
   ```
   puis un fichier `~/.cloudflared/config.yml` :
   ```
   tunnel: stellio
   credentials-file: /root/.cloudflared/<ID-du-tunnel>.json
   ingress:
     - hostname: stellio.votre-domaine.fr
       service: http://localhost:5000
     - service: http_status:404
   ```
   et `sudo cloudflared service install` pour le lancer au démarrage.
4. Pour restreindre l'accès, ajoutez Cloudflare Access (Zero Trust) devant le nom de domaine.
Limite : le port par défaut de Stellio et ces commandes n'ont pas été essayés ici ; vérifiez le port dans votre installation.
