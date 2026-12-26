@@@ Home | Accueil
# 🧊 Stellio, votre atelier 3D au même endroit
{{img:dashboard}}

> **Bibliothèque, imprimantes, bobines, coûts et devis : tout est rangé, tout est à portée de clic, et tout reste chez vous.**

🔒 **100 % local** · 🆓 **Gratuit et open source** (AGPL v3) · 🌍 **8 langues** · 🖥️ Windows, macOS, Linux, Raspberry Pi, Proxmox · 📱 Android

**[⬇️ Télécharger Stellio](https://github.com/stellio-app/stellio/releases)** · **[💬 Rejoindre le Discord](https://discord.gg/ySxpHvS6bd)**

## ✨ Pourquoi vous allez l'adorer

| Pour vous… | Ce que Stellio change |
|---|---|
| 🗂️ **Une bibliothèque qui se range toute seule** | Miniatures 3D automatiques, étiquettes par IA, recherche en langage naturel, doublons repérés. |
| 🖨️ **Toutes vos imprimantes sur un écran** | Bambu Lab, Prusa, Klipper, OctoPrint, Creality… température, caméra, progression, photo de fin et timelapse. |
| 🚀 **De la bibliothèque à la machine en un clic** | Envoi au slicer avec les bons profils et la bonne bobine (un slicer par imprimante), vérifications avant impression. |
| 🧵 **Vos bobines sous contrôle** | Inventaire, Spoolman, TigerTag, OpenPrintTag, prévision de rupture, rappels de séchage. |
| 💶 **Coûts, devis et commandes** | Coût réel (matière, électricité, usure), devis PDF, suivi client en ligne, factures. |
| 🤖 **Une IA qui reste chez vous** | Ollama en local : étiquetage, recherche, imprimabilité, surveillance des échecs, S.O.S Print. |
| 🛠️ **Les outils qui sauvent une pièce** | Visionneuse 3D, réparation de maillage, conversion, placement automatique, orientations suggérées. |
| 📱 **Partout avec vous** | Téléphone (PWA et application Android), accès à distance, notifications push, Home Assistant. |

## 🚀 Démarrer en 3 minutes

1. **Installez** Stellio : un installateur, un AppImage, ou une commande sur Raspberry Pi et Proxmox ([Installation](fr-Installation)).
2. **Ajoutez un dossier** contenant vos modèles : Stellio les range et crée les miniatures 3D tout seul.
3. **Ajoutez une imprimante** (facultatif) : elle est détectée automatiquement sur votre réseau.

👉 La suite : les [Premiers pas](fr-Getting-Started), puis le [Guide pas à pas](fr-How-To) qui explique **chaque fonction et comment s'en servir**.

## 🧭 Explorer le wiki

| Je veux… | Page |
|---|---|
| Savoir me servir de chaque fonction | [Guide pas à pas](fr-How-To) |
| Installer Stellio | [Installation](fr-Installation) |
| Faire mes premiers pas | [Premiers pas](fr-Getting-Started) |
| Gérer mes fichiers 3D | [Bibliothèque](fr-Library) |
| Connecter mes imprimantes | [Imprimantes](fr-Printers) |
| Suivre mes bobines | [Filament](fr-Filament) |
| Télécharger des modèles | [Téléchargements](fr-Downloads) |
| Utiliser l'IA et S.O.S Print | [Intelligence artificielle](fr-AI) |
| Calculer coûts, devis, factures | [Coûts et gestion](fr-Costs-and-Management) |
| Y accéder depuis mon téléphone | [Accès distant et mobile](fr-Remote-Access) |
| Installer sur Raspberry Pi / Proxmox | [Édition serveur](fr-Server-Edition) |
| Régler, sauvegarder, comprendre mes données | [Réglages et données](fr-Settings-and-Data) |
| Résoudre un problème | [Dépannage](fr-Troubleshooting) |
| Contribuer au projet | [Contribuer](fr-Contributing) |
| Voir les nouveautés de chaque version | [Nouveautés](fr-Changelog) |

> 🔒 **Philosophie** : vos données restent chez vous. Tout fonctionne en local ; par défaut, rien ne quitte votre machine.

## Liens utiles

- 🌐 Site : [stellio-app.com](https://stellio-app.com)
- 📦 [Téléchargements (Releases)](https://github.com/stellio-app/stellio/releases)
- 🐛 [Signaler un bug](https://github.com/stellio-app/stellio/issues) · 💡 [Proposer une idée](https://github.com/stellio-app/stellio/discussions) · 💬 [Discord](https://discord.gg/ySxpHvS6bd)
- 📜 Licence **AGPL v3**

@@@ Installation | Installation
# Installation

| Plateforme | Fichier / méthode | Mode |
|---|---|---|
| 🪟 Windows | `Stellio-Setup-<version>.exe` | Application de bureau |
| 🪟 Windows portable | `Stellio-v<version>-portable-win64.zip` | Application de bureau, sans installation |
| 🍎 macOS | `.dmg` (Apple Silicon `arm64` ou Intel `x86_64`) | Application de bureau |
| 🐧 Linux | `Stellio-v<version>-x86_64.AppImage` | Application de bureau |
| 🍓 Raspberry Pi / Linux | `install-pi.sh` | Serveur (navigateur) |
| 🖥️ Proxmox VE | `stellio-lxc.sh` | Conteneur LXC en une commande |
| 📲 Android | APK compagnon | Voir [Accès distant et mobile](fr-Remote-Access) |

Tous les fichiers sont sur la page [Releases](https://github.com/stellio-app/stellio/releases) et accompagnés d'une somme de contrôle `.sha256`.

## Windows

1. Téléchargez l'installateur depuis les Releases.
2. Lancez `Stellio-Setup-<version>.exe`.
3. Terminé.

**Version portable** : dézippez où vous voulez (disque, clé USB) et lancez `Stellio.exe`. Vos données restent dans le dossier `data` à côté de l'exécutable (gardez le fichier `portable.flag`).

> ⚠️ L'installateur n'est **pas signé** : Windows SmartScreen peut afficher un avertissement. Vérifiez le `.sha256` si vous le souhaitez ; la mise à jour intégrée le contrôle avant d'installer.

> 💡 Si la fenêtre intégrée ne peut pas s'ouvrir (WebView2 ou `Python.Runtime.dll` bloqué, souvent après un téléchargement), Stellio s'ouvre dans une fenêtre séparée Edge/Chrome et s'arrête quand vous la fermez. Pour retrouver la fenêtre intégrée : clic droit sur le zip → Propriétés → **Débloquer**, puis dézippez à nouveau. Le détail est dans `data\stellio.log`.

## macOS

Ouvrez le `.dmg` et glissez Stellio dans Applications. Choisissez le fichier adapté à votre Mac : `arm64` (M1, M2, M3…) ou `x86_64` (Intel). Les versions ne sont pas notariées : au premier lancement, clic droit → **Ouvrir**.

> Si l'écran reste blanc : le port 5000 est peut-être pris par le « Récepteur AirPlay » de macOS. Stellio choisit alors automatiquement un autre port libre. Voir [Dépannage](fr-Troubleshooting).

## Linux (AppImage)

```bash
chmod +x Stellio-v*-x86_64.AppImage
./Stellio-v*-x86_64.AppImage
```
L'AppImage embarque ses informations de mise à jour (`.zsync`).

## Raspberry Pi / serveur Linux

Mode **serveur sans interface** : Stellio tourne en arrière-plan et s'utilise depuis un navigateur. Voir [Édition serveur](fr-Server-Edition) pour le détail.

```bash
curl -O https://raw.githubusercontent.com/stellio-app/stellio/main/install-pi.sh
chmod +x install-pi.sh
./install-pi.sh
```

## Proxmox VE

Dans le **Shell de l'hôte Proxmox** :
```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/stellio-app/stellio/main/stellio-lxc.sh)"
```
Détails dans [Édition serveur](fr-Server-Edition).

## Mises à jour

- **Bureau** : Stellio détecte les nouvelles versions depuis GitHub et applique un patch `.zip` (même mécanisme sur Windows, macOS et Linux). Le widget « Mise à jour » du tableau de bord ouvre la fenêtre de mise à jour.
- **Serveur** : même mise à jour automatique, ou `update-stellio` (conteneur LXC) / `./install-pi.sh` (Raspberry Pi).
- Au premier lancement de chaque version, les modules manquants (devis PDF, import de tableur, notifications…) sont téléchargés automatiquement.

@@@ Getting-Started | Premiers pas
# Premiers pas
{{img:library}}

La barre de gauche est un **rail** d'icônes ; un clic sur une catégorie ouvre son **volet** à droite, qui se referme après votre choix.

{{img:sidebar-panel}}


## 1. Premier lancement
Stellio affiche une **visite guidée** et une liste de démarrage (« Premiers pas »). Vous pouvez relancer la visite à tout moment depuis les Réglages.

## 2. Créer votre compte
Les comptes sont **locaux** : mot de passe + code de récupération + question secrète. La réinitialisation du mot de passe est 100 % locale, sans e-mail ni internet.

## 3. Ajouter vos sources
Une **source** est un dossier ou un partage qui contient vos modèles :
- dossier local, fichier isolé, partage **SMB** ou **NFS** ;
- les dossiers 3D détectés sur votre ordinateur vous sont **suggérés** et s'ajoutent en un clic ;
- pour chaque source, vous choisissez les types de fichiers affichés.

Stellio scanne alors vos fichiers et génère les miniatures 3D en arrière-plan.

## 4. Ajouter une imprimante (facultatif)
Allez dans la page **Imprimantes** : la découverte réseau propose les machines détectées. Voir [Imprimantes](fr-Printers).

## 5. Choisir votre slicer
Stellio détecte automatiquement vos slicers installés (OrcaSlicer, Bambu Studio, PrusaSlicer, Cura…). Le bouton d'envoi ouvre le fichier directement dans le slicer.

## Tableau de bord
La page d'accueil réunit impressions en cours, stock bas, impressions et fichiers récents. Les **widgets** (une vingtaine) se réorganisent par glisser-déposer et peuvent être masqués : impressions en cours, stock bas, derniers S.O.S Print, suggestions, instances Stellio, projets terminés, galerie, devis…

## Navigation
La barre de gauche est un **rail étroit** : Accueil, Bibliothèque, Impression, Filament, Outils et Suivi. Cliquez une catégorie pour ouvrir son **volet** ; il se referme après votre choix. Les pastilles de notification des pages d'une catégorie sont **additionnées** sur son icône. En bas : Mode atelier, Aide, **Mises à jour** et Paramètres. **Projets** et **Déjà imprimés** se trouvent dans Impression.

## Outils du quotidien
- **Palette de commandes** `Ctrl+K` : naviguer, lancer une action, retrouver un fichier, une étiquette, une bobine ou un profil.
- **Centre de notifications** (cloche) : fin d'impression, échec, maintenance, stock bas, séchage de bobine.
- **Widget flottant** de progression de l'impression en cours, visible sur toutes les pages.
- **Raccourcis clavier** : voir [Réglages et données](fr-Settings-and-Data).

## Profils d'usage
Au premier lancement, Stellio propose un **profil** pour garder une interface simple. Il se change à tout moment dans **Paramètres › Profil d'usage** et règle d'un coup la barre latérale et les widgets de l'accueil.

- **Maker** : l'essentiel (bibliothèque, impression, matières) ; les outils avancés et les widgets d'atelier sont masqués.
- **Atelier** : tout le suivi (file d'impression, caméras, MQTT, stock, devis).
- **Tout** : toutes les entrées et tous les widgets.

Ensuite, ajustez à la main dans **Paramètres › Éléments de navigation** et avec le bouton **Personnaliser** de l'accueil. Les widgets de l'accueil sont repliables (chevron dans l'en-tête, repliés par défaut).

## Cas d'usage

### Maker débutant : ranger ses fichiers
Choisissez le profil **Maker**, ajoutez votre dossier de modèles comme source, puis classez avec les tags et les collections. Envoyez un fichier au slicer depuis son menu d'actions ; la mention « Non envoyé au slicer » retire l'envoi.

### Suivre ses impressions et ses bobines
Ajoutez votre imprimante, notez le résultat (réussi / raté) dans « Déjà imprimé » et renseignez la bobine utilisée : l'inventaire de filament et les statistiques se mettent à jour.

### Atelier : devis et suivi des commandes
Profil **Atelier** : file d'impression, widgets caméras et MQTT, puis l'écran **Gestion** pour les devis clients (coût matière, machine, temps).

### Ferme d'impression
Ajoutez plusieurs imprimantes, activez MQTT/caméras, utilisez la file d'impression et les alertes ; déployez Stellio avec **Docker** ou **Proxmox LXC** pour qu'il tourne en continu.

### Télécharger depuis MakerWorld / Thingiverse
Connectez vos comptes externes (Paramètres), cherchez dans **Téléchargement**, puis laissez Stellio ranger le fichier dans la source choisie.

@@@ How-To | Guide pas à pas
# Guide pas à pas

Chaque fonction de Stellio, **à quoi elle sert et comment s'en servir**. Les détails techniques sont dans les autres pages ; ici, on fait.

> 💡 Dans toute l'application : `Ctrl+K` ouvre la **palette de commandes** (aller quelque part, lancer une action, retrouver un fichier, une étiquette, une bobine) et `?` affiche les raccourcis.

## Se repérer dans Stellio

| Menu | À quoi ça sert |
|---|---|
| **Tableau de bord** | Impressions en cours, stock bas, fichiers récents ; widgets réorganisables. |
| **Bibliothèque** | Tous vos modèles 3D, avec miniatures, étiquettes, filtres et recherche. |
| **À imprimer bientôt** | Votre liste d'attente d'impressions, réordonnable. |
| **Projets** | Plusieurs fichiers regroupés pour un même objet. |
| **Imprimantes** | Suivi en direct, envoi, maintenance, pièces d'usure. |
| **Inventaire filament** | Vos bobines, la prévision de rupture, le séchage. |
| **Historique** | Chaque impression envoyée, notée réussie ou ratée. |
| **Galerie** | Les photos de vos impressions. |
| **Statistiques** | Fiabilité, consommation, formats, rapports. |
| **Gestion** | Coûts, devis clients, commandes, comptabilité. |
| **Mode atelier** | Affichage plein écran pour tablette ou téléphone. |
| **S.O.S Print** | Diagnostic guidé d'un échec d'impression. |
| **Télécharger** | Récupérer des modèles depuis Printables, MakerWorld, Thingiverse… |
| **Réparation** | Trouver et réparer les maillages abîmés. |
| **Convertisseur** | Passer d'un format 3D à un autre. |
| **Doublons** | Repérer les fichiers en double. |
| **Corbeille** | Restaurer ce que vous avez supprimé. |
| **Paramètres** | Apparence, slicer, IA, sauvegardes, accès à distance. |

## Ajouter et retrouver mes fichiers

1. Cliquez **Ajouter une source** (ou `Ctrl+K` puis « Ajouter une source ») et choisissez un **dossier**, un fichier isolé ou un partage **SMB / NFS**. Les dossiers 3D trouvés sur votre ordinateur sont suggérés.
2. Stellio scanne et crée les **miniatures 3D** en arrière-plan ; la génération se met en pause quand vous utilisez l'application.
3. Pour retrouver un modèle : tapez dans la barre de **recherche**, ou décrivez-le en langage naturel (« un support pour casque ») avec la recherche par IA.
4. Glissez-déposez des fichiers 3D depuis l'explorateur pour les ajouter directement.

💡 Les archives (ZIP, RAR, 7z, TAR) s'explorent sans les extraire.

## Organiser avec étiquettes, favoris et filtres

1. Ouvrez le menu **⋯** d'un fichier, ou sélectionnez-en plusieurs (`Maj+clic` pour une plage) pour agir en masse.
2. Ajoutez des **étiquettes** colorées à la main, ou laissez l'IA les proposer ; `T` ouvre le gestionnaire d'étiquettes.
3. Cliquez l'étoile pour passer un modèle en **favori** (`F` ouvre les favoris).
4. Combinez les **filtres** (type, taille, poids, statut d'impression, « Stock de filament ») puis **enregistrez** le filtre pour le réutiliser.
5. Pour renommer beaucoup de fichiers : **Renommage en masse** (rechercher/remplacer, préfixe, suffixe, numérotation), avec aperçu avant validation.

## Regarder et préparer un modèle en 3D

1. Cliquez la miniature d'un fichier : la **visionneuse 3D** s'ouvre (elle fonctionne hors ligne).
2. Tournez, zoomez ; pour un 3MF multi-plateaux, passez d'un plateau à l'autre.
3. Lancez l'**analyse d'imprimabilité** (surplombs) : Stellio propose des **orientations** conseillées.
4. Utilisez le **placement automatique** pour disposer plusieurs pièces sur le plateau de votre imprimante.
5. Envoyez le résultat au slicer depuis la visionneuse.

## Réparer un maillage abîmé

1. Ouvrez **Réparation** : Stellio liste les fichiers avec des trous ou des arêtes ouvertes (analyse aussi faite en arrière-plan à la création des miniatures).
2. Choisissez un fichier et lancez la **réparation** ; comparez l'**avant / après**.
3. Le fichier est réparé sur place ; une copie de sécurité `.bak` est conservée au cas où.

## Convertir des fichiers

1. Ouvrez **Convertisseur** et choisissez un ou plusieurs fichiers (STL, 3MF, OBJ, PLY, AMF, STEP).
2. Sélectionnez le format de sortie : STL, 3MF, OBJ, PLY, OFF ou GLB.
3. Cochez au besoin **Réparer automatiquement le maillage** et **Supprimer le fichier d'origine**.
4. Lancez. Une conversion en lot peut être annulée à tout moment : les fichiers déjà convertis sont conservés.

## Agrandir un modèle grandeur nature (BigPrint)
BigPrint (menu **Outils**) agrandit un modèle à la taille voulue — 1,8 m ou plus — et le découpe en pièces qui tiennent sur votre plateau : pièces évidées, goujons d'assemblage et numéro gravé sur chaque pièce. Le calcul est assuré par le moteur open source [bigprint](https://github.com/PooterTF/bigprint) (AGPL-3.0, de Michael Christopher Stone), intégré à Stellio.

{{img:bigprint}}

1. Choisissez le modèle : **Choisir dans la bibliothèque**, **Importer un fichier**, ou le bouton **Envoyer vers BigPrint** du menu **Actions** d'un fichier (STL, 3MF, OBJ, PLY).
2. Indiquez la **taille finale** (hauteur, largeur, profondeur ou facteur d'échelle) et votre **imprimante** (liste de modèles ou dimensions personnalisées).
3. Réglez la **solidité** (usage, matière, évidement, épaisseur de coque) et les **goujons** ; les options avancées (axe vertical, marge, lissage…) sont repliées.
4. Cliquez **Aperçu** : Stellio affiche les pièces en vue éclatée, le poids de filament, le coût estimé et le tableau des pièces. Un calcul peut être annulé à tout moment.

{{img:bigprint-result}}

Choisissez où enregistrer (source de la bibliothèque, sous-dossier, création de dossier possible, partages réseau compris), puis **Enregistrer les fichiers** : pièces STL, projet 3MF, goujons, rapport et aperçu sont copiés dans le dossier `<modèle>_bigprint`.

Si vous changez un réglage après l'aperçu, relancez-le avant d'enregistrer.

## Faire le ménage : doublons et corbeille

1. Ouvrez **Doublons** : les fichiers identiques, et ceux de **géométrie proche** (même modèle renommé ou ré-exporté), sont regroupés.
2. Gardez celui que vous voulez et supprimez les autres.
3. Une suppression par erreur ? `Ctrl+Z` l'annule pendant 5 minutes ; la **Corbeille** garde les éléments plus longtemps et permet de les restaurer ou de les supprimer définitivement.

## Regrouper des fichiers en projets

1. Ouvrez **Projets** et créez un projet ; ajoutez-y les fichiers d'un même objet (corps, couvercle, supports…).
2. Un 3MF **multi-plateaux** ajouté à un projet est découpé en un 3MF par plateau (action aussi disponible : **Découper les plateaux**, dans le menu ⋯).
3. Suivez l'avancement (« En cours » / « Terminés ») et cliquez **Coût du projet** pour chiffrer tout l'ensemble.

## Télécharger des modèles

1. Ouvrez **Télécharger** (ou `Ctrl+N`) et collez le lien d'un modèle (Printables, MakerWorld, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space).
2. Connectez le compte demandé une fois (voir [Téléchargements](fr-Downloads)).
3. Choisissez la **source** de destination : le fichier arrive avec son **origine** (lien, auteur, licence).
4. Stellio vérifie chaque jour si une **nouvelle version** du modèle existe ; **Mes likes** et **Mes créations** retrouvent vos modèles sur les comptes connectés.

## Connecter une imprimante

1. Ouvrez **Imprimantes → Ajouter** : la **détection réseau** propose les machines trouvées ; sinon saisissez type, adresse et clé d'accès.
2. Indiquez le **volume d'impression** (X, Y, Z) : Stellio vous avertit avant l'envoi si une pièce est trop grande.
3. Choisissez, si vous le souhaitez, le **slicer de cette imprimante** (1.0.8) : c'est lui qui s'ouvrira pour cette machine.
4. Activez les options utiles : **timelapse**, **photo de fin d'impression**, **surveillance IA**, **prise connectée** (consommation réelle).

## Envoyer un fichier au slicer

1. Depuis la bibliothèque ou la visionneuse, cliquez **Envoyer au slicer**.
2. Dans la fenêtre : regardez l'**estimation** (poids, temps), choisissez l'**imprimante**, la **bobine** et le **profil de réglages** — ou laissez « Automatique ».
3. Lisez les **vérifications avant impression** : bobine à sécher, filament abrasif, volume dépassé, matière insuffisante.
4. Cliquez **Envoyer** : le fichier s'ouvre dans le slicer de l'imprimante (ou celui des Paramètres), avec les profils rattachés à la machine. La bobine est décomptée si vous l'avez demandé.

💡 Pour rattacher des profils à une imprimante, importez-les depuis les Paramètres → Slicer.

## Préparer la suite : « À imprimer bientôt »

1. Dans le menu **⋯** d'un fichier, choisissez **Ajouter à imprimer bientôt**.
2. Ouvrez **À imprimer bientôt** : glissez pour **réordonner**.
3. Envoyez directement un élément au slicer ou retirez-le de la file.

## Suivre une impression

1. Sur la carte de l'imprimante : température, progression, **caméra en direct** et nom du fichier en cours.
2. Un **widget flottant** montre l'avancement sur toutes les pages.
3. La **cloche** vous prévient (fin, échec, maintenance, stock bas) ; activez les **notifications push** (ntfy, Gotify, Pushover, Telegram, Discord, Slack, webhook) pour être prévenu fenêtre fermée.
4. À 100 %, Stellio prend la **photo de fin** : classez-la *Réussi* ou *Raté* d'un clic. Le **timelapse** est monté automatiquement.

## Noter, réimprimer, retrouver ses photos

1. Ouvrez **Historique** : filtrez par plateforme, résultat ou dates.
2. Notez chaque impression **réussie** ou **ratée** : cela nourrit les recommandations et les statistiques.
3. **Voir le fichier** ou **Réimprimer** comme la dernière fois (mêmes réglages).
4. Retrouvez vos photos dans la **Galerie** ; **Mes G-codes** garde les G-codes liés à un fichier avec le bouton **Ouvrir dans le slicer**.

## Suivre mes bobines

1. Ouvrez **Inventaire filament** : ajoutez vos bobines à la main (ou import Excel/CSV), reliez **Spoolman**, **TigerTag** ou **OpenPrintTag**, ou cherchez une bobine dans l'**Open Filament Database**.
2. À l'envoi au slicer, choisissez la bobine : Stellio **décompte** la consommation et vérifie qu'il en reste assez.
3. Dans **Pesée et prévision**, pesez une bobine : Stellio estime sa **date de rupture** et vous alerte quand elle approche.
4. Marquez le **séchage** d'une bobine pour suivre son état ; utilisez **Racheter** pour ouvrir la boutique du fabricant.

## Calculer un coût et faire un devis

1. Ouvrez le calculateur depuis un fichier (**Coût**) ou un projet (**Coût du projet**).
2. Vérifiez matière, électricité, **usure machine**, **frais fixes**, **marge** et **quantité** : prix unitaire et total s'affichent.
3. Cliquez **Générer le devis (PDF)** : renseignez client et désignation. Le PDF est conservé et retrouvable dans le widget **Devis**.
4. Réglez la marge par défaut dans **Paramètres → Tarification d'impression**.

## Gérer commandes, clients et factures

1. Activez *Activer les fonctions de coût, devis et facturation* dans les Paramètres : l'écran **Gestion** apparaît.
2. Envoyez un devis au client avec son **lien de suivi** : il peut l'accepter ou le refuser en ligne ; l'acceptation crée la tâche d'impression. **Stellio ne traite aucun paiement.**
3. Suivez la **file de commandes**, les paiements, les factures d'acompte et les avoirs ; la **répartition intelligente** propose l'imprimante adaptée sans jamais lancer d'impression.
4. Chaque mois, exportez la **comptabilité** (ZIP avec CSV et PDF).

## Planifier la production (planning et capacité)
La page **Planning** (menu **Impression**) calcule, pour chaque imprimante, la date de fin estimée de chaque commande, compare la capacité disponible à la charge demandée et vous prévient d'une surcharge ou d'un retard avant qu'il n'arrive.

{{img:planning}}

1. Dans **Commandes**, saisissez pour chaque commande la **durée par pièce** (en heures) : une commande née d'un devis la reprend du chiffrage. Une commande sans durée n'est pas planifiée et reste signalée en haut de la page (vous pouvez la renseigner directement).
2. Choisissez l'**imprimante** de chaque commande (sinon Stellio la place à titre indicatif sur la machine qui se libère le plus tôt) et sa **date de livraison**.
3. Ouvrez **Planning** : les barres montrent l'enchaînement des commandes par imprimante (rouge = retard prévu, orange = moins d'un jour de marge), avec le **taux de charge** de chaque machine. L'impression en cours est prise en compte grâce au temps restant lu sur l'imprimante.
4. Réglez l'**horizon** (7, 14 ou 30 jours). Les cartes du haut résument la capacité, la charge, les retards prévus et le **respect des délais** sur 90 jours.

**Capacité des imprimantes** : indiquez les heures d'impression possibles par jour et les jours travaillés (par défaut 16 h, tous les jours), machine par machine ; décochez une imprimante pour l'exclure du planning.

Stellio vous envoie une notification quand une commande va dépasser sa date de livraison ou qu'une imprimante est surchargée (une fois par commande et par jour).

Le calcul est volontairement simple : durées saisies, commandes enchaînées par date de livraison, sans tenir compte des changements de matière ni des pannes.

## Retrouver la meilleure combinaison (traçabilité)
La page **Traçabilité** (menu **Impression**) relie chaque impression à la **version exacte du modèle** et au **profil de slicer** utilisés, puis vous montre, pour chaque modèle, la combinaison qui réussit le mieux.

{{img:trace}}

1. Imprimez comme d'habitude depuis Stellio : l'impression est automatiquement reliée au modèle. Si le fichier a changé depuis la dernière version, Stellio enregistre une version « Avant impression », donc l'association est toujours exacte.
2. Après l'impression, **notez le résultat** (réussite, échec, partiel) dans l'historique : ce sont ces notes qui alimentent les taux.
3. Ouvrez **Traçabilité** : une ligne par modèle avec ses versions et sa **meilleure combinaison** (version + profil, réussites sur impressions notées). Un clic ouvre **Versions du modèle**.
4. Dans **Versions du modèle**, chaque version affiche ses réussites, échecs et son taux, et le tableau croise **version × profil**.

{{img:trace_versions}}

Le classement ne se laisse pas tromper par un petit échantillon : 8 réussites sur 9 passent avant 1 sur 1. La meilleure combinaison n'est proposée qu'à partir de 2 impressions notées et d'une version connue.

Le suivi démarre avec la v1.1.6 : les impressions plus anciennes ne sont pas reconstituées.

## Entretenir mes imprimantes

1. Sur la carte d'une imprimante, ouvrez **Maintenance** et choisissez la **marque** : des tâches recommandées sont proposées.
2. Ajoutez-les à votre suivi : elles passent « à faire » selon les heures d'impression et les jours écoulés.
3. Enregistrez vos **pièces d'usure** (buses, plaques, courroies) avec seuil d'alerte, et vos **calibrations** par filament.

## Diagnostiquer un échec : S.O.S Print et IA

1. Ouvrez **S.O.S Print** et décrivez le problème (photo possible).
2. Répondez aux questions, une à la fois, **sans limite** : Stellio réduit les hypothèses (et en ajoute de nouvelles si besoin) jusqu'à trouver la cause, puis rend un **diagnostic final**. Si la solution ne marche pas, répondez « toujours pas résolu » : l'enquête continue.
3. Pour l'IA locale, installez [Ollama](https://ollama.com/) puis réglez-le dans **Paramètres → Intelligence artificielle**. La **surveillance des échecs** vous alerte sans jamais arrêter l'impression.

## Utiliser Stellio sur téléphone et à distance

1. Dans **Paramètres → Accès mobile**, scannez le **QR code** : la bibliothèque s'ouvre sur votre téléphone (installable comme une application).
2. Pour l'application **Android**, scannez le QR code dédié.
3. Hors de chez vous : activez l'**accès à distance** (Cloudflare Tunnel ou adresse personnalisée), ou créez un **lien de partage** temporaire.
4. Partagez en lecture seule avec un **compte invité**.

## Sauvegarder et restaurer

1. Ouvrez **Paramètres → Sauvegarde et données** et **exportez** vos données (.zip).
2. Programmez des **sauvegardes automatiques**.
3. Pour restaurer, **importez** le fichier .zip. Une mise à jour de Stellio ne touche jamais à vos données.

## Raccourcis à connaître

| Raccourci | Action |
|---|---|
| `Ctrl+K` | Palette de commandes |
| `Ctrl+N` | Nouveau téléchargement |
| `Ctrl+Z` | Annuler la dernière suppression |
| `F` · `T` | Favoris · gestionnaire d'étiquettes |
| `?` | Aide des raccourcis |

Liste complète : [Réglages et données](fr-Settings-and-Data).

@@@ Library | Bibliothèque
# Bibliothèque
{{img:library}}


## Sources et miniatures
- Sources multiples : dossiers locaux, fichiers, partages SMB/NFS.
- **Miniatures 3D automatiques** (PyRender, ou rendu CPU de repli) avec aperçu agrandi au survol.
- La génération se met **en pause dès que vous utilisez l'application** et reprend ensuite.
- Réglage **Performance des miniatures** : Automatique / Éco / Normal / Rapide.
- Formats : STL, 3MF (y compris multi-plateaux et PrusaSlicer), OBJ, STEP/STP, PLY, AMF (convertis en STL pour les slicers qui ne les lisent pas), et archives (ZIP, RAR, 7z, TAR) explorables directement.

## Organiser
- **Étiquettes** colorées, avec étiquetage automatique par IA ; étiquetage de plusieurs fichiers en un clic.
- **Favoris**, filtres avancés (type, taille, poids, statut d'impression), **filtres enregistrés**. Accès : touche **F**, widget du tableau de bord ou étoile de chaque fichier (un retrait d'étoile fait disparaître le fichier de la vue Favoris immédiatement).
- Filtres de statut : « Envoyé au slicer », « Déjà imprimé », « Déjà réussi », « Déjà raté ».
- **Filtre « Stock de filament »** : ne garde que les fichiers imprimables avec les bobines que vous possédez.
- Tri, recherche et filtres **mémorisés** à la réouverture.
- **File « À imprimer bientôt »**, réordonnable, envoyable au slicer.
- **Renommage en masse** (rechercher/remplacer, préfixe, suffixe, numérotation) avec aperçu.
- **Annuler une suppression** (`Ctrl+Z`) grâce à une corbeille temporaire de 5 minutes ; vaut aussi pour étiquettes, projets et sources.
- **Halo vert / rouge** autour de la miniature : vert pour un fichier déjà imprimé avec succès, rouge pour une impression ratée (vues galerie et détails).
- **Déjà imprimé** (menu ⋯ d'un fichier) : notez à la main une impression faite ailleurs — choisissez l'imprimante, les réglages (profil du slicer), la bobine, puis **Réussi** ou **Raté**. Le fichier rejoint les filtres « Déjà réussi » / « Déjà raté » et sa fiche (clic droit) affiche l'imprimante, les réglages et la bobine. Avec **Raté**, un champ facultatif **Raison de l'échec** est enregistré avec l'impression (1.1.9).
- **Page « Déjà imprimés »** (volet Impression) : tous les fichiers imprimés ou marqués « déjà imprimé », avec les mêmes miniatures et halos que la bibliothèque, une recherche et un filtre Réussis / Ratés. Une **croix rouge** apparaît au survol de la miniature (sur téléphone : un premier appui l'affiche, un second ouvre le fichier) ; après confirmation, elle retire le fichier de la liste et il redevient « jamais imprimé ». Le bouton **Retirer** de la fiche du fichier fait la même chose. Un widget du même nom est disponible sur l'accueil.
- Sélection rapide : `Maj+clic` pour une plage, flèches + `Entrée`.
- **Détection de doublons** (exacts et de géométrie proche).
- **Origine du modèle** : lien source, auteur, licence, notes, date de téléchargement.
- **Glisser-déposer** de fichiers 3D depuis l'explorateur, y compris via navigateur.

{{img:library-halo}}

{{img:already-printed}}

Pour un 3MF **multi-plateaux**, la fenêtre « Déjà imprimé » propose une zone par plateau, avec une bobine différente pour chacun ; un fichier **multicolore** accepte plusieurs couleurs par plateau (**Ajouter une couleur**). Les pastilles de couleur reprennent celles des bobines, et la fiche du fichier affiche le détail.

{{img:already-printed-plates}}

Les fichiers **envoyés au slicer** portent un **halo ambre** (vert si l'impression a réussi, rouge si elle a échoué) dès l'envoi, et la pastille **Envoyés au slicer** de la bibliothèque les retrouve d'un clic.

- **Collections** : regroupez des modèles par thème (menu du fichier → *Ajouter à une collection*). Chaque collection devient une puce de filtre dans la bibliothèque ; réglez une **quantité** par fichier et **ajoutez toute la collection à la file d'impression** en un clic.
- **Versions de modèles** : menu du fichier → *Versions*. Enregistrez une copie avant de modifier un modèle, **comparez** avec le fichier actuel (taille, triangles, dimensions, volume), téléchargez ou **restaurez** (l'état actuel est sauvegardé d'abord).

## Recherche
- Recherche classique et **recherche sémantique par IA** (« je cherche un support pour… »), avec recherches récentes mémorisées.
- **Collections intelligentes**.

## Projets / assemblages
Regroupez plusieurs fichiers pour un même objet.
- 3MF **multi-plateaux** : l'ajout à un projet le découpe en un 3MF par plateau (6 plateaux = 6 fichiers), rangés dans un dossier caché.
- Action **« Découper les plateaux »** dans le menu ⋯ d'un fichier.
- Carte de projet : clic sur la miniature = visionneuse 3D ; filtre « Tous / En cours / Terminés » mémorisé ; **Coût du projet** en un bouton.

{{img:projects}}

## Bibliothèque SVG
- Les fichiers SVG (`.svg`) trouvés dans vos sources (dossiers, partages réseau, fichiers ajoutés un par un par glisser-déposer) sont listés dans une **bibliothèque SVG à part**, jamais mélangés à vos modèles 3D.
- L'entrée **Bibliothèque SVG** (groupe Bibliothèque du menu) n'apparaît que si le plugin **SVG to 3D** est installé et activé **et** qu'il y a au moins un SVG.
- Grille d'aperçus avec recherche et filtres par dossier, étiquette et favoris. Chaque carte propose **Ouvrir dans SVG to 3D**, favori, étiquettes, renommer et supprimer (vers la corbeille de Stellio).
- Les étiquettes et les favoris sont les mêmes que pour les modèles 3D.
- Dans le plugin SVG to 3D, **Choisir dans la bibliothèque SVG** charge directement un fichier.

## Visionneuse 3D et outils
- **Visionneuse 3D** (Three.js, fonctionne hors ligne), navigation entre plateaux.
- **Placement automatique** sur le plateau (rectpack, ou silhouette réelle avec shapely).
- **BigPrint** (menu **Outils**) : agrandit un modèle à la taille voulue et le découpe en pièces numérotées avec goujons, aperçu 3D éclaté et estimation du filament et du coût (moteur open source bigprint).
- **Fusion en 3MF** : sélectionnez plusieurs modèles (STL, 3MF, OBJ…) et Stellio en fait un seul fichier 3MF — un seul plateau si tout tient, sinon un fichier à plusieurs plateaux (structure compatible Bambu Studio / OrcaSlicer ; PrusaSlicer affiche toutes les pièces ensemble). Vous choisissez le nom et le dossier (partages réseau compris, création de dossier possible), puis Stellio propose de supprimer ou de garder les fichiers d'origine.
- **Couleur de la bobine vers le slicer** : à l'envoi, la couleur et la matière de la bobine choisie sont appliquées au profil de filament chargé dans OrcaSlicer, Bambu Studio ou PrusaSlicer (un profil de filament importé et rattaché à l'imprimante est nécessaire ; en envoi groupé, la couleur n'est appliquée que si toutes les bobines sont identiques).
- **Barre de sélection** : tous les boutons ont la même taille et tiennent sur une seule ligne (icônes seules sur petit écran, nom dans l'infobulle).
- **Réparation de maillage** (trimesh + pymeshfix) avec comparaison avant/après.
- **Convertisseur** STL ↔ 3MF ↔ OBJ.
- **Analyse d'imprimabilité** (surplombs) et **orientations suggérées**.
- **Contrôle d'intégrité** (fichiers corrompus ou manquants).
- **Statistiques** détaillées (formats, plateformes, fiabilité des profils).

{{img:viewer}}

## Historique et photos
- **Historique** paginé par semaine, avec notation réussi/raté (qui nourrit l'IA), boutons **Voir le fichier** et **Réimprimer**, filtres par plateforme, résultat et dates.
- **Galerie de photos** d'impression. La photo de fin d'impression se choisit ensuite *Réussi* ou *Raté* d'un clic.
- **Mes G-codes** : G-codes liés à un fichier, téléchargement, et bouton **Ouvrir dans le slicer**.
- **Sauvegarde** de la bibliothèque : voir [Réglages et données](fr-Settings-and-Data).

## Modèles volumineux
Un STL se charge en mémoire à environ 12 fois sa taille. Au-delà d'un seuil (256 Mo, jusqu'à 1 Go si l'ordinateur a beaucoup de mémoire libre), Stellio ne le charge plus en entier : analyse en flux (STL binaire et texte), miniature et viewer sur une **version simplifiée** (environ 300 000 triangles), opérations d'écriture (réparation, conversion…) refusées avec un message clair.
Pour travailler quand même dessus : clic droit › **Créer une version allégée**. Stellio écrit une copie simplifiée à côté de l'original (`nom (allégé).stl`), qui n'est jamais modifié. Cette copie sert à regarder, mesurer, réparer ou indexer, pas à imprimer en pleine résolution. L'action est aussi proposée quand une réparation est refusée pour taille ; elle ne s'applique qu'aux fichiers STL locaux. Un export du slicer (OrcaSlicer…) en STL ou 3MF est souvent bien plus léger.
Dans l'Atelier avancé, chaque champ « Chemin du modèle » propose **Choisir dans la bibliothèque** : source, recherche, filtre par format (STL, 3MF…), miniatures et pagination.

@@@ Printers | Imprimantes
# Imprimantes
{{img:printers}}

Sur l'accueil, le widget **Caméras** affiche jusqu'à **4 caméras** (une par imprimante en cours) : un clic sur une vignette ouvre une fenêtre avec **seulement la caméra** (le widget « Impressions en cours » garde le suivi complet). Le bouton **Voir tout** ouvre la liste de toutes les caméras pour choisir celle à afficher.


## Marques prises en charge

| Marque | Modèles | Connexion |
|---|---|---|
| **Bambu Lab** | X1/X1C/X1E, X2D, P1P/P1S, P2S, A1/A1 mini, H2D/H2S/H2C | MQTT (LAN + cloud) : suivi, AMS, caméra, découverte SSDP |
| **Prusa** | MK4, MK3.9, MK3.5, MINI+, XL, CORE One | PrusaLink (HTTP) |
| **Creality** | Séries K1/K2, Ender-3 V3, Hi | WebSocket : suivi, CFS, découverte UDP |
| **Elegoo** | Centauri Carbon 1 & 2, séries résine Saturn/Mars | SDCP (WebSocket) |
| **Résine Chitubox** | Phrozen, Uniformation GKtwo et autres cartes Chitubox | SDCP v3 : suivi (même protocole qu'Elegoo) |
| **Imprimante USB** | Marlin, Prusa, Creality, cartes Klipper… branchées au PC de Stellio | Détection des ports série (le port n'est jamais ouvert) : branchée / absente, sans état ni températures |
| **Anycubic Photon** | Anciens Wi-Fi : Mono X, Mono X 6K, Mono SQ (pas les M5s / M7) | Commandes texte TCP 6000 : état et fichier en cours seulement |
| **Formlabs** | Form 3 / 3L / 4 | API web officielle (client_id:client_secret) : suivi, progression, couches ; l'envoi se fait avec PreForm |
| **FlashForge** | Adventurer 5M/5M Pro, AD5X | API propriétaire |
| **Klipper / Moonraker** | Toute machine Klipper (Voron, Snapmaker U1…) | HTTP : suivi, envoi, caméra, heures exactes |
| **OctoPrint** | Toute imprimante pilotée par OctoPrint | HTTP |
| **Duet / RepRapFirmware** | Duet 2/3, standalone ou avec SBC (DSF) | HTTP : suivi, envoi de fichiers, températures |
| **Repetier-Server** | Toute imprimante gérée par Repetier-Server | HTTP : suivi, envoi de fichiers, températures (Marlin en USB-série non géré) |

> **Imprimantes résine : suivi uniquement.** Stellio ne lance ni n'arrête jamais une impression résine. Signalez ce qui ne marche pas sur GitHub (Creality Halot : pas encore pris en charge).

Les autres modèles qui parlent le même protocole fonctionnent en général. Dites-nous sur GitHub si le vôtre marche.

## Ajouter une imprimante
- **Découverte automatique** du réseau local (SSDP, diffusion UDP, sondes ciblées) : les imprimantes détectées s'ajoutent en un clic.
- Sinon, saisie manuelle (type, modèle, adresse, clé d'accès).
- Indiquez le **volume d'impression** (X, Y, Z) : Stellio avertit avant l'envoi si la pièce est trop grande.

## Suivi
- Température, progression, caméra en temps réel ; miniature et nom du fichier en cours sur la carte.
- Compteur automatique des heures d'impression.
- **Widget flottant** de progression ; il se place à gauche de la flèche « haut de page » quand elle s'affiche.

## Envoyer au slicer / à l'imprimante
- Fenêtre d'envoi avec **aperçu rapide** (poids, temps estimé), **choix de la bobine** et calibrations rappelées.
- **Vérification avant impression** : bobine à sécher, filament abrasif (buse en acier trempé conseillée), absence de calibration, volume d'impression, matière suffisante.
- **Réimprimer comme la dernière fois** depuis l'historique.
- **Mode collaboratif léger** : prévient si un autre appareil regarde le fichier ou avant un double envoi.
- **Ouvrir dans le slicer** depuis « Mes G-codes ».
- **Slicer par imprimante** : chaque imprimante peut avoir son propre slicer par défaut (OrcaSlicer, QIDIStudio, Bambu Studio…). L'envoi l'utilise avec les profils (réglages, filament) rattachés à cette imprimante, et la liste des profils s'adapte.
- **Logiciels résine** : Stellio détecte CHITUBOX, CHITUBOX Pro, Anycubic Photon Workshop, PreForm (Formlabs), Voxeldance Tango et Lychee Slicer. Une imprimante résine sans slicer choisi ouvre automatiquement le premier logiciel résine détecté ; vous pouvez aussi en choisir un à la main (Paramètres → Slicer, ou fiche de l'imprimante). Les chemins d'installation courants sont testés : si votre logiciel n'est pas reconnu, sélectionnez-le à la main.

{{img:printer-slicer}}

**Produire avec assistance (1.1.8).** Dans le menu d'un fichier, **Produire avec assistance** propose l'imprimante la plus adaptée (libre, bonne matière, file courte) et le profil de slicer recommandé par Intelligence, puis contrôle le fichier (modèle brut à découper, format incompatible avec l'imprimante), l'imprimante (hors ligne, occupée) et les consommables (bobine ou flacon de résine suffisant). **Rien n'est envoyé sans votre validation** : le serveur refuse l'envoi tant que vous n'avez pas cliqué sur *Valider ce choix*. Stellio envoie ensuite le fichier à l'imprimante, **sans démarrer l'impression à distance** (vous la lancez sur la machine). Il relève la fin de l'impression et la note dans l'historique ; si la machine ne la signale pas, indiquez le résultat vous-même. Les recommandations **suivies** et leur résultat corrigent le classement d'Intelligence : un profil suivi au moins 3 fois qui réussit moins de 40 % du temps est rétrogradé, à partir de 80 % il est favorisé (carte *Production assistée* de la page Statistiques).

## Pendant l'impression
- **Prise connectée** (Shelly, Tasmota, Home Assistant) : Stellio lit les watts, enregistre la consommation réelle (kWh) et le coût.
- **Consommation réelle de filament** relevée après l'impression.
- **Photo de fin d'impression** prise quand l'impression atteint **100 %** (la pièce est encore sur le plateau), une seule photo à classer *Réussi/Raté*.
- **Surveillance IA des échecs** (Ollama avec vision, 100 % local) : alerte en cas de spaghetti ou de pièce décollée, **jamais d'arrêt automatique**.
- **Timelapse** automatique (caméra → vidéo MP4, nécessite ffmpeg).
- **Liens de partage d'état** en lecture seule.

## Détection d'échecs par caméra (Obico)
Dans *Réglages → Obico*, indiquez l'adresse de votre serveur Obico (auto-hébergé ou obico.io) et un jeton d'API. Stellio vérifie régulièrement les alertes et vous **notifie par push** dès qu'Obico détecte un échec. L'action (pause, annulation) reste celle d'Obico : Stellio ne coupe jamais une impression de lui-même. Un bouton *Tester la connexion* vérifie l'adresse et le jeton.

## Maintenance
- **Maintenance résine** : le bouton **Maintenance** des cartes d'imprimante résine propose des tâches adaptées (film FEP/nFEP, filtrage de la résine, plateau, écran LCD, filtre à charbon, axe Z, IPA du lavage, usure du module UV/LCD).
- **Maintenance prédictive** avec tâches propres à chaque marque.
- **Pièces d'usure** (buses, plaques, courroies…) avec alertes de stock, liées aux tâches de maintenance.
- **Calibrations** (débit, pressure advance, températures) par filament et imprimante.

@@@ Filament | Filament
# Filament

## Résine
La catégorie de la barre latérale s'appelle désormais **Matières** et regroupe deux pages : **Filament** (inventaire des bobines) et **Résine**. L'inventaire de résine est **manuel** : ajoutez vos flacons (nom, marque, famille, couleur, volume, reste, prix, rangement, notes) et utilisez le bouton « Utiliser » pour retirer un volume en ml. Depuis la 1.1.8, **Consommation automatique** (en bas de la page Résine) : choisissez le **flacon actif** de chaque imprimante résine ; à la fin d'une impression, Stellio retire la résine utilisée de ce flacon. Le volume est lu dans le fichier `.sl1` (champ `usedMaterial`) ; à défaut, il est **estimé** d'après le modèle de même nom dans votre bibliothèque (volume du maillage fermé + 15 % de marge pour les supports et les pertes) et signalé comme estimation ; si rien de fiable n'existe, **rien n'est déduit** et une notification vous le dit. Une impression échouée ne retire que la part déjà imprimée (si la progression est connue). Chaque déduction apparaît dans l'historique et peut être **annulée** ; le reste ne descend jamais sous zéro.

Comme pour les filaments, le rappel **« À commander »** fonctionne aussi pour la résine : une résine (marque + nom + couleur, tous flacons confondus) passe dans la liste quand son total restant descend sous le seuil réglé sur la page (200 ml par défaut, 0 = désactivé) ou quand vous cochez « À commander » sur un flacon. Elle apparaît dans le widget « À commander » du tableau de bord ; **Commander** ouvre les liens de recherche de vos boutiques (le stock n'est pas vérifié automatiquement pour la résine) et **Déjà commandé** reporte le rappel de 14 jours.

## Sources d'inventaire
| Source | Détails |
|---|---|
| **Spoolman** | Détection automatique sur le réseau. Stellio **ne lui écrit plus** la consommation (évite un double décompte). |
| **Manuel** | Bobines saisies à la main, import Excel/CSV. |
| **TigerTag** | Identification NFC/RFID. Connexion par e-mail et mot de passe (seul un jeton chiffré est conservé) ou reprise d'une session TigerTag Studio. **Lecture seule.** |
| **OpenPrintTag** | Standard ouvert d'étiquettes NFC : import/export de fichiers `.bin`, lecture/écriture depuis l'app Android, poids consommé tenu à jour. |
| **Bambu AMS / Creality CFS** | Lecture des emplacements. |

**Open Filament Database** : cherchez une bobine par marque, matière et couleur, puis créez-la en un clic (poids, diamètre et densité préremplis).

Dans la fenêtre d'envoi au slicer, la liste des bobines est triée et dispose d'un **champ de recherche**.

## Au quotidien
- **Consommation automatique** à l'envoi au slicer, avec contrôle de compatibilité (assez de matière ?).
- **Alertes de stock bas** au démarrage, seuil réglable, case « À commander » et lien d'achat.
- **Racheter une bobine** : boutique du fabricant en tête (Arianeplast, Bambu Lab, Polymaker, eSUN, Sunlu…), puis boutiques générales ; stock vérifié automatiquement quand le site le permet.
- **Séchage** : journal, état (sec / à sécher) selon la matière, température et durée suggérées, rappels.
- **Fiche bobine** : impressions, grammes, coût et écart non suivi.

## Pesée et prévision
Le bloc **Pesée et prévision de filament** estime la **date de rupture** de chaque bobine d'après sa consommation par jour.
- Le poids restant vient d'une pesée manuelle ou de TigerTag.
- Les poids TigerTag alimentent **uniquement la prévision** : ils ne s'affichent ici que pour une bobine **bientôt à court** (14 jours ou moins). Le reste est dans l'inventaire.
- Formulaire de pesée manuelle toujours disponible.

{{img:filament}}

Les **boutiques de l'Open Filament Database** (86) sont ajoutées aux **Liens utiles**, filtrées selon votre pays, et utilisées aussi par la recherche **Racheter une bobine** : Stellio propose les boutiques qui expédient chez vous.

## Prévision de consommation
La bibliothèque peut afficher un **avertissement de réassort** quand le stock ne suffit pas pour vos favoris.

@@@ Downloads | Téléchargements
# Téléchargements

Téléchargez des modèles directement dans vos sources depuis plusieurs plateformes :

| Plateforme | Connexion |
|---|---|
| **Printables** | API GraphQL |
| **MakerWorld** | Connexion Bambu Lab en 2 étapes |
| **Thingiverse** | Clé d'API |
| **Nexprint** (Elegoo) | E-mail et mot de passe du compte, stockés chiffrés |
| **Creality Cloud** | Depuis les Réglages (identifiants chiffrés ; connexion Google non prise en charge) |
| **Snapmaker Space** | Idem |

- **Ctrl+N** ouvre un nouveau téléchargement.
- Le fichier arrive dans la source de votre choix et l'**origine du modèle** (lien, auteur, licence) est enregistrée.
- **Nouvelle version** : chaque jour, Stellio vérifie si les modèles téléchargés (Printables, MakerWorld, Thingiverse) ont été mis à jour.
- **Mes likes / Mes créations** : les comptes connectés sont testés à chaque lancement du bureau (toutes les 24 h sur serveur).
- **Liens utiles** : boutiques, constructeurs, sites de modèles et ressources, en sections repliables.

## Extension navigateur « Envoyer vers Stellio »

Une extension navigateur envoie la page que vous consultez (Printables, MakerWorld, Thingiverse…) directement dans Stellio, sans copier-coller le lien.

- Téléchargement : [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/). Safari n'est pas pris en charge.
- Un clic sur l'icône : l'adresse de l'onglet actif arrive dans la **boîte de réception** de votre Stellio ; la fenêtre **Télécharger** affiche les liens reçus et vous cliquez sur **Utiliser**. L'extension ne télécharge rien elle-même.
- Réglage : dans Stellio, créez un jeton d'accès avec le droit **écriture** (Réglages › Jetons d'accès), puis saisissez dans les réglages de l'extension l'adresse de Stellio et le jeton. Le jeton reste dans le navigateur et n'est envoyé qu'à cette adresse.
- Raccourci : fenêtre **Télécharger** › **Installer l'extension navigateur** prépare tout pour vous.

@@@ AI | Intelligence artificielle
# Intelligence artificielle

> ⚠️ L'IA n'est pas fiable à 100 % : elle peut se tromper (étiquettes, descriptions, diagnostics S.O.S Print…). Considérez ses réponses comme des pistes à vérifier, pas comme des certitudes.

## IA locale (Ollama)
Par défaut, l'IA tourne **100 % en local** avec [Ollama](https://ollama.com/). Elle est désactivable.

Fonctions :
- **Étiquetage automatique** et **description** des modèles ;
- **Recherche sémantique** en langage naturel ;
- **Analyse d'imprimabilité** et **orientations suggérées** ;
- **Recommandation de profil de slicer** (géométrie + historique de réussite) ;
- **Estimation du temps d'impression** avant découpe ;
- **Surveillance des échecs** (modèle de vision).

L'adresse du serveur Ollama se règle dans les Réglages (`ollama_url`) : vous pouvez viser une machine distante plus puissante (utile sur Raspberry Pi).

## IA en ligne (édition serveur, facultatif)
Au lieu d'Ollama, utilisez **Claude** (Anthropic), **ChatGPT** (OpenAI) ou **Gemini** (Google) avec **votre propre clé d'API** (Réglages → Intelligence artificielle).
- La clé est chiffrée sur le serveur et jamais renvoyée au navigateur.
- Les requêtes (noms de fichiers, étiquettes, descriptions, photos S.O.S Print) partent chez le fournisseur choisi et sont facturées sur votre clé.
- Ollama reste le choix par défaut.

## S.O.S Print
Diagnostic **adaptatif** d'un échec d'impression :
1. Vous décrivez le problème (photo possible à chaque étape) et, si vous voulez, les réglages utilisés (températures, vitesses, rétraction…). Les **vitesses** sont lues dans le profil de slicer choisi (ou saisies par vous) ; si elles manquent, l'IA vous les demande. En **multicolore**, l'IA s'intéresse à la **tour de purge** (décrochage, effondrement, chute sur la pièce, couleurs mélangées) et pose les questions utiles ; la largeur de la tour est lue dans le profil. Dès la première étape et après chaque réponse, l'IA affiche ses **hypothèses classées par probabilité** (en %), chacune avec sa raison ou un test rapide.
2. Stellio pose **une question à la fois**, sans limite, et réduit une liste d'hypothèses en direct (nouvelles pistes ajoutées si les premières sont écartées).
3. Il rend un **diagnostic final**.

Dès la **question 3**, le bouton **Conclure et proposer une solution** donne les causes les plus probables puis demande « Ce diagnostic a-t-il résolu le problème ? » (**Oui, c'est résolu** / **Non, continuer l'enquête**). Le bouton **Arrêter l'enquête** permet d'abandonner à tout moment.

Les conversations sont enregistrées : rouvrez-les ou marquez-les comme résolues.

> ℹ️ Les résultats « Réussi / Raté » que vous notez dans l'historique améliorent les recommandations.

@@@ Costs-and-Management | Coûts et gestion

> ⚠️ L'IA n'est pas fiable à 100 % : elle peut se tromper. Ses hypothèses sont des pistes à vérifier, pas des certitudes ; vérifiez avant de modifier vos réglages ou votre machine.

# Coûts et gestion
{{img:management}}


## Calcul du coût d'impression
Matière, électricité, usure machine (par heure), frais fixes, marge en % et quantité : prix unitaire et total au centime près.
- La **marge par défaut** se règle une fois dans *Réglages → Tarification d'impression* ; l'historique affiche le **prix de vente** à côté du coût, tandis que les statistiques gardent le coût réel.
- **Coût du projet** : même calcul pour tous les fichiers d'un projet.
- **Prise connectée** : la puissance mesurée remplace l'estimation d'électricité.
- **Empreinte CO₂** de vos impressions (matière + électricité).

## Devis PDF
Générés depuis le calculateur : client, désignation, notes ; en-tête configurable (nom/société, logo, adresse, téléphone, e-mail, site, n° fiscal) et mentions légales en pied de page. Chaque devis est conservé (copie PDF) et consultable dans le widget **Devis**.

## Écran « Gestion »
Visible quand l'option *Activer les fonctions de coût, devis et facturation* est cochée :
- **Devis clients** : un **lien de suivi** permet au client de consulter, accepter ou refuser le devis en ligne ; l'acceptation crée la tâche d'impression et affiche vos infos d'acompte. **Stellio ne traite aucun paiement.** Les liens sont toujours externes ; si l'accès à distance est inactif, l'écran propose de l'activer en un clic.
- **Comptabilité** : export mensuel ZIP (CSV des documents, PDF des factures, totaux par mois).
- **Stock de pièces finies** : seuil d'alerte et réassort (tâche créée à la main ou automatiquement).

## Atelier
- **File de commandes** avec marge réelle, carnet de clients, paiements, factures d'acompte et avoirs, e-mail SMTP, export CSV.
- **Page de suivi client** publique par commande, sans compte : jamais de prix, de marge ni de notes internes.
- **Répartition intelligente** : Stellio propose l'imprimante la plus adaptée à chaque tâche (libre, matière chargée, file) **sans jamais lancer d'impression**.
- **Résumé quotidien ou hebdomadaire** par notification et push (tâches, retards, énergie, bobines, factures, stock).
- **Partage de profils de slicer** vers une autre instance appairée.

## Rapports
- **Fiabilité** : taux de réussite et coût des échecs par profil, matière, imprimante ou bobine.
- **Rapport mensuel** comparé au mois précédent, exportable en PDF.
- **Rapport d'impression** partageable (image PNG) depuis l'historique.
- **Énergie** réelle par prise connectée.
- **Heures creuses / pleines** : dans *Réglages → Électricité*, saisissez deux prix au kWh et vos plages creuses (ex. `22:00-06:00`, week-end possible). Le **coût réel** des impressions mesurées en tient compte, un bilan sur 30 jours montre le **gain possible**, un simulateur compare « maintenant » et « prochain créneau creux », et un rappel prévient quand les heures creuses commencent avec des tâches en attente. Stellio ne lance jamais d'impression tout seul.
- **Pourquoi mes impressions ratent** : dans *Statistiques*, taux d'échec par motif, matière, imprimante, profil de slicer, jour et moment de la journée, fichiers qui échouent le plus, et pistes chiffrées (ex. « PETG : 45 % d'échecs contre 12 % en moyenne »). Notez vos impressions dans l'historique pour l'alimenter.



{{img:stats}}
@@@ Remote-Access | Accès distant et mobile
# Accès distant et mobile

## Téléphone et tablette
- **QR code** d'accès mobile à la bibliothèque (**PWA installable**).
- **Application Android compagnon** : un QR code dédié (Réglages → accès mobile) permet de télécharger l'APK. Elle gère adresse interne et externe avec bascule automatique, liaison par QR, photos directement depuis une impression, et lecture/écriture d'étiquettes NFC OpenPrintTag.
- **Mise à jour de l'application Android** : à l'ouverture, une fenêtre signale la nouvelle version publiée sur GitHub et propose de la télécharger et de l'installer en un geste (somme de contrôle vérifiée).
- **Mises à jour par-dessus** : depuis la 1.1.0, l'APK est signé avec une clé permanente. Si Android affiche « package en conflit avec un package déjà présent », désinstallez une fois l'ancienne version puis installez la nouvelle ; les mises à jour suivantes s'installent normalement.
- **Mode atelier** plein écran pour tablette/téléphone. Sur la carte imprimante (1.1.9), la caméra est à gauche et les infos à droite sur PC / serveur, sans défilement ; sur téléphone, la progression s'affiche avant les températures. En mode atelier, un appui sur une imprimante en cours d'impression ouvre sa carte.

{{img:android-update}}

**Menu sur petit écran** : la barre du bas disparaît, un bouton en haut à gauche ouvre la même barre latérale que sur ordinateur (catégories + volet à droite). Les badges (impression en cours, notifications, bandeaux) se réduisent pour ne pas la gêner. Le logo Stellio s'affiche sur les pages de configuration et « Serveur injoignable ».

{{img:mobile-drawer}}

## Accès à distance
- **Cloudflare Tunnel** (gratuit, adresse aléatoire ou fixe), ou **adresse personnalisée** (nom de domaine, DynDNS, VPN, Tailscale…) pour éviter Cloudflare, avec retour à Cloudflare en un clic.
- **Liens de partage** temporaires (24 h, usage unique).

## Comptes
- **Comptes locaux** avec code de récupération et question secrète.
- **Confirmation de session** : à l'ouverture avec une session enregistrée, Stellio demande de confirmer le compte.
- **Comptes invités en lecture seule** : partagez bibliothèque, imprimantes et stock sans risque.
- Sur PC, l'accès par navigateur à l'application Windows est bloqué (jeton interne) : utilisez la fenêtre de l'application.

## Plusieurs instances Stellio
- Les autres installations du réseau local sont **détectées** et s'ajoutent en un clic (saisissez leur clé locale).
- **Envoyer un fichier** à une autre instance, dans le dossier de votre choix.
- Widget d'état des instances sur le tableau de bord.

## Notifications
- Notifications **Windows** natives, notifications **navigateur** (Pi, mobile).
- **Push** : ntfy, Gotify, Pushover, Telegram, Discord, Slack ou webhook, même fenêtre fermée (fin d'impression avec le nom du fichier et la durée, échec, maintenance, stock, imprimante hors ligne).

## Domotique
- **MQTT / Home Assistant** : publication d'état et découverte automatique ; appareil MQTT « Stellio » et capteurs.

@@@ Desktop-Edition | Édition desktop
# Édition desktop

L'**édition desktop** est l'application de bureau : une fenêtre Stellio sur votre PC (Windows, macOS). Elle garde son comportement d'origine ; seules quelques fonctions pensées pour un serveur toujours allumé en sont absentes.

## Quelle édition ai-je ?
| Système | Édition par défaut |
|---|---|
| Windows, macOS | Desktop |
| Linux, Raspberry Pi, VM, LXC, Docker | Serveur |

Pour forcer le choix (tests, poste Linux utilisé comme bureau) :
```bash
STELLIO_SERVER_EDITION=0   # desktop
STELLIO_SERVER_EDITION=1   # serveur (STELLIO_HEADLESS=1 y mène aussi)
```

## Ce qui est propre au desktop
- **Fenêtre intégrée** (pywebview). Sous Windows, ouvrir Stellio dans un navigateur du même PC est bloqué (jeton interne) : utilisez la fenêtre. Le téléphone, l'APK et le tunnel restent autorisés.
- **Notifications Windows** natives.
- **Slicers du PC** détectés automatiquement (OrcaSlicer, Bambu Studio, PrusaSlicer, Cura…).
- **Sources** : dossier local, fichier, SMB et NFS.
- **Données** dans `%APPDATA%\Stellio` sous Windows ; en version portable, dans le dossier `data` à côté de `Stellio.exe`.
- **Mises à jour** depuis GitHub par patch `.zip`, vérifié avant installation.

## Fonctions réservées à l'édition serveur
Ces fonctions répondent « réservé à l'édition serveur » dans l'application de bureau :

| Fonction | Rôle |
|---|---|
| IA en ligne | Claude, ChatGPT ou Gemini avec votre clé |
| Profils de slicer importés | Import des profils exportés depuis vos slicers |
| Notifications push | ntfy, Telegram, Discord, webhook… |
| MQTT / Home Assistant | Publication d'état et découverte automatique |
| Résumé périodique | Quotidien ou hebdomadaire |
| Synchro entre deux instances | Outils › Synchro |
| Webhooks sortants | Messages signés (HMAC-SHA256) vers vos services |
| API publique et accès mobile | Jetons à portée limitée, routes /api/v1 |

L'entrée **Synchro** du menu Outils est masquée en desktop puisqu'elle n'afficherait que ce message.

## Atelier avancé en desktop
Tout le reste fonctionne comme sur un serveur. Les outils de l'Atelier avancé sont rangés dans la barre latérale, chacun dans sa catégorie : **Bibliothèque** (Organisation, Diff 3D, Similaires, Licences, Fiche pièce), **Impression** (Compatibilité, Vérif. impression, Archives G-code), **Matières** (Besoins matière), **Outils** (Plateau, Assistant fabrication) et **Administration** (Tâches, Base de données, Journal d'audit, Équipes, Sessions). Ils sont réservés au compte propriétaire ; chaque entrée a son interrupteur dans *Paramètres › Éléments de navigation*. Dans **Similaires**, le bouton **Fichiers ignorés** (1.1.9) ouvre la liste des fichiers que l'index n'a pas pu traiter, avec miniatures et cause (trop gros au-delà de 60 Mo, maillage vide, illisible, introuvable) et la solution pour chacun (réexporter ou simplifier le modèle, vérifier la source) ; **Réessayer** relance leur indexation.

## Passer à l'édition serveur
Pour un Stellio toujours allumé et accessible depuis un navigateur, voir [Édition serveur](fr-Server-Edition) et [Installation](fr-Installation).

@@@ Server-Edition | Édition serveur
# Édition serveur

L'**édition serveur** s'active sur Linux (Raspberry Pi, VM, LXC, Docker) ou avec `STELLIO_HEADLESS=1`. Windows et macOS gardent l'application de bureau. Stellio tourne en arrière-plan et s'utilise depuis un navigateur : `http://<ip>:5000`.

## Raspberry Pi / Linux
Prérequis : Raspberry Pi 4 ou 5 recommandé, Raspberry Pi OS **64 bits**.

`install-pi.sh` installe les dépendances système (`ffmpeg`, `unrar`, bibliothèques de rendu 3D), un environnement Python dédié et un **service systemd** `stellio` qui démarre au boot et redémarre en cas de plantage.

```bash
sudo systemctl status stellio
sudo systemctl restart stellio
sudo journalctl -u stellio -f
```
Peu de RAM ? Augmentez le swap si l'installation des dépendances Python échoue, puis relancez le script.

## Docker
L'image (fichiers `Dockerfile` et `docker-compose.yml` à la racine du dépôt) fait tourner Stellio en mode serveur, sur n'importe quelle machine Docker (PC, NAS, VPS, Raspberry Pi 64 bits).

- Les **données** (base, vignettes, réglages) sont dans le volume `stellio-data` (`/data`) : c'est lui à sauvegarder.
- Vos **fichiers 3D** : montez un dossier dans `/library` (par défaut `./library`), puis ajoutez-le comme source dans Stellio. Un dossier réseau déjà monté sur l'hôte (SMB/NFS) se monte de la même façon.
- Le conteneur a un **contrôle de santé** (`/api/ping`) : `docker ps` affiche `healthy` quand Stellio répond.
- Le port se change avec `STELLIO_PORT`. Le conteneur tourne sans droits root.

```bash
git clone https://github.com/stellio-app/stellio.git && cd stellio
docker compose up -d          # http://localhost:5000
docker compose logs -f        # logs
docker compose up -d --build  # update after a git pull
```

## Proxmox VE (conteneur LXC)
Le script `stellio-lxc.sh` propose des réglages **par défaut** ou **avancés** (CTID, cœurs, RAM, disque, pont, VLAN, DHCP ou IP fixe, stockage, dossier hôte à monter), puis :
- crée un conteneur **Debian 12 non privilégié** (2 cœurs, 2 Go de RAM, 32 Go de disque, démarrage automatique) ;
- y installe Stellio avec `install-pi.sh` ;
- affiche l'adresse `http://<ip-du-conteneur>:5000` et le mot de passe root.

```bash
pct exec <CTID> -- update-stellio              # mettre à jour
pct exec <CTID> -- journalctl -u stellio -f    # logs
```
- **Mode non interactif** : variables `var_mode=default var_cpu=4 var_ram=4096 var_disk=16 var_ip=192.168.1.50/24 var_gw=192.168.1.1` (liste en tête du script).
- **Stockage** : `var_choose_storage=1`, `var_storage`, `var_template_storage`.
- **Langue** du script : `var_lang=fr` (fr, en, de, es, pt, it, zh, ja).
- **Sources** : dans ce conteneur, seuls les partages **SMB/NFS** sont proposés. Avec `var_mount=/hote:/mnt/modeles`, « Dossier local » est autorisé aussi. Réglage : `/etc/systemd/system/stellio.service.d/sources.conf` (`STELLIO_ALLOWED_SOURCE_TYPES`).

## Garde-fous (1.0.7)
`install-pi.sh` met en place :
- une **surveillance chaque minute** (`stellio-watchdog`) : redémarre Stellio s'il ne répond plus (3 contrôles ratés, 3 minutes de grâce après un démarrage), le relance s'il est arrêté, relance le réseau si l'adresse IP est perdue, nettoie journaux et cache apt si le disque a moins de 300 Mo libres ;
- un service qui **ne renonce jamais** à redémarrer ;
- des plafonds **CPU 75 %**, **RAM 75 % (ralentissement) / 85 % (limite dure)**, priorité basse, et Stellio sacrifié en premier en cas de manque de mémoire ;
- des journaux limités à **100 Mo**.

Interventions de la surveillance : `journalctl -t stellio-watchdog`. Les conteneurs existants reçoivent tout cela avec `update-stellio`.

## Spécificités de l'édition serveur
- 👥 **Comptes** : le compte propriétaire (le premier créé) ajoute des comptes depuis **Réglages › Comptes**, même si les inscriptions sont fermées dès qu'un compte existe. Chaque compte a sa propre bibliothèque, ses imprimantes et ses réglages ; le code de récupération n'est affiché qu'une fois. Créer un compte active automatiquement le plugin **Administration**.
- ☁️ **IA en ligne** facultative (voir [Intelligence artificielle](fr-AI)).
- 📥 **Profils de slicer** : Stellio ne voit pas les slicers de votre PC et ne se connecte pas aux clouds (Orca Cloud, Bambu Cloud…). Exportez vos profils (OrcaSlicer : Fichier → Exporter → Exporter le lot de préréglages) puis importez-les dans *Réglages → Mes profils de slicer*, ou utilisez un **dossier de profils surveillé** (Syncthing, partage réseau, scp…).
- 🐯 **TigerTag** : connexion officielle par e-mail et mot de passe ; compte Google ? définissez d'abord un mot de passe via « Mot de passe oublié » dans l'app TigerTag. Repli : copier le dossier de données de TigerTag Studio sur le serveur.
- Après une mise à jour, le navigateur se recharge automatiquement.

## Fonctions réservées au serveur (1.1.7)
Ces fonctions n'existent pas dans l'application de bureau, où leurs routes répondent « réservé à l'édition serveur » :

| Fonction | Rôle |
|---|---|
| IA en ligne | Claude, ChatGPT ou Gemini avec votre clé, à la place d'Ollama (voir [Intelligence artificielle](fr-AI)) |
| Profils de slicer | Import des profils exportés depuis vos slicers |
| Notifications push | ntfy, Gotify, Pushover, Telegram, Discord, Slack ou webhook, même fenêtre fermée |
| MQTT / Home Assistant | Publication d'état et découverte automatique |
| Résumé périodique | Quotidien ou hebdomadaire, en notification et en push |
| Synchro (Atelier avancé) | Synchronise un dossier avec celui d'une instance appairée : plan d'abord, application confirmée ensuite, aucune suppression propagée, les deux versions gardées en cas de conflit. Les deux instances doivent être en édition serveur |

Le reste des outils (plateau, vérification d'impression, archives G-code…) fonctionne à l'identique sur les deux éditions.

## Variables d'environnement
| Variable | Rôle |
|---|---|
| `STELLIO_HEADLESS` | Force le mode serveur |
| `STELLIO_PORT` | Port (défaut 5000) |
| `STELLIO_SERVER_URL` | Adresse publique du serveur |
| `STELLIO_DATA_DIR` | Dossier de données |
| `STELLIO_ALLOW_REGISTRATION` | Autorise de nouvelles inscriptions sur l'édition serveur une fois un compte créé (fermées par défaut) |
| `STELLIO_CSP_REPORT_ONLY` | Journalise ce qu'une CSP stricte sans `unsafe-inline` bloquerait ; la politique appliquée ne change pas |
| `STELLIO_ALLOWED_SOURCE_TYPES` | Types de sources autorisés (`folder,smb,nfs`) |
| `STELLIO_START_MINIMIZED` | Démarrer réduit |
| `STELLIO_NO_AUTO_INSTALL` | Désactive l'installation automatique de modules |

@@@ Settings-and-Data | Réglages et données
# Réglages et données

## Apparence
- **Thème** : Sombre / Clair / Système. Par défaut, **clair** ; sombre seulement si le système (ou vous) le demande.
- **Thèmes de marque** : Stellio, Bambu, Prusa, Voron, Creality ; 33 palettes, couleur d'accent personnalisée, image de fond réglable. Une image Stellio est proposée par défaut (bouton **Image par défaut**).
- **Accessibilité** : contraste élevé, animations réduites, focus clavier visible, taille du texte, mode daltonien.
- **8 langues** : fr, en, de, es, it, pt, ja, zh.
- Navigation réordonnable par glisser-déposer ; **annuler le dernier réglage modifié**.

{{img:settings}}

## Raccourcis clavier
| Raccourci | Action |
|---|---|
| `Ctrl+K` | Palette de commandes |
| `Ctrl+F` | Recherche |
| `Ctrl+N` | Nouveau téléchargement |
| `Ctrl+,` | Réglages |
| `Ctrl+Z` | Annuler la dernière suppression |
| `Alt+1-8` | Navigation rapide |
| `Maj+clic` | Sélectionner une plage |
| `↑ ↓ ← →` + `Entrée` | Naviguer et ouvrir |
| `F` | Favoris |
| `T` | Gestionnaire d'étiquettes |
| `?` | Aide des raccourcis |
| `Échap` | Fermer / effacer la recherche |

## Où sont mes données ?
| Système | Dossier |
|---|---|
| Windows | `%APPDATA%\Stellio` |
| macOS / Linux | `~/.stellio` |
| Windows portable | `data` à côté de `Stellio.exe` |
| Personnalisé | variable `STELLIO_DATA_DIR` |

Contenu : base `stellio.db` (SQLite), réglages `app_settings.json`, journal `stellio.log`, modules téléchargés `extra_libs`. Le code reste séparé des données et n'est jamais touché par une mise à jour.

## Sauvegarde
- **Export / import complet** (.zip) des données.
- **Sauvegardes automatiques** programmables.
- **Corbeille** de 5 minutes, journal des opérations avec annulation.
- Mise à jour : jamais de perte de données.

## Journaux et diagnostic
- Le niveau de journal par défaut est **avertissement** ; le fichier `stellio.log` est recréé à chaque démarrage.
- **Mode debug** : activez-le dans les Réglages ; il s'applique au prochain démarrage.
- **Exporter le diagnostic** (Réglages → Diagnostics) : secrets masqués, imprimantes intégrées listées (type, modèle, état — sans nom, adresse ni clé).
- Bloc **Santé de Stellio** : état général de l'application.

## Suggestions et bugs
Depuis l'application : **Suggestions & bugs** dans la barre latérale. Le message devient un ticket GitHub (anonyme, via une GitHub App), avec un badge « Nouvelle réponse ».

@@@ Troubleshooting | Dépannage
# Dépannage

Avant tout : exportez le **diagnostic** (Réglages → Diagnostics) et gardez-le pour un signalement.

## L'écran reste blanc au lancement (macOS)
Le port **5000** est souvent pris par le *Récepteur AirPlay* (réponse 403 dans Safari). Stellio choisit désormais **automatiquement** un port libre (5001–5030). Sinon : Réglages Système → Général → AirDrop et Handoff → désactivez *Récepteur AirPlay*. Journal : `~/.stellio/stellio.log` (vide en niveau normal : activez le mode debug).

## Le conteneur LXC devient injoignable
Depuis le shell Proxmox :
1. `pct status <CTID>` puis `pct start <CTID>` s'il est arrêté.
2. `pvesm status` : **stockage plein** ? C'est la cause la plus fréquente si le stockage est partagé.
3. `pct exec <CTID> -- free -m` et `dmesg -T | grep -i "oom\|killed process"` : manque de mémoire.
4. `pct exec <CTID> -- ip -4 a` : l'IP DHCP a-t-elle changé ? Réservez-la sur le routeur.
5. `pct exec <CTID> -- systemctl status stellio` et `journalctl -u stellio -n 100`.

Depuis la 1.0.7, la surveillance automatique traite les cas courants ; voir `journalctl -t stellio-watchdog`.

## Les miniatures sont lentes ou ne s'affichent pas
- Choisissez *Réglages → Performance des miniatures* : **Éco** sur une petite machine.
- Les fichiers très lourds gardent une miniature de remplacement après un dépassement de délai.
- La génération se met en pause quand vous utilisez l'application : c'est normal.

## Mon imprimante n'est pas détectée
- Vérifiez qu'elle est sur le même réseau (VLAN, Wi-Fi invité).
- Ajoutez-la à la main avec son adresse IP et sa clé.
- Bambu Lab : activez le mode LAN ; Klipper : l'API Moonraker doit être joignable.

## La photo de fin d'impression manque
Activez la case *Photo de fin d'impression* sur l'imprimante (comme la surveillance IA et la prise connectée) et vérifiez que la caméra répond.

## « Module manquant »
Au premier lancement de chaque version, Stellio télécharge les modules manquants. Vérifiez la connexion internet ; ne définissez pas `STELLIO_NO_AUTO_INSTALL` sauf besoin.

## Windows SmartScreen / macOS bloque l'application
Les installateurs ne sont pas signés. Vérifiez le `.sha256`, puis *Informations complémentaires → Exécuter quand même* (Windows) ou clic droit → *Ouvrir* (macOS).

## Obtenir de l'aide
[GitHub Issues](https://github.com/stellio-app/stellio/issues), [Discord](https://discord.gg/ySxpHvS6bd), ou **Suggestions & bugs** dans l'application. Indiquez : version de Stellio, système, étapes pour reproduire, journal exporté.

@@@ Plugins | Plugins
# Plugins

Un plugin est un petit programme Python qui réagit à un évènement de Stellio (impression terminée, impression échouée, commande en retard, imprimante en surcharge) : envoyer une notification, écrire dans un tableur, allumer une lampe… Les plugins sont publiés par leurs auteurs sur **GitHub** ; Stellio affiche un **catalogue public** (logo + description) dans le menu **Plugins › Catalogue**, où on les installe en un clic.

Chaque plugin du catalogue porte un badge : **Officiel** s'il est hébergé sur le dépôt `stellio-app/stellio-plugins`, **Communautaire** s'il est hébergé ailleurs (ou installé depuis un .zip). Le badge est déterminé par Stellio d'après l'adresse réelle de l'archive : lisez toujours les permissions et le code d'un plugin communautaire.

**Sécurité des plugins (1.1.8).** Avant toute installation, Stellio **audite le code** (analyse statique : réseau non déclaré, lancement de processus, code dynamique, binaires…) ; un constat bloquant refuse l'installation, sauf acceptation explicite du risque. Le catalogue et les plugins peuvent être **signés (Ed25519)** : dès qu'une clé de confiance est configurée, une signature invalide est refusée, un plugin officiel non signé aussi, et une mise à jour non signée d'un plugin signé également (sans clé configurée, seule la somme SHA-256 protège, et la page Plugins l'indique). Sous **Linux**, le noyau restreint aussi chaque plugin : fichiers en lecture seule (écriture seulement dans son dossier `data/`) et pas de réseau sans permission `network` ; **sous Windows et macOS, ces restrictions ne sont pas appliquées** : les permissions restent déclaratives. Une signature prouve l'origine, pas l'innocuité, et un audit peut rater du code masqué : lisez toujours le code.

**Plugins intégrés.** Certaines fonctions de Stellio sont livrées sous forme de plugins intégrés (BigPrint, résine, imprimantes USB, timelapse, outils de fichiers, atelier plateau, notifications push, webhooks, résumé périodique, MQTT / Home Assistant, Obico, partage et synchro, Spoolman, fournisseurs d'IA et Assistant IA, Stellio Pro). Ils sont dans l'application, mais ne se chargent que lorsqu'ils sont activés (section « Plugins intégrés » de la page Plugins ; le changement s'applique au redémarrage). **Mise à jour depuis une version antérieure : rien à faire.** Au premier démarrage de la 1.1.7, les plugins que vous utilisiez (par exemple MQTT activé, une imprimante USB, des webhooks, un timelapse) sont activés automatiquement et gardent exactement leurs réglages ; les outils sans réglage (BigPrint, outils de fichiers, atelier plateau) sont conservés tels quels. Une installation neuve n'en active aucun. Désactiver un plugin ne supprime jamais ses réglages. Autres plugins intégrés : Partage & synchro, Spoolman, un plugin par fournisseur d'IA + l'Assistant IA (qui active toutes les fonctions IA) et **Stellio Pro** (clients, devis, factures, commandes, compta, tarif d'énergie, planning, besoins en matière, stock de pièces) : ils ajoutent leurs pages et boutons seulement s'ils sont activés.

## Utiliser un plugin
1. Ouvrez **Plugins › Catalogue** (réservé au compte propriétaire).
2. Parcourez le catalogue, cliquez sur **Installer** : Stellio télécharge l'archive et vérifie sa somme SHA-256.
3. Lisez les **permissions** demandées et acceptez-les. Le plugin est installé **désactivé**.
4. Renseignez sa configuration si besoin, activez-le, puis cliquez sur **Essai** pour le déclencher avec un évènement de test. Le journal des exécutions affiche la sortie et les erreurs.

Vous pouvez aussi installer une archive `.zip` locale (plugin en cours de développement) ou changer la source du catalogue avec l'URL d'un autre catalogue.

## Plugins du catalogue

- **SVG to 3D** (`svg-print`) : transforme un dessin SVG en STL ou 3MF imprimable — extrusion, plaque avec relief (plaque rectangulaire, ronde ou en contour, trou de suspension facultatif) ou pochoir. La pièce garde la taille du SVG ; vous ne choisissez que l'épaisseur, puis le dossier de destination parmi vos sources. Le texte doit d'abord être converti en chemins ; couleurs, dégradés et images intégrées sont ignorés. Avec Stellio 1.3.7 ou plus, les fichiers se choisissent dans la bibliothèque SVG.

## Créer un plugin
### 1. Structure
Un plugin est un dossier à plat, avec un fichier `plugin.json` et un script Python :
```
mon-plugin/
├── plugin.json     Manifeste (obligatoire)
├── main.py         Point d'entrée (nom libre, indiqué dans « entry »)
└── ...             Autres fichiers : 100 maximum, 8 Mo décompressé
```

### 2. Le manifeste plugin.json
```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "api": 1,
  "description": "Écrit une ligne à chaque impression terminée.",
  "author": "Votre nom",
  "entry": "main.py",
  "events": ["print.finished", "print.failed"],
  "permissions": ["events"]
}
```
| Champ | Rôle |
|---|---|
| `id` | Identifiant unique : minuscules, chiffres, `-` ou `_`, 2 à 40 caractères |
| `name`, `description`, `author` | Texte affiché dans Stellio |
| `version` | Numérique, par exemple `1.2.0` ; sert à détecter les mises à jour |
| `api` | Version de l'API de plugins : `1` |
| `entry` | Script Python à la racine (par défaut `main.py`) |
| `events` | Évènements écoutés |
| `permissions` | Droits demandés |
| `ui` | Page affichée dans Stellio : `title`, `icon` (Font Awesome) et `entry` (fichier `.html`) |

### 3. Évènements et permissions
| Évènement | Déclenché quand |
|---|---|
| `print.finished` | Une impression se termine |
| `print.failed` | Une impression échoue |
| `order.late` | Une commande dépasse son échéance |
| `printer.overload` | Une imprimante est en surcharge |

| Permission | Effet |
|---|---|
| `events` | Recevoir les évènements (obligatoire si `events` est déclaré) |
| `api:read` | Lire les données via l'API publique de Stellio |
| `api:write` | Modifier les données via l'API publique |
| `network` | Information : le plugin accède à Internet |
| `ui` | Afficher une page du plugin dans le menu Plugins |

### 4. Le script
Stellio lance `python -I main.py <évènement>` dans un processus séparé et envoie sur l'entrée standard un JSON `{"event": "...", "data": {...}}`. Le mode `-I` (isolé) n'ajoute pas le dossier du plugin au chemin Python : pour importer un fichier du plugin, ajoutez ce chemin vous-même. La sortie standard est enregistrée dans le journal.
```python
import json, os, sys

payload = json.loads(sys.stdin.read() or "{}")
event, data = payload.get("event", ""), payload.get("data", {})
config = json.loads(os.environ.get("STELLIO_PLUGIN_CONFIG") or "{}")

print(f"{event}: {data.get('file_name') or data.get('printer') or '-'}")
```
Pour agir sur Stellio (permissions `api:*`), le script reçoit `STELLIO_API_URL` et `STELLIO_API_TOKEN` (clés `api_url` et `token` de la configuration du plugin). Le SDK Python `stellio_sdk.py` (dossier `sdk/python` du dépôt) fournit `plugin_event()`, `plugin_config()` et un client prêt à l'emploi : copiez-le dans votre plugin et ajoutez `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))` avant l'import. Un exemple complet se trouve dans `sdk/examples/hello-plugin`.

Limites : 10 secondes par exécution, 512 Mo de mémoire, environnement minimal (variables `STELLIO_*` uniquement, plus `PATH`). Python 3 doit être installé sur la machine qui exécute Stellio. La configuration est une liste de paires clé/valeur (texte, nombre, booléen) de 4 000 caractères maximum.

### 5. Tester
Compressez le **contenu** du dossier en `mon-plugin.zip` (2 Mo maximum), installez-le depuis **Plugins › Catalogue** (archive locale), acceptez les permissions, activez-le et utilisez **Essai**. Corrigez en lisant le journal.

## Plugin avec une page

Un plugin peut aussi afficher **sa propre page** dans Stellio. Il apparaît alors dans le menu **Plugins** de la barre latérale, sous « Catalogue », dans la liste « Installés » : un clic ouvre sa page. Le manifeste ci-dessous en est un exemple minimal.

```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "api": 1,
  "description": "Shows your archived G-code files layer by layer.",
  "author": "Stellio",
  "permissions": ["ui", "api:read"],
  "ui": {
    "title": "Mon plugin",
    "icon": "fa-layer-group",
    "entry": "viewer.html"
  }
}
```

- La page est **un seul fichier HTML autonome** (CSS et JavaScript à l'intérieur, images en `data:`), 1 Mo maximum. Sans évènement, le plugin n'a pas besoin de script Python.
- Elle s'affiche dans un cadre **isolé** : aucun accès au réseau, aux cookies ni au reste de Stellio.
- Elle lit les données de Stellio avec `window.stellio.api(chemin)` : lecture seule (GET), permission `api:read` obligatoire, résultat en JSON, ou en texte avec `'text'` en second argument. Les réglages, comptes, sécurité et plugins sont inaccessibles.
- Le thème est fourni par les variables CSS `--st-bg`, `--st-panel`, `--st-card`, `--st-text`, `--st-muted`, `--st-border`, `--st-accent`, `--st-success`, `--st-warning` et `--st-danger`, et la langue par `window.stellio.lang`.

```js
document.addEventListener('stellio-ready', async () => {
  const list = await window.stellio.api('/api/gcodes?limit=50');
  const id = list.gcodes[0].id;
  const text = await window.stellio.api('/api/projects/gcodes/' + id + '/download', 'text');
});
```

Pour l'essayer : compressez le contenu du dossier `mon-plugin`, installez l'archive depuis **Plugins › Catalogue**, acceptez les permissions, activez-le, puis ouvrez-le depuis le menu **Plugins**. Il faut au moins un G-code archivé (fiche d'un fichier ou projet). Un plugin désactivé reste grisé dans la liste.

## Publier sur GitHub
1. Créez un dépôt public pour votre plugin avec le code, un `README` et une licence.
2. Pour chaque version, créez une **release** GitHub et joignez-y l'archive `mon-plugin-1.0.0.zip`.
3. Calculez la somme SHA-256 de l'archive, nécessaire au catalogue :
```bash
sha256sum mon-plugin-1.0.0.zip
```
4. Augmentez toujours `version` dans `plugin.json` avant une nouvelle release.

## Être présent dans le catalogue Stellio
Le catalogue officiel est un fichier `catalog.json` du dépôt `stellio-app/stellio-plugins`. On y ajoute son plugin par une **Pull Request**.

1. Forkez le dépôt `stellio-app/stellio-plugins`.
2. Ajoutez l'entrée de votre plugin dans `catalog.json` :
```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "description": {"fr": "Écrit une ligne à chaque impression terminée.", "en": "Writes a line when a print finishes."},
  "author": "Votre nom",
  "url": "https://github.com/vous/mon-plugin/releases/download/v1.0.0/mon-plugin-1.0.0.zip",
  "sha256": "64 caractères hexadécimaux",
  "permissions": ["events"],
  "logo": "https://raw.githubusercontent.com/vous/mon-plugin/main/logo.png",
  "homepage": "https://github.com/vous/mon-plugin"
}
```
3. Ouvrez la Pull Request : une vérification automatique contrôle les liens, la somme SHA-256 et le logo, puis l'équipe Stellio relit le plugin.

| Champ | Règle |
|---|---|
| `description` | Court (environ 140 caractères) ; texte simple ou un texte par langue (`fr`, `en`, `de`, `es`, `pt`, `it`, `zh`, `ja`) |
| `url` | Lien `https` direct vers l'archive ; la somme `sha256` doit correspondre exactement |
| `logo` | `https`, PNG, JPEG ou WebP, 200 Ko maximum, idéalement 128 × 128 (le SVG est refusé) |
| `homepage` | Lien `https` vers la page du plugin (facultatif) |
| `permissions` | Doivent correspondre à celles du manifeste |

**Mise à jour** : publiez une nouvelle release, puis proposez une Pull Request qui change `version`, `url` et `sha256`. Si la nouvelle version demande des permissions supplémentaires, le plugin est désactivé chez l'utilisateur jusqu'à ce qu'il les accepte ; sa configuration est conservée.

## Sécurité
- Un plugin **n'est pas isolé** par un bac à sable : il s'exécute avec les droits de Stellio sur la machine. N'installez que des plugins dont vous faites confiance à l'auteur.
- Les plugins sont installés désactivés, et leurs permissions doivent être acceptées.
- Les téléchargements ne passent que par `https` vers des adresses publiques, avec vérification SHA-256.
- Le catalogue est relu avant publication, mais cela ne remplace pas votre propre vigilance : lisez le code et les permissions.

Pour aller plus loin : [Contribuer](fr-Contributing), le fichier `docs/plugins.md` du dépôt et l'exemple `sdk/examples/hello-plugin`.

## Administration et instances supervisées
Le plugin **Administration** (actif d'office) regroupe en une page (Administration › Administration) les **comptes invités et leurs rôles**, les équipes, les sessions, le journal d'audit et les **instances**.
- **Instance autonome** (par défaut) : contrôle total, rien ne change.
- **Instance principale** : le sous-onglet Instances liste les instances Stellio appairées et permet d'en superviser.
- **Instance supervisée** : après **acceptation** de son propriétaire, ses comptes, rôles et permissions ne se gèrent plus que depuis la principale ; le contenu local (bibliothèque, imprimantes) reste privé sauf choix contraire à l'acceptation ; le propriétaire peut **quitter la supervision** à tout moment.
Une instance supervisée ne peut pas en superviser d'autres, et une instance principale ne peut pas être supervisée. Le reste des réglages reste modifiable localement.

## Publier votre propre plugin, pas à pas
1. **Créer** : `python tools/plugin_new.py new mon-plugin` (ajoutez `--kind page` pour un plugin avec page). Le dossier contient `plugin.json`, `main.py` (ou une page `.html`), un README, une licence MIT et un workflow GitHub.
2. **Écrire** : un plugin d'évènements reçoit l'évènement en JSON sur l'entrée standard, ne peut écrire que dans `STELLIO_PLUGIN_DATA` et lit ses réglages dans `STELLIO_PLUGIN_CONFIG`. Exemple complet : `sdk/examples/accounting-export` (une ligne CSV par impression, à importer dans un logiciel de comptabilité).
3. **Tester** : `python tools/plugin_new.py pack mon-plugin` contrôle le manifeste, fabrique l'archive `.zip` (2 Mo, 100 fichiers maximum) et affiche son SHA-256 ; installez l'archive depuis Plugins › Catalogue.
4. **Publier** : poussez le dépôt sur GitHub, changez `version`, créez le tag `v<version>` ; le workflow joint l'archive à la release et affiche l'entrée de catalogue à copier.
5. **Proposer au catalogue** : ouvrez une Pull Request sur le dépôt du catalogue avec l'entrée (modèle de demande fourni). Un contrôle automatique vérifie liens, SHA-256 et logo, puis l'équipe relit le code.

## Fédération entre instances
- La fédération est **désactivée par défaut**. Elle permet de publier un flux **en lecture seule et signé** (Ed25519) des modèles que vous choisissez : nom, type, taille, date et, en option, miniature. **Jamais le fichier ni son chemin.**
- Ouvrez Plugins › Fédération entre instances : activez le partage, nommez votre instance, cochez les fichiers à partager. Votre flux est à l'adresse `/api/federation/feed` (accessible depuis Internet seulement si vous exposez Stellio).
- Pour **suivre** une autre instance, saisissez son adresse : la clé de signature est mémorisée au premier contact ; si elle change, le flux est refusé jusqu'à ce que vous supprimiez puis rajoutiez le suivi.
- **Retrait** : retirer un fichier du partage le fait disparaître au prochain rafraîchissement ; un suiveur ne conserve rien (cache mémoire de 5 minutes).
- **Sécurité** : adresses locales/privées refusées (`STELLIO_FEDERATION_ALLOW_PRIVATE=1` pour un réseau domestique), pas de redirection, 1 Mo et 8 s maximum. Les miniatures distantes transitent par votre serveur : l'autre instance ne voit pas votre navigateur.
- Pas de compatibilité ActivityPub pour l'instant.

@@@ Contributing | Contribuer
## Serveur MCP, notes Markdown et règles ET/OU

Le serveur MCP officiel (`tools/stellio_mcp.py`, sans dépendance) permet à un assistant compatible MCP (Claude Desktop, Claude Code…) de consulter votre bibliothèque, vos imprimantes, tâches, matières, historique et projets via l'API publique. Créez un jeton dans les Réglages, puis déclarez la commande `python tools/stellio_mcp.py` avec les variables `STELLIO_URL` (ex. `http://192.168.1.20:5000`) et `STELLIO_TOKEN`. Il est en lecture seule ; `STELLIO_MCP_WRITE=1` active la création de tâches et la mise à jour des tâches et matières. Recommandation : créez un jeton en lecture seule, limité aux ressources utiles (Réglages › API) ; l'écriture exige `STELLIO_MCP_WRITE=1` et un jeton avec le droit « write ».

La **fiche pièce** propose une note Markdown par modèle (titres, gras, italique, code, listes, citations, liens http/https ; le reste est échappé). Dans **Organisation automatique**, une règle accepte un NON et une condition supplémentaire combinée en ET ou OU (jusqu'à 4 conditions par l'API). `GET /api/files` accepte `limit`, `offset` et `q` pour paginer ; sans paramètre, la réponse est inchangée. Depuis la 1.2.8, les conditions supplémentaires s'enchaînent (jusqu'à 4), chacune reliée à la précédente par ET ou OU ; ET est prioritaire sur OU (A ET B OU C = (A ET B) OU C). Depuis la 1.2.9, la liste des fichiers ne relit plus l'index tant qu'il est inchangé ; les propositions de plugins sont contrôlées automatiquement (`tools/validate_plugin_proposal.py`) ; la signature des exécutables et des plugins est décrite dans `docs/SIGNING.md`. Depuis la 1.3.0, au-delà de 30 000 fichiers la grille de la Bibliothèque est paginée (tri et recherche par le serveur) ; les filtres qui exigent toute la bibliothèque déclenchent un chargement complet unique ; voir `docs/LARGE-LIBRARIES.md`. **1.3.1** : bouton « Tout » comme les autres, étoile des favoris seule, Filtres dans l'en-tête, Traçabilité / Historique / Déjà imprimés / Archives G-code dans Suivi, stock de pièces choisi dans une liste avec champs dynamiques. Aussi en 1.3.1 : étiquettes QR (bobines, pièces), extension navigateur « Envoyer vers Stellio » + outils MCP, import des commandes WooCommerce / Shopify, slicer sans interface (API, non validé avec un vrai OrcaSlicer) — voir docs/INTEGRATIONS-1.3.1.md.

# Contribuer

Les contributions sont les bienvenues. 🎉

1. **Forkez** le dépôt.
2. Créez votre branche : `git checkout -b feature/MaFonction`.
3. Commitez : `git commit -m "Ajoute MaFonction"`.
4. Poussez : `git push origin feature/MaFonction`.
5. Ouvrez une **Pull Request**.

Règles : respecter le style existant, commenter en français ou en anglais, tester si possible sous Windows, mettre la documentation à jour. Toute nouvelle chaîne d'interface doit être ajoutée dans les **8 fichiers de langue**.

## Technologies
| Composant | Technologie |
|---|---|
| Backend | Python 3.8+, Flask, Waitress |
| Frontend | HTML5, CSS3, JavaScript pur (sans compilation) |
| Base de données | SQLite (mode WAL) |
| Bureau | pywebview (Windows, macOS) / navigateur (serveur) |
| 3D | PyRender, rendu CPU numpy, Three.js |
| Maillage | trimesh, pymeshfix, shapely, rectpack |
| IA | Ollama (local) |
| Réseau | paho-mqtt, smbclient, requests |
| Chiffrement | cryptography (AES) |

## Structure du dépôt
```
stellio/
├── main.py            Noyau Flask : base, auth, bibliothèque, imprimantes, IA, démarrage
├── modules/           Fonctions séparées de main.py (print_session, timelapse, quote_portal…)
├── interface/         index.html, script.js, style.css, management.js (JavaScript pur)
├── packaging/         launcher.py, installateur Windows (.iss), droits macOS
├── languages/         Traductions (8 langues) et changelog.json
├── tests/  tools/     Tests pytest, outils de maintenance
├── release-notes/     notes.txt
├── install-pi.sh      Installation Raspberry Pi / Linux
└── stellio-lxc.sh     Installation Proxmox LXC
```
Un module déclare les services de `main.py` qu'il utilise (`_REQUIRED`), ses routes (`_ROUTES`) et une fonction `init`. Contrôle avant publication : `python -m pytest tests -q`.

## Sécurité et confidentialité
- Stellio est **local-first** : rien n'est collecté ni envoyé par défaut. Seule exception, si vous l'activez : l'IA en ligne de l'édition serveur.
- Les fichiers de code et de configuration ne sont pas accessibles depuis le navigateur ; API protégée par session et CSRF ; invités en lecture seule ; secrets chiffrés.
- Chaque version est publiée avec une somme `.sha256` vérifiée par la mise à jour intégrée.
- **Réseau local** (1.4.7) : sous Windows et macOS, une nouvelle installation n'écoute que sur l'ordinateur ; *Paramètres › Démarrage › Accès depuis le réseau local* ouvre Stellio à votre téléphone ou à un autre appareil (effet au redémarrage). Sur serveur, `STELLIO_BIND=127.0.0.1` derrière un proxy inverse.
- Une clé de signature de plugins compromise se révoque avec `STELLIO_PLUGIN_REVOKED_KEYS` ou `plugins/revoked_keys.json` (voir `docs/SECURITY.md`).

## Licence
**GNU AGPL v3** : vous pouvez copier, modifier et distribuer Stellio ; si vous le modifiez ou l'offrez comme service réseau, vous devez publier le code source sous la même licence.

## Partenariat et remerciements
Stellio est partenaire d'intégration officiel de **TigerTag** ([tigersystem.io](https://tigersystem.io)). Merci à Ollama, Flask, Three.js, trimesh, Spoolman et à la communauté des makers. ☕ Soutenir : [Ko-fi](https://ko-fi.com/E6J828RYVD).
