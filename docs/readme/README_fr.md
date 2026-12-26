<p align="center">
  <img src="https://stellio-app.com/assets/logo-nom-stellio.png" alt="Logo Stellio" width="360">
</p>

<h3 align="center">Le gestionnaire de fichiers 3D ultime pour les makers et propriétaires d'imprimantes 3D</h3>

<p align="center">
  <a href="https://github.com/stellio-app/stellio/releases"><img src="https://img.shields.io/github/v/release/stellio-app/stellio?color=blue" alt="Version"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python"></a>
  <a href="https://flask.palletsprojects.com/"><img src="https://img.shields.io/badge/flask-3.0+-green.svg" alt="Flask"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL%20v3-blue.svg" alt="License: AGPL v3"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Raspberry%20Pi%20%2F%20Linux-lightgrey.svg" alt="Platform"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/docs/"><b>📖 Documentation</b></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/download.html?os=windows"><img src="buttons/download-windows.fr.svg" width="260" alt="Télécharger pour Windows"></a>
  <a href="https://stellio-app.com/download.html?os=mac"><img src="buttons/download-macos.fr.svg" width="260" alt="Télécharger pour macOS"></a>
  <a href="https://stellio-app.com/download.html?os=linux"><img src="buttons/download-linux.fr.svg" width="260" alt="Télécharger pour Linux"></a>
</p>
<p align="center"><sub>Windows : installateur ou version portable · macOS : Apple Silicon et Intel (.dmg) · Linux : AppImage · <a href="https://github.com/stellio-app/stellio/releases/latest">tous les fichiers de la dernière version</a></sub></p>

<p align="center">
  <img src="../demo.gif" alt="Stellio demo" width="860">
</p>

<table align="center">
  <tr>
    <td align="center"><a href="../screenshots/02-library.png"><img src="../screenshots/02-library.png" width="200"><br>Bibliothèque</a></td>
    <td align="center"><a href="../screenshots/03-viewer.png"><img src="../screenshots/03-viewer.png" width="200"><br>Visionneuse 3D</a></td>
    <td align="center"><a href="../screenshots/04-filters.png"><img src="../screenshots/04-filters.png" width="200"><br>Filtres</a></td>
    <td align="center"><a href="../screenshots/05-repair.png"><img src="../screenshots/05-repair.png" width="200"><br>Réparation</a></td>
    <td align="center"><a href="../screenshots/06-converter.png"><img src="../screenshots/06-converter.png" width="200"><br>Convertisseur</a></td>
  </tr>
</table>


<p align="center">
  <a href="../../README.md">🇬🇧 English</a> |
  🇫🇷 <strong>Français</strong> |
  <a href="README_de.md">🇩🇪 Deutsch</a> |
  <a href="README_es.md">🇪🇸 Español</a> |
  <a href="README_it.md">🇮🇹 Italiano</a> |
  <a href="README_pt.md">🇵🇹 Português</a> |
  <a href="README_ja.md">🇯🇵 日本語</a> |
  <a href="README_zh.md">🇨🇳 中文</a>
</p>

<p align="center">
  <a href="#-installation">🚀 Installation</a> •
  <a href="#-fonctionnalités">✨ Fonctionnalités</a> •
  <a href="#-documentation">📖 Documentation</a> •
  <a href="#-contribuer">🤝 Contribuer</a> •
  <a href="#-licence">📜 Licence</a>
</p>

---

## 🎯 Présentation

**Stellio** est une application de bureau moderne qui centralise toute votre bibliothèque 3D (STL, 3MF, OBJ, STEP, PLY, AMF), automatise les tâches répétitives et s'intègre parfaitement à votre workflow d'impression 3D.

Que vous soyez un maker débutant ou un propriétaire expérimenté gérant plusieurs machines, Stellio vous fait gagner un temps précieux grâce à l'**IA locale** (Ollama), une **gestion intelligente des imprimantes** et une **interface pensée pour la productivité**.

> 💡 **Philosophie** : Vos données restent chez vous. Tout tourne en local. Sur Raspberry Pi / Linux, vous pouvez en option brancher une IA en ligne avec votre propre clé API (voir plus bas) ; par défaut, rien ne quitte votre machine.

---

## ✨ Fonctionnalités

### 🏠 Tableau de bord et productivité
- 📊 **Tableau de bord au lancement** : impressions en cours, stock filament faible, dernières impressions et fichiers récents en un coup d'œil
- 🧱 **Entièrement personnalisable** : glisser-déposer et masquage des widgets (20 disponibles : impressions en cours, stock faible, dernier S.O.S Print, suggestions, instances Stellio…)
- 🖼️ **Widgets supplémentaires** : « Projets terminés », « Galerie » (les photos de la galerie défilent, pause au survol, clic pour agrandir) et « Devis » (les 5 derniers devis créés) ; tous les widgets ont la même taille, le contenu défile à l'intérieur
- ✅ **Checklist « Premiers pas »** pour les nouveaux utilisateurs
- 💡 **Widget « Suggestions »** : repère les fichiers souvent réimprimés mais pas revus récemment, et les profils slicer avec un taux d'échec élevé
- ⌨️ **Palette de commandes (`Ctrl+K`)** : naviguer, lancer une action ou retrouver instantanément un fichier, un tag, une bobine ou un profil slicer
- 🔔 **Centre de notifications (cloche)** : fin d'impression, échec, maintenance à prévoir, stock filament bas et rappels de séchage regroupés au même endroit
- 📺 **Widget flottant** affichant la progression de l'impression en cours, visible sur toutes les pages
- 🧭 **Visite guidée interactive** pour découvrir les fonctionnalités principales, relançable depuis les Paramètres
- ♿ **Accessibilité** : mode contraste élevé, réduction des animations, indicateurs de focus clavier visibles partout
- 🪟 **Icône dans la zone de notification (Windows)** : une icône Stellio à côté de l'horloge montre que l'application tourne toujours (clic = ouvrir, clic droit = Ouvrir / Quitter)

### 📚 Gestion de bibliothèque
- 🗂️ **Sources multiples** : dossiers locaux, fichiers uniques, partages SMB/NFS — les dossiers 3D détectés sur l'ordinateur sont proposés et ajoutables en un clic
- 🖼️ **Miniatures 3D automatiques** via PyRender (rendu haute qualité) ou un rasteriseur CPU numpy (solution de repli), avec effet de chargement et **aperçu agrandi au survol**
- 🌀 **Toujours fluide** : la génération des miniatures se met en pause dès que vous utilisez l'application et reprend quand vous ne faites plus rien
- ⚙️ **Réglage « Performance des miniatures »** (Automatique / Économe / Normal / Rapide) avec un indicateur de progression traduit ; les STL très détaillés et les 3MF énormes ou multicolores obtiennent des miniatures 3D propres, et les 3MF PrusaSlicer sont rendus en 3D comme les STL
- 🏷️ **Tags personnalisés** avec couleurs + auto-tagging par IA, et **tag en un clic sur plusieurs fichiers sélectionnés**
- 🔍 **Recherche sémantique assistée par IA** ("je cherche un support pour...") avec **recherches récentes mémorisées**
- ⭐ **Favoris** et filtres avancés (type, taille, poids, statut d'impression), avec une **alerte de réassort** quand le stock de filament est insuffisant pour vos favoris
- 🧵 **Filtre « Stock de filament »** : ne garde que les fichiers imprimables avec les bobines que vous avez réellement (Spoolman, inventaire manuel, [TigerTag](https://tigersystem.io)), par matière
- 💾 **Filtres sauvegardés** : enregistrez une combinaison de filtres et réutilisez-la en un clic
- 🔀 **Tri et recherche mémorisés** : le tri choisi (A → Z, dossier, taille, date, tag…) est retrouvé à la réouverture, et la recherche, les filtres actifs et les résultats de la recherche IA restent affichés quand la bibliothèque s'actualise automatiquement ; vider le champ de recherche arrête immédiatement la recherche IA en cours
- 🖨️ **Filtres de statut d'impression** : « Envoyé au slicer », « Déjà imprimé (réussi ou raté) », « Déjà réussi » et « Déjà échoué »
- 📋 **File « À imprimer bientôt »**, distincte des favoris, réordonnable par glisser-déposer et envoyable directement au slicer
- 🖱️ **Sélection rapide** : sélection par plage (`Maj+clic`) et navigation au clavier (flèches + `Entrée`)
- ✏️ **Renommage en masse** (rechercher/remplacer, préfixe, suffixe, numérotation) avec aperçu avant validation
- ↩️ **Annulation des suppressions** (`Ctrl+Z`) grâce à une corbeille temporaire de 5 minutes — la suppression d'un tag, d'un projet ou d'une source est aussi annulable, sans confirmation bloquante
- 🔗 **Origine du modèle** : lien d'origine, auteur, licence et notes dans la fiche fichier, avec la date de téléchargement le cas échéant
- 🧩 **Projets/Assemblages** : regrouper plusieurs fichiers pour un même objet, avec support multi-plateaux 3MF (navigation entre plateaux dans le viewer)
- 🧱 **3MF multi-plateaux dans les projets** : ajouter un 3MF multi-plateaux à un projet le découpe automatiquement en un fichier 3MF par plateau (6 plateaux = 6 fichiers à imprimer), rangés dans un dossier masqué pour ne pas encombrer la bibliothèque, avec miniatures immédiates et envoi au slicer depuis le projet ; l'action **« Découper les plateaux »** (menu ⋯ d'un fichier) crée un STL ou 3MF distinct par plateau
- 🔎 **Cartes de projet** : un clic sur une miniature ouvre le fichier dans la visionneuse 3D ; filtre « Tous / En cours / Terminés » mémorisé d'une session à l'autre ; noter une impression « réussie » ajoute la pièce imprimée aux projets concernés et la retire de « À imprimer bientôt »
- 💰 **Coût du projet** : un bouton sur la carte d'un projet calcule le coût de l'ensemble de ses fichiers, avec les mêmes réglages que le coût d'une pièce (estimation précise du slicer, bobine, électricité, usure, frais fixes, marge, quantités), et exporte le devis PDF
- 🔁 **Détection de doublons** (exacts et similaires par géométrie)
- 🗜️ **Support des archives** : parcourir et extraire des modèles directement depuis les archives
- 🖱️ **Glisser-déposer de fichiers 3D** depuis l'explorateur — fonctionne sur l'app de bureau et aussi via un navigateur (Raspberry Pi, mobile, accès distant)
- 📊 **Statistiques détaillées** (formats, plateformes, fiabilité des profils)

### 🤖 Intelligence artificielle (Ollama local)
> ⚠️ L'IA n'est pas fiable à 100 % : elle peut se tromper (étiquettes, descriptions, diagnostics S.O.S Print…). Considérez ses réponses comme des pistes à vérifier, pas comme des certitudes.

- 🏷️ **Auto-tagging** intelligent des fichiers
- 📝 **Description automatique** des modèles
- 🔎 **Recherche sémantique** en langage naturel
- 📐 **Analyse d'imprimabilité** (détection des porte-à-faux) et **orientations suggérées** (moins de porte-à-faux, contact avec le plateau affiché)
- 🎯 **Recommandation de profil slicer** basée sur la géométrie + l'historique de réussite
- ⏱️ **Estimation du temps d'impression** avant le slicing
- 🩺 **S.O.S Print** : diagnostic de raté d'impression adaptatif, question par question — Stellio pose une question à la fois, réduit une liste d'hypothèses au fur et à mesure de vos réponses (sans limite de questions : de nouvelles pistes s'ajoutent et l'enquête continue après un « toujours pas résolu »), puis délivre un diagnostic final ; l'analyse photo est disponible à tout moment, et les conversations sont sauvegardées (réouverture, marquage « résolu ») ⚠️ L'IA n'est pas fiable à 100 % et peut se tromper : ses hypothèses sont des pistes à vérifier. Dès la **question 3**, le bouton **Conclure et proposer une solution** donne les causes les plus probables puis demande « Ce diagnostic a-t-il résolu le problème ? » (**Oui, c'est résolu** / **Non, continuer l'enquête**). Le bouton **Arrêter l'enquête** permet d'abandonner à tout moment.

### 🖨️ Gestion des imprimantes
- 🔌 Support **OctoPrint**, **Klipper/Moonraker**, **Bambu Lab** (MQTT), **Creality** (WebSocket), **FlashForge**, **Elegoo** (SDCP) et **PrusaLink**
- 📡 **Détection automatique sur le réseau** : Stellio scanne votre réseau local (SSDP pour Bambu Lab, broadcast UDP pour Elegoo/Centauri/FlashForge, sondage ciblé pour Klipper/OctoPrint/PrusaLink/Creality) et vous permet d'ajouter les imprimantes détectées en un clic
- 📡 Suivi en temps réel (températures, progression, caméra)
- 🖼️ **Impression en cours sur la carte** : miniature et nom du fichier imprimé lorsqu'il est dans la bibliothèque (miniature du G-code pour les impressions Klipper/Moonraker lancées hors Stellio) ; la taille du plateau (X, Y, Z) se renseigne par imprimante et déclenche un avertissement avant l'envoi si la pièce est trop grande
- 🔧 **Maintenance prédictive** avec suivi des tâches et recommandations par marque (Bambu, Prusa, Creality, etc.)
- 🔩 **Pièces d'usure et consommables** : stock de buses, plateaux, courroies… avec alertes, lié aux tâches de maintenance (chaque intervention décompte une pièce)
- ⏱️ Compteur d'heures d'impression automatique
- 📤 Envoi direct au slicer, avec un sélecteur de bobine pour assigner le bon filament directement depuis la fenêtre d'envoi, ou upload vers l'imprimante
- 👀 **Aperçu rapide** (poids, temps d'impression estimé) directement dans la fenêtre d'envoi au slicer, avant de valider
- 🛡️ **Vérification avant impression renforcée** : alerte si la bobine assignée doit être séchée, si le filament est abrasif (buse en acier trempé conseillée) ou si aucune calibration n'existe pour cette imprimante
- 🔁 **Réimprimer comme la dernière fois** : depuis l'historique, un clic rouvre la fenêtre d'envoi avec la même imprimante, le même profil et la même bobine
- 🎛️ **Calibrations** : enregistrez flow, pressure advance, températures… par filament et par imprimante, rappelées dans la fenêtre d'envoi au slicer
- 👥 **Mode collaboratif léger** : voyez si un autre appareil connecté consulte déjà un fichier, et une alerte évite d'envoyer deux fois le même fichier au slicer par erreur
- 🛡️ **Plugin Administration et instances supervisées** : une page pour les comptes invités et rôles, les équipes, les sessions, le journal d'audit et les instances appairées. Une instance principale peut en superviser une autre **après acceptation de son propriétaire** : comptes, rôles et permissions se gèrent alors depuis la principale, le contenu local reste privé par défaut et le propriétaire peut quitter la supervision à tout moment. Une instance non connectée garde le contrôle total.

### 🧵 Matières : filament et résine
- **Inventaire de résine** : la catégorie de la barre latérale devient **Matières** (Filament + Résine). Ajoutez vos flacons à la main (marque, famille, couleur, volume, reste, prix, rangement), retirez ce que vous utilisez en ml et profitez du même rappel **« À commander »** que pour les filaments (seuil bas, case manuelle, liens de recherche boutiques, « déjà commandé »), aussi affiché dans le widget du tableau de bord. Depuis la 1.1.8, choisissez le **flacon actif** de chaque imprimante résine et la résine utilisée est **déduite automatiquement** à la fin d'une impression (volume lu dans le fichier `.sl1`, sinon estimé d'après le modèle et signalé comme tel ; rien n'est déduit sans volume fiable ; chaque déduction est annulable)
- 🏭 **Production assistée (1.1.8)** : depuis le menu d'un fichier, Stellio propose l'imprimante et le profil de slicer, contrôle le fichier, l'imprimante et les consommables, puis **attend votre validation** avant d'envoyer le fichier (il ne démarre pas l'impression à distance). La fin de l'impression est relevée, et les recommandations suivies, avec leur résultat, corrigent le classement d'Intelligence.
- 🆕 **Aussi en 1.1.9** : dans **Pièces similaires**, un bouton **Fichiers ignorés** liste les fichiers que l'index n'a pas pu lire (miniatures, cause — trop gros au-delà de 60 Mo, maillage vide, illisible, introuvable — et solution pour chacun) avec **Réessayer** ; la **carte imprimante** tient à l'écran sans défiler sur PC / serveur et affiche la progression avant les températures sur téléphone ; en **mode atelier**, un appui sur une imprimante en cours d'impression ouvre sa carte (et la mise en page n'est plus coupée en portrait sur l'APK) ; une **raison de l'échec** facultative quand on note une impression ratée ; les fenêtres ouvertes depuis les Paramètres (ex. *Ajouter une source*) passent devant ; les textes des notifications suivent la langue de l'application ; l'avertissement *Aucune restriction du noyau* de la page Plugins disparaît.
- 🆕 **Aussi en 1.2.0** : l'adresse Spoolman garde son chemin (ex. FilaMan avec son plugin *Spoolman API* : `http://hôte:port/spoolman`) ; inventaire manuel désactivé, la section de pesée ne propose plus la pesée manuelle ; les sections de *Mes likes* / *Mes créations* se replient au retour sur la page ; le widget *Fichiers récents* classe les fichiers SMB et extraits par date d'ajout et *Téléchargements récents* se met à jour tout seul. Les plugins du catalogue signés peuvent embarquer du code Python (refusé sans signature de confiance) ; premier exemple **Séparer par couleur** (3MF multicolore → un plateau par couleur).
- 🔗 Intégration **Spoolman** (serveur de gestion de bobines), avec détection automatique sur votre réseau
- 🟠 Support **AMS Bambu Lab** (lecture des slots)
- 🟢 Support **CFS Creality**
- 🐯 Intégration [**TigerTag**](https://tigersystem.io) (identification NFC/RFID des bobines) : connectez-vous pour voir vos bobines TigerTag dans l'inventaire, ou laissez Stellio récupérer automatiquement une session TigerTag Studio existante — en lecture seule, ne modifie jamais votre inventaire TigerTag
- ⚪ Bobines manuelles
- 📉 Suivi automatique de la consommation lors de l'envoi au slicer, avec vérification de compatibilité avant impression (quantité suffisante ?)
- 🔔 **Alertes de stock faible** au démarrage, avec un lien rapide pour racheter
- 🛒 **Racheter une bobine** : Stellio propose d'abord la boutique du fabricant de la marque (Arianeplast, Bambu Lab, Polymaker, eSUN, Sunlu…), puis les boutiques généralistes, avec le stock vérifié automatiquement quand le site le permet
- 💨 **Séchage des bobines** : journal de séchage, état (sèche / à sécher) selon la matière, température et durée suggérées, et rappels dans les notifications
- 📈 **Résumé par bobine** : impressions, grammes, coût et écart non suivi dans la fiche de chaque bobine

### 📥 Téléchargement depuis les plateformes
- 🟠 **Printables** (API GraphQL)
- 🟢 **MakerWorld** (connexion Bambu Lab en 2 étapes)
- 🔵 **Thingiverse** (via clé API)
- 🟣 **Nexprint** (bibliothèque de modèles d'Elegoo ; connexion avec l'email et le mot de passe du compte, stockés chiffrés)
- 🔷 **Creality Cloud** et **Snapmaker Space** (connexion depuis Paramètres, identifiants stockés chiffrés ; la connexion Google n'est pas prise en charge)
- 📁 Téléchargement direct vers vos sources configurées
- 🆕 **Détection de nouvelles versions** : Stellio vérifie chaque jour si les modèles téléchargés (Printables, MakerWorld, Thingiverse) ont été mis à jour
- 🛒 **Liens utiles** : boutiques, constructeurs, sites de modèles 3D et ressources regroupés en sections dépliantes
- 🧲 **Extension navigateur « Envoyer vers Stellio »** : Une extension navigateur envoie la page que vous consultez (Printables, MakerWorld, Thingiverse…) directement dans Stellio, sans copier-coller le lien. Téléchargement : [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/). Safari n'est pas pris en charge.

### 🧩 Outils avancés
- 🧩 **Plugins intégrés (1.1.7)** : BigPrint, imprimantes résine, imprimantes USB, timelapse, outils de fichiers (conversion / fusion 3MF), studio de plateau, notifications push, webhooks, résumé hebdomadaire, MQTT et Obico sont désormais des plugins livrés avec Stellio, chargés seulement s'ils sont activés (onglet Plugins). La mise à jour depuis la 1.1.6 est invisible : ce que vous utilisiez est activé automatiquement, réglages intacts ; une installation neuve démarre allégée. Aussi intégrés : **Partage & synchro**, **Spoolman**, un plugin par fournisseur d'IA + l'**assistant IA**, et **Stellio Pro** (clients, devis, factures, commandes, compta, tarif d'énergie, planning, besoins en matière, stock de pièces) — chacun n'ajoute ses pages et boutons que s'il est activé. Depuis la 1.1.8, les plugins externes sont **audités avant installation**, le catalogue et les plugins peuvent être **signés (Ed25519)**, et sous **Linux** le noyau restreint leurs fichiers et leur réseau (sous Windows et macOS les permissions restent déclaratives).
- 🗂️ **Atelier avancé (1.1.7)** : outils rangés dans la barre latérale par catégorie (compte propriétaire) — **Bibliothèque** (organisation automatique par règles, diff 3D visuel y compris STEP, pièces similaires par forme avec miniatures, licences avec notifications d'expiration, fiche pièce), **Impression** (compatibilité modèle ↔ imprimante, vérification avant impression avec orientation conseillée, archive du G-code de chaque impression), **Matières** (besoins en matière face au stock), **Outils** (plateau multi-modèles avec imbrication de la vraie géométrie, assistant de fabrication) et **Administration** (tâches, base de données, journal d'audit, équipes, sessions). Chaque entrée se désactive dans Paramètres › Éléments de navigation.
- 🔑 **API publique et webhooks** : jetons à portée limitée, routes `/api/v1` avec documentation OpenAPI, SDK Python et JavaScript ; webhooks sortants signés (HMAC-SHA256) avec nouvelles tentatives et journal.
- 🤖 **Serveur MCP (1.2.5)** : `tools/stellio_mcp.py` permet à un assistant MCP (Claude Desktop, Claude Code…) de consulter vos fichiers, imprimantes, tâches, matières, historique et projets via l'API publique. Lecture seule par défaut, sans dépendance. Mise en place : créez un jeton dans les Réglages, puis déclarez `python tools/stellio_mcp.py` avec `STELLIO_URL` et `STELLIO_TOKEN` (ajoutez `STELLIO_MCP_WRITE=1` pour autoriser l'écriture).
- 📝 **Notes Markdown par modèle (1.2.5)** : notice d'assemblage, réglages conseillés et liens dans la fiche pièce, avec aperçu (texte toujours échappé). Les **règles d'organisation** gèrent désormais NON, ET et OU. `/api/files` accepte `limit`, `offset` et `q` (facultatifs) pour les très grosses bibliothèques.
- ⚡ **Performances (1.2.5)** : interface compressée (script principal ≈1,5 Mo → 350 Ko), liste des fichiers plus rapide (≈35 % de temps serveur en moins sur 20 000 fichiers), vérification des changements allégée, SQLite réglé, actualisations suspendues quand l'onglet est masqué. **1.2.6** : premier affichage par page sur les grosses bibliothèques ; les notes suivent les fichiers renommés ou déplacés. **1.2.9** : liste des fichiers ≈ 25 à 55 % plus rapide sur les grosses bibliothèques (mesuré jusqu'à 100 000 fichiers ; mémoire inchangée), contrôle automatique des propositions de plugins, signature facultative des exécutables et des plugins (voir `docs/SIGNING.md`). **1.3.0** : au-delà de 30 000 fichiers, la grille de la Bibliothèque est paginée (première page, puis la suite en défilant ; tri et recherche faits par le serveur) : mesuré dans un vrai navigateur avec 100 000 fichiers, 0,2 Mo transférés au lieu de 66 Mo (voir `docs/LARGE-LIBRARIES.md`). **1.3.1** : bouton « Tout » comme les autres, étoile des favoris seule, Filtres dans l'en-tête, Traçabilité / Historique / Déjà imprimés / Archives G-code dans Suivi, stock de pièces choisi dans une liste avec champs dynamiques. Aussi en 1.3.1 : étiquettes QR (bobines, pièces), extension navigateur « Envoyer vers Stellio » + outils MCP, import des commandes WooCommerce / Shopify, slicer sans interface (API, non validé avec un vrai OrcaSlicer) — voir docs/INTEGRATIONS-1.3.1.md.
- 🧩 **Proposer un plugin (1.2.5)** : page *Plugins* de l'application et du site, avec champs obligatoires ; la proposition est préparée sur le dépôt officiel des plugins et rien n'est envoyé avant votre validation sur GitHub.
- 👥 **Équipes et sécurité** : rôles (administrateur, gestionnaire, opérateur, utilisateur simple, invité), permissions par dossier, projet et imprimante, espaces de travail partagés, sessions actives révocables, journal des connexions, journal d'audit paginé avec export CSV.
- 🧠 **Stellio Intelligence** (Statistiques) : profil de slicer recommandé par matière / imprimante et causes probables d'échec, appris de vos impressions notées (des statistiques, pas un modèle d'IA). Le planning de production gagne aussi la rentabilité par imprimante et le temps de travail humain.
- 🪶 **STL géants** : analyse en flux, miniature et viewer simplifiés, seuil de chargement adapté à la mémoire libre et **Créer une version allégée** (copie simplifiée à côté de l'original, jamais modifié). Les miniatures des gros fichiers sont dessinées dans un processus séparé : un plantage ne fait plus tomber l'application.
- 🎨 **Nesting automatique sur plateau** (rectpack ou silhouette réelle via shapely)
- 🧩 **Fusion en 3MF** : sélectionnez plusieurs modèles (STL, 3MF, OBJ…) et Stellio en fait un seul fichier 3MF — un seul plateau si tout tient, sinon un fichier à plusieurs plateaux (structure compatible Bambu Studio / OrcaSlicer ; PrusaSlicer affiche toutes les pièces ensemble). Vous choisissez le nom et le dossier (partages réseau compris, création de dossier possible), puis Stellio propose de supprimer ou de garder les fichiers d'origine.
- 🖌️ **Couleur de la bobine vers le slicer** : à l'envoi, la couleur et la matière de la bobine choisie sont appliquées au profil de filament chargé dans OrcaSlicer, Bambu Studio ou PrusaSlicer (un profil de filament importé et rattaché à l'imprimante est nécessaire ; en envoi groupé, la couleur n'est appliquée que si toutes les bobines sont identiques).
- 🔧 **Réparation de mesh** (trimesh + pymeshfix) avec **comparatif avant/après** (étanchéité, triangles, sommets, taille)
- 🔄 **Convertisseur de format** (STL ↔ 3MF ↔ OBJ)
- 🖋️ **Bibliothèque SVG (1.3.7)** : avec le plugin **SVG to 3D** installé et activé, les fichiers `.svg` de vos sources (dossiers, partages réseau, fichiers seuls) apparaissent dans une **bibliothèque SVG à part** — jamais mélangés à vos modèles 3D — visible seulement s'il y a au moins un SVG. Grille d'aperçus, recherche, filtres dossier / étiquette / favoris, étiquettes, renommer, supprimer (vers la corbeille) et **Ouvrir dans SVG to 3D**.
- 🧩 **Plugin SVG to 3D** (catalogue, `svg-print`) : transforme un dessin SVG en STL ou 3MF imprimable (extrusion, plaque avec relief, pochoir). La pièce garde la taille du SVG, vous ne choisissez que l'épaisseur et le dossier de destination, et le SVG se choisit directement dans la bibliothèque SVG.
- 📏 **BigPrint (Outils)** : agrandissez un modèle à taille réelle (ex. 1,8 m) ; il est découpé en pièces qui tiennent sur votre plateau, évidé, muni de goujons et numéroté, avec aperçu 3D éclaté et estimation filament/coût ; enregistre les pièces STL, un projet 3MF et un rapport dans un dossier local ou réseau. Basé sur le moteur open source [bigprint](https://github.com/PooterTF/bigprint) (AGPL-3.0).
- 📅 **Planning de production** (menu **Impression**) : date de fin estimée par imprimante, capacité disponible contre charge demandée, alertes de surcharge et de retard prévisible, taux de respect des délais.
- 🧬 **Traçabilité d'impression** (menu **Impression**) : chaque impression reliée à la version exacte du modèle et au profil de slicer, meilleure combinaison par modèle.
- 🛡️ **Vérification d'intégrité** (fichiers corrompus/manquants)
- 💰 **Calcul du coût d'impression** : matière, électricité, usure machine (par heure), frais fixes, marge en % et quantité — prix unitaire et total calculés au centime
- 🏷️ **Marge et prix de vente** : réglez votre marge par défaut (%) une fois dans Paramètres → Tarifs d'impression ; l'historique affiche le prix de vente (coût + marge) à côté du coût, tandis que les statistiques restent calculées sur le coût réel
- 🧾 **Devis PDF** : générés depuis le calcul de coût, avec client, désignation et notes personnalisables ; en-tête de devis configurable (nom/société, logo, adresse, téléphone, e-mail, site web, SIRET / N° TVA) et mentions légales en pied de page
- 🗃️ **Historique des devis** : chaque devis généré est conservé (copie du PDF) et reste consultable, re-téléchargeable et supprimable depuis le widget « Devis » du tableau de bord
- 🌱 **Estimation environnementale** : empreinte CO₂ de vos impressions (matière + électricité)
- 📸 **Galerie photo d'impressions** (réussies/échouées)
- 🕒 **Historique** avec notation succès/échec (nourrit l'IA), boutons **« Voir le fichier »** et **« Réimprimer »** sur chaque ligne (avec détection des fichiers déplacés/supprimés), et filtres par plateforme, résultat (réussi/raté/partiel/non noté) et plage de dates

### 📈 Rapports et fiabilité
- 🧮 **Fiabilité d'impression** : taux de réussite et coût des échecs classés par profil slicer, matière, imprimante ou bobine
- 🗓️ **Rapport mensuel** : impressions, taux de réussite, filament, coût, échecs et CO₂ du mois, comparés au mois précédent, exportable en PDF

### 🔔 Notifications
- 🪟 **Notifications natives Windows**
- 🌐 **Notifications navigateur** activables pour un accès via Raspberry Pi ou mobile
- 📖 **Documentation** : [stellio-app.com/docs](https://stellio-app.com/docs/)
- 📣 **Notifications push** (ntfy, Telegram, Discord ou webhook) : fin et échec d'impression détectés même fenêtre fermée, ainsi que les alertes de maintenance et de stock

### 🌐 Accès mobile et à distance
- 📱 **QR code** pour accéder à votre bibliothèque depuis mobile (PWA installable)
- 📲 **App compagnon Android** : un QR code dédié permet de télécharger et installer l'APK de l'app compagnon Stellio directement depuis les paramètres d'accès mobile, avec la possibilité de prendre des photos directement depuis une impression
- 🌍 **Accès à distance** via Cloudflare Tunnel (gratuit, URL aléatoire ou fixe), ou **adresse personnalisée** (nom de domaine, DynDNS, VPN, Tailscale…) pour se passer de Cloudflare, avec retour à Cloudflare en un clic
- 🔗 **Liens de partage** temporaires (24h, usage unique)

### 👥 Comptes et multi-instance
- 🔐 **Comptes locaux** avec code de récupération et question secrète : réinitialisation du mot de passe 100 % locale, sans e-mail ni internet
- 🙋 **Confirmation de session** : à l'ouverture avec une session enregistrée, Stellio demande de confirmer le compte (Oui / Non) ; sur téléphone, revenir dans l'application ne redemande pas les identifiants tant que la session est valide
- 👤 **Comptes invités en lecture seule** : partagez votre bibliothèque, vos imprimantes et votre stock sans aucun risque
- 🔄 **Instances Stellio** : détection automatique des autres installations sur le réseau local, ajout en un clic (il ne reste qu'à saisir leur clé locale)
- 📨 **Envoi de fichier vers une autre instance** : choix du dossier de destination sur l'instance cible, le fichier reçu apparaît immédiatement dans sa bibliothèque
- ✅ **Widget d'état des instances** sur le tableau de bord (coche verte ou croix rouge pour chaque instance enregistrée)

### 🎨 Personnalisation
- 🌓 Thèmes : Sombre / Clair / Système
- 🎨 Thèmes de marque : Stellio, Bambu, Prusa, Voron, Creality
- 🎯 Couleur d'accent personnalisée
- 🌍 **8 langues** : FR, EN, DE, ES, IT, PT, JA, ZH
- 🧲 Réorganisation de la navigation par glisser-déposer
- ↩️ **Annulation des paramètres** : revenez sur le tout dernier changement de configuration effectué

### 💾 Sauvegarde et mises à jour
- 📦 Export/import de sauvegarde complète (.zip)
- 🔄 Mises à jour automatiques depuis GitHub (patch `.zip` — même mécanisme sur Windows et Raspberry Pi/Linux)
- 🧰 **Contrôle des modules** : au premier lancement de chaque version, les modules manquants (devis PDF, import de tableur, notifications…) sont téléchargés automatiquement
- 🔁 Redémarrage fiable après une mise à jour ou l'activation du mode debug, sur Windows comme sur Raspberry Pi/Linux
- 📋 Export de logs de diagnostic (secrets masqués)
- 💬 **Suggestions et signalements depuis l'app** : envoyez une suggestion ou un bug sans quitter Stellio — une issue GitHub est créée pour vous (de façon anonyme, via une application GitHub dédiée), avec un lien vers l'issue et un badge « Nouvelle réponse » quand vous recevez une réponse

---

## 🖼️ Captures d'écran

| | |
|---|---|
| ![Tableau de bord personnalisable](../../images/dashboard.png) *Tableau de bord personnalisable* | ![Bibliothèque avec tags et favoris](../../images/library-tags.png) *Bibliothèque avec tags et favoris* |
| ![Détails du fichier : poids, durée et coût d'impression](../../images/file-details.png) *Détails du fichier : poids, durée et coût d'impression* | ![Palette de commandes (Ctrl+K)](../../images/command-palette.png) *Palette de commandes (Ctrl+K)* |
| ![Projets / assemblages](../../images/projects.png) *Projets / assemblages* | ![Inventaire filament](../../images/filament-inventory.png) *Inventaire filament* |
| ![Statistiques de la bibliothèque](../../images/statistics.png) *Statistiques de la bibliothèque* | ![Tarifs d'impression : électricité, usure, marge](../../images/print-pricing.png) *Tarifs d'impression : électricité, usure, marge* |
| ![Bibliothèque avec miniatures](../../images/library.png) *Bibliothèque avec miniatures* | ![Suivi d'imprimante](../../images/monitoring.png) *Suivi d'imprimante* |
| ![Recommandation de profil par IA](../../images/slicer.png) *Recommandation de profil par IA* | ![Nesting automatique](../../images/nesting.png) *Nesting automatique* |
| ![Détection des doublons](../../images/duplicates.png) *Détection des doublons* | ![Filtres avancés](../../images/filters.png) *Filtres avancés* |
| ![BigPrint : agrandir à taille réelle et découper en pièces](../wiki/images/fr/bigprint.png) *BigPrint : agrandir à taille réelle et découper en pièces* | ![BigPrint : aperçu éclaté, filament et liste des pièces](../wiki/images/fr/bigprint-result.png) *BigPrint : aperçu éclaté, filament et liste des pièces* |
| ![Planning de production : fin estimée par imprimante, capacité et alertes](../wiki/images/fr/planning.png) *Planning de production : fin estimée par imprimante, capacité et alertes* | |
| ![Traçabilité : meilleure combinaison version + profil par modèle](../wiki/images/fr/trace.png) *Traçabilité : meilleure combinaison version + profil par modèle* | ![Versions du modèle : taux de réussite par version et par profil](../wiki/images/fr/trace_versions.png) *Versions du modèle : taux de réussite par version et par profil* |

---

## 🚀 Installation

### 🪟 Windows (recommandé)

1. Téléchargez le dernier installeur depuis les [Releases](https://github.com/stellio-app/stellio/releases)
2. Lancez `Stellio-Setup-<version>.exe`
3. C'est fait ! 🎉

> 💼 **Version portable (sans installation)** : téléchargez `Stellio-v<version>-portable-win64.zip` dans les Releases, décompressez-le où vous voulez (disque, clé USB) et lancez `Stellio.exe`. Vos données restent dans le dossier `data` à côté de l'exécutable (gardez le fichier `portable.flag`).

### 🍎 macOS

1. Téléchargez depuis les [Releases](https://github.com/stellio-app/stellio/releases) le `.dmg` adapté à votre Mac : `Stellio-v<version>-macOS-arm64.dmg` (Apple Silicon : M1, M2, M3…) ou `Stellio-v<version>-macOS-x86_64.dmg` (Intel).
2. Ouvrez le `.dmg` et glissez **Stellio** dans **Applications**.
3. Premier lancement : clic droit (ou Ctrl+clic) sur **Stellio → Ouvrir**, puis confirmez. 🎉

> ⚠️ Les versions macOS ne sont **pas encore notariées** : Gatekeeper affiche un avertissement au premier lancement (clic droit → Ouvrir le contourne). Chaque fichier est accompagné d'une somme de contrôle `.sha256` à vérifier.
>
> 💡 **Fenêtre blanche ?** Le port 5000 est souvent pris par le « Récepteur AirPlay » de macOS : Stellio choisit alors automatiquement un autre port libre (5001–5030). Vos données sont dans `~/.stellio`.

### 🐧 Raspberry Pi / Linux

Fonctionne en **mode serveur headless** (sans interface graphique) : Stellio tourne en arrière-plan et se pilote depuis un navigateur, que ce soit sur le Pi lui-même ou depuis n'importe quel appareil du réseau local.

**Prérequis** : Raspberry Pi 4 ou 5 recommandé, Raspberry Pi OS **64 bits**.

```bash
curl -O https://raw.githubusercontent.com/stellio-app/stellio/main/install-pi.sh
chmod +x install-pi.sh
./install-pi.sh
```

Le script installe automatiquement :
- les dépendances système (`ffmpeg`, `unrar`, bibliothèques de rendu 3D)
- un environnement virtuel Python dédié
- un **service systemd** (`stellio.service`) qui démarre Stellio au boot et le redémarre automatiquement en cas de crash

Une fois installé, Stellio est accessible sur `http://<ip-du-pi>:5000`.

```bash
sudo systemctl status stellio     # Statut du service
sudo systemctl restart stellio    # Redémarrer
sudo journalctl -u stellio -f     # Suivre les logs en direct
```

> 💡 **Mêmes mises à jour que sur Windows** : le patch `.zip` publié à chaque version est identique sur les deux plateformes (code source pur, rien de compilé). Stellio le détecte et l'applique automatiquement, puis redémarre le service — aucune réinstallation manuelle nécessaire.
>
> 🎥 Mêmes fonctionnalités que la version Windows, à l'exception de la fenêtre de bureau native (remplacée par l'accès navigateur) et de l'IA Ollama locale, qui nécessite un modèle raisonnablement performant pour bien tourner sur un Pi — pointez `ollama_url` vers un serveur Ollama distant dans les Paramètres si besoin.

### 🖥️ Proxmox VE (conteneur LXC en une commande)

Sur un serveur **Proxmox VE**, un script crée et configure tout le conteneur pour vous. Ouvrez le **Shell de l'hôte Proxmox** (Datacenter → votre nœud → Shell) et collez :

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/stellio-app/stellio/main/stellio-lxc.sh)"
```

Le script propose des paramètres par défaut ou avancés (CTID, cœurs, RAM, disque, bridge, VLAN, IP DHCP ou fixe, stockage, dossier de l'hôte à monter), puis :
- crée un conteneur **Debian 12 non privilégié** (2 cœurs, 2 Go de RAM, 32 Go de disque par défaut, démarrage automatique) ;
- y installe Stellio avec `install-pi.sh` (dépendances, environnement Python, **service systemd**) ;
- affiche l'adresse d'accès `http://<ip-du-conteneur>:5000` et le mot de passe root généré.

> 🔒 **Sources** : dans ce conteneur, l'ajout de **dossiers et fichiers locaux est masqué** dans Stellio ; seules les sources réseau **SMB** et **NFS** sont proposées. Si vous montez un dossier de l'hôte avec `var_mount=/chemin/hote:/mnt/modeles`, « Dossier local » est autorisé en plus. Le réglage se trouve dans `/etc/systemd/system/stellio.service.d/sources.conf` (variable `STELLIO_ALLOWED_SOURCE_TYPES`).

```bash
pct exec <CTID> -- update-stellio                 # Mettre Stellio à jour (depuis l'hôte Proxmox)
pct exec <CTID> -- journalctl -u stellio -f       # Suivre les logs
```

Mode sans menu : toutes les options se règlent par variables d'environnement, par exemple `var_mode=default var_cpu=4 var_ram=4096 var_disk=16 var_ip=192.168.1.50/24 var_gw=192.168.1.1` (liste complète en tête du script).

💾 **Choix du stockage** : sélectionnez « Paramètres par défaut + choix des stockages » dans le premier menu (ou `var_choose_storage=1`) pour choisir où sont stockés le disque du conteneur (`var_storage`, ex. `local-zfs`) et les modèles (`var_template_storage`, ex. `local`). Le script vérifie que le stockage existe et qu'il reste assez de place.

🌍 **Langue** : les textes du script suivent la langue de Proxmox (fr, en, de, es, pt, it, zh, ja) ; forcez-en une avec `var_lang=fr` (anglais par défaut).

### 🐳 Docker / Docker Compose

Le dépôt fournit un `Dockerfile` et un `docker-compose.yml` : Stellio tourne en **mode serveur** sur n'importe quelle machine Docker (PC, NAS, VPS, Raspberry Pi 64 bits), sans installer Python.

```bash
git clone https://github.com/stellio-app/stellio.git && cd stellio
docker compose up -d            # ouvrir http://localhost:5000
docker compose logs -f          # journaux
docker compose up -d --build    # mettre à jour après un git pull
```

- **Données** (base, miniatures, réglages) : volume `stellio-data` (`/data`) — c'est ce qu'il faut sauvegarder.
- **Vos fichiers 3D** : le dossier `./library` est monté sur `/library` ; ajoutez `/library` comme source dans Stellio. Un partage réseau déjà monté sur l'hôte (SMB/NFS) se monte de la même façon, p. ex. `- /mnt/nas/modeles:/nas`.
- **Contrôle de santé** sur `/api/ping` : `docker ps` affiche `healthy` quand Stellio répond.
- Port : changez-le avec `STELLIO_PORT` (et la ligne `ports:`). Le conteneur ne tourne pas en root.

### 🧰 Spécifique à l'édition serveur (Raspberry Pi / Linux)

> La version Windows n'est pas concernée : ces fonctions n'apparaissent que sur Raspberry Pi, VM, LXC, Docker et Linux.

- 🧱 **Réservé à l'édition serveur en 1.1.7** : notifications push externes, résumé périodique, MQTT / Home Assistant, webhooks sortants, API publique, synchronisation entre instances et accès mobile sont masqués et désactivés sous Windows.
- ☁️ **IA en ligne (facultatif)** : à la place d'Ollama, utilisez Claude (Anthropic), ChatGPT (OpenAI) ou Gemini (Google) avec votre propre clé API (Paramètres → Intelligence artificielle). La clé est chiffrée sur le serveur et jamais renvoyée au navigateur ; Ollama reste le choix par défaut, 100 % local. Les requêtes (noms de fichiers, étiquettes, descriptions, photos du S.O.S Print) partent chez le fournisseur choisi et sont facturées sur votre clé.
- 📥 **Profils de slicer** : Stellio ne voit pas les slicers de votre PC et ne se connecte pas aux clouds des slicers (Orca Cloud, Bambu Cloud…). Exportez vos profils depuis le slicer (OrcaSlicer : Fichier → Exporter → Exporter le lot de préréglages), puis importez-les depuis Paramètres → Mes profils de slicer ; pour Orca Cloud, vous pouvez aussi coller le « Copy raw JSON » d'un profil. Un **dossier de profils surveillé** que Stellio relit automatiquement est également possible (Syncthing, partage réseau, scp…).
- 🐯 [**TigerTag**](https://tigersystem.io) : connexion officielle par e-mail et mot de passe dans Paramètres → Inventaire filament → TigerTag (votre mot de passe n'est pas conservé, seul un jeton de session chiffré l'est). Compte créé avec Google ? Définissez d'abord un mot de passe via « Mot de passe oublié » dans l'application TigerTag. Méthode de secours : copier sur le serveur le dossier de données de TigerTag Studio (Windows : dossier « TigerTag… » dans `%APPDATA%`, au minimum `Local Storage` et `IndexedDB`) et indiquer son chemin.

### Slicers supportés

Stellio détecte automatiquement :
- ✅ OrcaSlicer
- ✅ Snapmaker Orca
- ✅ Bambu Studio
- ✅ PrusaSlicer / SuperSlicer
- ✅ Ultimaker Cura
- ✅ Creality Print
- ✅ Elegoo Slicer
- ✅ Qidi Studio
- ✅ Anycubic Slicer Next
- ✅ Anycubic Slicer
- ✅ Simplify3D
- ✅ ideaMaker
- ✅ FlashPrint
- ✅ Lychee Slicer
- ✅ CHITUBOX / CHITUBOX Pro / Anycubic Photon Workshop / PreForm / Voxeldance Tango 
- ✅ CraftWare
- ✅ MatterControl
- ✅ MakerBot Print
- ✅ Voxelizer
- ✅ Slic3r
- ✅ KISSlicer

### Imprimantes prises en charge

| Marque | Modèles | Connexion et fonctionnalités |
|---|---|---|
| **Bambu Lab** | X1 / X1C / X1E · X2D · P1P / P1S · P2S · A1 / A1 mini · H2D / H2S / H2C | MQTT (LAN + cloud) : suivi temps réel, AMS, caméra, détection SSDP |
| **Prusa** | MK4 · MK3.9 · MK3.5 · MINI+ · XL · CORE One | PrusaLink (HTTP) : suivi, envoi, caméra |
| **Creality** | Série K1 / K2 · Ender-3 V3 · Hi | WebSocket : suivi, CFS, détection UDP |
| **Elegoo** | Centauri Carbon 1 et 2 · résine Saturn / Mars | SDCP sur WebSocket : suivi, détection UDP |
| **FlashForge** | Adventurer 5M / 5M Pro · AD5X | API propriétaire : suivi, détection UDP |
| **Klipper / Moonraker** | Toute machine sous Klipper (Voron, Snapmaker U1…) | HTTP : suivi, envoi, caméra, heures d'impression exactes |
| **OctoPrint** | Toute imprimante pilotée par OctoPrint | HTTP : suivi, envoi, caméra |
| **Duet / RepRapFirmware** | Toute carte Duet 2/3 | HTTP : suivi, envoi |
| **Repetier-Server** | Toute imprimante gérée par Repetier-Server | HTTP : suivi, envoi |
| **Résine** | Formlabs (API web) · Anycubic Photon Wi-Fi · Chitubox / Phrozen / Uniformation (SDCP) | Suivi uniquement · maintenance (FEP, bac, LCD…) |
| **Imprimante USB** | Marlin, Prusa, Creality, cartes Klipper… branchées au PC de Stellio | Détection des ports série (le port n'est jamais ouvert) : branchée / absente, sans état ni températures |

> Les modèles listés sont ceux proposés dans le formulaire « Ajouter une imprimante » de Stellio. D'autres modèles utilisant le même protocole fonctionnent en général aussi, mais tous n'ont pas été testés — [dites-nous sur GitHub](https://github.com/stellio-app/stellio/issues) si la vôtre fonctionne ou non.

---

## 🛠️ Technologie

| Composant | Technologie |
|---|---|
| Backend | Python 3.8+, Flask, Waitress |
| Frontend | HTML5, CSS3, JavaScript vanilla |
| Base de données | SQLite (mode WAL) |
| Bureau | pywebview (Windows, macOS) / mode navigateur headless (Raspberry Pi, Linux) |
| Rendu 3D | PyRender, rasteriseur CPU numpy, Three.js |
| Mesh et nesting | trimesh, pymeshfix, shapely, rectpack |
| IA | Ollama (local) |
| Réseau | paho-mqtt, smbclient, requests |
| Chiffrement | cryptography (AES, IV aléatoire par appel) |
| Archives | zipfile, rarfile, py7zr, tarfile |

---

## 📖 Documentation

### Raccourcis clavier

| Raccourci | Action |
|---|---|
| `Ctrl+K` | Palette de commandes |
| `Ctrl+F` | Recherche |
| `Ctrl+N` | Nouveau téléchargement |
| `Ctrl+,` | Paramètres |
| `Ctrl+Z` | Annuler la dernière suppression (corbeille de 5 min) |
| `Alt+1-8` | Navigation rapide |
| `Maj+Clic` | Sélectionner une plage de fichiers |
| `↑ ↓ ← →` + `Enter` | Naviguer et ouvrir les fichiers dans la bibliothèque |
| `F` | Basculer les favoris |
| `T` | Gestionnaire de tags |
| `?` | Aide raccourcis |
| `Échap` | Fermer la modale / vider la recherche |

### Structure du projet

```
stellio/
├── main.py             # Backend Flask + Desktop
├── interface/              # index.html, script.js, style.css (UI)
├── packaging/              # launcher.py, installer (.iss), macOS entitlements
├── release-notes/          # notes.txt (release text, replaced at each release)
├── tests/  tools/          # pytest tests, maintenance tools (incl. stellio_manager.bat)
├── check_deps.py       # Vérificateur de dépendances auto-réparant
├── modules/            # Modules du noyau séparés de main.py (print_session, share_link, plugin_host, print_events…)
├── bundled_plugins/    # Plugins intégrés (BigPrint, MQTT, webhooks, timelapse…), chargés seulement s'ils sont activés
├── worker.py           # Squelette de worker 3MF non utilisé (provisoire)
├── assets/             # Logos, icônes
├── languages/          # Fichiers de traduction (JSON)
├── apk/                # Package de l'app compagnon Android
├── docs/               # Documentation, politique de confidentialité, READMEs traduits
├── requirements.txt    # Dépendances Python
├── install-pi.sh       # Script d'installation Raspberry Pi / Linux (service systemd)
├── Dockerfile, docker-compose.yml # Image Docker et fichier Compose (mode serveur)
└── stellio-lxc.sh      # Script d'installation LXC pour Proxmox VE
```

Une idée ? [Ouvrez une issue](https://github.com/stellio-app/stellio/issues) !

---

## 🤝 Contribuer


Les contributions sont les bienvenues ! 🎉

1. **Forkez** le projet
2. Créez votre branche (`git checkout -b feature/MaSuperFonctionnalite`)
3. Commitez vos changements (`git commit -m 'Ajout de MaSuperFonctionnalite'`)
4. Poussez la branche (`git push origin feature/MaSuperFonctionnalite`)
5. Ouvrez une **Pull Request**

### Recommandations
- Respectez le style de code existant
- Ajoutez des commentaires en français ou en anglais
- Testez vos changements sur Windows si possible
- Mettez à jour la documentation si nécessaire

### Signaler un bug

Le plus simple est de le faire directement depuis l'app : ouvrez **Suggestions & bugs** dans la barre latérale et décrivez le problème — il est envoyé sous forme d'issue GitHub à votre place. Vous pouvez aussi ouvrir une issue vous-même sur GitHub.

Utilisez le modèle de rapport de bug et incluez :
- La version de Stellio
- Le système d'exploitation
- Les étapes de reproduction
- Les logs d'erreur (exportables depuis Paramètres → Diagnostic)

---

## 📜 Licence

Ce projet est sous licence **GNU Affero General Public License v3.0** — voir le fichier [LICENSE](../../LICENSE) pour les détails.

> 💡 **En résumé** : vous êtes libre de copier, modifier et distribuer ce logiciel. Si vous modifiez Stellio ou l'utilisez pour proposer un service hébergé en réseau, vous devez publier le code source complet sous la même licence AGPLv3.

---

## 🔒 Confidentialité

Stellio est local-first : vos données restent sur votre machine, rien n'est collecté ni envoyé vers des serveurs externes par défaut. Consultez notre [Politique de confidentialité](../privacy/PRIVACY.md) pour tous les détails. Seule exception, uniquement si vous l'activez vous-même : l'IA en ligne (Claude, ChatGPT, Gemini) de l'édition serveur envoie vos requêtes IA au fournisseur choisi.

---

## 🛡️ Sécurité

Stellio exige une connexion sur toute son API, protège chaque écriture par un jeton CSRF, limite les tentatives répétées de connexion et de récupération, et n'installe que des plugins signés avec une clé Ed25519 de confiance (après un audit automatique du code).

- **Exposition réseau** : sous Windows et macOS, une nouvelle installation n'écoute que sur l'ordinateur lui-même ; activez *Paramètres › Démarrage › Accès depuis le réseau local* pour l'ouvrir à un téléphone ou à un autre appareil (les installations existantes le gardent activé). L'édition serveur (Linux, Raspberry Pi, Docker) écoute sur toutes les interfaces ; définissez `STELLIO_BIND=127.0.0.1` derrière un proxy inverse.
- **Politique stricte du navigateur** (facultatif) : `STELLIO_CSP_STRICT=1` limite images, connexions et médias à l'application (les appareils `http://` externes, comme les imprimantes du réseau local, ne sont alors plus joints directement par le navigateur).
- **Clé de signature des plugins** : une clé compromise peut être révoquée avec `STELLIO_PLUGIN_REVOKED_KEYS` ou `plugins/revoked_keys.json`.

Détails, limites connues et signalement d'une faille : [docs/SECURITY.md](../SECURITY.md).

---

## 🔏 Politique de signature de code

L'installeur Windows et l'AppImage Linux publiés dans les [Releases](https://github.com/stellio-app/stellio/releases) ne sont **pas encore signés numériquement** : Windows SmartScreen peut afficher un avertissement. Les builds macOS ne sont pas notarisés. Chaque fichier d'une release est accompagné d'une somme de contrôle SHA-256 (`.sha256`) que vous pouvez vérifier, et le système de mise à jour intégré la contrôle avant d'installer. Voir [CODE_SIGNING_POLICY.md](../../CODE_SIGNING_POLICY.md) pour l'état actuel, la vérification d'un téléchargement et nos projets de signature.

---

## 🤝 Partenariat

<p align="center">
  <a href="https://tigersystem.io"><img src="../../images/tigertag-logo.png" alt="TigerTag" width="240"></a>
</p>

Stellio est partenaire d'intégration de [**TigerTag**](https://tigersystem.io), le système d'identification NFC/RFID des filaments : retrouvez vos bobines directement dans l'inventaire filament de Stellio.

- 🌐 [Site officiel](https://tigersystem.io) — [tigertag.io](https://tigertag.io)
- 🖥️ [Studio Manager (application de bureau)](https://github.com/TigerTag-Project/TigerTag-Studio-Manager)
- 📘 [Guide RFID et documentation](https://github.com/TigerTag-Project/TigerTag-RFID-Guide)
- 📱 [Application iOS](https://apps.apple.com/fr/app/tigertag-rfid-connect/id6745437963)

---

## 🙏 Remerciements

- [Ollama](https://ollama.com/) pour l'IA locale
- [Flask](https://flask.palletsprojects.com/) pour le backend
- [Three.js](https://threejs.org/) pour le rendu 3D web
- [trimesh](https://github.com/mikedh/trimesh) pour le traitement de mesh
- [Spoolman](https://github.com/Donkie/Spoolman) pour la gestion des bobines de filament
- [TigerTag](https://tigersystem.io) pour l'identification NFC/RFID des filaments
- [Open Filament Database](https://openfilamentdatabase.org) (Open Filament Collective) pour le catalogue de bobines (licence MIT)
- [bigprint](https://github.com/PooterTF/bigprint) de Michael Christopher Stone (PooterTF) pour l'outil BigPrint (découpe de modèles grandeur nature, AGPL-3.0)
- [OpenPrintTag](https://specs.openprinttag.org/) pour le standard d'étiquettes NFC de bobines (Prusa Research, licence MIT)
- La communauté des makers pour ses retours et suggestions
- Tous les contributeurs ❤️

---

## 📞 Contact et support

- 🐛 **Signaler un bug** : [GitHub Issues](https://github.com/stellio-app/stellio/issues) ou directement depuis l'app (**Suggestions & bugs**)
- 💡 **Demande de fonctionnalité** : [GitHub Discussions](https://github.com/stellio-app/stellio/discussions)
- 📧 **Email** : contact@stellio-app.com
- 🌐 **Site web** : [stellio-app.com](https://stellio-app.com)
- 🧩 **Plugins** : [stellio-app/stellio-plugins](https://github.com/stellio-app/stellio-plugins) (catalogue officiel, ajoutez votre plugin par Pull Request)
- 💬 **Discord** : [Rejoindre la communauté Discord](https://discord.gg/ySxpHvS6bd)

---

## ⭐ Soutenir le projet

Si Stellio vous est utile, pensez à :
- Lui mettre une **star** ⭐ sur GitHub
- Partager le projet autour de vous
- [Contribuer au code](#-contribuer) ou aux traductions
- Signaler des bugs pour aider à améliorer l'app
- Soutenir le développement avec un petit don sur Ko-fi ☕

<p align="center">
  <a href="https://ko-fi.com/E6J828RYVD">
    <img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Soutenir Stellio sur Ko-fi">
  </a>
</p>

---

<p align="center"><strong>Fait avec ❤️ pour la communauté des makers</strong></p>

<p align="center">
  <a href="https://github.com/stellio-app/stellio">⭐ Star ce dépôt</a> •
  <a href="https://github.com/stellio-app/stellio/issues">🐛 Signaler un bug</a> •
  <a href="https://github.com/stellio-app/stellio/discussions">💡 Proposer une fonctionnalité</a> •
  <a href="https://discord.gg/ySxpHvS6bd">💬 Rejoindre le Discord</a>
</p>
