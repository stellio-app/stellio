CATEGORIES = [
    ('ia', 'Intelligence artificielle', 'Un assistant et quatre fournisseurs d\'IA au choix, dont un 100 % local.'),
    ('fichiers', 'Fichiers 3D et préparation', 'Réparer, convertir, fusionner, disposer et découper vos modèles.'),
    ('matiere', 'Matières et imprimantes', 'Résine, Spoolman, imprimantes USB, suivi caméra.'),
    ('atelier', 'Atelier et activité commerciale', 'Devis, factures, commandes, planning, stock de pièces.'),
    ('notif', 'Notifications et intégrations', 'Push, MQTT / Home Assistant, webhooks, résumés, Obico.'),
    ('partage', 'Partage et administration', 'Plusieurs instances Stellio, synchronisation, supervision.'),
    ('catalogue', 'Plugins du catalogue', 'Plugins officiels à installer depuis Plugins › Catalogue.'),
]

LICENSE_NOTE = "Code source ouvert, licence indiquée dans le dépôt du plugin."

PLUGINS = {

'ai-assistant': dict(
    cat='ia', kind='integre', icon='fa-wand-magic-sparkles',
    where="Outils › Assistant fabrication, assistant de bibliothèque, boutons « Suggérer des tags », recherche par photo, section Paramètres › Intelligence artificielle",
    summary="Active toutes les fonctions qui s'appuient sur l'IA : assistant de bibliothèque, assistant de fabrication, étiquettes et descriptions automatiques, correction du temps d'impression et recherche par photo.",
    needs="Il faut au moins un fournisseur d'IA activé : Ollama (local), ChatGPT, Gemini ou Claude (voir les pages correspondantes).",
    intro=[
        "Ce plugin regroupe quatre familles de fonctions. Sans lui, Stellio fonctionne normalement mais n'affiche plus aucune fonction d'IA ; la recherche classique reste disponible.",
    ],
    sections=[
        ('Assistant de bibliothèque', [
            "Vous posez une question en langage courant qui croise votre bibliothèque, vos imprimantes, vos matières et votre historique d'impression.",
            "L'IA ne touche jamais à la base de données. Elle choisit seulement, dans un catalogue fermé de requêtes prédéfinies, celle qui répond à votre question et avec quels paramètres. Sa réponse est ensuite validée : identifiant connu, paramètres bornés, imprimante vérifiée parmi celles de votre compte. Tout ce qui sort du schéma est écarté, et aucune requête ne modifie de donnée.",
            "Sans IA configurée, ou si elle échoue, un routeur à règles (mots-clés, noms d'imprimantes, de matières et de modèles) choisit à sa place.",
            "Le « meilleur réglage » est la meilleure combinaison version de modèle + profil de slicer, calculée sur vos propres impressions.",
        ]),
        ('Assistant de fabrication', [
            "Accessible dans Outils › Assistant fabrication. Il propose un diagnostic d'échecs, un choix de matière, les réglages qui ont fonctionné chez vous et des pièces voisines.",
            "Les analyses sont en lecture seule et calculées sur vos impressions : aucune donnée n'est inventée. Les pistes de correction affichées sont des conseils généraux d'impression 3D rattachés au motif d'échec que vous avez noté ; ce sont des pistes, pas un diagnostic certain.",
            "Avec moins de 3 impressions dans un groupe, aucune conclusion statistique n'est tirée.",
            "Les seules écritures possibles sont des propositions (par exemple poser une étiquette). Chacune doit être confirmée une par une.",
        ]),
        ('Étiquettes, descriptions et temps d\'impression', [
            "Suggestion d'étiquettes à partir du fichier, description d'un modèle, explication de l'orientation conseillée pour l'impression.",
            "Correction du temps d'impression : Stellio compare le temps annoncé par le slicer au temps réellement mesuré sur vos impressions précédentes et en déduit un facteur de correction, par imprimante et par profil quand c'est possible.",
        ]),
        ('Recherche par photo', [
            "Vous glissez, collez ou choisissez une photo, et Stellio retrouve les modèles ressemblants de votre bibliothèque.",
            "Cette fonction reste 100 % locale : elle exige Ollama (et pas un fournisseur en ligne) avec un modèle de vision, par exemple qwen2.5vl, llava ou gemma3.",
            "La bibliothèque doit d'abord être indexée (bouton « Indexer la bibliothèque »). L'indexation se met en pause quand vous utilisez Stellio ou que la machine est occupée ; une option permet d'aller plus vite en chargeant davantage le processeur.",
        ]),
    ],
    steps=[
        "Ouvrez Plugins › Plugins intégrés et activez « Assistant IA ». Redémarrez Stellio pour appliquer le changement.",
        "Activez au moins un fournisseur d'IA (par exemple « Ollama (IA locale) ») de la même façon.",
        "Ouvrez Paramètres › Intelligence artificielle, activez l'IA, choisissez le fournisseur et, pour un service en ligne, enregistrez votre clé API.",
        "Utilisez ensuite l'assistant depuis Outils › Assistant fabrication ou les boutons d'IA de la bibliothèque.",
    ],
    notes=[
        "Les clés API sont stockées chiffrées et ne sont jamais renvoyées au navigateur.",
        "Désactiver ce plugin retire les fonctions d'IA, jamais vos données.",
    ],
    related=['ai-ollama', 'ai-openai', 'ai-gemini', 'ai-anthropic'],
),

'ai-ollama': dict(
    cat='ia', kind='integre', icon='fa-server',
    where="Paramètres › Intelligence artificielle › Ollama",
    summary="Fournisseur d'IA local : les modèles tournent sur votre machine via Ollama et rien ne sort de chez vous.",
    needs="Ollama installé et lancé sur la machine (gratuit, Windows, Mac et Linux), et un modèle téléchargé.",
    intro=[
        "C'est le seul fournisseur compatible avec la recherche par photo, qui doit rester 100 % locale. Il sert aussi aux étiquettes automatiques, aux descriptions et au diagnostic S.O.S print.",
    ],
    sections=[
        ('Recommandation de modèle', [
            "Le bouton « Recommandation de modèle (selon mon matériel) » analyse votre machine (cœurs de processeur, mémoire, carte graphique et sa mémoire vidéo) et propose un modèle adapté.",
            "Si votre configuration ne permet que des modèles légers, Stellio le dit : les performances restent alors limitées. La recommandation indique aussi si le modèle sait analyser des photos.",
        ]),
        ('Installer Ollama pas à pas', [
            "Depuis Paramètres › Intelligence artificielle, le guide intégré (« Vous n'avez pas encore Ollama ? Suivez le guide ») détaille deux étapes : installer Ollama et lancer l'application une première fois, puis télécharger un modèle avec la commande affichée dans un terminal.",
            "Une fois le modèle téléchargé, cliquez sur « Tester » : il apparaît dans la liste.",
        ]),
    ],
    steps=[
        "Installez Ollama depuis le bouton « Télécharger Ollama » de Stellio puis lancez-le.",
        "Dans Plugins › Plugins intégrés, activez « Ollama (IA locale) » puis redémarrez Stellio.",
        "Dans Paramètres › Intelligence artificielle, choisissez « Ollama (local, 100 % privé) ».",
        "Cliquez sur « Tester la connexion », puis choisissez le modèle dans la liste.",
    ],
    settings=[
        ('Adresse du serveur', "Adresse d'Ollama (par défaut sur votre machine)."),
        ('Modèle', "Modèle utilisé pour les textes ; pour la recherche par photo, choisissez un modèle de vision."),
    ],
    notes=[
        "Les erreurs courantes affichées par Stellio : « Impossible de joindre Ollama » (Ollama n'est pas lancé ou l'adresse est fausse) et « Ollama ne répond pas (timeout) » (le modèle est trop lourd pour la machine).",
        "Une analyse peut prendre une à deux minutes sur une machine modeste.",
    ],
    related=['ai-assistant'],
),

'ai-openai': dict(
    cat='ia', kind='integre', icon='fa-comments', server=True,
    where="Paramètres › Intelligence artificielle › ChatGPT",
    summary="Fournisseur d'IA en ligne : ChatGPT (OpenAI). Vous utilisez votre propre clé API.",
    needs="Un compte OpenAI et une clé API. L'utilisation est facturée par OpenAI selon votre contrat.",
    intro=["Le plugin gère l'envoi de texte (et d'images en entrée) au service et la liste des modèles disponibles. Il s'enregistre auprès du « hub » de fournisseurs d'IA de Stellio quand il est activé."],
    sections=[('Vie privée', [
        "Contrairement à Ollama, ce fournisseur envoie vos requêtes à un service en ligne. Ne l'utilisez pas si vous ne voulez pas que des informations sur vos fichiers quittent votre machine.",
        "La clé API est enregistrée chiffrée et n'est jamais renvoyée au navigateur.",
        "La recherche par photo n'est pas disponible avec un fournisseur en ligne.",
    ])],
    steps=[
        "Activez « ChatGPT (OpenAI) » dans Plugins › Plugins intégrés et redémarrez Stellio.",
        "Dans Paramètres › Intelligence artificielle, choisissez ChatGPT.",
        "Collez votre clé API et choisissez le modèle.",
    ],
    related=['ai-assistant', 'ai-ollama'],
),

'ai-gemini': dict(
    cat='ia', kind='integre', icon='fa-gem', server=True,
    where="Paramètres › Intelligence artificielle › Gemini",
    summary="Fournisseur d'IA en ligne : Gemini (Google). Vous utilisez votre propre clé API.",
    needs="Une clé API Google AI. L'utilisation est facturée ou limitée selon votre offre Google.",
    intro=["Le plugin gère l'envoi de texte (et d'images en entrée) au service et la liste des modèles. Il s'enregistre auprès du « hub » de fournisseurs d'IA de Stellio quand il est activé."],
    sections=[('Vie privée', [
        "Ce fournisseur envoie vos requêtes à un service en ligne. Pour garder tout en local, utilisez Ollama.",
        "La clé API est enregistrée chiffrée et n'est jamais renvoyée au navigateur.",
        "La recherche par photo n'est pas disponible avec un fournisseur en ligne.",
    ])],
    steps=[
        "Activez « Gemini (Google) » dans Plugins › Plugins intégrés et redémarrez Stellio.",
        "Dans Paramètres › Intelligence artificielle, choisissez Gemini.",
        "Collez votre clé API et choisissez le modèle.",
    ],
    related=['ai-assistant', 'ai-ollama'],
),

'ai-anthropic': dict(
    cat='ia', kind='integre', icon='fa-feather', server=True,
    where="Paramètres › Intelligence artificielle › Claude",
    summary="Fournisseur d'IA en ligne : Claude (Anthropic). Vous utilisez votre propre clé API.",
    needs="Une clé API Anthropic. L'utilisation est facturée par Anthropic selon votre contrat.",
    intro=["Le plugin gère l'envoi de texte (et d'images en entrée) au service et la liste des modèles. Il s'enregistre auprès du « hub » de fournisseurs d'IA de Stellio quand il est activé."],
    sections=[('Vie privée', [
        "Ce fournisseur envoie vos requêtes à un service en ligne. Pour garder tout en local, utilisez Ollama.",
        "La clé API est enregistrée chiffrée et n'est jamais renvoyée au navigateur.",
        "La recherche par photo n'est pas disponible avec un fournisseur en ligne.",
    ])],
    steps=[
        "Activez « Claude (Anthropic) » dans Plugins › Plugins intégrés et redémarrez Stellio.",
        "Dans Paramètres › Intelligence artificielle, choisissez Claude.",
        "Collez votre clé API et choisissez le modèle.",
    ],
    related=['ai-assistant', 'ai-ollama'],
),

'file-tools': dict(
    cat='fichiers', kind='integre', icon='fa-screwdriver-wrench',
    where="Outils › Réparation, Outils › Convertisseur, et le bouton « Fusionner en 3MF » dans la sélection de la bibliothèque",
    summary="Réparation de maillage, convertisseur de formats 3D et fusion de plusieurs modèles en un seul 3MF.",
    intro=["Trois outils pour préparer vos fichiers avant le slicer. Aucun n'écrase l'original sans que vous le demandiez."],
    sections=[
        ('Réparation de maillage', [
            "La page Outils › Réparation liste les fichiers détectés comme non étanches (non-manifold) ou avec des trous géométriques. Le bouton « Analyser ces fichiers » lance l'analyse ; la progression indique le nombre de fichiers analysés et de problèmes détectés. Une limite par session évite de bloquer la machine, et un fichier trop long à analyser est signalé « délai dépassé ».",
            "Le résultat de la réparation est présenté avant/après : étanchéité (watertight) et nombre de triangles.",
            "Depuis la fiche d'un fichier, « Tenter une réparation » corrige les normales, les trous et les faces en double.",
        ]),
        ('Convertisseur de formats', [
            "Convertit vos fichiers STL, 3MF, OBJ, PLY, AMF et STEP vers STL, 3MF, OBJ, PLY, OFF ou GLB. STEP (.step) et STP (.stp) existent aussi comme formats de sortie ; le maillage y est écrit en solide à facettes, sans cylindres ni congés.",
            "Options : format d'entrée et de sortie, unité du fichier source (mm, cm, m, pouces, pieds), réparation automatique du maillage, suppression ou conservation de l'original. La conversion peut se faire en lot ; Stellio indique la réduction de taille obtenue.",
        ]),
        ('Fusion en 3MF', [
            "Sélectionnez au moins deux modèles dans la bibliothèque puis « Fusionner en 3MF ». Stellio crée un seul fichier 3MF : un seul plateau si tout tient dessus, sinon plusieurs plateaux (les pièces sont réparties automatiquement).",
            "Le fichier suit la structure « plateaux » des 3MF de Bambu Studio et OrcaSlicer. Un slicer sans notion de plateau (PrusaSlicer) affiche toutes les pièces.",
            "Vous choisissez le nom du fichier (par défaut dans le dossier du premier fichier), puis Stellio vous demande si les fichiers d'origine doivent être supprimés.",
        ]),
    ],
    steps=[
        "Dans Plugins › Plugins intégrés, vérifiez que « Outils de fichiers 3D » est actif (il l'est par défaut sur une installation neuve).",
        "Ouvrez Outils › Réparation ou Outils › Convertisseur.",
        "Pour fusionner : cochez plusieurs fichiers dans la bibliothèque puis cliquez sur « Fusionner en 3MF ».",
    ],
    related=['plate-studio', 'bigprint'],
),

'plate-studio': dict(
    cat='fichiers', kind='integre', icon='fa-table-cells-large',
    where="Outils › Plateau",
    summary="Dispose plusieurs pièces sur un ou plusieurs plateaux et exporte le résultat en 3MF.",
    intro=["L'atelier de plateau place automatiquement plusieurs modèles sur le plateau d'une imprimante, sur plusieurs plateaux si tout ne tient pas, et exporte un 3MF prêt pour le slicer."],
    sections=[
        ('Deux modes de disposition', [
            "« Forme » (par défaut) : Stellio imbrique la vraie empreinte de chaque pièce (projection du maillage sur le plateau, trous remplis). Chaque pièce est dessinée en cellules d'environ 1 mm, élargie d'une demi-marge, et placée à la première position libre parmi plusieurs rotations (pas de 90°, 45°, 30° ou 15° autour de l'axe vertical). Une pièce concave peut loger une petite pièce dans son creux ; les trous fermés (anneaux) restent inutilisés.",
            "« Boîte » : l'empreinte d'une pièce est sa boîte englobante, avec l'algorithme MaxRects (heuristique « meilleur côté court »), rotation de 90° facultative.",
        ]),
        ('Contrôles et sortie', [
            "Marge réglable entre les pièces. Une pièce plus haute que le volume d'impression est signalée, jamais tronquée.",
            "La sortie est une disposition JSON et un export 3MF : un objet par pièce, déjà tourné et positionné sur son plateau.",
        ]),
    ],
    steps=[
        "Activez « Atelier plateau » dans Plugins › Plugins intégrés si besoin.",
        "Ouvrez Outils › Plateau et choisissez l'imprimante pour connaître la taille du plateau.",
        "Ajoutez les modèles, réglez la marge et la rotation, puis lancez la disposition.",
        "Exportez en 3MF et ouvrez le fichier dans votre slicer.",
    ],
    notes=[
        "Limite assumée : l'empreinte est la projection vue de dessus. Il n'y a pas d'orientation automatique de la pièce à plat ni de pièces superposées en hauteur.",
        "Au-delà de 400 000 triangles, l'empreinte est l'enveloppe convexe de la pièce.",
    ],
    related=['file-tools', 'bigprint', 'catalogue-split-color'],
),

'bigprint': dict(
    cat='fichiers', kind='integre', icon='fa-up-right-and-down-left-from-center',
    where="Outils › BigPrint, et l'onglet BigPrint de la suite pour les projets",
    summary="Mise à l'échelle grandeur nature d'un modèle et découpe en pièces imprimables.",
    intro=[
        "BigPrint agrandit un modèle à la taille réelle voulue puis le découpe en pièces qui tiennent sur votre plateau, avec les éléments d'assemblage.",
        "Il intègre le moteur open source bigprint de Michael Christopher Stone (licence AGPL-3.0 ou ultérieure), copié tel quel. Stellio n'apporte que la « colle » : sessions par utilisateur, lecture d'un modèle de la bibliothèque (dossier local ou partage SMB) et copie des fichiers générés dans le dossier choisi.",
    ],
    sections=[('Fonctionnement', [
        "Le calcul tourne dans un processus séparé : il est annulable instantanément et un plantage de la bibliothèque native n'arrête pas Stellio.",
        "Les textes du moteur sont traduits par Stellio dans les huit langues de l'interface (réglages « Usage », résumé du calcul, journal, aperçu 3D). Un message inconnu est affiché tel quel : jamais d'erreur, jamais de texte perdu.",
        "Le rapport bigprint_report.md écrit à côté des pièces reste en anglais : c'est le document de référence du moteur.",
    ])],
    steps=[
        "Ouvrez Outils › BigPrint.",
        "Choisissez un modèle de votre bibliothèque et la taille finale souhaitée.",
        "Réglez l'usage et le plateau de l'imprimante, puis lancez le calcul.",
        "Récupérez les pièces et le rapport dans le dossier de destination.",
    ],
    related=['catalogue-mesh-cut', 'plate-studio'],
),

'resin': dict(
    cat='matiere', kind='integre', icon='fa-droplet',
    where="Matières › Résine, et la liste des imprimantes pour les modèles résine",
    summary="Inventaire de résine et suivi des imprimantes résine (Formlabs, Anycubic Photon, cartes Chitubox).",
    intro=["Le plugin ajoute un inventaire de flacons de résine, trois types d'imprimantes résine suivis en lecture seule, et une déduction automatique de la consommation."],
    sections=[
        ('Inventaire de flacons', [
            "Chaque flacon se saisit à la main : marque, nom, famille, couleur, volume, reste, prix, rangement et notes. Il n'y a pas de synchronisation avec l'imprimante. Le bouton « Utiliser » retire un volume en ml.",
        ]),
        ('Imprimantes résine suivies (lecture seule)', [
            "Formlabs (Form 3, 3L, 4) : via l'API web officielle de Formlabs. Le champ « Clé API » attend « client_id:client_secret » ; une configuration facultative « slug » désigne l'imprimante par numéro de série ou alias (par défaut la première). Pas d'envoi de fichier : Formlabs passe par PreForm.",
            "Anycubic Photon (anciens modèles Wi-Fi : Mono X, Mono X 6K, Mono SQ…) : commandes texte sur le port TCP 6000. Le format des réponses n'étant pas documenté publiquement, l'analyse est tolérante (état et fichier) et n'invente ni progression ni durée. Les Photon récents (M5s, M7…) utilisent un mode LAN MQTT signé qui n'est pas géré.",
            "Phrozen, Uniformation (GKtwo), Elegoo et autres cartes Chitubox en SDCP v3 : réutilise le code SDCP d'Elegoo.",
            "Stellio ne lance ni n'arrête jamais une impression résine.",
        ]),
        ('Consommation automatique', [
            "Chaque imprimante résine peut recevoir un « flacon actif ». Quand une impression se termine, Stellio retire du flacon actif le volume utilisé, jamais plus que ce qu'il reste, et garde une ligne d'historique annulable.",
            "Origine du volume, par ordre de confiance (la source est toujours enregistrée et affichée) : le fichier découpé .sl1 de PrusaSlicer présent dans la bibliothèque (champ usedMaterial, en ml) ; sinon un modèle de même nom (STL, 3MF, OBJ, PLY, OFF), dont le volume du maillage fermé est majoré pour les supports et les pertes (15 % par défaut, réglable), ce qui est une estimation signalée comme telle ; sinon rien n'est déduit et une notification le dit.",
            "Une impression échouée ne retire que la part déjà imprimée, et seulement si la progression est connue. Un même événement ne déduit jamais deux fois.",
        ]),
    ],
    steps=[
        "Activez « Résine » dans Plugins › Plugins intégrés (redémarrage de Stellio requis).",
        "Ajoutez vos flacons dans Matières › Résine.",
        "Ajoutez votre imprimante résine depuis la détection d'imprimantes ou la liste des imprimantes, puis choisissez son flacon actif.",
    ],
    related=['usb-printers'],
),

'spoolman': dict(
    cat='matiere', kind='integre', icon='fa-circle-nodes',
    where="Matières › Bobines (section Spoolman de l'inventaire des filaments)",
    summary="Ajoute la section Spoolman à l'inventaire des filaments : bobines lues sur votre serveur Spoolman et reste en grammes.",
    needs="Un serveur Spoolman sur votre réseau.",
    intro=["Spoolman est un gestionnaire de bobines auto-hébergé. Avec ce plugin, Stellio lit vos bobines Spoolman et affiche le poids restant de chacune dans l'inventaire des filaments."],
    sections=[('Fonctionnement', [
        "Stellio recherche automatiquement un serveur Spoolman sur le réseau local à la connexion et vous propose de l'ajouter. Vous pouvez aussi saisir l'adresse vous-même : entrez seulement l'IP, le port 7912 est ajouté automatiquement.",
        "Le cœur de Stellio garde l'assignation des bobines aux fichiers et leur historique. Sans ce plugin, aucune bobine Spoolman n'est lue et la section disparaît de l'interface ; les bobines manuelles, AMS et TigerTag continuent de fonctionner.",
        "Dans l'inventaire, la légende de couleur indique la source : bleu pour Spoolman, orange pour AMS, vert pour CFS, gris pour manuel. La compatibilité avec un fichier est signalée en vert (quantité suffisante), rouge (insuffisante) ou gris (poids inconnu).",
    ])],
    steps=[
        "Activez « Spoolman » dans Plugins › Plugins intégrés (redémarrage requis).",
        "Dans Paramètres, saisissez l'adresse de votre serveur Spoolman, ou acceptez la découverte automatique.",
        "Ouvrez Matières › Bobines : les bobines Spoolman apparaissent avec leur reste en grammes.",
    ],
    related=['catalogue-paint-stock'],
),

'usb-printers': dict(
    cat='matiere', kind='integre', icon='fa-usb', brands=True,
    where="Détection d'imprimantes, puis la liste des imprimantes",
    summary="Détecte les imprimantes branchées en USB à l'ordinateur qui fait tourner Stellio.",
    intro=["Stellio lit la liste des ports série (USB) de l'ordinateur et propose ceux qui ressemblent à une imprimante 3D dans « Détecter mes imprimantes ». Une imprimante ajoutée ainsi a le type « usb_serial » ; son adresse est le nom du port (COM3, /dev/ttyACM0, /dev/cu.usbmodem…)."],
    sections=[('Ce que le plugin fait, et ne fait pas', [
        "Il n'ouvre jamais le port : ouvrir une liaison série redémarre beaucoup de cartes (Arduino, Marlin) et interromprait une impression en cours. Il lit seulement la liste des ports du système.",
        "Aucune commande n'est envoyée, aucune impression n'est lancée ni arrêtée : c'est un suivi de présence (branchée ou absente). L'état de l'impression reste donc « inconnu » tant que l'imprimante est branchée.",
        "Détection : la bibliothèque pyserial si elle est installée, sinon un repli sans dépendance (/dev/ttyUSB*, /dev/ttyACM*, /dev/cu.usb* ; sous Windows, le registre HARDWARE\\DEVICEMAP\\SERIALCOMM).",
    ])],
    steps=[
        "Branchez l'imprimante en USB à l'ordinateur qui exécute Stellio.",
        "Ouvrez la détection d'imprimantes et choisissez le port proposé.",
        "L'imprimante apparaît dans la liste avec sa présence (branchée ou absente).",
    ],
    notes=["Modèles typiques : Marlin, Prusa, Creality. Si l'imprimante n'apparaît pas, vérifiez le câble et le pilote USB du système."],
    related=['resin'],
),

'timelapse': dict(
    cat='matiere', kind='integre', icon='fa-film',
    where="Impression › Timelapses, et l'option « Timelapse automatique » dans la fiche d'une imprimante",
    summary="Prend des images périodiques de la caméra pendant l'impression et les assemble en vidéo.",
    needs="Une imprimante avec caméra, et ffmpeg pour assembler la vidéo.",
    intro=["Pendant une impression, Stellio enregistre une image à intervalle régulier puis assemble l'ensemble en vidéo. La page Timelapses permet de lire, télécharger ou supprimer chaque vidéo."],
    sections=[('Détails', [
        "L'intervalle par défaut est d'une photo toutes les 30 secondes ; il se règle dans la page Timelapses.",
        "Si ffmpeg est introuvable, Stellio le signale et ne peut pas créer les vidéos : placez ffmpeg dans le dossier bin/ de Stellio.",
        "Un enregistrement en cours est indiqué avec le nombre d'images déjà prises.",
    ])],
    steps=[
        "Dans la fiche de l'imprimante, activez « Timelapse automatique ».",
        "Lancez une impression : l'enregistrement démarre tout seul.",
        "Retrouvez la vidéo dans Impression › Timelapses à la fin de l'impression.",
    ],
    related=['ai-assistant'],
),

'stellio-pro': dict(
    cat='atelier', kind='integre', icon='fa-briefcase',
    where="Devis et factures, Impression › Planning, Suivi › Gestion, Matières › Besoins matière, sections de Paramètres (devis, e-mail SMTP)",
    summary="Toute la partie commerciale et financière : clients, devis et portail de devis, factures, commandes et suivi, export comptable, tarif d'électricité, planning de production, besoins en matière et stock de pièces.",
    intro=["Stellio Pro ajoute les pages et boutons de gestion d'un petit atelier de fabrication : du premier devis jusqu'à la livraison et à la comptabilité. Désactivé, il retire ces pages sans effacer vos données."],
    sections=[
        ('Clients, devis et commandes', [
            "Carnet de clients avec import. Devis avec en-tête et mentions légales personnalisables (section « Devis : en-tête et mentions légales » de Paramètres). Commandes liées aux devis acceptés. L'envoi par e-mail utilise la section « E-mail (SMTP) » de Paramètres.",
        ]),
        ('Portail client des devis', [
            "Vous créez un lien public pour un devis. Votre client l'ouvre, consulte le devis (PDF), l'accepte ou le refuse. L'acceptation crée la tâche d'impression, comme le bouton « Accepté » de l'application, et vous prévient.",
            "Stellio ne traite aucun paiement : il affiche seulement le texte et le lien de paiement de l'acompte que vous avez saisis dans vos réglages. Les données publiques sont minimales : jamais de notes internes, de marge, de coût ni de prix unitaire.",
        ]),
        ('Suivi de commande pour le client', [
            "Une page de suivi publique avec un lien par commande, pour que votre client voie l'avancement sans compte.",
        ]),
        ('Export comptable', [
            "Un seul fichier ZIP par période, prêt à remettre au comptable : documents.csv (même format que l'export CSV existant), recapitulatif.csv (totaux par type et par mois), un dossier pdf/ avec les factures, factures d'acompte et avoirs (et les devis si demandé), et un LISEZMOI.txt.",
        ]),
        ('Tarif d\'électricité', [
            "Réglages : tarif heures pleines et heures creuses en €/kWh, plages d'heures creuses (par exemple 22:00-06:00 et 12:30-14:30), week-end entièrement en heures creuses, et rappel quand les heures creuses commencent alors que des tâches attendent.",
            "Stellio ne lance jamais une impression tout seul. Il calcule le coût réel d'une impression selon l'heure où elle tourne (la consommation est répartie à la minute entre heures creuses et pleines), indique le gain possible d'un départ en heures creuses et peut envoyer un rappel. Sans tarif activé, le prix unique de l'électricité reste utilisé.",
        ]),
        ('Planning de production', [
            "Pour chaque imprimante : file des commandes ouvertes, date de fin estimée de chacune, capacité disponible (heures par jour et jours travaillés, réglables par imprimante) comparée à la charge demandée, taux de respect des délais, alertes de surcharge et de retard prévisible. Coût, rendement et retards constatés sont aussi affichés.",
            "Règles : durée d'une commande = pièces restantes × durée par pièce (saisie sur la commande, sinon issue du chiffrage du devis). Une commande sans durée n'est pas planifiée mais signalée. Sur une imprimante, les commandes s'enchaînent : en cours d'abord, puis par date de livraison, puis par ancienneté. Les commandes sans imprimante sont placées à titre indicatif sur celle qui se libère le plus tôt.",
        ]),
        ('Besoins en matière', [
            "Ce que la file d'impression et les projets en cours demandent, par matière, face à votre stock : il manque tant de grammes, soit tant de bobines à commander. Lecture seule.",
            "Le poids d'un modèle vient, par ordre de fiabilité : de la moyenne réellement consommée sur ses impressions précédentes ; du poids annoncé par le slicer ou lu dans le G-code ; en dernier recours d'une estimation géométrique (volume × densité), signalée comme un ordre de grandeur.",
        ]),
        ('Stock de pièces finies', [
            "Chaque pièce a une quantité en stock, un seuil minimal et une quantité de réassort. Sous le seuil, Stellio vous prévient (notification et push) et, si « réassort automatique » est coché, crée une tâche d'impression. Quand cette tâche avance, les pièces terminées sont ajoutées au stock.",
        ]),
    ],
    steps=[
        "Activez « Stellio Pro » dans Plugins › Plugins intégrés (redémarrage requis).",
        "Renseignez votre en-tête de devis et, si besoin, l'e-mail SMTP dans Paramètres.",
        "Créez vos clients puis vos devis ; ouvrez Impression › Planning pour voir la charge des imprimantes.",
    ],
    notes=["Les montants et le coût d'énergie sont calculés d'après vos réglages : vérifiez les taux et mentions légales avant d'émettre un document officiel."],
    related=['digest', 'push-notify', 'webhooks'],
),

'digest': dict(
    cat='notif', kind='integre', icon='fa-bell',
    where="Paramètres (réglages du résumé périodique)",
    summary="Envoie un résumé quotidien ou hebdomadaire de l'atelier, par notification Stellio et par push.",
    intro=["Le résumé rassemble : tâches terminées, commandes en retard, énergie consommée, bobines presque vides (ou bientôt vides d'après les pesées), factures en retard, devis en attente ou acceptés par le client, pièces dont le stock est bas."],
    sections=[('Réglages', [
        "Activation, fréquence (quotidienne ou hebdomadaire), heure d'envoi et, pour l'hebdomadaire, jour de la semaine.",
        "Chaque résumé n'est envoyé qu'une seule fois par période.",
        "Il part comme notification Stellio et sur les canaux push déjà configurés (ntfy, Telegram, Discord, webhook).",
    ])],
    steps=[
        "Activez « Résumé périodique » dans Plugins › Plugins intégrés.",
        "Dans Paramètres, activez le résumé et choisissez fréquence et heure.",
        "Pour le recevoir sur le téléphone, configurez aussi le plugin Notifications push.",
    ],
    related=['push-notify', 'stellio-pro'],
),

'push-notify': dict(
    cat='notif', kind='integre', icon='fa-bell', server=True,
    where="Paramètres › Notifications push",
    summary="Alertes sur votre téléphone : ntfy, Telegram, Discord ou webhook générique.",
    intro=["Stellio envoie un message à votre service préféré quand une impression se termine ou échoue, qu'une maintenance est due ou qu'un stock est bas. Fonction de l'édition serveur."],
    sections=[
        ('Services pris en charge', [
            "ntfy (auto-hébergeable) : adresse du serveur, sujet (topic) et jeton d'accès facultatif.",
            "Telegram : jeton du bot et identifiant de conversation (chat_id).",
            "Discord : URL du webhook Discord.",
            "Webhook générique : une URL de votre choix.",
        ]),
        ('Événements', [
            "Au choix : impression terminée, échec d'impression, maintenance et séchage, stock bas et pièces.",
            "Le bouton « Envoyer un test » vérifie la configuration.",
        ]),
    ],
    steps=[
        "Activez « Notifications push » dans Plugins › Plugins intégrés puis redémarrez.",
        "Dans Paramètres › Notifications push, choisissez le service et renseignez ses champs.",
        "Cochez les événements à envoyer, enregistrez, puis cliquez sur « Envoyer un test ».",
    ],
    related=['digest', 'obico', 'webhooks'],
),

'mqtt': dict(
    cat='notif', kind='integre', icon='fa-house-signal', server=True,
    where="Paramètres › MQTT / Home Assistant",
    summary="Publie l'état des imprimantes, des bobines et de Stellio sur votre broker MQTT, avec découverte automatique Home Assistant.",
    intro=["Home Assistant détecte les entités automatiquement : une carte par imprimante, plus un appareil Stellio. Fonction de l'édition serveur."],
    sections=[
        ('Réglages', [
            "Adresse du broker et port (1883 par défaut, 8883 en TLS), utilisateur et mot de passe facultatifs, préfixe des topics (par défaut « stellio »).",
            "Connexion chiffrée (TLS), avec une option pour accepter un certificat auto-signé.",
            "Découverte automatique Home Assistant, avec le préfixe de découverte « homeassistant » par défaut.",
            "Intervalle de publication de 15 secondes par défaut (réglable de 5 à 300).",
            "Boutons « Tester la connexion » et « Enregistrer ». L'état connecté ou non est affiché.",
        ]),
        ('Topics publiés', [
            "<code>&lt;préfixe&gt;/printer/&lt;id&gt;/state</code> : état de chaque imprimante.",
            "<code>&lt;préfixe&gt;/printer/&lt;id&gt;/event</code> : événements d'impression.",
            "<code>&lt;préfixe&gt;/app/state</code> : état de l'application.",
            "<code>&lt;préfixe&gt;/status</code> : disponibilité (online/offline).",
            "Si la découverte est désactivée, Stellio affiche la liste des topics pour créer vous-même les capteurs.",
        ]),
    ],
    steps=[
        "Activez « MQTT / Home Assistant » dans Plugins › Plugins intégrés puis redémarrez.",
        "Dans Paramètres › MQTT / Home Assistant, saisissez l'adresse du broker et vos identifiants.",
        "Cliquez sur « Tester la connexion », puis activez MQTT et enregistrez.",
        "Dans Home Assistant, ouvrez MQTT › Appareils : les imprimantes et Stellio apparaissent.",
    ],
    related=['push-notify', 'webhooks'],
),

'webhooks': dict(
    cat='notif', kind='integre', icon='fa-diagram-project', server=True,
    where="Paramètres › Webhooks",
    summary="Envoie des événements signés (HMAC) à vos services : impression terminée ou échouée, commande en retard, imprimante surchargée.",
    intro=["Un webhook est une URL, une liste d'événements et un secret."],
    sections=[
        ('Signature', [
            "Chaque envoi est signé en HMAC-SHA256. L'en-tête <code>X-Stellio-Signature: t=&lt;horodatage&gt;,v1=&lt;hex&gt;</code> est calculé sur <code>&lt;horodatage&gt;.&lt;corps JSON&gt;</code>. Votre service doit vérifier la signature et la fraîcheur de l'horodatage pour se protéger du rejeu.",
            "Le secret (« whsec_… ») est affiché à la création, puis seulement lors d'une rotation.",
        ]),
        ('Fiabilité', [
            "Les envois passent par une file en base. Si votre service ne répond pas 2xx, Stellio réessaie avec un délai croissant : 30 s, 2 min, 10 min, 1 h, 6 h (6 essais au total).",
            "Un envoi encore en attente après 24 heures est abandonné : si le PC est éteint la nuit, Stellio n'envoie pas « impression terminée » avec un jour de retard.",
            "Journal des envois (statut, code HTTP, erreur, nombre d'essais), bouton « tester » et renvoi manuel.",
            "Aucune redirection n'est suivie.",
        ]),
    ],
    steps=[
        "Activez « Webhooks sortants » dans Plugins › Plugins intégrés puis redémarrez.",
        "Dans Paramètres › Webhooks, ajoutez l'URL et choisissez les événements.",
        "Copiez le secret affiché et configurez la vérification de signature côté destinataire.",
        "Envoyez un test et consultez le journal des envois.",
    ],
    related=['push-notify', 'mqtt'],
),

'obico': dict(
    cat='notif', kind='integre', icon='fa-eye',
    where="Paramètres (section Obico)",
    summary="Relaie dans Stellio les alertes d'échec d'impression détectées par Obico.",
    needs="Un serveur Obico (auto-hébergé) ou un compte obico.io.",
    intro=["Obico détecte les échecs d'impression par caméra (le « spaghetti »). Stellio interroge son API et, quand une impression en cours porte une alerte non acquittée, crée une notification « échec possible » et l'envoie par vos canaux push."],
    sections=[('Détails', [
        "Si Obico a mis l'impression en pause, le message le dit. Chaque alerte n'est annoncée qu'une fois.",
        "Stellio ne pilote pas l'imprimante : l'action (pause, annulation) reste celle d'Obico.",
        "Réglages : activation, adresse du serveur (par exemple http://192.168.1.50:3334), jeton d'API Obico (enregistré chiffré) et intervalle d'interrogation (de 20 à 600 secondes).",
    ])],
    steps=[
        "Activez « Obico » dans Plugins › Plugins intégrés.",
        "Dans Paramètres, saisissez l'adresse de votre serveur Obico et le jeton d'API.",
        "Activez l'intégration. Configurez aussi Notifications push pour recevoir l'alerte sur le téléphone.",
    ],
    related=['push-notify'],
),

'sharing': dict(
    cat='partage', kind='integre', icon='fa-share-nodes',
    where="Paramètres › Instances Stellio, Outils › Synchro, Communauté, bouton « Envoyer vers une instance Stellio »",
    summary="Liens d'état partageables, partage de profils de slicer, instances Stellio distantes, synchronisation de bibliothèques et paquets communautaires .stlpack.",
    intro=["Ce plugin sert à faire dialoguer plusieurs Stellio entre eux, sans serveur central. Les instances s'appairent avec une clé : celle que vous donnez à l'autre instance."],
    sections=[
        ('Instances distantes', [
            "Dans Paramètres › Instances Stellio, vous voyez votre clé locale (à communiquer à l'autre instance), puis vous ajoutez l'instance : nom, adresse (IP:port), clé locale de l'autre instance et dossier de réception facultatif. Le bouton « Tester la connexion » indique si elle est en ligne.",
            "Vous pouvez ensuite envoyer des fichiers avec « Envoyer vers une instance Stellio », et découvrir les instances du réseau local.",
        ]),
        ('Lien d\'état partageable', [
            "Un lien en lecture seule, sans compte, pour montrer l'état de votre atelier.",
        ]),
        ('Partage de profils de slicer', [
            "Envoie le fichier d'origine d'un profil à une instance appairée. À la réception, seuls les fichiers de profil sont acceptés (.json, .ini, .cfg, .orca_filament, .orca_printer, 2 Mo au plus) ; un profil déjà présent (même nom, même slicer) est ignoré. Rien n'est exécuté : le fichier est seulement analysé comme profil.",
        ]),
        ('Synchronisation de bibliothèques (édition serveur)', [
            "Deux dossiers, un local et un sur l'instance appairée, sont comparés fichier par fichier avec l'état du dernier accord. Cela permet de distinguer « modifié ici », « modifié là-bas » et « modifié des deux côtés » (conflit).",
            "Règles de sécurité : aucune suppression n'est jamais propagée (un fichier disparu d'un côté est seulement signalé). Aucun écrasement silencieux : en cas de conflit, la version perdante est conservée à côté sous « nom (conflit …).ext ». Tout commence par un plan en lecture seule ; l'application est une seconde étape confirmée qui refait le plan à neuf. Les écritures passent par un fichier temporaire vérifié par empreinte puis un remplacement atomique, et les chemins sont validés.",
            "Sens : « pull » (le distant alimente le local, le plus prudent), « push » ou « both ». Conflits : « newer » (le plus récent gagne, l'autre est gardé), « keep_both » (rien n'est écrasé) ou « skip » (signalé seulement). Empreintes SHA-256 jusqu'à 64 Mo ; au-delà, taille et date (signalé comme non vérifiable). Réservé à l'édition serveur des deux côtés.",
        ]),
        ('Communauté : paquets .stlpack', [
            "Un paquet est un zip : un manifeste (titre, auteur, licence obligatoire, description, liste des fichiers avec taille et empreinte) et les fichiers. À l'import, tout est vérifié : liste exacte des fichiers, empreintes, extensions autorisées, chemins sûrs, taille décompressée plafonnée, jamais d'écrasement. Rien n'est exécuté ni téléchargé tout seul.",
            "La « Communauté » est formée de vos instances appairées : un pair expose la liste de ses paquets visibles ; vous en récupérez un dans votre étagère puis vous l'importez quand vous le décidez. Le propriétaire modère : signalements, masquage, suppression ; au bout de 3 signalements, un paquet est masqué automatiquement.",
        ]),
    ],
    steps=[
        "Activez « Partage & synchro » dans Plugins › Plugins intégrés (redémarrage requis).",
        "Sur chaque instance, ouvrez Paramètres › Instances Stellio et notez la clé locale.",
        "Ajoutez l'autre instance avec son adresse et sa clé, puis testez la connexion.",
        "Utilisez ensuite l'envoi de fichiers, la synchronisation (Outils › Synchro) ou la Communauté.",
    ],
    related=['administration'],
),

'administration': dict(
    cat='partage', kind='integre', icon='fa-user-shield', default_on=True,
    where="Administration",
    summary="Page d'administration : comptes invités et rôles, équipes, sessions, journal d'audit, et supervision d'instances Stellio appairées depuis une instance principale.",
    intro=["Activé par défaut. Désactiver ce plugin retire la page ; les protections elles-mêmes (droits d'accès, sessions, journal d'audit) restent dans le cœur de Stellio et continuent de s'appliquer."],
    sections=[('Trois situations pour une instance', [
        "Autonome (par défaut) : contrôle total sur elle-même, rien ne change.",
        "Principale : elle a au moins une instance appairée qui a accepté sa supervision.",
        "Supervisée : elle a accepté la supervision d'une instance principale. Les comptes invités, leurs rôles, leurs permissions et les espaces d'équipe ne se modifient alors plus qu'à partir de la principale. Le propriétaire local garde la main sur tout le reste et peut quitter la supervision à tout moment.",
    ]),
    ('Confidentialité de la supervision', [
        "Le contenu local (bibliothèque, imprimantes, dossiers) reste local. L'instance principale n'en voit que des totaux, et seulement si le propriétaire de l'instance supervisée l'a explicitement permis à l'acceptation.",
        "L'appairage réutilise celui des instances distantes (clé d'appairage de l'autre instance). La supervision exige en plus l'acceptation du propriétaire de l'instance visée, qui reçoit un jeton propre à ce lien : seule son empreinte est conservée. Les commandes de la principale exigent la clé d'appairage et ce jeton.",
    ])],
    steps=[
        "Appairez d'abord les deux instances (voir le plugin Partage & synchro).",
        "Depuis la principale, ouvrez Administration et demandez la supervision de l'instance.",
        "Le propriétaire de l'autre instance accepte la demande (et choisit s'il autorise l'affichage de totaux).",
    ],
    related=['sharing'],
),

# ---- catalogue
'gcode-viewer': dict(
    cat='catalogue', kind='catalogue', icon='fa-layer-group', catalog_id='gcode-viewer',
    where="Plugins (barre de gauche) › G-code viewer",
    summary="Visionneuse 3D de G-code.",
    intro=["Ouvre un fichier G-code en 3D pour vérifier une tranche avant de lancer l'impression."],
    sections=[('Fonctions', [
        "Vue 3D : rotation, déplacement, zoom, vues Iso, Dessus, Face et Côté.",
        "Curseurs de plage de couches et curseur de mouvements avec lecture (de ×0,25 à ×16).",
        "Couleurs par type d'extrusion, par couche, par vitesse ou par débit.",
        "Déplacements, rétractions, plateau et axes activables ; la taille du plateau est reprise de vos imprimantes.",
        "Statistiques : couches, hauteur, zone, filament (m ≈ g) et durée estimée.",
    ])],
    steps=[
        "Plugins › Catalogue › G-code viewer › Installer, puis activez le plugin.",
        "Ouvrez-le depuis le menu Plugins de la barre de gauche.",
        "Choisissez un G-code et explorez les couches avec les curseurs.",
    ],
    notes=["Lecture seule : permissions « ui » et « api:read » uniquement, aucun accès réseau. Licence GNU AGPL v3."],
    related=['catalogue-mesh-cut'],
),

'hollow-drain': dict(
    cat='catalogue', kind='catalogue', icon='fa-circle-notch', catalog_id='hollow-drain',
    where="Plugins (barre de gauche) › Hollow & drain",
    summary="Évide un modèle 3MF ou STL à paroi constante et perce des trous de drainage et d'évent, avec bouchons à imprimer.",
    intro=["Pour économiser de la résine ou du filament, le plugin creuse l'intérieur d'un modèle, puis perce les trous qui permettent de le vider."],
    sections=[('Fonctions', [
        "Épaisseur de paroi au choix (jamais plus fine que demandé), petites poches ignorables, trois niveaux de qualité.",
        "Chaque poche séparée reçoit son trou de vidange (au point le plus bas) et un évent facultatif (au point le plus haut), placés là où le tunnel dans la paroi est le plus court. La vidange peut être en bas ou en haut pour un modèle imprimé à l'envers.",
        "Aperçu en coupe (WebGL) avec plan de section réglable, volume et matière économisée.",
        "Bouchons imprimables en option, avec jeu réglable, pour refermer les trous.",
        "Écrit un nouveau 3MF (modèle creux et bouchons) ou STL. Le fichier d'origine n'est jamais modifié.",
    ])],
    steps=[
        "Plugins › Catalogue › Hollow & drain › Installer, puis activez le plugin.",
        "Ouvrez-le depuis le menu Plugins et choisissez un modèle de votre bibliothèque.",
        "Réglez la paroi, la qualité et les trous, puis regardez l'aperçu en coupe.",
        "Générez le fichier : il est enregistré à côté de l'original.",
    ],
    notes=[
        "Plugin signé à code intégré : il ne s'installe que si sa signature est valide et que Stellio fait confiance à la clé.",
        "Les gros modèles passent en tâche de fond quand Stellio le permet. Utilise numpy, scipy, scikit-image et manifold3d, livrés avec Stellio.",
        "Permissions « ui », « api:read » et « api:write » (n'écrit que le nouveau fichier), aucun réseau.",
    ],
    related=['catalogue-mesh-cut'],
),

'mesh-cut': dict(
    cat='catalogue', kind='catalogue', icon='fa-scissors', catalog_id='mesh-cut', name_override='3D cutter',
    where="Plugins (barre de gauche) › 3D cutter",
    summary="Découpe un modèle 3MF ou STL en pièces qui tiennent sur le plateau, avec connecteurs et guide d'assemblage PDF.",
    intro=["Découpe un modèle avec un ou plusieurs plans pour qu'il tienne sur votre plateau."],
    sections=[('Fonctions', [
        "Aperçu WebGL avec une couleur de chaque côté du plan de coupe ; coupes automatiques selon la taille du plateau.",
        "Connecteurs entre les pièces : tenons, goujons, logements d'aimants ou aucun ; formes ronde, carrée ou croix ; jeu réglable.",
        "Pièces posées à plat sur leur face de coupe et rangées sur des plateaux.",
        "Guide d'assemblage au format PDF.",
        "Le fichier d'origine n'est jamais modifié.",
    "Découpe par zones : détachez une zone libre de la surface (régions cliquables ou contour tracé point par point qui suit les arêtes et les plis) en pièce séparée, avec jeu d'assemblage réglable (0 = sans jeu pour le multicolore), découpes successives avec annuler/rétablir, contrôle des pièces et 3MF à une couleur par pièce."])],
    steps=[
        "Plugins › Catalogue › 3D cutter › Installer, puis activez le plugin.",
        "Ouvrez-le depuis le menu Plugins et choisissez un modèle.",
        "Posez les plans de coupe (ou laissez le calcul automatique les placer) et choisissez les connecteurs.",
        "Générez les pièces et le guide d'assemblage PDF.",
    ],
    notes=[
        "Plugin signé à code intégré : installation seulement si la signature est valide et la clé de confiance connue (Stellio 1.2.0 ou plus). Les découpes lourdes passent en tâche de fond avec Stellio 1.2.2 ou plus.",
        "Permissions « ui », « api:read » et « api:write » (n'écrit que les nouveaux fichiers), aucun réseau.",
    ],
    related=['bigprint', 'catalogue-hollow-drain'],
),

'paint-stock': dict(
    cat='catalogue', kind='catalogue', icon='fa-paintbrush', catalog_id='paint-stock', name_override='Filament painter',
    where="Plugins (barre de gauche) › Filament painter",
    summary="Peint un modèle 3MF/STL avec les couleurs des bobines de votre stock et crée un 3MF multicolore.",
    intro=["Vous coloriez le modèle directement, avec les couleurs de vos vraies bobines, et le plugin produit un 3MF peint (une couleur = un filament) pour Bambu Studio ou OrcaSlicer."],
    sections=[('Fonctions', [
        "Outils : pinceau, pot de peinture, tout remplir, gomme, annuler et rétablir.",
        "Les couleurs viennent de votre stock : bobines manuelles, Spoolman, TigerTag.",
        "Peinture par face : peindre le dessus ne colore pas les côtés. Les grandes faces sont subdivisées pour pouvoir en peindre une partie.",
        "La part de chaque filament est affichée pendant la peinture.",
        "Le fichier d'origine n'est jamais modifié.",
        "Détection automatique des régions avec curseur de sensibilité et nombre de régions visé ; profils d'export : Orca / Bambu (16 filaments), Snapmaker Orca (4), PrusaSlicer (8).",
    ])],
    steps=[
        "Plugins › Catalogue › Filament painter › Installer, puis activez le plugin.",
        "Ouvrez-le depuis le menu Plugins et choisissez un modèle.",
        "Peignez avec les couleurs de votre stock.",
        "Enregistrez le 3MF peint et ouvrez-le dans votre slicer.",
    ],
    notes=["Plugin signé à code intégré (Stellio 1.2.0 ou plus). Permissions « ui », « api:read » et « api:write », aucun réseau."],
    related=['spoolman', 'catalogue-split-color'],
),

'split-color': dict(
    cat='catalogue', kind='catalogue', icon='fa-palette', catalog_id='split-color',
    where="Plugins (barre de gauche) › Split by color",
    summary="Sépare un modèle par couleur (3MF multicolore, un plateau par couleur) ou par région (3MF/STL coupé aux creux, aperçu 3D, graines au clic).",
    intro=["Deux onglets : « Par couleur » pour un 3MF multicolore de Bambu Studio ou OrcaSlicer, et « Par régions » pour n'importe quel 3MF ou STL, même d'une seule couleur."],
    sections=[
        ('Par couleur', [
            "Découpe un 3MF multicolore en un nouveau 3MF avec un plateau par couleur.",
            "Vous choisissez le 3MF dans votre bibliothèque, le dossier d'enregistrement et le nom du résultat.",
            "Regroupement des couleurs avec tolérance réglable ; la taille du plateau est prise en compte.",
            "Chaque morceau est réparé (trous refermés), posé sur le plateau et rangé près du centre ; chaque objet reçoit le filament de sa couleur.",
            "Option connecteurs d'emboîtement : un tenon sur la plus petite pièce et le trou correspondant, avec jeu réglable, dans celle qui la reçoit.",
            "Une analyse (aperçu) précède toute écriture ; le fichier d'origine n'est jamais modifié.",
        ]),
        ('Par régions', [
            "Remplace l'ancien plugin « Split by region ». Fonctionne avec tout 3MF ou STL.",
            "Aperçu 3D interactif. Les régions sont trouvées automatiquement, par pièce séparée ou à partir de graines que vous posez d'un clic sur le modèle ; un filament de votre stock par partie.",
            "Sortie : un 3MF peint (une pièce, une couleur par région) ou des plateaux (chaque région devient une pièce pleine avec une coupe plane).",
        ]),
    ],
    steps=[
        "Plugins › Catalogue › Split by color › Installer, puis activez le plugin.",
        "Ouvrez-le depuis le menu Plugins et choisissez l'onglet voulu.",
        "Choisissez le fichier, regardez l'analyse, réglez la tolérance ou les graines.",
        "Générez le résultat : un nouveau 3MF est écrit à côté de l'original.",
    ],
    notes=["Plugin signé à code intégré (Stellio 1.2.0 ou plus). Permissions « ui », « api:read » et « api:write », aucun réseau. Licence GNU AGPL v3."],
    related=['catalogue-paint-stock', 'plate-studio'],
),

'svg-print': dict(
    cat='catalogue', kind='catalogue', icon='fa-vector-square', catalog_id='svg-print', name_override='SVG to 3D',
    where="Plugins (barre de gauche) › SVG to 3D",
    summary='Transforme un dessin SVG en pièce imprimable : extrusion, plaque avec relief ou pochoir (STL / 3MF).',
    intro=["Transforme un dessin SVG en pièce 3D imprimable. S'ouvre depuis le menu **Plugins** de la barre de gauche."],
    sections=[('Fonctions', ['Trois types de pièce : extrusion (logos, lettres, formes), plaque + relief (plaque rectangulaire, ronde ou en contour, trou de suspension facultatif pour porte-clés) et pochoir (dessin découpé dans la plaque)', "La pièce garde la taille du SVG : vous ne choisissez que l'épaisseur", 'Miroir (tampon), traits convertis en formes, fond blanc ignoré, simplification et détail minimal', 'Aperçu 2D en direct avec la taille finale', 'Enregistre un fichier STL ou 3MF dans un dossier de votre bibliothèque : le dossier est à choisir (liste ou bouton Parcourir), et un nouveau dossier peut être créé depuis le plugin', "Le texte, les dégradés, les couleurs et les images intégrées du SVG ne sont pas convertis (convertissez d'abord le texte en chemins)", 'Image vers SVG : déposez une image PNG, JPG, WebP, BMP ou GIF, Stellio la vectorise localement (seuil automatique ou manuel, inversion, lissage, suppression des taches, largeur finale) avec aperçu en direct ; aucun réseau', "Porte-clés et fond : un anneau (diamètre extérieur et trou réglables) se place où l'on veut, au clic sur l'aperçu ou avec les boutons Haut / Bas / Gauche / Droite ; il se fond dans la pièce et son trou traverse tout. En extrusion, un fond d'épaisseur choisie peut être ajouté sous le dessin", 'Avec Stellio 1.3.7 ou plus, les SVG se choisissent dans la bibliothèque SVG (bouton « Choisir dans la bibliothèque SVG » ou « Ouvrir dans SVG to 3D » sur une carte de la bibliothèque)', 'Fond par pièce : avec « Contour par pièce », chaque pièce du dessin reçoit son propre fond, à sa forme', 'Anneau sur chaque pièce : quand le dessin compte plusieurs pièces, un anneau est ajouté à chacune, au même emplacement ; un anneau placé trop loin se recale contre la pièce la plus proche', "Gravure : en extrusion avec fond, le dessin peut être creusé dans le fond (profondeur réglable) au lieu d'être surélevé", '« Voir en 3D » : vue libre comme dans le visualiseur de Stellio (clic gauche pour tourner, clic droit pour déplacer, molette pour zoomer, double-clic pour recentrer) avec des boutons de vues (dessus, face, dos, côtés, dessous)'])],
    steps=['Plugins › Catalogue › SVG to 3D › Installer, puis activez-le.', 'Ouvrez-le depuis le menu Plugins.', "Choisissez un SVG, le type de pièce et l'épaisseur, puis enregistrez le STL ou le 3MF dans un dossier de votre bibliothèque."],
    notes=['Permissions `ui`, `api:read` et `api:write`, aucun accès réseau Licence : GNU AGPL v3.'],
    related=['catalogue-paint-stock', 'catalogue-hollow-drain'],
),
'fill-inlay': dict(
    cat='catalogue', kind='catalogue', icon='fa-fill-drip', catalog_id='fill-inlay', name_override='Fill & color',
    where='Plugins (barre de gauche) › Fill & color',
    summary="Bouche les creux d'un modèle 3MF ou STL avec une seconde pièce de la forme exacte du creux et enregistre un 3MF à deux couleurs.",
    intro=["Prend un modèle qui a des creux traversants (cadre, pochoir, badge, jeton…) et fabrique la pièce qui les remplit, dans une autre couleur. Le résultat est un seul objet à deux parties, « Cadre » et « Remplissage », que l'on peut copier dans le trancheur. S'ouvre depuis le menu **Plugins** de la barre de gauche."],
    sections=[('Fonctions', ['Choisissez un modèle 3MF ou STL par glisser-déposer ou dans la bibliothèque ; si le fichier contient plusieurs pièces différentes, une liste permet de choisir celle à traiter', "Les creux sont détectés sur une coupe du modèle (hauteur de coupe réglable) ; l'aperçu 2D montre le cadre et le remplissage, et une case à cocher par creux permet d'en laisser certains vides", 'Deux couleurs : cadre et remplissage, choisies parmi les bobines de votre stock de filament ou avec un sélecteur libre ; un bouton les inverse', 'Hauteur du cadre (le contour est étiré à la hauteur voulue), début du remplissage depuis le bas et épaisseur du remplissage : le remplissage peut dépasser au-dessus du cadre', "Anneau de porte-clés : à l'extérieur (anneau ajouté, collé au cadre, trou débouchant) ou trou percé dans l'objet (traverse le cadre et le remplissage) ; placé au clic sur l'aperçu, avec les boutons ou par coordonnées", 'Réglages avancés : hauteur de la coupe, jeu autour du remplissage, surface minimale des creux', '« Voir en 3D » : vue libre au clic, avec les deux couleurs', "Enregistre un 3MF dans un dossier de votre bibliothèque (à choisir dans la liste ou avec Parcourir ; un dossier peut être créé depuis le plugin). Le fichier d'origine n'est jamais modifié", "Le 3MF contient un seul objet à deux parties : le cadre prend le filament 1 et le remplissage le filament 2 ; copier l'objet dans le trancheur copie donc les deux"]), ('Limites', ['Une seule pièce unique est traitée à chaque passage : les copies présentes dans le fichier ne sont pas disposées, dupliquez la pièce dans le trancheur', 'Seuls les creux traversants à la hauteur de coupe choisie sont détectés', 'Les couleurs sont affectées aux extrudeurs 1 et 2 (3MF de type Bambu) : vérifiez-les dans votre trancheur', "Le trou percé dans l'objet demande la bibliothèque manifold3d, fournie avec Stellio ; si le perçage échoue, une erreur est affichée"])],
    steps=['Plugins › Catalogue › Fill & color › Installer, puis activez le plugin.', 'Ouvrez-le depuis le menu Plugins et choisissez un modèle.', "Réglez les couleurs, les hauteurs et, au besoin, l'anneau ou le trou ; contrôlez l'aperçu et la vue 3D.", 'Choisissez le dossier de destination et créez la pièce, puis ouvrez le 3MF dans votre trancheur.'],
    notes=['Permissions `ui`, `api:read` et `api:write`, aucun accès réseau. Licence : GNU AGPL v3.'],
    related=['catalogue-svg-print', 'catalogue-paint-stock'],
),
'bambu-convert': dict(
    cat='catalogue', kind='catalogue', icon='fa-right-left', catalog_id='bambu-convert', name_override='Bambu converter',
    where='Plugins (barre de gauche) › Bambu converter',
    summary='Convertit un projet 3MF Bambu Studio pour une autre imprimante multicolore (Snapmaker U1, Creality CFS, Anycubic ACE…).',
    intro=["Prend un projet 3MF enregistré avec Bambu Studio (non tranché) et écrit un nouveau 3MF nettoyé pour une autre imprimante multicolore : Snapmaker U1, Creality avec CFS (K1, K1C, K1 Max, K2 Pro, K2 Plus, Hi), Anycubic Kobra avec ACE, ou OrcaSlicer générique / plateau personnalisé. S'ouvre depuis le menu **Plugins** de la barre de gauche."],
    sections=[('Fonctions', ["Choisis un projet 3MF Bambu par glisser-déposer ou dans la bibliothèque ; le plugin affiche l'application et l'imprimante d'origine, le nombre d'objets et de plateaux, et les couleurs utilisées", "Choisis l'imprimante cible : taille du plateau et nombre d'emplacements couleur sont pré-remplis et modifiables", "L'aperçu montre chaque plateau sur le plateau cible (les objets qui ne tiennent pas sont en rouge)", 'Les objets sont recentrés sur le plateau cible ; les couleurs (couleurs des filaments et affectations par objet / par pièce) sont conservées ; les couleurs peintes sont gardées telles quelles', "Les données propres à Bambu sont retirées : images de plateau, infos de tranchage, données d'assemblage, fichiers de séquence et de coupe, auxiliaires", "Un fichier par plateau (ou seulement le plateau choisi), enregistré dans un dossier de ta bibliothèque (liste ou Parcourir, création de dossier possible depuis le plugin). Le fichier d'origine n'est jamais modifié"]), ('Limites', ['Fichiers tranchés : le G-code est retiré, il faut retrancher dans le logiciel cible', "Les couleurs au-delà du nombre d'emplacements de la cible sont ramenées sur la couleur la plus proche", 'Les modèles peints (peinture multicolore) sont conservés tels quels mais non vérifiés dans les trancheurs cibles', "Le résultat a été vérifié en le rechargeant, pas ouvert dans Snapmaker Orca, Creality Print ou Anycubic Slicer Next : dis-nous si l'un d'eux le refuse", "Les réglages propres à l'imprimante (profils, températures, vitesses) ne sont pas convertis : choisis le profil dans le logiciel cible"])],
    steps=['Plugins › Catalogue › Bambu converter › Installer, puis activez le plugin.', 'Ouvrez-le depuis le menu Plugins et choisissez un projet 3MF Bambu.', "Choisissez l'imprimante cible ; contrôlez l'aperçu des plateaux (objets en rouge = hors plateau).", 'Choisissez le dossier de destination et lancez la conversion, puis ouvrez le fichier dans le logiciel de la cible.'],
    notes=['Permissions `ui`, `api:read` et `api:write`, aucun accès réseau.'],
    related=['catalogue-fill-inlay', 'catalogue-svg-print'],
),
'color-lab': dict(
    cat='catalogue',
    kind='catalogue',
    icon='fa-flask',
    catalog_id='color-lab',
    name_override='Color lab',
    where='Plugins (barre de gauche) › Color lab',
    summary="Laboratoire de mélange de couleurs basé sur vos bobines : recettes, approche d'une couleur cible, communauté.",
    intro=["Mélangez les couleurs de vos propres bobines, trouvez la recette qui approche une couleur et partagez vos recettes avec la communauté. S'ouvre depuis le menu **Plugins** de la barre de gauche."],
    sections=[('Fonctions', ["Mon labo : jusqu'à 4 bobines, parts réglables au curseur, couleur obtenue en direct (même mélange que Filament painter), températures et note, enregistrement de la recette.", "Approcher une couleur : le labo cherche la meilleure recette (1 à 3 bobines, par pas de 5 %) avec les bobines que vous possédez et indique l'écart avec la cible ; une ligne donne aussi la meilleure recette possible avec des bobines courantes, même si vous ne les avez pas.", 'Au hasard : une couleur aléatoire réalisable, ou un mélange aléatoire de vos bobines.', 'Mes recettes : export et import en JSON, les recettes déjà présentes sont ignorées.', "Communauté : recettes partagées par d'autres makers (CC0). Chaque carte indique si vous possédez toutes les bobines du mélange ; filtres par famille de couleur, matière, nombre de bobines, réalisable avec votre stock ou vos propres parts, et tri par nom ou teinte.", "Partage sans compte GitHub : nom, marque, matière, couleur, mélange, températures, note et pseudo passent par un relais dédié et sont vérifiés avant d'apparaître sur le site des profils. Prix, quantités et emplacements ne sont jamais envoyés.", 'Retirer du site : une recette partagée peut être retirée à tout moment ; une clé secrète reste sur votre ordinateur.', 'Dans Filament painter, le panneau « Recettes Color lab » permet de peindre directement avec une recette.'])],
    steps=['Plugins › Catalogue › Color lab › Installer, puis activez le plugin.', 'Ouvrez-le depuis le menu Plugins : vos bobines du stock sont proposées automatiquement.', 'Réglez les parts, regardez la couleur obtenue, puis enregistrez la recette.', "Pour viser une couleur précise, utilisez « Approcher une couleur » ; pour vous inspirer, ouvrez l'onglet Communauté."],
    notes=['Plugin signé à code intégré. Permissions « ui », « api:read », « api:write » et « network » (réseau uniquement pour la liste communautaire et le partage). Licence GNU AGPL v3.', 'Les recettes partagées sont publiques et sous licence CC0 ; ne partagez rien que vous ne voulez pas rendre public.'],
    related=['catalogue-paint-stock', 'spoolman'],
),
'plugin-catalog': dict(
    cat='catalogue',
    kind='guide',
    icon='fa-store',
    where='Plugins (barre de gauche) › Catalogue',
    summary='Mini tutoriel : installer, activer, mettre à jour et retirer un plugin du catalogue.',
    intro=["Le catalogue regroupe les plugins officiels de Stellio, publiés sur GitHub et signés. Chaque plugin est téléchargé, vérifié puis installé depuis l'application, sans rien copier à la main."],
    sections=[('Comment ça marche', ["Chaque plugin est une archive signée : Stellio contrôle son empreinte SHA-256 et sa signature avant de l'installer, et refuse l'archive si l'un des deux ne correspond pas.", 'Un plugin du catalogue tourne dans Stellio avec uniquement les permissions affichées sur sa carte : « ui » (afficher sa page), « api:read » (lire la bibliothèque), « api:write » (écrire de nouveaux fichiers) et « network » (accès réseau, seulement si le plugin en a besoin).', 'Le catalogue est relu au lancement de Stellio. Un plugin déjà installé affiche une pastille quand une nouvelle version est disponible.']), ('Bon à savoir', ["Installer un plugin ne l'active pas : il faut ensuite l'activer, et certains demandent un redémarrage de Stellio (un bouton le propose).", "Désactiver ou désinstaller un plugin ne supprime jamais vos modèles ni les fichiers qu'il a créés.", "Chaque plugin a sa page de documentation ; le bouton « Documentation » de sa carte l'ouvre dans votre langue."])],
    steps=["Ouvrez Plugins › Catalogue : la liste des plugins officiels s'affiche avec leur description et leurs permissions.", "Cliquez sur Installer : Stellio télécharge l'archive et vérifie son empreinte et sa signature.", "Cliquez sur Activer et confirmez les permissions demandées ; redémarrez Stellio si le message l'indique.", 'Ouvrez le plugin depuis le menu Plugins de la barre de gauche.', 'Pour mettre à jour, cliquez sur Mettre à jour quand la pastille apparaît ; pour le retirer, désactivez-le puis désinstallez-le.'],
    notes=["Un plugin qui ne figure pas au catalogue ne peut être installé que s'il est fourni en archive signée avec une clé de confiance (Stellio 1.2.0 ou plus)."],
    related=['catalogue-color-lab', 'catalogue-mesh-cut'],
),
}
