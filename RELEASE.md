## Stellio v1.3.1
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Interface : le choix de profil « Tout » est un vrai bouton comme « Maker » et « Atelier » ; l'étoile des favoris sur les cartes n'a plus de cadre (étoile seule) ; le bouton Filtres passe dans l'en-tête de la Bibliothèque, à côté d'Actualiser (il n'est plus dans la barre latérale)

✓ Navigation : Traçabilité, Historique, Déjà imprimés et Archives G-code sont maintenant dans Suivi (ils étaient sous Impression)

✓ Gestion, Stock de pièces : on choisit d'abord le type de pièce dans une liste (buse, hotend, plateau, courroie, ventilateur, roulement / tige, autre) ; les champs propres à ce type (taille, matière, modèle, imprimante compatible…) n'apparaissent qu'ensuite. Limite : ces détails sont regroupés dans le nom de la pièce, il n'y a pas encore de filtre par attribut ; essayé dans Chromium, pas sur écran tactile ou mobile

✓ Étiquettes QR : bouton « Étiquettes QR » dans Matières (une étiquette par bobine) et dans Gestion › Stock de pièces ; page imprimable en plusieurs tailles (50×30, 40×30, 62×29, 70×40, 100×50 mm), le QR ouvre Stellio sur la bonne page. Non essayé sur une vraie imprimante d'étiquettes

✓ Extension navigateur « Envoyer vers Stellio » (dossier browser-extension/, Chrome, Edge, Firefox) : un clic envoie l'adresse d'un modèle dans une boîte de réception, visible dans la fenêtre Télécharger ; nouvelle route /api/v1/imports et deux outils MCP (liste et envoi de liens). Non essayée sur les vrais sites

✓ Gestion › Commandes en ligne : importe les commandes WooCommerce ou Shopify (une seule fois chacune) comme projets ; le secret n'est jamais renvoyé à l'interface. Limites : import manuel, articles non reliés aux fichiers ni au stock, Etsy non pris en charge, essayé avec de fausses réponses de boutique seulement

✓ Slicer sans interface (API) : Stellio peut lancer OrcaSlicer, PrusaSlicer ou SuperSlicer installé sur le serveur et garder le G-code (routes /api/slicer/…, xvfb-run ajouté si besoin). Non validé avec un vrai OrcaSlicer (téléchargement impossible dans l'environnement de développement), testé avec un faux programme ; pas d'écran « Trancher » pour l'instant. Le mur de caméras n'est pas dans cette version Deux modes : service orcaslicer-headless (conteneur Docker tiers, AGPL, appelé en HTTP) ou programme local.

✓ Résine, fichiers .goo : Stellio lit les .goo (Elegoo, Anycubic Photon Mono) — réglages (couches, hauteur, expositions, durée, volume, masse), aperçu intégré, images de couche — et les accepte dans les Archives G-code (puces + miniature). Testé sur un seul fichier réel (Elegoo SatelLite, 992 couches) ; les .ctb, .prz et autres formats résine ne sont pas lus, et l'interface n'a pas de visionneuse de couches (l'image d'une couche est disponible par l'API) ; « Envoyer au slicer » ouvre les .goo dans un logiciel résine (réglage dans Paramètres › Slicer, sinon le premier détecté) — non essayé avec un vrai logiciel résine

✓ Coût de l'impression : avec un G-code importé, la durée affichée est celle du G-code (elle montrait avant celle du modèle 3D, d'où des durées « farfelues » alors que le coût utilisait déjà la bonne) ; les réglages de slicer et l'imprimante de référence sont masqués dans ce cas ; sans G-code, un message invite à importer le G-code (bouton direct) pour une estimation précise, et l'estimation se recalcule dès l'import. Corrigé pour la fenêtre d'un fichier ; la fenêtre de coût d'un projet n'est pas modifiée

✓ Visionneuse 3D : un modèle noir (3MF en filament noir, ou couleur très sombre) n'est plus une silhouette sans détails ; l'affichage relève légèrement les couleurs très sombres et ajoute une lumière d'appoint, le relief ressort tout en restant sombre (les couleurs du fichier ne sont pas modifiées). Vérifié sur un rendu de test ; pas encore sur tes fichiers réels ni sur la miniature de la bibliothèque, qui peut rester sombre

✓ Bibliothèque : le menu d'actions a un bouton « Déjà envoyé au slicer » (affiché quand « Envoyer au slicer » l'est) qui marque le fichier comme envoyé sans ouvrir le slicer ; et un 3MF multiplateaux séparé dans les projets passe à « envoyé au slicer » dans la bibliothèque quand tous ses plateaux ont été envoyés. Le retrait « Non envoyé au slicer » ne défait pas cet état calculé : il faut retirer l'envoi des plateaux eux-mêmes. Testé en automatique, pas avec un vrai slicer

✓ Devis clients : le texte de paiement du portail (IBAN, référence…) est désormais chiffré dans les réglages (l'ancien texte en clair est chiffré à la première lecture) ; et l'envoi d'un devis par e-mail accepte des pièces jointes (5 fichiers, 15 Mo au total, exécutables refusés) en plus du PDF du devis. Le chiffrement protège le fichier de réglages, pas contre quelqu'un qui a la clé de l'application sur la même machine ; le champ « Conditions de paiement » des factures (texte libre) n'est pas chiffré. Testé en automatique, envoi réel par SMTP non essayé

✓ Fenêtre Télécharger : nouveau bouton « Installer l'extension navigateur » (Chrome, Edge, Firefox). Il crée un jeton d'accès « écriture » limité aux fichiers (l'ancien jeton de l'extension est remplacé, il ne s'en accumule pas), prépare un dossier d'extension déjà réglé avec l'adresse de Stellio et ce jeton, puis, depuis le PC qui fait tourner Stellio, ouvre ce dossier et la page des extensions du navigateur. Depuis un autre appareil, le bouton propose le .zip à décompresser. Limite : les navigateurs interdisent l'installation silencieuse d'une extension hors boutique, il reste donc un clic à faire vous-même (« Charger l'extension non empaquetée » / « Charger un module complémentaire temporaire »). Vérifié par test sur le serveur (jeton, dossier, zip) ; l'ouverture du navigateur et le chargement dans Chrome/Edge/Firefox n'ont pas été essayés sur de vrais navigateurs

✓ Étiquettes QR (bobines du stock manuel et pièces) : le bouton ouvre maintenant une fenêtre dans l'application au lieu d'une page du navigateur, qui affichait « Stellio n'est pas accessible depuis le navigateur » sur Windows. Les textes de chaque étiquette sont modifiables, on coche celles à imprimer, on choisit le format (50×30, 40×30, 62×29, 70×40, 100×50 mm), le nombre d'exemplaires et « rouleau » (une étiquette par page au format exact, pour une mini imprimante d'étiquettes) ou « planche A4 ». L'adresse encodée dans le QR est modifiable (pour qu'un téléphone puisse l'ouvrir). Limite : testé dans un navigateur de test, pas avec une vraie imprimante d'étiquettes ; le pilote de l'imprimante doit gérer le format choisi

✓ Extension navigateur : icône Stellio (au lieu de la pièce de puzzle), placée directement dans la barre sous Firefox (Chrome et Edge imposent d'épingler l'icône soi-même), et correction de « Stellio injoignable » sur Windows : la vérification CORS envoyée par le navigateur avant l'envoi était refusée ; elle est maintenant acceptée uniquement pour les extensions et uniquement sur l'API publique. Non essayé sur de vrais navigateurs

✓ Extension navigateur : une fois l'extension publiée sur la boutique de Chrome, Edge ou Firefox, le bouton « Installer l'extension navigateur » ouvre sa fiche dans le navigateur choisi et affiche l'adresse et le jeton à coller dans les Réglages de l'extension (copie en un clic) ; « Installer à la main depuis un dossier » reste disponible. Tant que l'adresse de la fiche n'est pas renseignée dans browser-extension/store-links.json, le bouton garde l'installation depuis un dossier. Non essayé avec les vraies boutiques (extension en cours de validation)

✓ Extension navigateur : le panneau d'installation de la fenêtre Télécharger se referme tout seul dès que l'extension a servi (un message le confirme), et une nouvelle section Réglages › Extension navigateur retrouve l'état (en attente / connectée, dernière utilisation), l'adresse et le jeton masqués (œil pour afficher, bouton Copier), avec « Générer un nouveau jeton » et « Révoquer ». L'extension teste maintenant la connexion à l'enregistrement de ses réglages (cette partie n'arrivera qu'avec la prochaine version publiée sur les boutiques ; d'ici là, le panneau se referme au premier envoi). Le jeton est conservé en clair dans le dossier de données de Stellio pour pouvoir être réaffiché. Non essayé avec de vrais navigateurs

✓ Fenêtre Télécharger : les liens envoyés par l'extension apparaissent d'eux-mêmes sans fermer ni rouvrir la fenêtre ; tous les liens reçus sont listés dans une zone qui défile (environ 3,5 lignes visibles), et chacun a un bouton « Annuler » (croix) pour l'enlever sans le télécharger. Extension navigateur : correction des réglages perdus sur Chrome/Edge (la fenêtre d'autorisation du navigateur fermait l'extension avant l'enregistrement) ; cette correction arrive avec la prochaine version publiée sur les boutiques. Non essayé avec de vrais navigateurs

✓ Fenêtre Télécharger : un badge sur le bouton « Télécharger » (barre latérale et barre du bas) indique le nombre de liens reçus de l'extension en attente ; il se met à jour seul (toutes les 5 s, et dès que vous revenez sur Stellio), et la liste de la fenêtre ouverte se rafraîchit toutes les 1,5 s

✓ Installation Proxmox LXC : 4 Go de RAM par défaut (au lieu de 2 Go, jugé juste pour une grosse bibliothèque). Si vous augmentez la RAM du conteneur dans Proxmox, les plafonds mémoire du service Stellio sont recalculés automatiquement par le surveillant (toutes les quelques minutes, ou à la prochaine mise à jour), sans toucher à un réglage fait à la main. Limite : testé avec un faux /proc/meminfo, pas sur un vrai Proxmox

✓ Extension navigateur (installation depuis un dossier) : le panneau affiche maintenant aussi l'adresse et le jeton avec un bouton « Copier », pour les coller à la main dans les Réglages de l'extension si le navigateur n'a pas lu le préréglage (cas signalé avec Chrome). Limite : la cause exacte du préréglage non lu sous Chrome n'a pas pu être reproduite ; vérifiez que vous chargez bien le dossier indiqué par le panneau

✓ Bouton « Installer l'extension navigateur » avec Chrome : ouvre maintenant la fiche de l'extension sur le Chrome Web Store (version 1.3.2) ; l'adresse et le jeton s'affichent à coller dans ses Réglages. « Installer à la main depuis un dossier » reste disponible. Limite : la version 1.3.2 de la boutique garde l'ancien défaut (réglages perdus au 1er enregistrement : enregistrer deux fois) jusqu'à la publication de la 1.3.3

✓ Slicers : Snapmaker Orca (U1, J1…) est ajouté à la liste (réglages « Slicer par défaut » et « Slicer préféré »). Détection automatique sous Windows et macOS, et sous Linux dans le PATH ou en AppImage rangée dans ~/Applications, ~/.local/bin, ~/Téléchargements, /opt… ; les profils OrcaSlicer déjà importés lui sont proposés aussi, et ceux de son dossier utilisateur (Snapmaker_Orca) sont repérés. Corrige aussi OrcaSlicer et les autres sous Linux : leurs profils d'impression n'étaient pas appliqués faute de reconnaître le programme sans « .exe ». Limite : les chemins d'installation de Snapmaker Orca n'ont pas pu être vérifiés sur une vraie machine ; sinon, le choix manuel reste possible

✓ Sélecteur de dossiers et de fichiers : quand la fenêtre native n'existe pas (Linux, navigateur, conteneur), Stellio ouvre maintenant son propre explorateur (dossier personnel, /mnt, /media, dossiers cachés en option, sélection multiple de fichiers 3D) au lieu d'une erreur sans message. Il parcourt les dossiers de l'ordinateur qui fait tourner Stellio, pour les comptes non invités. Limite : cause exacte de l'erreur sous Ubuntu non vue sur la machine concernée ; testé avec un faux serveur de dossiers, pas sur un vrai Ubuntu

✓ Demandes (Suggestions & signalements) : on peut joindre des captures d'écran et de courtes vidéos. Depuis Stellio : « Capturer la fenêtre » (image de Stellio, sans autorisation), « Enregistrer une vidéo » de la fenêtre Stellio (le navigateur demande de choisir la fenêtre ; l'écran entier est refusé ; 90 s ou 38 Mo maximum), ou glisser/coller/choisir des fichiers. Chaque image passe par un éditeur d'annotations : flèche, rectangle, ellipse, trait libre, texte, étapes numérotées, flou pour masquer une information privée, annuler (Ctrl+Z). Les fichiers sont envoyés par le relais Cloudflare et hébergés sur GitHub (pièces jointes d'une release du dépôt, ou R2 en option, voir relay/GUIDE-CLOUDFLARE.md), puis liés dans la demande : visibles par quiconque a le lien. Le bouton ⬇ d'une miniature enregistre une copie sur l'ordinateur. Nettoyage automatique (facultatif) : quand une issue est supprimée, ses fichiers le sont aussi du dépôt de pièces jointes (webhook de la GitHub App vers le relais, étape 9 du guide). Limites : relais non déployé ni testé en réel ; testé avec un faux flux d'écran, pas avec une vraie capture d'écran ni un vrai Chrome/Firefox/Edge ; la capture de la fenêtre redessine la page (rendu proche, pas toujours identique) ; html2canvas 1.4.1 (MIT) ajouté

✓ Téléchargements (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space) : quand une page propose plusieurs fichiers ou profils, Stellio affiche d'abord la liste à cocher au lieu de tout télécharger, ce qui créait des doublons. Quand un même fichier existe en plusieurs formats (3MF, STL, STEP…), seul le meilleur format est coché par défaut ; sur MakerWorld, seul le premier profil l'est. Les tailles sont indiquées quand le site les donne. Seuls les fichiers cochés sont téléchargés. Un fichier qui existe déjà n'est plus écrasé : le nouveau prend un nom libre (_2, _3…) pour Thingiverse, Printables, Nexprint et MakerWorld. Une adresse qui vise déjà un profil MakerWorld (#profileId-…), un lien direct vers un fichier ou une page à un seul fichier se téléchargent sans question. Si un fichier du même nom existe déjà dans le dossier de destination, la liste le signale (« Déjà présent », décoché par défaut) pour que vous choisissiez de le garder ou non ; le nouveau serait enregistré sous un autre nom (_2). L'avertissement vaut aussi pour un lien direct vers un fichier. Limites : Thingiverse n'est listé qu'avec un compte connecté (sinon l'archive complète est téléchargée comme avant) ; testé avec de fausses réponses des sites, pas avec les vrais sites ; Nexprint, Creality Cloud et Snapmaker Space non essayés (liste construite à partir du code existant)

✓ Corbeille : le widget du tableau de bord a maintenant un bouton « Vider la corbeille » (avec confirmation, suppression définitive de tout), à côté de « Ouvrir la corbeille »

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Interface: the “All” profile choice is a real button like “Maker” and “Workshop”; the favorites star on cards no longer has a frame (star only); the Filters button moves to the Library header next to Refresh (no longer in the sidebar)

✓ Navigation: Traceability, History, Already printed and G-code archives are now under Tracking (they used to be under Printing)

✓ Management, Parts stock: you first pick the part type from a list (nozzle, hotend, build plate, belt, fan, bearing / rod, other); the fields specific to that type (size, material, model, compatible printer…) only appear afterwards. Limit: these details are combined into the part name, there is no per-attribute filter yet; tried in Chromium, not on touch screens or mobile

✓ QR labels: “QR labels” button in Materials (one label per spool) and in Management › Parts stock; printable page in several sizes (50×30, 40×30, 62×29, 70×40, 100×50 mm), the QR opens Stellio on the right page. Not tried on a real label printer

✓ “Send to Stellio” browser extension (browser-extension/ folder, Chrome, Edge, Firefox): one click sends a model's address to an inbox shown in the Download window; new /api/v1/imports route and two MCP tools (list and send links). Not tried on the real sites

✓ Management › Online orders: imports WooCommerce or Shopify orders (once each) as projects; the secret is never sent back to the interface. Limits: manual import, items not linked to files or stock, Etsy not supported, tried with fake shop responses only

✓ Headless slicer (API): Stellio can run OrcaSlicer, PrusaSlicer or SuperSlicer installed on the server and keep the G-code (/api/slicer/… routes, xvfb-run added when needed). Not validated with a real OrcaSlicer (cannot be downloaded in the development environment), tested with a fake program; no “Slice” screen yet. The camera wall is not in this version Two modes: the orcaslicer-headless service (third-party Docker container, AGPL, called over HTTP) or a local program.

✓ Resin, .goo files: Stellio reads .goo files (Elegoo, Anycubic Photon Mono) — settings (layers, height, exposures, time, volume, mass), embedded preview, layer images — and accepts them in the G-code archive (chips + thumbnail). Tested on a single real file (Elegoo SatelLite, 992 layers); .ctb, .prz and other resin formats are not read, and the interface has no layer viewer (a layer image is available through the API); “Send to slicer” opens .goo files in resin software (setting in Settings › Slicer, otherwise the first one detected) — not tried with real resin software

✓ Print cost: with an imported G-code the displayed time is the G-code's (it used to show the 3D model's, hence “wild” durations although the cost already used the right one); slicer settings and the reference printer are hidden in that case; without a G-code, a message invites you to import it (direct button) for an accurate estimate, and the estimate recalculates right after the import. Fixed for a single file's window; a project's cost window is unchanged

✓ 3D viewer: a black model (3MF in black filament, or a very dark colour) is no longer a featureless silhouette; the display slightly lifts very dark colours and adds a fill light, so the relief shows while staying dark (the file's colours are not modified). Checked on a test render; not yet on your real files, nor on the library thumbnail, which may stay dark

✓ Library: the actions menu has an “Already sent to slicer” button (shown when “Send to slicer” is) that marks the file as sent without opening the slicer; and a multi-plate 3MF split into projects becomes “sent to slicer” in the library once all its plates have been sent. “Not sent to slicer” does not undo this computed state: remove the send on the plates themselves. Covered by automated tests, not tried with a real slicer

✓ Customer quotes: the portal payment text (IBAN, reference…) is now encrypted in the settings (existing plain text is encrypted on first read); and sending a quote by e-mail accepts attachments (5 files, 15 MB in total, executables refused) in addition to the quote PDF. The encryption protects the settings file, not against someone holding the application key on the same machine; the invoices' “Payment terms” field (free text) is not encrypted. Covered by automated tests, real SMTP delivery not tried

✓ Download window: new “Install the browser extension” button (Chrome, Edge, Firefox). It creates a write-only access token limited to files (the extension's previous token is replaced, so they don't pile up), prepares an extension folder already set with Stellio's address and that token, then, from the PC running Stellio, opens that folder and the browser's extensions page. From another device the button offers the .zip to unzip. Limit: browsers forbid silently installing an extension from outside a store, so one click remains for you (“Load unpacked” / “Load Temporary Add-on”). Checked by server tests (token, folder, zip); opening the browser and loading the extension in real Chrome/Edge/Firefox was not tried

✓ QR labels (manual-inventory spools and parts): the button now opens a window inside the app instead of a browser page, which showed “Stellio is not available from a browser” on Windows. Each label's text is editable, you tick the ones to print and pick the size (50×30, 40×30, 62×29, 70×40, 100×50 mm), the number of copies and “roll” (one label per page at the exact size, for a small label printer) or “A4 sheet”. The address encoded in the QR is editable (so a phone can open it). Limit: tested in a test browser, not with a real label printer; the printer driver must support the chosen size

✓ Browser extension: Stellio icon (instead of the puzzle piece), placed directly in the toolbar on Firefox (Chrome and Edge require pinning the icon yourself), and fix for “Stellio unreachable” on Windows: the CORS check the browser sends before posting was refused; it is now accepted only for extensions and only on the public API. Not tried in real browsers

✓ Browser extension: once the extension is published on the Chrome, Edge or Firefox store, the “Install the browser extension” button opens its page in the chosen browser and shows the address and token to paste into the extension's Settings (one-click copy); “Install by hand from a folder” remains available. As long as the page address is not set in browser-extension/store-links.json, the button keeps the install-from-folder flow. Not tried with the real stores (extension under review)

✓ Browser extension: the install panel in the Download window closes by itself as soon as the extension has been used (a message confirms it), and a new Settings › Browser extension section shows the status (waiting / connected, last use), the address and the token masked (eye to reveal, Copy button), with “Generate a new token” and “Revoke”. The extension now tests the connection when its settings are saved (that part only arrives with the next version published on the stores; until then the panel closes on the first send). The token is kept in clear text in Stellio's data folder so it can be shown again. Not tried with real browsers

✓ Download window: links sent by the extension now appear by themselves without closing and reopening the window; all received links are listed in a scrollable area (about 3.5 rows visible) and each has a “Cancel” (cross) button to remove it without downloading. Browser extension: fix for settings lost on Chrome/Edge (the browser's permission prompt closed the extension before saving); this fix arrives with the next version published on the stores. Not tried with real browsers

✓ Download window: a badge on the “Download” button (sidebar and bottom bar) shows the number of links received from the extension that are waiting; it updates by itself (every 5 s, and as soon as you return to Stellio), and the list in an open window refreshes every 1.5 s

✓ Proxmox LXC install: 4 GB RAM by default (instead of 2 GB, which was tight for a large library). If you raise the container's RAM in Proxmox, the Stellio service memory caps are recomputed automatically by the watchdog (every few minutes, or at the next update), leaving any hand-made setting alone. Limit: tested with a fake /proc/meminfo, not on a real Proxmox

✓ Browser extension (install from a folder): the panel now also shows the address and token with a “Copy” button, to paste by hand into the extension's Settings if the browser did not read the preset (reported with Chrome). Limit: the exact cause of the unread preset in Chrome could not be reproduced; make sure you load the folder shown in the panel

✓ “Install the browser extension” button with Chrome: now opens the extension's Chrome Web Store page (version 1.3.2); the address and token are shown to paste into its Settings. “Install by hand from a folder” remains available. Limit: the store's 1.3.2 keeps the old defect (settings lost on the first save: save twice) until 1.3.3 is published

✓ Slicers: Snapmaker Orca (U1, J1…) is added to the list (“Default slicer” and “Preferred slicer” settings). Automatic detection on Windows and macOS, and on Linux in the PATH or as an AppImage in ~/Applications, ~/.local/bin, ~/Downloads, /opt…; OrcaSlicer profiles already imported are offered for it too, and those in its user folder (Snapmaker_Orca) are picked up. Also fixes OrcaSlicer and the others on Linux: their print profiles were not applied because the program was not recognised without “.exe”. Limit: Snapmaker Orca's install paths could not be checked on a real machine; manual choice remains possible

✓ Folder and file picker: when the native window does not exist (Linux, browser, container), Stellio now opens its own explorer (home folder, /mnt, /media, optional hidden folders, multi-select of 3D files) instead of an error with no message. It browses the folders of the computer running Stellio, for non-guest accounts. Limit: the exact cause of the error on Ubuntu was not seen on the affected machine; tested with a fake folder server, not on a real Ubuntu

✓ Requests (Suggestions & bug reports): screenshots and short videos can be attached. From inside Stellio: “Capture the window” (image of Stellio, no permission needed), “Record a video” of the Stellio window (the browser asks you to pick the window; a whole screen is refused; 90 s or 38 MB maximum), or drag/paste/pick files. Each image goes through an annotation editor: arrow, rectangle, ellipse, freehand, text, numbered steps, blur to hide private information, undo (Ctrl+Z). Files are sent through the Cloudflare relay and hosted on GitHub (assets of a repository release, or R2 as an option, see relay/GUIDE-CLOUDFLARE.md), then linked in the request: anyone with the link can see them. The ⬇ button on a thumbnail saves a copy on the computer. Limits: relay not deployed or tested live; tested with a fake screen stream, not with a real screen capture or a real Chrome/Firefox/Edge; the window capture redraws the page (close but not always identical); html2canvas 1.4.1 (MIT) added

✓ Downloads (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space): when a page offers several files or profiles, Stellio now shows a tick list first instead of downloading everything, which created duplicates. When the same file exists in several formats (3MF, STL, STEP…), only the best format is ticked by default; on MakerWorld only the first profile is. Sizes are shown when the site gives them. Only the ticked files are downloaded. An existing file is no longer overwritten: the new one gets a free name (_2, _3…) for Thingiverse, Printables, Nexprint and MakerWorld. An address that already targets a MakerWorld profile (#profileId-…), a direct file link or a single-file page downloads without a question. If a file with the same name already exists in the destination folder, the list flags it (“Already in the folder”, unticked by default) so you can choose whether to keep it; the new one would be saved under another name (_2). The warning also applies to a direct link to a file. Limits: Thingiverse is only listed with a connected account (otherwise the full archive is downloaded as before); tested with fake site replies, not the real sites; Nexprint, Creality Cloud and Snapmaker Space not tried (list built from the existing code)

✓ Trash: the dashboard widget now has an “Empty trash” button (with confirmation, permanently deletes everything) next to “Open trash”

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Oberfläche: Die Profilauswahl „Alles“ ist ein richtiger Button wie „Maker“ und „Werkstatt“; der Favoriten-Stern auf den Karten hat keinen Rahmen mehr (nur Stern); der Filter-Button wandert in die Kopfzeile der Bibliothek neben „Aktualisieren“ (nicht mehr in der Seitenleiste)

✓ Navigation: Rückverfolgbarkeit, Verlauf, Bereits gedruckt und G-Code-Archive sind jetzt unter Verfolgung (vorher unter Drucken)

✓ Verwaltung, Teilebestand: Zuerst wählen Sie den Teiletyp aus einer Liste (Düse, Hotend, Druckplatte, Riemen, Lüfter, Lager / Stange, anderes); die typspezifischen Felder (Größe, Material, Modell, kompatibler Drucker …) erscheinen erst danach. Grenze: Die Angaben werden im Teilenamen zusammengefasst, einen Filter pro Eigenschaft gibt es noch nicht; in Chromium erprobt, nicht auf Touchscreens oder Mobilgeräten

✓ QR-Etiketten: Schaltfläche „QR-Etiketten“ unter Materialien (eine Etikette pro Spule) und in Verwaltung › Teilebestand; druckbare Seite in mehreren Größen (50×30, 40×30, 62×29, 70×40, 100×50 mm), der QR öffnet Stellio auf der richtigen Seite. Nicht auf einem echten Etikettendrucker erprobt

✓ Browser-Erweiterung „An Stellio senden“ (Ordner browser-extension/, Chrome, Edge, Firefox): Ein Klick sendet die Adresse eines Modells in einen Posteingang, sichtbar im Fenster Herunterladen; neue Route /api/v1/imports und zwei MCP-Werkzeuge (Links auflisten und senden). Nicht auf den echten Seiten erprobt

✓ Verwaltung › Online-Bestellungen: importiert WooCommerce- oder Shopify-Bestellungen (je einmal) als Projekte; das Geheimnis wird nie an die Oberfläche zurückgegeben. Grenzen: manueller Import, Artikel nicht mit Dateien oder Bestand verknüpft, Etsy nicht unterstützt, nur mit simulierten Shop-Antworten erprobt

✓ Slicer ohne Oberfläche (API): Stellio kann einen auf dem Server installierten OrcaSlicer, PrusaSlicer oder SuperSlicer starten und den G-Code behalten (Routen /api/slicer/…, xvfb-run bei Bedarf). Nicht mit einem echten OrcaSlicer validiert (im Entwicklungsumfeld nicht herunterladbar), mit einem Testprogramm geprüft; noch keine Oberfläche „Slicen“. Die Kamerawand ist nicht in dieser Version Zwei Modi: der Dienst orcaslicer-headless (Docker-Container eines Dritten, AGPL, per HTTP aufgerufen) oder ein lokales Programm.

✓ Harz, .goo-Dateien: Stellio liest .goo-Dateien (Elegoo, Anycubic Photon Mono) — Einstellungen (Schichten, Höhe, Belichtungen, Dauer, Volumen, Masse), eingebettete Vorschau, Schichtbilder — und nimmt sie ins G-Code-Archiv auf (Chips + Miniatur). Nur an einer einzigen echten Datei getestet (Elegoo SatelLite, 992 Schichten); .ctb, .prz und andere Harzformate werden nicht gelesen, und die Oberfläche hat keinen Schichtbetrachter (ein Schichtbild ist über die API abrufbar); „An Slicer senden“ öffnet .goo-Dateien in einer Harz-Software (Einstellung unter Einstellungen › Slicer, sonst die erste erkannte) — nicht mit echter Harz-Software ausprobiert

✓ Druckkosten: Mit importiertem G-Code zeigt die Anzeige die Dauer des G-Codes (vorher die des 3D-Modells, daher „abwegige“ Zeiten, obwohl die Kosten schon die richtige nutzten); Slicer-Einstellungen und Referenzdrucker sind dann ausgeblendet; ohne G-Code lädt ein Hinweis zum Import ein (direkter Button) für eine genaue Schätzung, und die Schätzung wird nach dem Import neu berechnet. Behoben für das Fenster einer einzelnen Datei; das Kostenfenster eines Projekts ist unverändert

✓ 3D-Betrachter: Ein schwarzes Modell (3MF in schwarzem Filament oder sehr dunkle Farbe) ist keine detaillose Silhouette mehr; die Anzeige hellt sehr dunkle Farben leicht auf und ergänzt ein Fülllicht, sodass das Relief sichtbar wird und dunkel bleibt (die Farben der Datei bleiben unverändert). An einem Testrendering geprüft; noch nicht an Ihren echten Dateien und nicht an der Bibliotheks-Miniatur, die dunkel bleiben kann

✓ Bibliothek: Das Aktionsmenü hat die Schaltfläche „Bereits an den Slicer gesendet“ (sichtbar, wenn „An Slicer senden“ es ist), die die Datei als gesendet markiert, ohne den Slicer zu öffnen; und ein in Projekte aufgeteiltes Mehrplatten-3MF gilt in der Bibliothek als „an den Slicer gesendet“, sobald alle Platten gesendet wurden. „Nicht an den Slicer gesendet“ macht diesen berechneten Zustand nicht rückgängig: der Versand der Platten selbst muss entfernt werden. Automatisch getestet, nicht mit einem echten Slicer

✓ Kundenangebote: Der Zahlungstext des Portals (IBAN, Referenz …) wird jetzt verschlüsselt in den Einstellungen gespeichert (vorhandener Klartext wird beim ersten Lesen verschlüsselt); und der E-Mail-Versand eines Angebots akzeptiert Anhänge (5 Dateien, insgesamt 15 MB, ausführbare Dateien abgelehnt) zusätzlich zum Angebots-PDF. Die Verschlüsselung schützt die Einstellungsdatei, nicht vor jemandem mit dem Anwendungsschlüssel auf demselben Rechner; das Feld „Zahlungsbedingungen“ der Rechnungen (Freitext) ist nicht verschlüsselt. Automatisch getestet, realer SMTP-Versand nicht ausprobiert

✓ Fenster „Herunterladen“: neue Schaltfläche „Browser-Erweiterung installieren“ (Chrome, Edge, Firefox). Sie erstellt ein Zugriffstoken mit Schreibrecht, auf Dateien beschränkt (das frühere Token der Erweiterung wird ersetzt, es sammeln sich keine an), bereitet einen Erweiterungsordner mit Stellios Adresse und diesem Token vor und öffnet dann vom PC aus, auf dem Stellio läuft, diesen Ordner und die Erweiterungsseite des Browsers. Von einem anderen Gerät bietet die Schaltfläche die .zip zum Entpacken an. Einschränkung: Browser verbieten die stille Installation einer Erweiterung außerhalb eines Stores, ein Klick bleibt also bei Ihnen („Entpackte Erweiterung laden“ / „Temporäres Add-on laden“). Per Servertest geprüft (Token, Ordner, Zip); das Öffnen des Browsers und das Laden in echtem Chrome/Edge/Firefox wurde nicht ausprobiert

✓ QR-Etiketten (Spulen des manuellen Bestands und Teile): Die Schaltfläche öffnet jetzt ein Fenster in der App statt einer Browserseite, die unter Windows „Stellio ist im Browser nicht erreichbar“ zeigte. Der Text jedes Etiketts ist editierbar, man hakt die zu druckenden an und wählt Format (50×30, 40×30, 62×29, 70×40, 100×50 mm), Anzahl der Exemplare sowie „Rolle“ (ein Etikett pro Seite im genauen Format, für einen kleinen Etikettendrucker) oder „A4-Bogen“. Die im QR codierte Adresse ist änderbar (damit ein Telefon sie öffnen kann). Einschränkung: in einem Testbrowser geprüft, nicht mit einem echten Etikettendrucker; der Druckertreiber muss das gewählte Format unterstützen

✓ Browser-Erweiterung: Stellio-Symbol (statt Puzzleteil), unter Firefox direkt in der Leiste platziert (Chrome und Edge verlangen, das Symbol selbst anzuheften), und Behebung von „Stellio nicht erreichbar“ unter Windows: Die CORS-Prüfung des Browsers vor dem Senden wurde abgelehnt; sie wird jetzt nur für Erweiterungen und nur für die öffentliche API akzeptiert. In echten Browsern nicht ausprobiert

✓ Browser-Erweiterung: Sobald die Erweiterung im Chrome-, Edge- oder Firefox-Store veröffentlicht ist, öffnet die Schaltfläche „Browser-Erweiterung installieren“ ihre Seite im gewählten Browser und zeigt Adresse und Token zum Einfügen in die Einstellungen der Erweiterung (Kopieren mit einem Klick); „Von Hand aus einem Ordner installieren“ bleibt verfügbar. Solange die Adresse der Seite nicht in browser-extension/store-links.json eingetragen ist, bleibt die Installation aus einem Ordner. Mit den echten Stores nicht ausprobiert (Erweiterung in Prüfung)

✓ Browser-Erweiterung: Das Installationsfeld im Download-Fenster schließt sich von selbst, sobald die Erweiterung benutzt wurde (eine Meldung bestätigt es), und ein neuer Bereich Einstellungen › Browser-Erweiterung zeigt Status (wartet / verbunden, letzte Nutzung), Adresse und Token maskiert (Auge zum Anzeigen, Schaltfläche Kopieren) mit „Neues Token erzeugen“ und „Widerrufen“. Die Erweiterung testet jetzt die Verbindung beim Speichern ihrer Einstellungen (das kommt erst mit der nächsten in den Stores veröffentlichten Version; bis dahin schließt sich das Feld beim ersten Senden). Das Token wird im Klartext im Datenordner von Stellio aufbewahrt, damit es wieder angezeigt werden kann. Mit echten Browsern nicht ausprobiert

✓ Download-Fenster: Von der Erweiterung gesendete Links erscheinen von selbst, ohne das Fenster zu schließen und neu zu öffnen; alle empfangenen Links stehen in einem scrollbaren Bereich (etwa 3,5 Zeilen sichtbar), jeder mit einer Schaltfläche „Abbrechen“ (Kreuz), um ihn ohne Download zu entfernen. Browser-Erweiterung: Behebung verlorener Einstellungen unter Chrome/Edge (die Berechtigungsabfrage des Browsers schloss die Erweiterung vor dem Speichern); die Korrektur kommt mit der nächsten in den Stores veröffentlichten Version. Mit echten Browsern nicht ausprobiert

✓ Download-Fenster: Ein Badge auf der Schaltfläche „Herunterladen“ (Seitenleiste und untere Leiste) zeigt die Anzahl der wartenden, von der Erweiterung empfangenen Links; es aktualisiert sich selbst (alle 5 s und sobald Sie zu Stellio zurückkehren), und die Liste im geöffneten Fenster wird alle 1,5 s aktualisiert

✓ Proxmox-LXC-Installation: standardmäßig 4 GB RAM (statt 2 GB, was für große Bibliotheken knapp war). Erhöhen Sie den RAM des Containers in Proxmox, berechnet der Wächter die Speichergrenzen des Stellio-Dienstes automatisch neu (alle paar Minuten oder beim nächsten Update); von Hand gesetzte Werte bleiben unangetastet. Einschränkung: mit einer simulierten /proc/meminfo getestet, nicht auf echtem Proxmox

✓ Browser-Erweiterung (Installation aus einem Ordner): Das Panel zeigt jetzt auch Adresse und Token mit „Kopieren“-Schaltfläche, zum manuellen Einfügen in die Einstellungen der Erweiterung, falls der Browser die Voreinstellung nicht gelesen hat (bei Chrome gemeldet). Einschränkung: Die genaue Ursache unter Chrome ließ sich nicht reproduzieren; laden Sie unbedingt den im Panel angezeigten Ordner

✓ Schaltfläche „Browser-Erweiterung installieren“ mit Chrome: öffnet jetzt die Seite der Erweiterung im Chrome Web Store (Version 1.3.2); Adresse und Token werden zum Einfügen in deren Einstellungen angezeigt. „Von Hand aus einem Ordner installieren“ bleibt verfügbar. Einschränkung: Die 1.3.2 im Store hat noch den alten Fehler (Einstellungen gehen beim ersten Speichern verloren: zweimal speichern), bis 1.3.3 veröffentlicht ist

✓ Slicer: Snapmaker Orca (U1, J1…) wurde zur Liste hinzugefügt (Einstellungen „Standard-Slicer“ und „Bevorzugter Slicer“). Automatische Erkennung unter Windows und macOS sowie unter Linux im PATH oder als AppImage in ~/Applications, ~/.local/bin, ~/Downloads, /opt…; bereits importierte OrcaSlicer-Profile werden ihm ebenfalls angeboten, und die aus seinem Benutzerordner (Snapmaker_Orca) werden erkannt. Behebt außerdem für OrcaSlicer und die anderen unter Linux: Ihre Druckprofile wurden nicht angewendet, weil das Programm ohne „.exe“ nicht erkannt wurde. Einschränkung: Die Installationspfade von Snapmaker Orca ließen sich nicht auf einem echten Rechner prüfen; die manuelle Auswahl bleibt möglich

✓ Ordner- und Dateiauswahl: Wenn das native Fenster fehlt (Linux, Browser, Container), öffnet Stellio jetzt einen eigenen Explorer (Home-Ordner, /mnt, /media, optional versteckte Ordner, Mehrfachauswahl von 3D-Dateien) statt einer Fehlermeldung ohne Text. Er durchsucht die Ordner des Rechners, auf dem Stellio läuft, für Nicht-Gast-Konten. Einschränkung: Die genaue Fehlerursache unter Ubuntu wurde auf dem betroffenen Rechner nicht gesehen; mit einem simulierten Ordnerserver getestet, nicht auf echtem Ubuntu

✓ Anfragen (Vorschläge & Fehlermeldungen): Screenshots und kurze Videos können angehängt werden. Direkt in Stellio: „Fenster aufnehmen“ (Bild von Stellio, ohne Berechtigung), „Video aufzeichnen“ des Stellio-Fensters (der Browser lässt das Fenster wählen; ein ganzer Bildschirm wird abgelehnt; höchstens 90 s oder 38 MB) oder Dateien ziehen/einfügen/auswählen. Jedes Bild durchläuft einen Anmerkungs-Editor: Pfeil, Rechteck, Ellipse, Freihand, Text, nummerierte Schritte, Verpixeln zum Verbergen privater Angaben, Rückgängig (Strg+Z). Die Dateien werden über das Cloudflare-Relay gesendet und auf GitHub gehostet (Anhänge einer Release des Repositorys, optional R2, siehe relay/GUIDE-CLOUDFLARE.md) und in der Anfrage verlinkt: für jeden mit dem Link sichtbar. Die Schaltfläche ⬇ an einer Vorschau speichert eine Kopie auf dem Computer. Einschränkungen: Relay nicht live bereitgestellt oder getestet; getestet mit einem simulierten Bildschirmstrom, nicht mit einer echten Bildschirmaufnahme oder einem echten Chrome/Firefox/Edge; die Fensteraufnahme zeichnet die Seite neu (nahe dran, nicht immer identisch); html2canvas 1.4.1 (MIT) hinzugefügt

✓ Downloads (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space): Bietet eine Seite mehrere Dateien oder Profile, zeigt Stellio zuerst eine Liste zum Ankreuzen, statt alles herunterzuladen, was Duplikate erzeugte. Gibt es dieselbe Datei in mehreren Formaten (3MF, STL, STEP…), ist standardmäßig nur das beste Format angekreuzt; bei MakerWorld nur das erste Profil. Größen werden angezeigt, wenn die Seite sie liefert. Nur angekreuzte Dateien werden geladen. Eine vorhandene Datei wird nicht mehr überschrieben: Die neue erhält einen freien Namen (_2, _3…) bei Thingiverse, Printables, Nexprint und MakerWorld. Eine Adresse mit MakerWorld-Profil (#profileId-…), ein direkter Dateilink oder eine Seite mit nur einer Datei lädt ohne Rückfrage. Existiert im Zielordner schon eine Datei mit demselben Namen, markiert die Liste sie („Schon im Ordner vorhanden“, standardmäßig nicht angekreuzt), damit Sie entscheiden, ob Sie sie behalten; die neue würde unter anderem Namen (_2) gespeichert. Die Warnung gilt auch für einen direkten Dateilink. Einschränkungen: Thingiverse wird nur mit verbundenem Konto aufgelistet (sonst wie bisher das ganze Archiv); mit simulierten Antworten getestet, nicht mit den echten Seiten; Nexprint, Creality Cloud und Snapmaker Space nicht ausprobiert (Liste aus dem vorhandenen Code gebildet)

✓ Papierkorb: Das Dashboard-Widget hat jetzt neben „Papierkorb öffnen“ eine Schaltfläche „Papierkorb leeren“ (mit Bestätigung, löscht alles endgültig)

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Interfaz: la opción de perfil «Todo» es un botón normal como «Maker» y «Taller»; la estrella de favoritos en las tarjetas ya no tiene marco (solo la estrella); el botón Filtros pasa a la cabecera de la Biblioteca junto a Actualizar (ya no está en la barra lateral)

✓ Navegación: Trazabilidad, Historial, Ya impresos y Archivos G-code están ahora en Seguimiento (antes en Impresión)

✓ Gestión, Stock de piezas: primero se elige el tipo de pieza en una lista (boquilla, hotend, cama, correa, ventilador, rodamiento / varilla, otra); los campos propios de ese tipo (tamaño, material, modelo, impresora compatible…) aparecen después. Límite: estos detalles se agrupan en el nombre de la pieza, todavía no hay filtro por atributo; probado en Chromium, no en pantallas táctiles ni móviles

✓ Etiquetas QR: botón «Etiquetas QR» en Materiales (una por bobina) y en Gestión › Stock de piezas; página imprimible en varios tamaños (50×30, 40×30, 62×29, 70×40, 100×50 mm), el QR abre Stellio en la página correcta. No probado en una impresora de etiquetas real

✓ Extensión de navegador «Enviar a Stellio» (carpeta browser-extension/, Chrome, Edge, Firefox): un clic envía la dirección de un modelo a una bandeja visible en la ventana Descargar; nueva ruta /api/v1/imports y dos herramientas MCP (listar y enviar enlaces). No probada en los sitios reales

✓ Gestión › Pedidos en línea: importa pedidos de WooCommerce o Shopify (una vez cada uno) como proyectos; el secreto nunca se devuelve a la interfaz. Límites: importación manual, artículos no vinculados a archivos ni stock, Etsy no compatible, probado solo con respuestas simuladas

✓ Slicer sin interfaz (API): Stellio puede lanzar OrcaSlicer, PrusaSlicer o SuperSlicer instalado en el servidor y conservar el G-code (rutas /api/slicer/…, xvfb-run si hace falta). No validado con un OrcaSlicer real (no se puede descargar en el entorno de desarrollo), probado con un programa simulado; aún sin pantalla «Laminar». El muro de cámaras no está en esta versión Dos modos: el servicio orcaslicer-headless (contenedor Docker de terceros, AGPL, llamado por HTTP) o un programa local.

✓ Resina, archivos .goo: Stellio lee los .goo (Elegoo, Anycubic Photon Mono) — ajustes (capas, altura, exposiciones, duración, volumen, masa), vista previa integrada, imágenes de capa — y los acepta en el archivo de G-code (etiquetas + miniatura). Probado con un solo archivo real (Elegoo SatelLite, 992 capas); los .ctb, .prz y otros formatos de resina no se leen, y la interfaz no tiene visor de capas (la imagen de una capa está disponible por la API); «Enviar al slicer» abre los .goo en un software de resina (ajuste en Ajustes › Slicer, si no el primero detectado) — no probado con un software de resina real

✓ Coste de impresión: con un G-code importado, la duración mostrada es la del G-code (antes mostraba la del modelo 3D, de ahí duraciones «disparatadas» aunque el coste ya usaba la correcta); los ajustes del slicer y la impresora de referencia se ocultan en ese caso; sin G-code, un aviso invita a importarlo (botón directo) para una estimación precisa, y la estimación se recalcula al importar. Corregido en la ventana de un archivo; la ventana de coste de un proyecto no cambia

✓ Visor 3D: un modelo negro (3MF en filamento negro, o un color muy oscuro) ya no es una silueta sin detalles; la vista aclara ligeramente los colores muy oscuros y añade una luz de relleno, de modo que se ve el relieve sin dejar de ser oscuro (los colores del archivo no se modifican). Comprobado con un render de prueba; aún no con tus archivos reales ni con la miniatura de la biblioteca, que puede seguir oscura

✓ Biblioteca: el menú de acciones tiene un botón «Ya enviado al slicer» (visible cuando lo está «Enviar al slicer») que marca el archivo como enviado sin abrir el slicer; y un 3MF multiplaca separado en proyectos pasa a «enviado al slicer» en la biblioteca cuando todas sus placas se han enviado. «No enviado al slicer» no deshace este estado calculado: hay que quitar el envío de las propias placas. Probado automáticamente, no con un slicer real

✓ Presupuestos de clientes: el texto de pago del portal (IBAN, referencia…) ahora se cifra en los ajustes (el texto en claro existente se cifra en la primera lectura); y el envío de un presupuesto por e-mail acepta archivos adjuntos (5 archivos, 15 MB en total, ejecutables rechazados) además del PDF. El cifrado protege el archivo de ajustes, no frente a quien tenga la clave de la aplicación en la misma máquina; el campo «Condiciones de pago» de las facturas (texto libre) no se cifra. Probado automáticamente, envío SMTP real no probado

✓ Ventana Descargar: nuevo botón «Instalar la extensión del navegador» (Chrome, Edge, Firefox). Crea un token de acceso de escritura limitado a los archivos (el token anterior de la extensión se reemplaza, no se acumulan), prepara una carpeta de extensión ya configurada con la dirección de Stellio y ese token y, desde el PC que ejecuta Stellio, abre esa carpeta y la página de extensiones del navegador. Desde otro dispositivo, el botón ofrece el .zip para descomprimir. Límite: los navegadores prohíben instalar en silencio una extensión fuera de una tienda, así que queda un clic por su parte («Cargar descomprimida» / «Cargar complemento temporal»). Comprobado con pruebas del servidor (token, carpeta, zip); no se probó la apertura del navegador ni la carga en Chrome/Edge/Firefox reales

✓ Etiquetas QR (bobinas del inventario manual y piezas): el botón abre ahora una ventana dentro de la aplicación en lugar de una página del navegador, que mostraba «Stellio no es accesible desde el navegador» en Windows. El texto de cada etiqueta es editable, se marcan las que se imprimen y se elige el formato (50×30, 40×30, 62×29, 70×40, 100×50 mm), las copias y «rollo» (una etiqueta por página en el tamaño exacto, para una mini impresora de etiquetas) u «hoja A4». La dirección codificada en el QR es editable (para que un teléfono pueda abrirla). Límite: probado en un navegador de prueba, no con una impresora de etiquetas real; el controlador debe admitir el formato elegido

✓ Extensión del navegador: icono de Stellio (en lugar de la pieza de puzle), colocado directamente en la barra en Firefox (Chrome y Edge obligan a fijar el icono uno mismo), y corrección de «Stellio inaccesible» en Windows: la comprobación CORS previa al envío era rechazada; ahora solo se acepta para extensiones y solo en la API pública. No probado en navegadores reales

✓ Extensión del navegador: cuando la extensión esté publicada en la tienda de Chrome, Edge o Firefox, el botón «Instalar la extensión del navegador» abre su ficha en el navegador elegido y muestra la dirección y el token que hay que pegar en los Ajustes de la extensión (copia con un clic); «Instalar a mano desde una carpeta» sigue disponible. Mientras la dirección de la ficha no figure en browser-extension/store-links.json, el botón mantiene la instalación desde una carpeta. No probado con las tiendas reales (extensión en revisión)

✓ Extensión del navegador: el panel de instalación de la ventana Descargar se cierra solo en cuanto la extensión se ha usado (un mensaje lo confirma), y una nueva sección Ajustes › Extensión del navegador muestra el estado (en espera / conectada, último uso), la dirección y el token enmascarados (ojo para mostrar, botón Copiar), con «Generar un nuevo token» y «Revocar». La extensión ahora prueba la conexión al guardar sus ajustes (esa parte solo llegará con la próxima versión publicada en las tiendas; hasta entonces el panel se cierra en el primer envío). El token se conserva en claro en la carpeta de datos de Stellio para poder mostrarse de nuevo. No probado con navegadores reales

✓ Ventana Descargar: los enlaces enviados por la extensión aparecen solos sin cerrar ni reabrir la ventana; todos los enlaces recibidos se listan en una zona con desplazamiento (unas 3,5 filas visibles) y cada uno tiene un botón «Cancelar» (cruz) para quitarlo sin descargarlo. Extensión del navegador: corrección de los ajustes perdidos en Chrome/Edge (la ventana de permiso del navegador cerraba la extensión antes de guardar); esta corrección llegará con la próxima versión publicada en las tiendas. No probado con navegadores reales

✓ Ventana Descargar: una insignia en el botón «Descargar» (barra lateral y barra inferior) indica el número de enlaces recibidos de la extensión que esperan; se actualiza sola (cada 5 s y en cuanto vuelve a Stellio), y la lista de la ventana abierta se actualiza cada 1,5 s

✓ Instalación Proxmox LXC: 4 GB de RAM por defecto (en lugar de 2 GB, justos para una biblioteca grande). Si aumenta la RAM del contenedor en Proxmox, el vigilante recalcula automáticamente los límites de memoria del servicio Stellio (cada pocos minutos o en la próxima actualización), sin tocar un ajuste hecho a mano. Límite: probado con un /proc/meminfo simulado, no en un Proxmox real

✓ Extensión del navegador (instalación desde carpeta): el panel muestra ahora también la dirección y el token con un botón «Copiar», para pegarlos a mano en los Ajustes de la extensión si el navegador no leyó el preajuste (caso señalado con Chrome). Límite: no se pudo reproducir la causa exacta en Chrome; compruebe que carga la carpeta indicada por el panel

✓ Botón «Instalar la extensión del navegador» con Chrome: ahora abre la ficha de la extensión en Chrome Web Store (versión 1.3.2); se muestran la dirección y el token para pegarlos en sus Ajustes. «Instalar a mano desde una carpeta» sigue disponible. Límite: la 1.3.2 de la tienda conserva el defecto anterior (ajustes perdidos al primer guardado: guardar dos veces) hasta que se publique la 1.3.3

✓ Slicers: se añade Snapmaker Orca (U1, J1…) a la lista (ajustes «Slicer por defecto» y «Slicer preferido»). Detección automática en Windows y macOS, y en Linux en el PATH o como AppImage en ~/Applications, ~/.local/bin, ~/Descargas, /opt…; los perfiles de OrcaSlicer ya importados también se le ofrecen, y se detectan los de su carpeta de usuario (Snapmaker_Orca). También corrige OrcaSlicer y los demás en Linux: sus perfiles de impresión no se aplicaban porque no se reconocía el programa sin «.exe». Límite: las rutas de instalación de Snapmaker Orca no se pudieron comprobar en un equipo real; la elección manual sigue disponible

✓ Selector de carpetas y archivos: cuando no existe la ventana nativa (Linux, navegador, contenedor), Stellio abre ahora su propio explorador (carpeta personal, /mnt, /media, carpetas ocultas opcionales, selección múltiple de archivos 3D) en lugar de un error sin mensaje. Recorre las carpetas del equipo que ejecuta Stellio, para cuentas no invitadas. Límite: no se vio la causa exacta del error en Ubuntu en el equipo afectado; probado con un servidor de carpetas simulado, no en un Ubuntu real

✓ Solicitudes (Sugerencias e incidencias): se pueden adjuntar capturas de pantalla y vídeos cortos. Desde Stellio: «Capturar la ventana» (imagen de Stellio, sin permiso), «Grabar un vídeo» de la ventana de Stellio (el navegador pide elegir la ventana; se rechaza la pantalla completa; máximo 90 s o 38 MB), o arrastrar/pegar/elegir archivos. Cada imagen pasa por un editor de anotaciones: flecha, rectángulo, elipse, trazo libre, texto, pasos numerados, difuminado para ocultar información privada, deshacer (Ctrl+Z). Los archivos se envían por el relé de Cloudflare y se alojan en GitHub (adjuntos de una release del repositorio, o R2 como opción, ver relay/GUIDE-CLOUDFLARE.md) y se enlazan en la solicitud: los ve cualquiera con el enlace. El botón ⬇ de una miniatura guarda una copia en el ordenador. Límites: relé no desplegado ni probado en real; probado con un flujo de pantalla simulado, no con una captura real ni con un Chrome/Firefox/Edge real; la captura de la ventana redibuja la página (cercana, no siempre idéntica); se añade html2canvas 1.4.1 (MIT)

✓ Descargas (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space): cuando una página ofrece varios archivos o perfiles, Stellio muestra primero una lista para marcar en lugar de descargarlo todo, lo que creaba duplicados. Si un mismo archivo existe en varios formatos (3MF, STL, STEP…), por defecto solo se marca el mejor formato; en MakerWorld, solo el primer perfil. Se indican los tamaños cuando el sitio los da. Solo se descargan los archivos marcados. Un archivo existente ya no se sobrescribe: el nuevo recibe un nombre libre (_2, _3…) en Thingiverse, Printables, Nexprint y MakerWorld. Una dirección que ya apunta a un perfil de MakerWorld (#profileId-…), un enlace directo a un archivo o una página con un solo archivo se descargan sin preguntar. Si ya existe un archivo con el mismo nombre en la carpeta de destino, la lista lo señala («Ya está en la carpeta», desmarcado por defecto) para que decida si conservarlo; el nuevo se guardaría con otro nombre (_2). El aviso también vale para un enlace directo a un archivo. Límites: Thingiverse solo se lista con una cuenta conectada (si no, se descarga el archivo completo como antes); probado con respuestas simuladas de los sitios, no con los sitios reales; Nexprint, Creality Cloud y Snapmaker Space no probados (lista construida con el código existente)

✓ Papelera: el widget del panel tiene ahora un botón «Vaciar la papelera» (con confirmación, elimina todo definitivamente) junto a «Abrir la papelera»

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Interface: a escolha de perfil «Tudo» é um botão normal como «Maker» e «Oficina»; a estrela de favoritos nos cartões já não tem moldura (só a estrela); o botão Filtros passa para o cabeçalho da Biblioteca ao lado de Atualizar (já não está na barra lateral)

✓ Navegação: Rastreabilidade, Histórico, Já impressos e Arquivos G-code estão agora em Acompanhamento (antes em Impressão)

✓ Gestão, Stock de peças: escolhe-se primeiro o tipo de peça numa lista (bico, hotend, mesa, correia, ventoinha, rolamento / haste, outra); os campos próprios desse tipo (tamanho, material, modelo, impressora compatível…) só aparecem depois. Limite: estes detalhes ficam agrupados no nome da peça, ainda não há filtro por atributo; testado no Chromium, não em ecrãs táteis nem no telemóvel

✓ Etiquetas QR: botão «Etiquetas QR» em Materiais (uma por bobina) e em Gestão › Stock de peças; página imprimível em vários tamanhos (50×30, 40×30, 62×29, 70×40, 100×50 mm), o QR abre o Stellio na página certa. Não testado numa impressora de etiquetas real

✓ Extensão de navegador «Enviar para o Stellio» (pasta browser-extension/, Chrome, Edge, Firefox): um clique envia o endereço de um modelo para uma caixa de entrada visível na janela Transferir; nova rota /api/v1/imports e duas ferramentas MCP (listar e enviar ligações). Não testada nos sites reais

✓ Gestão › Encomendas online: importa encomendas WooCommerce ou Shopify (uma vez cada) como projetos; o segredo nunca é devolvido à interface. Limites: importação manual, artigos não ligados a ficheiros nem ao stock, Etsy não suportado, testado só com respostas simuladas

✓ Slicer sem interface (API): o Stellio pode lançar o OrcaSlicer, PrusaSlicer ou SuperSlicer instalado no servidor e guardar o G-code (rotas /api/slicer/…, xvfb-run se necessário). Não validado com um OrcaSlicer real (não é possível transferi-lo no ambiente de desenvolvimento), testado com um programa simulado; ainda sem ecrã «Fatiar». O mural de câmaras não está nesta versão Dois modos: o serviço orcaslicer-headless (contentor Docker de terceiros, AGPL, chamado por HTTP) ou um programa local.

✓ Resina, ficheiros .goo: o Stellio lê os .goo (Elegoo, Anycubic Photon Mono) — definições (camadas, altura, exposições, duração, volume, massa), pré-visualização integrada, imagens de camada — e aceita-os no arquivo de G-code (etiquetas + miniatura). Testado com um único ficheiro real (Elegoo SatelLite, 992 camadas); os .ctb, .prz e outros formatos de resina não são lidos, e a interface não tem visualizador de camadas (a imagem de uma camada está disponível pela API); «Enviar para o slicer» abre os .goo num software de resina (definição em Definições › Slicer, caso contrário o primeiro detetado) — não testado com software de resina real

✓ Custo da impressão: com um G-code importado, a duração apresentada é a do G-code (antes mostrava a do modelo 3D, daí durações «absurdas» embora o custo já usasse a certa); as definições do slicer e a impressora de referência ficam ocultas nesse caso; sem G-code, uma mensagem convida a importá-lo (botão direto) para uma estimativa precisa, e a estimativa é recalculada logo após a importação. Corrigido na janela de um ficheiro; a janela de custo de um projeto não muda

✓ Visualizador 3D: um modelo preto (3MF em filamento preto, ou cor muito escura) já não é uma silhueta sem detalhes; a vista clareia ligeiramente as cores muito escuras e acrescenta uma luz de preenchimento, de modo que o relevo se vê sem deixar de ser escuro (as cores do ficheiro não são alteradas). Verificado num render de teste; ainda não com os seus ficheiros reais nem com a miniatura da biblioteca, que pode continuar escura

✓ Biblioteca: o menu de ações tem um botão «Já enviado ao slicer» (visível quando «Enviar ao slicer» o é) que marca o arquivo como enviado sem abrir o slicer; e um 3MF multiplaca separado em projetos passa a «enviado ao slicer» na biblioteca quando todas as placas foram enviadas. «Não enviado ao slicer» não desfaz esse estado calculado: é preciso remover o envio das próprias placas. Testado automaticamente, não com um slicer real

✓ Orçamentos de clientes: o texto de pagamento do portal (IBAN, referência…) agora é cifrado nas configurações (o texto em claro existente é cifrado na primeira leitura); e o envio de um orçamento por e-mail aceita anexos (5 arquivos, 15 MB no total, executáveis recusados) além do PDF. A cifragem protege o arquivo de configurações, não contra quem tenha a chave do aplicativo na mesma máquina; o campo «Condições de pagamento» das faturas (texto livre) não é cifrado. Testado automaticamente, envio SMTP real não testado

✓ Janela Transferir: novo botão «Instalar a extensão do navegador» (Chrome, Edge, Firefox). Cria um token de acesso de escrita limitado aos ficheiros (o token anterior da extensão é substituído, não se acumulam), prepara uma pasta de extensão já configurada com o endereço do Stellio e esse token e, a partir do PC que executa o Stellio, abre essa pasta e a página de extensões do navegador. A partir de outro dispositivo, o botão oferece o .zip para descompactar. Limite: os navegadores proíbem instalar em silêncio uma extensão fora de uma loja, por isso falta um clique seu («Carregar sem compactação» / «Carregar extensão temporária»). Verificado por testes do servidor (token, pasta, zip); a abertura do navegador e o carregamento em Chrome/Edge/Firefox reais não foram testados

✓ Etiquetas QR (bobinas do inventário manual e peças): o botão abre agora uma janela dentro da aplicação em vez de uma página do navegador, que mostrava «O Stellio não está acessível a partir do navegador» no Windows. O texto de cada etiqueta é editável, marcam-se as que se imprimem e escolhe-se o formato (50×30, 40×30, 62×29, 70×40, 100×50 mm), as cópias e «rolo» (uma etiqueta por página no tamanho exato, para uma mini impressora de etiquetas) ou «folha A4». O endereço codificado no QR é editável (para que um telemóvel o possa abrir). Limite: testado num navegador de teste, não com uma impressora de etiquetas real; o controlador tem de suportar o formato escolhido

✓ Extensão do navegador: ícone do Stellio (em vez da peça de puzzle), colocado diretamente na barra no Firefox (Chrome e Edge obrigam a fixar o ícone), e correção de «Stellio inacessível» no Windows: a verificação CORS anterior ao envio era recusada; agora só é aceite para extensões e só na API pública. Não testado em navegadores reais

✓ Extensão do navegador: quando a extensão estiver publicada na loja do Chrome, Edge ou Firefox, o botão «Instalar a extensão do navegador» abre a sua página no navegador escolhido e mostra o endereço e o token a colar nas Definições da extensão (cópia com um clique); «Instalar à mão a partir de uma pasta» continua disponível. Enquanto o endereço da página não estiver em browser-extension/store-links.json, o botão mantém a instalação a partir de uma pasta. Não testado com as lojas reais (extensão em revisão)

✓ Extensão do navegador: o painel de instalação da janela Transferir fecha-se sozinho assim que a extensão for usada (uma mensagem confirma), e uma nova secção Definições › Extensão do navegador mostra o estado (à espera / ligada, última utilização), o endereço e o token mascarados (olho para mostrar, botão Copiar), com «Gerar um novo token» e «Revogar». A extensão testa agora a ligação ao guardar as definições (essa parte só chega com a próxima versão publicada nas lojas; até lá o painel fecha-se no primeiro envio). O token é guardado em claro na pasta de dados do Stellio para poder ser mostrado de novo. Não testado com navegadores reais

✓ Janela Transferir: as ligações enviadas pela extensão aparecem sozinhas sem fechar e reabrir a janela; todas as ligações recebidas são listadas numa zona com deslocamento (cerca de 3,5 linhas visíveis) e cada uma tem um botão «Cancelar» (cruz) para a retirar sem a transferir. Extensão do navegador: correção das definições perdidas no Chrome/Edge (a janela de permissão do navegador fechava a extensão antes de guardar); esta correção chega com a próxima versão publicada nas lojas. Não testado com navegadores reais

✓ Janela Transferir: um distintivo no botão «Transferir» (barra lateral e barra inferior) indica o número de ligações recebidas da extensão em espera; atualiza-se sozinho (a cada 5 s e assim que voltar ao Stellio), e a lista da janela aberta atualiza-se a cada 1,5 s

✓ Instalação Proxmox LXC: 4 GB de RAM por padrão (em vez de 2 GB, apertado para uma biblioteca grande). Se aumentar a RAM do contêiner no Proxmox, o vigia recalcula automaticamente os limites de memória do serviço Stellio (a cada poucos minutos ou na próxima atualização), sem mexer em ajustes feitos à mão. Limite: testado com um /proc/meminfo simulado, não num Proxmox real

✓ Extensão do navegador (instalação a partir de uma pasta): o painel passa a mostrar também o endereço e o token com um botão «Copiar», para colar à mão nas Definições da extensão se o navegador não leu a predefinição (caso reportado com o Chrome). Limite: a causa exata no Chrome não foi reproduzida; confirme que carrega a pasta indicada no painel

✓ Botão «Instalar a extensão do navegador» com o Chrome: abre agora a ficha da extensão na Chrome Web Store (versão 1.3.2); o endereço e o token são mostrados para colar nas Definições. «Instalar à mão a partir de uma pasta» continua disponível. Limite: a 1.3.2 da loja mantém o defeito antigo (definições perdidas na primeira gravação: gravar duas vezes) até a 1.3.3 ser publicada

✓ Slicers: o Snapmaker Orca (U1, J1…) foi adicionado à lista (definições «Slicer predefinido» e «Slicer preferido»). Deteção automática no Windows e macOS, e no Linux no PATH ou como AppImage em ~/Applications, ~/.local/bin, ~/Transferências, /opt…; os perfis do OrcaSlicer já importados também lhe são propostos, e os da sua pasta de utilizador (Snapmaker_Orca) são detetados. Corrige também o OrcaSlicer e os outros no Linux: os perfis de impressão não eram aplicados porque o programa não era reconhecido sem «.exe». Limite: os caminhos de instalação do Snapmaker Orca não puderam ser verificados num computador real; a escolha manual continua possível

✓ Seletor de pastas e ficheiros: quando a janela nativa não existe (Linux, navegador, contentor), o Stellio abre agora o seu próprio explorador (pasta pessoal, /mnt, /media, pastas ocultas opcionais, seleção múltipla de ficheiros 3D) em vez de um erro sem mensagem. Percorre as pastas do computador que executa o Stellio, para contas não convidadas. Limite: a causa exata do erro no Ubuntu não foi vista na máquina afetada; testado com um servidor de pastas simulado, não num Ubuntu real

✓ Pedidos (Sugestões e relatos): é possível anexar capturas de ecrã e vídeos curtos. A partir do Stellio: «Capturar a janela» (imagem do Stellio, sem permissão), «Gravar um vídeo» da janela do Stellio (o navegador pede para escolher a janela; o ecrã inteiro é recusado; máximo 90 s ou 38 MB), ou arrastar/colar/escolher ficheiros. Cada imagem passa por um editor de anotações: seta, retângulo, elipse, traço livre, texto, passos numerados, desfocagem para ocultar informação privada, anular (Ctrl+Z). Os ficheiros são enviados pelo relé Cloudflare e alojados no GitHub (anexos de uma release do repositório, ou R2 como opção, ver relay/GUIDE-CLOUDFLARE.md) e ligados no pedido: visíveis por quem tiver a ligação. O botão ⬇ de uma miniatura guarda uma cópia no computador. Limites: relé não implementado nem testado em real; testado com um fluxo de ecrã simulado, não com uma captura real nem com um Chrome/Firefox/Edge real; a captura da janela redesenha a página (próxima, nem sempre idêntica); html2canvas 1.4.1 (MIT) adicionado

✓ Transferências (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space): quando uma página oferece vários ficheiros ou perfis, o Stellio mostra primeiro uma lista para marcar em vez de transferir tudo, o que criava duplicados. Quando o mesmo ficheiro existe em vários formatos (3MF, STL, STEP…), por predefinição só o melhor formato vem marcado; no MakerWorld, só o primeiro perfil. Os tamanhos são indicados quando o site os dá. Só os ficheiros marcados são transferidos. Um ficheiro existente já não é substituído: o novo recebe um nome livre (_2, _3…) no Thingiverse, Printables, Nexprint e MakerWorld. Um endereço que já aponta para um perfil do MakerWorld (#profileId-…), uma ligação direta para um ficheiro ou uma página com um só ficheiro são transferidos sem perguntar. Se já existir um ficheiro com o mesmo nome na pasta de destino, a lista assinala-o («Já existe na pasta», desmarcado por predefinição) para decidir se o mantém; o novo seria guardado com outro nome (_2). O aviso vale também para uma ligação direta para um ficheiro. Limites: o Thingiverse só é listado com uma conta ligada (senão, transfere-se o arquivo completo como antes); testado com respostas simuladas dos sites, não com os sites reais; Nexprint, Creality Cloud e Snapmaker Space não experimentados (lista construída a partir do código existente)

✓ Reciclagem: o widget do painel tem agora um botão «Esvaziar a reciclagem» (com confirmação, elimina tudo definitivamente) junto a «Abrir a reciclagem»

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Interfaccia: la scelta del profilo «Tutto» è un vero pulsante come «Maker» e «Officina»; la stella dei preferiti sulle schede non ha più il riquadro (solo la stella); il pulsante Filtri passa nell'intestazione della Libreria accanto ad Aggiorna (non è più nella barra laterale)

✓ Navigazione: Tracciabilità, Cronologia, Già stampati e Archivi G-code sono ora in Monitoraggio (prima sotto Stampa)

✓ Gestione, Scorte pezzi: prima si sceglie il tipo di pezzo da un elenco (ugello, hotend, piatto, cinghia, ventola, cuscinetto / barra, altro); i campi propri di quel tipo (dimensione, materiale, modello, stampante compatibile…) compaiono solo dopo. Limite: questi dettagli sono raggruppati nel nome del pezzo, non c'è ancora un filtro per attributo; provato in Chromium, non su touch screen o dispositivi mobili

✓ Etichette QR: pulsante «Etichette QR» in Materiali (una per bobina) e in Gestione › Scorte pezzi; pagina stampabile in più formati (50×30, 40×30, 62×29, 70×40, 100×50 mm), il QR apre Stellio sulla pagina giusta. Non provato su una stampante di etichette reale

✓ Estensione del browser «Invia a Stellio» (cartella browser-extension/, Chrome, Edge, Firefox): un clic invia l'indirizzo di un modello in una casella visibile nella finestra Scarica; nuova route /api/v1/imports e due strumenti MCP (elenco e invio di link). Non provata sui siti reali

✓ Gestione › Ordini online: importa gli ordini WooCommerce o Shopify (una volta ciascuno) come progetti; il segreto non viene mai restituito all'interfaccia. Limiti: importazione manuale, articoli non collegati a file o scorte, Etsy non supportato, provato solo con risposte simulate

✓ Slicer senza interfaccia (API): Stellio può avviare OrcaSlicer, PrusaSlicer o SuperSlicer installato sul server e conservare il G-code (route /api/slicer/…, xvfb-run se serve). Non validato con un vero OrcaSlicer (non scaricabile nell'ambiente di sviluppo), provato con un programma finto; ancora nessuna schermata «Slice». La parete di telecamere non è in questa versione Due modalità: il servizio orcaslicer-headless (container Docker di terze parti, AGPL, chiamato via HTTP) o un programma locale.

✓ Resina, file .goo: Stellio legge i .goo (Elegoo, Anycubic Photon Mono) — impostazioni (strati, altezza, esposizioni, durata, volume, massa), anteprima integrata, immagini degli strati — e li accetta nell'archivio G-code (etichette + miniatura). Provato su un solo file reale (Elegoo SatelLite, 992 strati); .ctb, .prz e altri formati resina non vengono letti e l'interfaccia non ha un visualizzatore di strati (l'immagine di uno strato è disponibile tramite API); «Invia allo slicer» apre i .goo in un software per resina (impostazione in Impostazioni › Slicer, altrimenti il primo rilevato) — non provato con un vero software per resina

✓ Costo di stampa: con un G-code importato, la durata mostrata è quella del G-code (prima mostrava quella del modello 3D, da cui durate «assurde» anche se il costo usava già quella giusta); le impostazioni dello slicer e la stampante di riferimento vengono nascoste in questo caso; senza G-code, un messaggio invita a importarlo (pulsante diretto) per una stima precisa, e la stima si ricalcola subito dopo l'importazione. Corretto nella finestra di un file; la finestra dei costi di un progetto non cambia

✓ Visualizzatore 3D: un modello nero (3MF in filamento nero, o colore molto scuro) non è più una sagoma senza dettagli; la vista schiarisce leggermente i colori molto scuri e aggiunge una luce di riempimento, così il rilievo si vede restando scuro (i colori del file non vengono modificati). Verificato su un rendering di prova; non ancora sui tuoi file reali né sulla miniatura della libreria, che può restare scura

✓ Libreria: il menu azioni ha un pulsante «Già inviato allo slicer» (visibile quando lo è «Invia allo slicer») che segna il file come inviato senza aprire lo slicer; e un 3MF multipiatto separato nei progetti diventa «inviato allo slicer» nella libreria quando tutti i piatti sono stati inviati. «Non inviato allo slicer» non annulla questo stato calcolato: va rimosso l'invio dei piatti stessi. Testato automaticamente, non con uno slicer reale

✓ Preventivi clienti: il testo di pagamento del portale (IBAN, riferimento…) ora è cifrato nelle impostazioni (il testo in chiaro esistente viene cifrato alla prima lettura); e l'invio di un preventivo via e-mail accetta allegati (5 file, 15 MB in totale, eseguibili rifiutati) oltre al PDF. La cifratura protegge il file delle impostazioni, non da chi ha la chiave dell'applicazione sulla stessa macchina; il campo «Condizioni di pagamento» delle fatture (testo libero) non è cifrato. Testato automaticamente, invio SMTP reale non provato

✓ Finestra Scarica: nuovo pulsante «Installa l'estensione del browser» (Chrome, Edge, Firefox). Crea un token di accesso in scrittura limitato ai file (il token precedente dell'estensione viene sostituito, non si accumulano), prepara una cartella dell'estensione già impostata con l'indirizzo di Stellio e quel token e, dal PC che esegue Stellio, apre quella cartella e la pagina delle estensioni del browser. Da un altro dispositivo il pulsante offre lo .zip da decomprimere. Limite: i browser vietano l'installazione silenziosa di un'estensione fuori da uno store, quindi resta un clic da fare («Carica estensione non pacchettizzata» / «Carica componente aggiuntivo temporaneo»). Verificato con test del server (token, cartella, zip); l'apertura del browser e il caricamento in Chrome/Edge/Firefox reali non sono stati provati

✓ Etichette QR (bobine dell'inventario manuale e pezzi): il pulsante apre ora una finestra nell'applicazione invece di una pagina del browser, che su Windows mostrava «Stellio non è accessibile dal browser». Il testo di ogni etichetta è modificabile, si spuntano quelle da stampare e si sceglie il formato (50×30, 40×30, 62×29, 70×40, 100×50 mm), le copie e «rotolo» (un'etichetta per pagina nelle dimensioni esatte, per una mini stampante di etichette) o «foglio A4». L'indirizzo codificato nel QR è modificabile (così un telefono può aprirlo). Limite: provato in un browser di test, non con una vera stampante di etichette; il driver deve supportare il formato scelto

✓ Estensione del browser: icona di Stellio (al posto del pezzo di puzzle), posizionata direttamente nella barra su Firefox (Chrome ed Edge richiedono di fissare l'icona da sé), e correzione di «Stellio irraggiungibile» su Windows: il controllo CORS inviato prima dell'invio veniva rifiutato; ora è accettato solo per le estensioni e solo sull'API pubblica. Non provato su browser reali

✓ Estensione del browser: quando l'estensione sarà pubblicata nello store di Chrome, Edge o Firefox, il pulsante «Installa l'estensione del browser» aprirà la sua pagina nel browser scelto e mostrerà indirizzo e token da incollare nelle Impostazioni dell'estensione (copia con un clic); «Installa a mano da una cartella» resta disponibile. Finché l'indirizzo della pagina non è indicato in browser-extension/store-links.json, il pulsante mantiene l'installazione da cartella. Non provato con gli store reali (estensione in revisione)

✓ Estensione del browser: il pannello di installazione della finestra Scarica si chiude da solo appena l'estensione è stata usata (un messaggio lo conferma), e una nuova sezione Impostazioni › Estensione del browser mostra lo stato (in attesa / collegata, ultimo utilizzo), l'indirizzo e il token mascherati (occhio per mostrare, pulsante Copia), con «Genera un nuovo token» e «Revoca». L'estensione ora verifica la connessione al salvataggio delle impostazioni (questa parte arriverà solo con la prossima versione pubblicata negli store; fino ad allora il pannello si chiude al primo invio). Il token è conservato in chiaro nella cartella dati di Stellio per poterlo mostrare di nuovo. Non provato con browser reali

✓ Finestra Scarica: i link inviati dall'estensione compaiono da soli senza chiudere e riaprire la finestra; tutti i link ricevuti sono elencati in un'area scorrevole (circa 3,5 righe visibili) e ognuno ha un pulsante «Annulla» (croce) per rimuoverlo senza scaricarlo. Estensione del browser: correzione delle impostazioni perse su Chrome/Edge (la finestra di autorizzazione del browser chiudeva l'estensione prima del salvataggio); la correzione arriverà con la prossima versione pubblicata negli store. Non provato con browser reali

✓ Finestra Scarica: un badge sul pulsante «Scarica» (barra laterale e barra inferiore) indica il numero di link ricevuti dall'estensione in attesa; si aggiorna da solo (ogni 5 s e appena torni su Stellio), e l'elenco della finestra aperta si aggiorna ogni 1,5 s

✓ Installazione Proxmox LXC: 4 GB di RAM di default (invece di 2 GB, scarsi per una grande libreria). Se aumenti la RAM del container in Proxmox, il watchdog ricalcola automaticamente i limiti di memoria del servizio Stellio (ogni pochi minuti o al prossimo aggiornamento), senza toccare le impostazioni fatte a mano. Limite: testato con un /proc/meminfo simulato, non su un vero Proxmox

✓ Estensione del browser (installazione da cartella): il pannello mostra ora anche indirizzo e token con un pulsante «Copia», da incollare a mano nelle Impostazioni dell'estensione se il browser non ha letto il preset (segnalato con Chrome). Limite: la causa esatta con Chrome non è stata riprodotta; verifica di caricare la cartella indicata dal pannello

✓ Pulsante «Installa l'estensione del browser» con Chrome: ora apre la scheda dell'estensione sul Chrome Web Store (versione 1.3.2); indirizzo e token vengono mostrati da incollare nelle sue Impostazioni. «Installa a mano da una cartella» resta disponibile. Limite: la 1.3.2 dello store mantiene il vecchio difetto (impostazioni perse al primo salvataggio: salvare due volte) finché non esce la 1.3.3

✓ Slicer: Snapmaker Orca (U1, J1…) è aggiunto all'elenco (impostazioni «Slicer predefinito» e «Slicer preferito»). Rilevamento automatico su Windows e macOS, e su Linux nel PATH o come AppImage in ~/Applications, ~/.local/bin, ~/Download, /opt…; anche i profili OrcaSlicer già importati gli vengono proposti, e quelli della sua cartella utente (Snapmaker_Orca) vengono rilevati. Corregge anche OrcaSlicer e gli altri su Linux: i loro profili di stampa non venivano applicati perché il programma non era riconosciuto senza «.exe». Limite: i percorsi di installazione di Snapmaker Orca non sono stati verificati su un computer reale; resta possibile la scelta manuale

✓ Selettore di cartelle e file: quando la finestra nativa non esiste (Linux, browser, container), Stellio apre ora il proprio esplora risorse (cartella personale, /mnt, /media, cartelle nascoste opzionali, selezione multipla di file 3D) invece di un errore senza messaggio. Sfoglia le cartelle del computer su cui gira Stellio, per gli account non ospiti. Limite: la causa esatta dell'errore su Ubuntu non è stata vista sul computer interessato; provato con un server di cartelle simulato, non su un vero Ubuntu

✓ Richieste (Suggerimenti e segnalazioni): si possono allegare screenshot e brevi video. Da Stellio: «Cattura la finestra» (immagine di Stellio, senza permesso), «Registra un video» della finestra di Stellio (il browser chiede di scegliere la finestra; lo schermo intero è rifiutato; massimo 90 s o 38 MB), oppure trascina/incolla/scegli file. Ogni immagine passa da un editor di annotazioni: freccia, rettangolo, ellisse, tratto libero, testo, passi numerati, sfocatura per nascondere informazioni private, annulla (Ctrl+Z). I file sono inviati tramite il relay Cloudflare e ospitati su GitHub (allegati di una release del repository, o R2 come opzione, vedi relay/GUIDE-CLOUDFLARE.md) e collegati nella richiesta: visibili a chiunque abbia il link. Il pulsante ⬇ di una miniatura salva una copia sul computer. Limiti: relay non distribuito né provato dal vivo; provato con un flusso schermo simulato, non con una vera cattura né con un vero Chrome/Firefox/Edge; la cattura della finestra ridisegna la pagina (vicina, non sempre identica); aggiunto html2canvas 1.4.1 (MIT)

✓ Download (MakerWorld, Printables, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space): quando una pagina offre più file o profili, Stellio mostra prima un elenco da spuntare invece di scaricare tutto, cosa che creava duplicati. Se lo stesso file esiste in più formati (3MF, STL, STEP…), per impostazione predefinita è spuntato solo il formato migliore; su MakerWorld solo il primo profilo. Le dimensioni sono indicate quando il sito le fornisce. Vengono scaricati solo i file spuntati. Un file esistente non viene più sovrascritto: il nuovo riceve un nome libero (_2, _3…) per Thingiverse, Printables, Nexprint e MakerWorld. Un indirizzo che indica già un profilo MakerWorld (#profileId-…), un link diretto a un file o una pagina con un solo file si scaricano senza domande. Se nella cartella di destinazione esiste già un file con lo stesso nome, l'elenco lo segnala («Già presente nella cartella», non spuntato per impostazione predefinita) così decidi se tenerlo; il nuovo verrebbe salvato con un altro nome (_2). L'avviso vale anche per un link diretto a un file. Limiti: Thingiverse è elencato solo con un account collegato (altrimenti si scarica l'archivio completo come prima); provato con risposte simulate dei siti, non con i siti reali; Nexprint, Creality Cloud e Snapmaker Space non provati (elenco costruito dal codice esistente)

✓ Cestino: il widget della dashboard ha ora un pulsante «Svuota il cestino» (con conferma, elimina tutto definitivamente) accanto a «Apri il cestino»

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 界面：「全部」档案选项现在和「Maker」「工坊」一样是真正的按钮；卡片上的收藏星标不再有边框（只保留星标）；「筛选」按钮移到资料库顶部栏、刷新按钮旁（不再位于侧边栏）

✓ 导航：可追溯性、历史记录、已打印和 G-code 归档现在位于「跟踪」下（原来在「打印」下）

✓ 管理 · 零件库存：先从列表中选择零件类型（喷嘴、热端、打印平台、皮带、风扇、轴承 / 光杆、其他），该类型专属的字段（尺寸、材质、型号、兼容打印机……）随后才出现。限制：这些细节合并在零件名称中，暂无按属性筛选；已在 Chromium 中试过，未在触屏或手机上试过

✓ 二维码标签：材料页（每卷一张）和 管理 › 零件库存 中新增「二维码标签」按钮；可打印页面支持多种尺寸（50×30、40×30、62×29、70×40、100×50 mm），扫码后打开 Stellio 的对应页面。未在真实标签打印机上试过

✓ 浏览器扩展「发送到 Stellio」（browser-extension/ 文件夹，Chrome、Edge、Firefox）：一键把模型网址发送到收件箱，在「下载」窗口中显示；新增 /api/v1/imports 路由和两个 MCP 工具（列出和发送链接）。未在真实网站上试过

✓ 管理 › 线上订单：把 WooCommerce 或 Shopify 订单（每单仅一次）导入为项目；密钥绝不会返回给界面。限制：手动导入，商品未关联文件或库存，不支持 Etsy，仅用模拟的商店响应试过

✓ 无界面切片（API）：Stellio 可以运行服务器上安装的 OrcaSlicer、PrusaSlicer 或 SuperSlicer 并保留 G-code（/api/slicer/… 路由，必要时加 xvfb-run）。未用真实 OrcaSlicer 验证（开发环境无法下载），仅用模拟程序测试；暂无「切片」界面。摄像头墙不在此版本中 两种模式：orcaslicer-headless 服务（第三方 Docker 容器，AGPL，通过 HTTP 调用）或本地程序。

✓ 树脂 .goo 文件：Stellio 可读取 .goo 文件（Elegoo、Anycubic Photon Mono）——参数（层数、层高、曝光、时长、体积、质量）、内置预览、层图像——并可存入 G-code 归档（标签 + 缩略图）。仅在一个真实文件上测试（Elegoo SatelLite，992 层）；.ctb、.prz 等其他树脂格式未读取，界面没有层查看器（可通过 API 获取单层图像）；「发送到切片软件」会用树脂软件打开 .goo（在 设置 › 切片软件 中选择，否则用检测到的第一个）——未用真实树脂软件测试

✓ 打印成本：导入 G-code 后，显示的时长改为 G-code 的时长（以前显示的是 3D 模型的时长，所以出现「离谱」的时间，而成本其实已经用了正确的值）；此时会隐藏切片设置和参考打印机；没有 G-code 时会提示导入 G-code（带直达按钮）以获得精确估算，导入后立即重新计算。已修复单个文件的窗口；项目的成本窗口未改动

✓ 3D 查看器：黑色模型（黑色耗材的 3MF 或很暗的颜色）不再是没有细节的剪影；显示时会略微提亮很暗的颜色并增加补光，细节清晰可见同时仍保持深色（不修改文件本身的颜色）。已用测试渲染验证；尚未用您的真实文件验证，资料库缩略图可能仍然偏暗

✓ 资料库：操作菜单新增“已发送到切片软件”按钮（在显示“发送到切片软件”时出现），可在不打开切片软件的情况下将文件标记为已发送；拆分到项目中的多盘 3MF，在其所有盘都已发送后，资料库中会显示为“已发送到切片软件”。“未发送到切片软件”无法撤销这个计算得出的状态，需要移除各个盘自身的发送记录。已通过自动测试，未用真实切片软件试过

✓ 客户报价：门户的付款说明（IBAN、参考号等）现在在设置中加密保存（已有的明文会在首次读取时加密）；通过电子邮件发送报价时，除报价 PDF 外还可添加附件（最多 5 个文件，总计 15 MB，拒绝可执行文件）。加密保护的是设置文件，无法防范在同一台机器上拥有应用密钥的人；发票的“付款条款”字段（自由文本）未加密。已通过自动测试，未实际通过 SMTP 发送测试

✓ “下载”窗口：新增“安装浏览器扩展”按钮（Chrome、Edge、Firefox）。它会创建仅限文件、具有写入权限的访问令牌（扩展之前的令牌会被替换，不会不断累积），准备好已设置 Stellio 地址和该令牌的扩展文件夹，然后在运行 Stellio 的电脑上打开该文件夹和浏览器的扩展页面。在其他设备上，按钮会提供需解压的 .zip。限制：浏览器禁止在商店之外静默安装扩展，因此仍需您自己点击一次（“加载已解压的扩展程序”/“临时载入附加组件”）。已通过服务器测试验证（令牌、文件夹、zip）；未在真实的 Chrome/Edge/Firefox 中试过打开浏览器和加载扩展

✓ 二维码标签（手动库存的线材盘和配件）：按钮现在会在应用内打开窗口，而不是打开浏览器页面（后者在 Windows 上显示“无法通过浏览器访问 Stellio”）。每个标签的文字都可编辑，可勾选要打印的标签，并选择尺寸（50×30、40×30、62×29、70×40、100×50 毫米）、份数，以及“卷纸”（每页一张、尺寸精确，适用于小型标签打印机）或“A4 纸张”。二维码中编码的地址可修改（以便手机打开）。限制：仅在测试浏览器中验证，未使用真实标签打印机；打印机驱动需支持所选尺寸

✓ 浏览器扩展：使用 Stellio 图标（取代拼图图标），在 Firefox 中直接放入工具栏（Chrome 和 Edge 需要自行固定图标），并修复 Windows 上的“无法连接 Stellio”：浏览器在发送前进行的 CORS 检查曾被拒绝；现在仅对扩展且仅对公共 API 接受。未在真实浏览器中试过

✓ 浏览器扩展：扩展在 Chrome、Edge 或 Firefox 商店上架后，“安装浏览器扩展”按钮会在所选浏览器中打开其页面，并显示需粘贴到扩展设置中的地址和令牌（一键复制）；“从文件夹手动安装”仍可使用。在 browser-extension/store-links.json 中填入页面地址之前，按钮仍使用从文件夹安装的方式。尚未用真实商店试过（扩展审核中）

✓ 浏览器扩展：扩展一经使用，“下载”窗口中的安装面板会自动关闭（并有消息提示），新增的“设置 › 浏览器扩展”部分可查看状态（等待中 / 已连接、最近使用）、已遮盖的地址和令牌（点击眼睛显示，带“复制”按钮），并提供“生成新令牌”和“撤销”。扩展现在会在保存设置时测试连接（这部分要等商店发布下一个版本后才生效；在此之前面板会在首次发送时关闭）。令牌以明文保存在 Stellio 的数据文件夹中，以便再次显示。未在真实浏览器中试过

✓ “下载”窗口：扩展发来的链接会自动出现，无需关闭再重新打开窗口；所有收到的链接都列在一个可滚动区域中（约可见 3.5 行），每条都有“取消”（叉号）按钮，可不下载直接移除。浏览器扩展：修复 Chrome/Edge 上设置丢失的问题（浏览器的权限弹窗在保存前就关闭了扩展）；此修复将随商店发布的下一个版本生效。未在真实浏览器中试过

✓ “下载”窗口：“下载”按钮（侧边栏和底部栏）上的角标显示扩展发来的待处理链接数量；它会自动更新（每 5 秒一次，回到 Stellio 时立即更新），已打开窗口中的列表每 1.5 秒刷新一次

✓ Proxmox LXC 安装：默认内存改为 4 GB（原 2 GB 对大型库偏紧）。在 Proxmox 中增加容器内存后，看门狗（每隔几分钟或下次更新时）会自动重新计算 Stellio 服务的内存上限，手动设置的值不会被改动。限制：仅用模拟的 /proc/meminfo 测试，未在真实 Proxmox 上验证

✓ 浏览器扩展（从文件夹安装）：面板现在同时显示地址和令牌，并带“复制”按钮，若浏览器未读取预设（Chrome 中有反馈），可手动粘贴到扩展的设置中。限制：未能复现 Chrome 下的确切原因；请确认加载的是面板中显示的文件夹

✓ 在 Chrome 中点击“安装浏览器扩展”按钮：现在会打开 Chrome 网上应用店中的扩展页面（1.3.2 版），并显示可粘贴到其设置中的地址和令牌。“从文件夹手动安装”仍可使用。限制：商店中的 1.3.2 仍有旧问题（首次保存时设置丢失：请保存两次），直到 1.3.3 发布

✓ 切片软件：已将 Snapmaker Orca（U1、J1 等）加入列表（“默认切片软件”和“首选切片软件”设置）。在 Windows 和 macOS 上自动检测；在 Linux 上可在 PATH 中，或在 ~/Applications、~/.local/bin、~/Downloads、/opt 等位置检测 AppImage。已导入的 OrcaSlicer 配置也可用于它，并能识别其用户文件夹（Snapmaker_Orca）中的配置。同时修复了 Linux 下 OrcaSlicer 等程序因无“.exe”而无法识别、打印配置未被应用的问题。限制：Snapmaker Orca 的安装路径未在真实机器上验证；仍可手动选择

✓ 文件夹和文件选择器：当原生窗口不存在时（Linux、浏览器、容器），Stellio 现在会打开自带的资源管理器（主文件夹、/mnt、/media、可选显示隐藏文件夹、可多选 3D 文件），而不是没有任何提示的错误。它浏览运行 Stellio 的计算机上的文件夹，仅限非访客账户。限制：未在受影响的机器上看到 Ubuntu 下错误的确切原因；使用模拟的文件夹服务器测试，未在真实 Ubuntu 上验证

✓ 请求（建议与问题反馈）：可附加截图和短视频。在 Stellio 内：“截取窗口”（Stellio 的画面，无需授权）、“录制视频”录制 Stellio 窗口（浏览器会让你选择窗口；整个屏幕会被拒绝；最长 90 秒或 38 MB），或拖放/粘贴/选择文件。每张图片都会进入标注编辑器：箭头、矩形、椭圆、自由画线、文字、编号步骤、用于隐藏隐私信息的模糊、撤销（Ctrl+Z）。文件通过 Cloudflare 中继发送并托管在 GitHub（仓库 release 的附件，或可选的 R2，见 relay/GUIDE-CLOUDFLARE.md），再链接到请求中：任何拿到链接的人都能看到。缩略图上的 ⬇ 按钮可在电脑上保存一份副本。限制：中继尚未实际部署和测试；使用模拟屏幕流测试，未用真实截屏或真实 Chrome/Firefox/Edge；窗口截图是重绘页面（接近但不一定完全一致）；新增 html2canvas 1.4.1（MIT）

✓ 下载（MakerWorld、Printables、Thingiverse、Nexprint、Creality Cloud、Snapmaker Space）：当页面提供多个文件或配置文件时，Stellio 会先显示可勾选的列表，不再一次性全部下载（那样会产生重复文件）。同一文件有多种格式（3MF、STL、STEP…）时，默认只勾选最佳格式；MakerWorld 上只勾选第一个配置文件。网站提供大小时会显示大小。只下载已勾选的文件。已存在的文件不再被覆盖：Thingiverse、Printables、Nexprint 和 MakerWorld 的新文件会使用空闲名称（_2、_3…）。已指向某个 MakerWorld 配置文件（#profileId-…）的地址、文件直链或只有一个文件的页面会直接下载，不再询问。如果目标文件夹中已有同名文件，列表会标出（“文件夹中已存在”，默认不勾选），由您决定是否保留；新文件将以另一个名称（_2）保存。该提示也适用于文件直链。限制：Thingiverse 仅在连接账户后才列出（否则像以前一样下载完整压缩包）；已用模拟的网站响应测试，未在真实网站上测试；Nexprint、Creality Cloud 和 Snapmaker Space 未试过（列表基于现有代码构建）

✓ 回收站：仪表盘小部件现在在“打开回收站”旁边有“清空回收站”按钮（需确认，永久删除全部内容）

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ インターフェース：プロファイル選択の「すべて」を「Maker」「工房」と同じ本物のボタンにしました。カードのお気に入りの星は枠なし（星のみ）。フィルターボタンはサイドバーからライブラリのヘッダー（更新ボタンの隣）に移動しました

✓ ナビゲーション：トレーサビリティ、履歴、印刷済み、G-codeアーカイブは「追跡」に移動しました（以前は「印刷」）

✓ 管理・部品在庫：まず一覧から部品の種類（ノズル、ホットエンド、ビルドプレート、ベルト、ファン、ベアリング / ロッド、その他）を選ぶと、その種類に応じた項目（サイズ、材質、モデル、対応プリンターなど）が表示されます。制限：これらの詳細は部品名にまとめて保存され、属性別のフィルターはまだありません。Chromiumで確認済み、タッチ画面やモバイルでは未確認

✓ QRラベル：材料ページ（スプールごと）と 管理 › 部品在庫 に「QRラベル」ボタンを追加。印刷用ページは複数サイズ（50×30、40×30、62×29、70×40、100×50 mm）に対応し、QRを読み取ると Stellio の該当ページが開きます。実際のラベルプリンターでは未確認

✓ ブラウザ拡張「Stellio に送る」（browser-extension/ フォルダー、Chrome、Edge、Firefox）：ワンクリックでモデルのアドレスを受信箱に送り、ダウンロード画面に表示します。新ルート /api/v1/imports と MCP ツール2つ（リンクの一覧と送信）。実サイトでは未確認

✓ 管理 › オンライン注文：WooCommerce または Shopify の注文を（各1回）プロジェクトとして取り込みます。シークレットが画面に返されることはありません。制限：手動取り込み、商品はファイルや在庫と未連携、Etsy は非対応、模擬のショップ応答でのみ確認

✓ ヘッドレススライサー（API）：サーバーにインストールした OrcaSlicer、PrusaSlicer、SuperSlicer を起動して G-code を保持します（/api/slicer/… ルート、必要なら xvfb-run）。実際の OrcaSlicer では未検証（開発環境ではダウンロード不可）、模擬プログラムでテスト済み。「スライス」画面はまだありません。カメラウォールは今回含まれません 2つのモード：orcaslicer-headless サービス（サードパーティの Docker コンテナ、AGPL、HTTP で呼び出し）またはローカルプログラム。

✓ レジン .goo ファイル：Stellio は .goo ファイル（Elegoo、Anycubic Photon Mono）を読み取ります — 設定（層数、層の高さ、露光、時間、体積、質量）、内蔵プレビュー、層画像 — G-code アーカイブに保存できます（チップ＋サムネイル）。実ファイル1件のみでテスト（Elegoo SatelLite、992層）。.ctb、.prz などの他のレジン形式は読み取れず、画面に層ビューアはありません（層画像は API で取得可能）。「スライサーに送る」は .goo をレジン用ソフトで開きます（設定 › スライサーで選択、未設定なら最初に検出したもの）— 実際のレジン用ソフトでは未検証

✓ 印刷コスト：G-code をインポートした場合、表示される時間は G-code の時間になります（以前は 3D モデルの時間が表示され、コストは正しい時間を使っているのに「おかしな」時間に見えていました）。この場合、スライサー設定と基準プリンターは非表示になります。G-code がない場合は、正確な見積もりのためにインポートを促すメッセージ（ボタン付き）を表示し、インポート直後に再計算します。単一ファイルのウィンドウのみ修正、プロジェクトのコストウィンドウは変更なし

✓ 3D ビューア：黒いモデル（黒フィラメントの 3MF や非常に暗い色）がディテールのないシルエットにならなくなりました。非常に暗い色をわずかに持ち上げ、補助ライトを加えるため、暗さを保ったまま凹凸が見えます（ファイル自体の色は変更しません）。テスト描画で確認済み。実際のファイルやライブラリのサムネイルでは未確認で、サムネイルは暗いままの場合があります

✓ ライブラリ：操作メニューに「スライサーへ送信済み」ボタン（「スライサーへ送信」が表示されるときに表示）を追加。スライサーを開かずにファイルを送信済みにできます。また、プロジェクトに分割した複数プレートの3MFは、全プレートを送信するとライブラリで「スライサーへ送信済み」になります。「スライサー未送信」はこの計算された状態を解除しません（各プレート側の送信を取り消してください）。自動テスト済み、実際のスライサーでは未確認

✓ 顧客向け見積：ポータルの支払い案内（IBAN、参照番号など）を設定内で暗号化して保存するようにしました（既存の平文は初回読み込み時に暗号化）。見積のメール送信では、見積PDFに加えて添付ファイルを付けられます（5ファイル、合計15MBまで、実行ファイルは拒否）。暗号化は設定ファイルを守るもので、同じマシン上でアプリの鍵を持つ人には効きません。請求書の「支払条件」欄（自由記述）は暗号化されません。自動テスト済み、実際のSMTP送信は未確認

✓ 「ダウンロード」画面：新しい「ブラウザ拡張機能をインストール」ボタン（Chrome、Edge、Firefox）。ファイルに限定した書き込み用アクセストークンを作成し（拡張機能の以前のトークンは置き換えられ、増え続けません）、Stellio のアドレスとそのトークンを設定済みの拡張機能フォルダを用意して、Stellio を実行している PC でそのフォルダとブラウザの拡張機能ページを開きます。別の端末では、展開用の .zip を提供します。制限：ブラウザはストア外の拡張機能のサイレントインストールを禁止しているため、最後の1クリック（「パッケージ化されていない拡張機能を読み込む」/「一時的なアドオンを読み込む」）はご自身で行う必要があります。サーバーのテスト（トークン、フォルダ、zip）で確認済みで、実際の Chrome/Edge/Firefox でのブラウザ起動と読み込みは試していません

✓ QR ラベル（手動在庫のスプールとパーツ）：ボタンはブラウザのページ（Windows では「Stellio はブラウザからは利用できません」と表示されていました）ではなく、アプリ内のウィンドウを開くようになりました。各ラベルの文字は編集でき、印刷するラベルにチェックを入れ、サイズ（50×30、40×30、62×29、70×40、100×50 mm）、部数、「ロール」（正確なサイズで1ページ1ラベル、小型ラベルプリンター向け）または「A4 シート」を選べます。QR に埋め込むアドレスも変更できます（スマートフォンで開けるように）。制限：テスト用ブラウザで確認したもので、実際のラベルプリンターでは未確認です。プリンタードライバーが選んだサイズに対応している必要があります

✓ ブラウザ拡張機能：Stellio のアイコン（パズルのピースの代わり）を使用し、Firefox ではツールバーに直接配置します（Chrome と Edge ではアイコンを自分でピン留めする必要があります）。また Windows での「Stellio に接続できません」を修正：送信前にブラウザが行う CORS 確認が拒否されていましたが、拡張機能かつ公開 API に限って受け入れるようにしました。実際のブラウザでは未確認です

✓ ブラウザ拡張機能：拡張機能が Chrome・Edge・Firefox のストアで公開されると、「ブラウザ拡張機能をインストール」ボタンが選んだブラウザでそのページを開き、拡張機能の設定に貼り付けるアドレスとトークンを表示します（ワンクリックでコピー）。「フォルダから手動でインストール」も引き続き使えます。browser-extension/store-links.json にページのアドレスを設定するまでは、従来どおりフォルダからのインストールです。実際のストアでは未確認です（審査中）

✓ ブラウザ拡張機能：拡張機能が使われると、「ダウンロード」画面のインストールパネルが自動で閉じ（メッセージで通知）、新しい「設定 › ブラウザ拡張機能」で状態（待機中／接続済み、最終使用）、マスクされたアドレスとトークン（目のアイコンで表示、コピーボタン）を確認でき、「新しいトークンを生成」「無効化」も使えます。拡張機能は設定の保存時に接続テストを行うようになります（この部分はストアで公開される次のバージョンから。それまではパネルは最初の送信時に閉じます）。トークンは再表示できるよう Stellio のデータフォルダに平文で保存されます。実際のブラウザでは未確認です

✓ 「ダウンロード」画面：拡張機能から送られたリンクは、画面を閉じて開き直さなくても自動で表示されます。受信したリンクはすべてスクロール可能な領域（約3.5行が見える高さ）に並び、各リンクの「キャンセル」（×）ボタンでダウンロードせずに削除できます。ブラウザ拡張機能：Chrome/Edge で設定が失われる問題を修正（ブラウザの権限ダイアログが保存前に拡張機能を閉じていました）。この修正はストアで公開される次のバージョンで反映されます。実際のブラウザでは未確認です

✓ 「ダウンロード」画面：「ダウンロード」ボタン（サイドバーと下部バー）のバッジに、拡張機能から届いて待機中のリンク数を表示します。自動で更新され（5秒ごと、Stellio に戻ったときはすぐに）、開いている画面の一覧は1.5秒ごとに更新されます

✓ Proxmox LXC インストール：RAM の既定値を 4 GB に変更（2 GB では大きなライブラリに対して余裕がないため）。Proxmox でコンテナの RAM を増やすと、ウォッチドッグ（数分ごと、または次回の更新時）が Stellio サービスのメモリ上限を自動で再計算します。手動で設定した値はそのままです。制限：実際の Proxmox ではなく、模擬の /proc/meminfo でテスト

✓ ブラウザ拡張機能（フォルダからのインストール）：パネルにアドレスとトークンを「コピー」ボタン付きで表示するようにしました。ブラウザがプリセットを読み込まなかった場合（Chrome で報告）、拡張機能の設定に手動で貼り付けできます。制限：Chrome での正確な原因は再現できていません。パネルに表示されたフォルダを読み込んでいるかご確認ください

✓ Chrome で「ブラウザ拡張機能をインストール」ボタンを押すと、Chrome ウェブストアの拡張機能ページ（バージョン 1.3.2）が開き、設定に貼り付けるアドレスとトークンが表示されます。「フォルダから手動でインストール」も引き続き使えます。制限：ストアの 1.3.2 には旧来の不具合（最初の保存で設定が失われる：2回保存）が残り、1.3.3 の公開まで続きます

✓ スライサー：Snapmaker Orca（U1、J1 など）を一覧に追加しました（「既定のスライサー」「優先スライサー」の設定）。Windows と macOS では自動検出、Linux では PATH 内、または ~/Applications、~/.local/bin、~/Downloads、/opt などにある AppImage を検出します。インポート済みの OrcaSlicer プロファイルも利用でき、ユーザーフォルダ（Snapmaker_Orca）のプロファイルも検出されます。あわせて、Linux の OrcaSlicer などで「.exe」なしだとプログラムが認識されず印刷プロファイルが適用されない問題も修正しました。制限：Snapmaker Orca のインストール先は実機で確認できていません。手動選択は引き続き可能です

✓ フォルダ／ファイルの選択：ネイティブのウィンドウがない環境（Linux、ブラウザ、コンテナ）では、メッセージのないエラーではなく、Stellio 独自のエクスプローラー（ホームフォルダ、/mnt、/media、任意で隠しフォルダ、3D ファイルの複数選択）が開くようになりました。Stellio を実行しているコンピューターのフォルダを、ゲスト以外のアカウントで閲覧します。制限：Ubuntu でのエラーの正確な原因は該当マシンで確認できていません。模擬フォルダサーバーでテストしており、実際の Ubuntu では未確認です

✓ リクエスト（提案・不具合報告）：スクリーンショットと短い動画を添付できます。Stellio 内から「ウィンドウをキャプチャ」（Stellio の画像、許可不要）、「動画を録画」で Stellio のウィンドウを録画（ブラウザがウィンドウの選択を求め、画面全体は拒否されます。最大 90 秒または 38 MB）、またはファイルのドラッグ/貼り付け/選択。各画像は注釈エディタを通ります：矢印、四角形、楕円、フリーハンド、テキスト、番号付きステップ、個人情報を隠すぼかし、元に戻す（Ctrl+Z）。ファイルは Cloudflare リレー経由で送信され GitHub に保管され（リポジトリの release の添付ファイル、またはオプションの R2。relay/GUIDE-CLOUDFLARE.md 参照）、リクエストにリンクされるため、リンクを知る人なら誰でも閲覧できます。サムネイルの ⬇ ボタンでコンピュータにコピーを保存できます。制限：リレーは未デプロイ・実環境で未テスト、模擬の画面ストリームでテストしており実際のキャプチャや実際の Chrome/Firefox/Edge ではありません。ウィンドウのキャプチャはページを再描画します（近いが完全一致とは限りません）。html2canvas 1.4.1（MIT）を追加

✓ ダウンロード（MakerWorld、Printables、Thingiverse、Nexprint、Creality Cloud、Snapmaker Space）：ページに複数のファイルまたはプロファイルがある場合、すべてをダウンロードして重複ファイルができる代わりに、まずチェックリストを表示します。同じファイルが複数の形式（3MF、STL、STEP…）にある場合、既定では最適な形式だけがチェックされます（MakerWorld では最初のプロファイルのみ）。サイトがサイズを提供する場合は表示します。チェックしたファイルだけをダウンロードします。既存のファイルは上書きされなくなりました：Thingiverse、Printables、Nexprint、MakerWorld では新しいファイルに空き名（_2、_3…）が付きます。MakerWorld のプロファイルを指すアドレス（#profileId-…）、ファイルへの直接リンク、ファイルが1つだけのページは確認なしでダウンロードします。保存先フォルダに同名のファイルが既にある場合、リストに「フォルダに既にあります」と表示され（既定ではチェックなし）、残すかどうかを選べます。新しいファイルは別名（_2）で保存されます。この警告はファイルへの直接リンクにも適用されます。制限：Thingiverse は連携アカウントがある場合のみ一覧表示されます（ない場合は従来どおりアーカイブ全体）。模擬のサイト応答でテストしており、実サイトでは未確認。Nexprint、Creality Cloud、Snapmaker Space は未試験（既存コードから一覧を構築）

✓ ゴミ箱：ダッシュボードのウィジェットに「ゴミ箱を開く」と並んで「ゴミ箱を空にする」ボタンが追加されました（確認あり、すべて完全に削除）

</details>

