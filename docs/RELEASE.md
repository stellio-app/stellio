## Stellio v1.3.3
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Plugins : les cartes des plugins installés et des plugins intégrés sont maintenant alignées (même hauteur, boutons en bas) ; la description est toujours affichée. Mesuré en test avec des données simulées : hauts et hauteurs identiques. Limite : l'alignement repose sur les sous-grilles CSS (navigateurs récents) ; sur un navigateur ancien les cartes restent en grille simple

✓ Plugins : un badge sur l'icône Plugins (barre de gauche) indique le nombre de mises à jour de plugins disponibles. Il se rafraîchit au démarrage puis toutes les 30 minutes. Limite : testé avec un catalogue simulé, pas encore contre de vraies mises à jour publiées sur GitHub

✓ Plugins : un bouton « Docs » sur chaque plugin officiel ouvre sa page dans la section Plugins de la documentation (https://stellio-app.com/docs/), dans la langue de l'interface. Limite : les pages ne s'ouvrent qu'une fois le site de documentation régénéré et mis en ligne

✓ Documentation : le site de documentation (tools/build_docs.py) a maintenant 2 parties, « Application » et « Plugins » : une page par plugin (20 intégrés et 5 du catalogue) et une vue d'ensemble, en 8 langues (fr, en, de, es, it, pt, ja, zh) avec captures d'écran, recherche et menu communs. Les textes sont rédigés d'après le code et les README. Limites : les captures viennent d'une instance de test avec des données simulées ; les écrans dépendant de matériel (caméras, imprimantes résine, Obico, courtier MQTT) ne sont pas capturés en réel ; les traductions n'ont pas été relues par des natifs

✓ TigerTag : la détection automatique de la session TigerTag Studio fonctionne maintenant sur Mac (~/Library/Application Support et Containers) et sur Linux (~/.config), au lieu de ne chercher que dans les dossiers Windows. Limite : corrigé d'après le fonctionnement de TigerTag Studio sous Windows et testé avec des dossiers simulés, pas sur un vrai Mac

✓ macOS et Linux : audit des fonctions pensées pour Windows. La détection automatique des profils de slicer lit maintenant les dossiers de configuration du Mac (~/Library/Application Support) et de Linux (~/.config), Ollama est retrouvé et démarré sur Mac (même quand Stellio est lancé depuis le Finder), la langue du Mac est reconnue au premier lancement, et les textes du démarrage automatique ne parlent plus que de Windows. Limite : vérifié avec des dossiers simulés, pas sur un vrai Mac

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Plugins: the cards of installed and built-in plugins are now aligned (same height, buttons at the bottom) and the description is always shown. Measured in a test with simulated data: identical tops and heights. Limit: alignment relies on CSS subgrid (recent browsers); older browsers keep a plain grid

✓ Plugins: a badge on the Plugins icon (left bar) shows the number of available plugin updates. It refreshes at startup then every 30 minutes. Limit: tested with a simulated catalog, not yet against real updates published on GitHub

✓ Plugins: a "Docs" button on each official plugin opens its page in the Plugins section of the documentation (https://stellio-app.com/docs/), in the interface language. Limit: pages only open once the documentation site is regenerated and uploaded

✓ Documentation: the documentation site (tools/build_docs.py) now has 2 parts, "Application" and "Plugins": one page per plugin (20 built-in and 5 catalog) plus an overview, in 8 languages (fr, en, de, es, it, pt, ja, zh) with screenshots and a shared menu and search. Texts are written from the code and READMEs. Limits: screenshots come from a test instance with simulated data; screens that depend on hardware (cameras, resin printers, Obico, MQTT broker) are not captured live; translations have not been reviewed by native speakers

✓ TigerTag: automatic detection of the TigerTag Studio session now works on Mac (~/Library/Application Support and Containers) and Linux (~/.config), instead of only searching Windows folders. Limit: fixed from how TigerTag Studio works on Windows and tested with simulated folders, not on a real Mac

✓ macOS and Linux: audit of features built with Windows in mind. Automatic slicer profile detection now reads the Mac (~/Library/Application Support) and Linux (~/.config) configuration folders, Ollama is found and started on Mac (even when Stellio is launched from the Finder), the Mac language is recognised at first launch, and the startup texts no longer mention only Windows. Limit: checked with simulated folders, not on a real Mac

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Plugins: Die Karten der installierten und integrierten Plugins sind jetzt ausgerichtet (gleiche Höhe, Schaltflächen unten) und die Beschreibung wird immer angezeigt. Im Test mit simulierten Daten gemessen: identische Oberkanten und Höhen. Einschränkung: Die Ausrichtung nutzt CSS-Subgrid (aktuelle Browser); ältere Browser behalten ein einfaches Raster

✓ Plugins: Ein Badge am Plugins-Symbol (linke Leiste) zeigt die Anzahl verfügbarer Plugin-Updates. Es wird beim Start und danach alle 30 Minuten aktualisiert. Einschränkung: mit einem simulierten Katalog getestet, noch nicht mit echten auf GitHub veröffentlichten Updates

✓ Plugins: Eine Schaltfläche „Docs“ bei jedem offiziellen Plugin öffnet dessen Seite im Bereich Plugins der Dokumentation (https://stellio-app.com/docs/) in der Sprache der Oberfläche. Einschränkung: Die Seiten öffnen sich erst, wenn die Dokumentationsseite neu erzeugt und hochgeladen ist

✓ Dokumentation: Die Dokumentationsseite (tools/build_docs.py) hat jetzt 2 Teile, „Anwendung“ und „Plugins“: eine Seite pro Plugin (20 integrierte und 5 aus dem Katalog) plus Übersicht, in 8 Sprachen (fr, en, de, es, it, pt, ja, zh) mit Screenshots sowie gemeinsamem Menü und gemeinsamer Suche. Die Texte stammen aus Code und READMEs. Einschränkungen: Die Screenshots stammen aus einer Testinstanz mit simulierten Daten; hardwareabhängige Ansichten (Kameras, Resin-Drucker, Obico, MQTT-Broker) sind nicht live aufgenommen; die Übersetzungen wurden nicht von Muttersprachlern geprüft

✓ TigerTag: Die automatische Erkennung der TigerTag-Studio-Sitzung funktioniert jetzt auf dem Mac (~/Library/Application Support und Containers) und unter Linux (~/.config), statt nur Windows-Ordner zu durchsuchen. Einschränkung: nach der Funktionsweise von TigerTag Studio unter Windows korrigiert und mit simulierten Ordnern getestet, nicht auf einem echten Mac

✓ macOS und Linux: Überprüfung der auf Windows ausgelegten Funktionen. Die automatische Erkennung von Slicer-Profilen liest jetzt die Konfigurationsordner von Mac (~/Library/Application Support) und Linux (~/.config), Ollama wird auf dem Mac gefunden und gestartet (auch wenn Stellio über den Finder gestartet wird), die Mac-Sprache wird beim ersten Start erkannt, und die Autostart-Texte erwähnen nicht mehr nur Windows. Einschränkung: mit simulierten Ordnern geprüft, nicht auf einem echten Mac

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Plugins: las tarjetas de los plugins instalados e integrados ahora están alineadas (misma altura, botones abajo) y la descripción siempre se muestra. Medido en una prueba con datos simulados: partes superiores y alturas idénticas. Límite: la alineación usa subgrid de CSS (navegadores recientes); los antiguos mantienen una cuadrícula simple

✓ Plugins: una insignia en el icono Plugins (barra izquierda) indica el número de actualizaciones de plugins disponibles. Se actualiza al iniciar y después cada 30 minutos. Límite: probado con un catálogo simulado, aún no con actualizaciones reales publicadas en GitHub

✓ Plugins: un botón «Docs» en cada plugin oficial abre su página en la sección Plugins de la documentación (https://stellio-app.com/docs/), en el idioma de la interfaz. Límite: las páginas solo se abren cuando el sitio de documentación se regenera y se sube

✓ Documentación: el sitio de documentación (tools/build_docs.py) tiene ahora 2 partes, «Aplicación» y «Plugins»: una página por plugin (20 integrados y 5 del catálogo) más un resumen, en 8 idiomas (fr, en, de, es, it, pt, ja, zh) con capturas de pantalla, menú y búsqueda comunes. Los textos se redactaron a partir del código y los README. Límites: las capturas proceden de una instancia de prueba con datos simulados; las pantallas que dependen de hardware (cámaras, impresoras de resina, Obico, broker MQTT) no se capturaron en real; las traducciones no las han revisado hablantes nativos

✓ TigerTag: la detección automática de la sesión de TigerTag Studio funciona ahora en Mac (~/Library/Application Support y Containers) y en Linux (~/.config), en lugar de buscar solo en las carpetas de Windows. Límite: corregido según el funcionamiento de TigerTag Studio en Windows y probado con carpetas simuladas, no en un Mac real

✓ macOS y Linux: revisión de las funciones pensadas para Windows. La detección automática de perfiles de slicer lee ahora las carpetas de configuración de Mac (~/Library/Application Support) y Linux (~/.config), Ollama se encuentra y se inicia en Mac (incluso si Stellio se abre desde el Finder), el idioma del Mac se reconoce en el primer arranque y los textos del inicio automático ya no mencionan solo Windows. Límite: comprobado con carpetas simuladas, no en un Mac real

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Plugins: os cartões dos plugins instalados e integrados estão agora alinhados (mesma altura, botões em baixo) e a descrição é sempre mostrada. Medido num teste com dados simulados: topos e alturas idênticos. Limite: o alinhamento usa subgrid de CSS (navegadores recentes); os antigos mantêm uma grelha simples

✓ Plugins: um selo no ícone Plugins (barra esquerda) indica o número de atualizações de plugins disponíveis. Atualiza-se no arranque e depois a cada 30 minutos. Limite: testado com um catálogo simulado, ainda não com atualizações reais publicadas no GitHub

✓ Plugins: um botão «Docs» em cada plugin oficial abre a sua página na secção Plugins da documentação (https://stellio-app.com/docs/), no idioma da interface. Limite: as páginas só abrem depois de o site da documentação ser regenerado e colocado online

✓ Documentação: o site da documentação (tools/build_docs.py) tem agora 2 partes, «Aplicação» e «Plugins»: uma página por plugin (20 integrados e 5 do catálogo) mais uma visão geral, em 8 idiomas (fr, en, de, es, it, pt, ja, zh) com capturas de ecrã, menu e pesquisa comuns. Os textos foram escritos a partir do código e dos README. Limites: as capturas vêm de uma instância de teste com dados simulados; os ecrãs que dependem de hardware (câmaras, impressoras de resina, Obico, broker MQTT) não foram capturados em real; as traduções não foram revistas por falantes nativos

✓ TigerTag: a deteção automática da sessão do TigerTag Studio funciona agora no Mac (~/Library/Application Support e Containers) e no Linux (~/.config), em vez de procurar só nas pastas do Windows. Limite: corrigido com base no funcionamento do TigerTag Studio no Windows e testado com pastas simuladas, não num Mac real

✓ macOS e Linux: revisão das funções pensadas para o Windows. A deteção automática de perfis de slicer lê agora as pastas de configuração do Mac (~/Library/Application Support) e do Linux (~/.config), o Ollama é encontrado e iniciado no Mac (mesmo quando o Stellio é aberto a partir do Finder), o idioma do Mac é reconhecido no primeiro arranque e os textos do arranque automático já não falam só do Windows. Limite: verificado com pastas simuladas, não num Mac real

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Plugin: le schede dei plugin installati e integrati sono ora allineate (stessa altezza, pulsanti in basso) e la descrizione è sempre mostrata. Misurato in un test con dati simulati: parti superiori e altezze identiche. Limite: l'allineamento usa il subgrid CSS (browser recenti); i browser datati mantengono una griglia semplice

✓ Plugin: un badge sull'icona Plugins (barra a sinistra) indica il numero di aggiornamenti di plugin disponibili. Si aggiorna all'avvio e poi ogni 30 minuti. Limite: provato con un catalogo simulato, non ancora con veri aggiornamenti pubblicati su GitHub

✓ Plugin: un pulsante «Docs» su ogni plugin ufficiale apre la sua pagina nella sezione Plugin della documentazione (https://stellio-app.com/docs/), nella lingua dell'interfaccia. Limite: le pagine si aprono solo dopo aver rigenerato e caricato il sito della documentazione

✓ Documentazione: il sito della documentazione (tools/build_docs.py) ha ora 2 parti, «Applicazione» e «Plugin»: una pagina per plugin (20 integrati e 5 del catalogo) più una panoramica, in 8 lingue (fr, en, de, es, it, pt, ja, zh) con schermate, menu e ricerca comuni. I testi sono scritti a partire dal codice e dai README. Limiti: le schermate provengono da un'istanza di prova con dati simulati; le schermate che dipendono dall'hardware (telecamere, stampanti a resina, Obico, broker MQTT) non sono catturate dal vivo; le traduzioni non sono state riviste da madrelingua

✓ TigerTag: il rilevamento automatico della sessione di TigerTag Studio ora funziona su Mac (~/Library/Application Support e Containers) e su Linux (~/.config), invece di cercare solo nelle cartelle di Windows. Limite: corretto in base al funzionamento di TigerTag Studio su Windows e testato con cartelle simulate, non su un Mac reale

✓ macOS e Linux: verifica delle funzioni pensate per Windows. Il rilevamento automatico dei profili degli slicer legge ora le cartelle di configurazione di Mac (~/Library/Application Support) e Linux (~/.config), Ollama viene trovato e avviato su Mac (anche quando Stellio è aperto dal Finder), la lingua del Mac è riconosciuta al primo avvio e i testi dell'avvio automatico non parlano più solo di Windows. Limite: verificato con cartelle simulate, non su un Mac reale

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 插件：已安装和内置插件的卡片现已对齐（高度一致，按钮置底），并始终显示说明。用模拟数据测试测得：顶部和高度一致。限制：对齐依赖 CSS subgrid（较新的浏览器）；旧浏览器保持普通网格

✓ 插件：左侧栏的“插件”图标上的徽章显示可用的插件更新数量。启动时刷新，之后每 30 分钟刷新一次。限制：仅用模拟目录测试，尚未用 GitHub 上真实发布的更新测试

✓ 插件：每个官方插件上的“Docs”按钮会以界面语言打开文档（https://stellio-app.com/docs/）插件部分中对应的页面。限制：需要重新生成并上传文档网站后页面才能打开

✓ 文档：文档网站（tools/build_docs.py）现在分为“应用”和“插件”两部分：每个插件一页（20 个内置、5 个目录插件）外加概览，提供 8 种语言（fr、en、de、es、it、pt、ja、zh）及截图，菜单和搜索共用。文字依据代码和 README 编写。限制：截图来自使用模拟数据的测试实例；依赖硬件的界面（摄像头、树脂打印机、Obico、MQTT 代理）没有实机截取；翻译未经母语者审校

✓ TigerTag：TigerTag Studio 会话的自动检测现在可在 Mac（~/Library/Application Support 和 Containers）和 Linux（~/.config）上使用，而不再只搜索 Windows 文件夹。限制：依据 TigerTag Studio 在 Windows 上的工作方式修复，并用模拟文件夹测试，未在真实 Mac 上验证

✓ macOS 和 Linux：检查了为 Windows 设计的功能。切片软件配置文件的自动检测现在会读取 Mac（~/Library/Application Support）和 Linux（~/.config）的配置文件夹；在 Mac 上即使从访达启动 Stellio 也能找到并启动 Ollama；首次启动时可识别 Mac 的语言；开机自启动的文字不再只提 Windows。限制：已用模拟文件夹验证，未在真实 Mac 上验证

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ プラグイン：インストール済みと内蔵プラグインのカードが揃うようになりました（高さを統一、ボタンは下部）。説明は常に表示されます。模擬データのテストで上端と高さが一致することを確認。制限：配置は CSS subgrid（新しいブラウザ）に依存し、古いブラウザでは通常のグリッドのままです

✓ プラグイン：左バーの「プラグイン」アイコンに、利用可能なプラグイン更新の数がバッジで表示されます。起動時に更新され、その後 30 分ごとに更新されます。制限：模擬カタログでテスト済みで、GitHub に公開された実際の更新ではまだ確認していません

✓ プラグイン：公式プラグインごとの「Docs」ボタンで、ドキュメント（https://stellio-app.com/docs/）のプラグインセクションにある該当ページが、画面の言語で開きます。制限：ドキュメントサイトを再生成してアップロードするまでページは開きません

✓ ドキュメント：ドキュメントサイト（tools/build_docs.py）が「アプリ」と「プラグイン」の 2 部構成になりました。プラグインごとに 1 ページ（内蔵 20、カタログ 5）と概要を、8 言語（fr、en、de、es、it、pt、ja、zh）でスクリーンショット付きで掲載し、メニューと検索は共通です。本文はコードと README に基づいています。制限：スクリーンショットは模擬データを使ったテスト用インスタンスのものです。ハードウェアに依存する画面（カメラ、レジンプリンター、Obico、MQTT ブローカー）は実機では撮影していません。翻訳はネイティブによる確認を受けていません

✓ TigerTag：TigerTag Studio のセッションの自動検出が、Windows のフォルダーだけでなく Mac（~/Library/Application Support と Containers）と Linux（~/.config）でも動作するようになりました。制限：Windows 版 TigerTag Studio の動作に基づく修正で、模擬フォルダーでテストしており、実際の Mac では未検証です

✓ macOS と Linux：Windows 向けに作られた機能を点検しました。スライサープロファイルの自動検出が Mac（~/Library/Application Support）と Linux（~/.config）の設定フォルダーを読み取るようになり、Mac では Finder から起動しても Ollama が見つかって起動し、初回起動時に Mac の言語が認識され、自動起動の文言が Windows だけを指さなくなりました。制限：模擬フォルダーで確認しており、実際の Mac では未検証です

</details>

## Stellio v1.3.2
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Performances (bibliothèques de plusieurs dizaines de milliers de fichiers) : le scan automatique ne réécrit plus toute la bibliothèque quand rien n'a changé, et les navigateurs ouverts ne retéléchargent plus la liste complète toutes les 5 minutes pour rien. Mesuré sur 50 000 fichiers de test : une réécriture de 16 Mo évitée à chaque scan, et la liste suivante restait 2,4× plus lente tant que le cache n'était pas relu (842 ms contre 352 ms). Limite : mesuré sur un disque de test, pas sur un vrai NAS ni un partage SMB

✓ Démarrage : le serveur est prêt environ 2× plus vite (mesuré : 1,6–1,9 s → 0,85 s, démarrage à chaud avec les fichiers déjà en cache disque ; l'écart est plus grand à froid). La bibliothèque 3D (trimesh) est chargée à la première utilisation au lieu du lancement, le rapport des 36 modules Python est produit en arrière-plan 10 s après le démarrage, et pour une installation à partir des sources la vérification complète des modules est mémorisée (refaite après toute installation de paquet, ou au bout d'une semaine). Limite : pas mesuré sur Windows ni sur la version empaquetée ; la première ouverture d'un modèle 3D ou d'une miniature peut durer 0,5 s de plus

✓ Téléchargements depuis MakerWorld, Printables, Thingiverse et les autres sites : la fenêtre de progression affichait « 0.0/0.0 Mo » pendant que le pourcentage montait ; elle affiche maintenant les Mo téléchargés et le total du fichier en cours (corrigé dans les 5 chemins de téléchargement ; vérifié par test sur la transmission des octets, pas sur un vrai téléchargement depuis ces sites)

✓ Conversion : nouveaux formats de sortie STEP (.step) et STP (.stp). Le maillage est écrit en solide à facettes (chaque triangle devient une face) : il s'ouvre dans les logiciels de CAO pour l'échange, la mesure ou l'impression, mais ne contient ni cylindres, ni congés, ni fonctions modifiables. Vérifié en relisant le fichier avec OpenCASCADE (volume et dimensions identiques) ; non testé dans FreeCAD, Fusion ou SolidWorks. Maximum 200 000 facettes (environ 140 Mo)

✓ Scan : le nombre de plateaux de chaque fichier 3MF est mémorisé tant que le fichier ne change pas (il était relu à chaque scan, une lecture réseau par fichier sur un partage SMB), et un seul accès disque par fichier au lieu de plusieurs. Mesuré sur 6 000 fichiers locaux : 0,05 s contre 0,40 s pour un scan sans changement. Non mesuré sur SMB

✓ Miniatures : la mise à jour du cache pendant la génération en masse est espacée selon son coût réel (de 2 s à 30 s), avec un dernier enregistrement garanti à la fin ; sur une petite bibliothèque rien ne change

✓ « Ajouté le » dans la fiche d'un fichier gardait la date du dernier scan au lieu de la vraie date d'ajout : un fichier déjà connu garde maintenant sa date (les fichiers déjà enregistrés repartent de leur dernier scan, pas de leur vraie date)

✓ Interface : la détection de nouveaux fichiers ne construit plus de chaînes géantes pour comparer les listes (comparaison directe, arrêtée à la première différence)

✓ Sécurité : les secrets enregistrés (mots de passe de comptes, clés API, jetons) sont maintenant chiffrés en AES-256-GCM, qui détecte toute altération (avant : AES-CFB sans authentification). Les anciens secrets restent lisibles et sont convertis au démarrage, après une copie de sécurité de la base (stellio.db.avant-gcm). Les mots de passe des comptes sont hachés avec scrypt ; les anciens hash restent acceptés et sont remplacés à la prochaine connexion. Attention : revenir à une version antérieure rend les secrets convertis illisibles (il faudrait les ressaisir ou restaurer la copie)

✓ Doublons géométriques : la recherche compare maintenant aussi la surface (deux formes de même volume et mêmes dimensions ne sont plus confondues), regroupe les fichiers beaucoup plus vite sur une grande bibliothèque et ne se limite plus aux 250 plus gros fichiers : les fichiers sont analysés par tranches ; s'il en reste, un message indique combien et il suffit de relancer la recherche (les analyses déjà faites sont conservées). Limite : la comparaison repose sur le volume, la surface et les dimensions triées, pas sur la topologie du maillage ; une pièce tournée à un angle quelconque (hors multiples de 90°) peut ne pas être reconnue

✓ Imprimantes Bambu Lab : les modèles récents A2L, H2D Pro, H3C et P3C sont ajoutés à la liste des modèles. Pour A2L, H3C et P3C, dont le protocole caméra n'est pas confirmé, Stellio essaie le flux RTSPS (port 322, ffmpeg requis) puis se replie sur le flux du port 6000 ; H2D Pro utilise le RTSPS comme les autres H2. L'avertissement de connexion explique aussi qu'il faut activer le « Mode développeur » (sous LAN Only Mode) sur les firmwares récents. Creality K3 (Klipper) : si le mode LAN ne répond pas, utiliser le type « Klipper (Moonraker) ». Limites : non testé sur ces imprimantes (aucune disponible) ; l'état détaillé des changeurs d'outil (H3C, P3C, K3) n'est pas lu, seuls la connexion, l'état général et la caméra sont couverts

✓ Bibliothèque : trois modes d'affichage au choix (grille, liste compacte, détails), mémorisés d'une visite à l'autre. Le tri par dossier présente des sections dépliables dans le style de « Mes likes », avec le nom du dossier seul, et leur état replié/déplié est mémorisé. La vue détaillée gagne les colonnes Temps, Imprimé (oui/non), Envoyé au slicer (oui/non), Date d'envoi, Date d'impression, Poids et Filament, avec un chevron sur chaque en-tête pour trier (les cases vides passent en dernier ; en tri par dossier, le tri s'applique à l'intérieur de chaque dossier). Temps, poids et filament viennent du G-code rattaché au fichier (le plus récent qui les contient), les dates de l'historique d'impression ; sans G-code les cases restent vides. L'aperçu au survol (dimensions, poids estimé) est remplacé par ces colonnes. Envoyer au slicer, déclarer envoyé/imprimé, retirer l'envoi, ajouter ou supprimer un G-code met la ligne à jour tout de suite, sans attendre un nouveau scan. Limite : vérifié dans un navigateur de test (Chromium) sur des données de test, pas sur une très grande bibliothèque réelle ni avec un vrai slicer ou le G-code de chaque slicer

✓ Installateur Windows : en installation « pour moi seulement » (sans droits administrateur), la création des raccourcis échouait avec « IPersistFile::Save a échoué ; code 0x80070005. Accès refusé » parce que les raccourcis étaient toujours placés dans les dossiers « tous les utilisateurs ». Ils suivent maintenant le mode choisi (menu Démarrer et Bureau de l'utilisateur en mode simple, communs en mode administrateur), et le dossier d'installation par défaut devient %LOCALAPPDATA%\Stellio-app en mode utilisateur simple (inchangé en mode administrateur). Pendant un scan, la pastille des miniatures n'affiche plus « 0/0 » : seul le nombre en attente est indiqué. Limite : correction non testée sur Windows (l'installateur n'a pas pu être compilé ici) ; si l'erreur persiste en mode administrateur, un antivirus ou l'« accès contrôlé aux dossiers » de Windows Defender peut bloquer l'écriture
</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Performance (libraries with tens of thousands of files): the automatic scan no longer rewrites the whole library when nothing changed, and open browsers no longer re-download the full list every 5 minutes for nothing. Measured on 50,000 test files: a 16 MB rewrite avoided on every scan, and the next list request stayed 2.4× slower until the cache was reloaded (842 ms vs 352 ms). Limit: measured on a test disk, not on a real NAS or SMB share

✓ Startup: the server is ready about 2× faster (measured: 1.6–1.9 s → 0.85 s, warm start with files already in the disk cache; the gap is larger on a cold start). The 3D library (trimesh) is loaded on first use instead of at launch, the report on the 36 Python modules is produced in the background 10 s after startup, and for a source install the full module check is remembered (redone after any package install, or after a week). Limit: not measured on Windows or on the packaged version; the first 3D model or thumbnail opened may take 0.5 s longer

✓ Downloads from MakerWorld, Printables, Thingiverse and the other sites: the progress window showed “0.0/0.0 MB” while the percentage went up; it now shows the MB downloaded and the total size of the current file (fixed in all 5 download paths; verified by test on how the bytes are passed on, not on a real download from those sites)

✓ Conversion: new STEP (.step) and STP (.stp) output formats. The mesh is written as a faceted solid (each triangle becomes a face): it opens in CAD software for exchange, measuring or printing, but contains no cylinders, fillets or editable features. Verified by re-reading the file with OpenCASCADE (same volume and dimensions); not tested in FreeCAD, Fusion or SolidWorks. Maximum 200,000 facets (about 140 MB)

✓ Scan: the plate count of each 3MF file is remembered until the file changes (it used to be re-read on every scan, one network read per file on an SMB share), and each file is hit once on disk instead of several times. Measured on 6,000 local files: 0.05 s vs 0.40 s for a scan with no change. Not measured on SMB

✓ Thumbnails: cache updates during bulk generation are now spaced by their real cost (2 s to 30 s), with a last save guaranteed at the end; nothing changes on a small library

✓ “Added on” in a file's sheet used to show the last scan date instead of the real date added: a known file now keeps its date (files already recorded start again from their last scan, not their real date)

✓ Interface: new-file detection no longer builds giant strings to compare lists (direct comparison, stopping at the first difference)

✓ Security: stored secrets (account passwords, API keys, tokens) are now encrypted with AES-256-GCM, which detects any tampering (before: AES-CFB without authentication). Existing secrets stay readable and are converted at startup, after a safety copy of the database (stellio.db.avant-gcm). Account passwords are hashed with scrypt; old hashes are still accepted and replaced at the next sign-in. Note: going back to an earlier version makes converted secrets unreadable (re-enter them or restore the copy)

✓ Geometric duplicates: the search now also compares surface area (two shapes with the same volume and dimensions are no longer confused), groups files much faster on a large library and is no longer limited to the 250 largest files: files are analysed in batches; if some remain, a message says how many and you just run the search again (analyses already done are kept). Limit: the comparison relies on volume, surface area and sorted dimensions, not on mesh topology; a part rotated by an arbitrary angle (not a multiple of 90°) may not be recognised

✓ Bambu Lab printers: the recent A2L, H2D Pro, H3C and P3C models are added to the model list. For A2L, H3C and P3C, whose camera protocol is unconfirmed, Stellio tries the RTSPS stream (port 322, ffmpeg required) and falls back to the port 6000 stream; H2D Pro uses RTSPS like the other H2 models. The connection warning also explains that “Developer Mode” (under LAN Only Mode) must be enabled on recent firmware. Creality K3 (Klipper): if LAN mode does not respond, use the “Klipper (Moonraker)” type. Limits: not tested on these printers (none available); the detailed state of the tool changers (H3C, P3C, K3) is not read, only the connection, general status and camera are covered

✓ Library: three display modes to choose from (grid, compact list, details), remembered between visits. Sorting by folder shows collapsible sections in the style of “My likes”, with the folder name only, and their collapsed/expanded state is remembered. The details view gains the columns Time, Printed (yes/no), Sent to slicer (yes/no), Sent on, Printed on, Weight and Filament, with a chevron on every header to sort (empty cells go last; when sorting by folder, the sort applies inside each folder). Time, weight and filament come from the G-code attached to the file (the most recent one that holds them), dates from the print history; without a G-code the cells stay empty. The hover preview (dimensions, estimated weight) is replaced by these columns. Sending to the slicer, marking sent/printed, removing the send, or adding/removing a G-code updates the row immediately, without waiting for a rescan. Limit: checked in a test browser (Chromium) on test data, not on a very large real library nor with a real slicer or each slicer's G-code

✓ Windows installer: when installing “for me only” (without administrator rights), creating the shortcuts failed with “IPersistFile::Save failed; code 0x80070005. Access denied” because shortcuts were always placed in the “all users” folders. They now follow the chosen mode (the user's own Start menu and Desktop in single-user mode, shared ones in administrator mode), and the default install folder becomes %LOCALAPPDATA%\Stellio-app in single-user mode (unchanged in administrator mode). During a scan, the thumbnail badge no longer shows “0/0”: only the pending count is shown. Limit: fix not tested on Windows (the installer could not be compiled here); if the error persists in administrator mode, an antivirus or Windows Defender's “Controlled folder access” may be blocking the write
</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Leistung (Bibliotheken mit zehntausenden Dateien): Der automatische Scan schreibt nicht mehr die ganze Bibliothek neu, wenn sich nichts geändert hat, und geöffnete Browser laden nicht mehr alle 5 Minuten umsonst die komplette Liste herunter. Gemessen mit 50.000 Testdateien: pro Scan wird ein 16-MB-Neuschreiben vermieden, und die nächste Listenabfrage blieb 2,4× langsamer, bis der Cache neu gelesen war (842 ms statt 352 ms). Einschränkung: auf einer Testplatte gemessen, nicht auf einem echten NAS oder SMB-Share

✓ Start: Der Server ist etwa 2× schneller bereit (gemessen: 1,6–1,9 s → 0,85 s, Warmstart mit Dateien bereits im Festplattencache; kalt ist der Unterschied größer). Die 3D-Bibliothek (trimesh) wird bei der ersten Nutzung statt beim Start geladen, der Bericht über die 36 Python-Module entsteht 10 s nach dem Start im Hintergrund, und bei einer Quellcode-Installation wird die vollständige Modulprüfung gemerkt (nach jeder Paketinstallation oder nach einer Woche wiederholt). Einschränkung: nicht unter Windows und nicht mit der gepackten Version gemessen; das erste geöffnete 3D-Modell oder Vorschaubild kann 0,5 s länger dauern

✓ Downloads von MakerWorld, Printables, Thingiverse und anderen Seiten: Das Fortschrittsfenster zeigte „0.0/0.0 MB“, während der Prozentwert stieg; es zeigt jetzt die heruntergeladenen MB und die Gesamtgröße der aktuellen Datei (in allen 5 Download-Pfaden behoben; per Test der Byte-Weitergabe geprüft, nicht mit einem echten Download von diesen Seiten)

✓ Konvertierung: neue Ausgabeformate STEP (.step) und STP (.stp). Das Netz wird als Facettenkörper geschrieben (jedes Dreieck wird zu einer Fläche): Er lässt sich in CAD-Programmen für Austausch, Messung oder Druck öffnen, enthält aber keine Zylinder, Rundungen oder bearbeitbaren Features. Geprüft durch erneutes Einlesen mit OpenCASCADE (gleiches Volumen und gleiche Maße); nicht in FreeCAD, Fusion oder SolidWorks getestet. Höchstens 200.000 Facetten (etwa 140 MB)

✓ Scan: Die Plattenanzahl jeder 3MF-Datei wird gemerkt, bis sich die Datei ändert (sie wurde bei jedem Scan neu gelesen, bei SMB ein Netzwerkzugriff pro Datei), und jede Datei wird nur einmal statt mehrfach auf der Platte angefragt. Gemessen mit 6.000 lokalen Dateien: 0,05 s statt 0,40 s bei einem Scan ohne Änderung. Auf SMB nicht gemessen

✓ Vorschaubilder: Cache-Aktualisierungen bei der Massenerzeugung werden nach ihren tatsächlichen Kosten gestaffelt (2 s bis 30 s), am Ende ist ein letztes Speichern garantiert; bei kleinen Bibliotheken ändert sich nichts

✓ „Hinzugefügt am“ im Dateiblatt zeigte das Datum des letzten Scans statt des echten Hinzufügedatums: Eine bekannte Datei behält nun ihr Datum (bereits gespeicherte Dateien beginnen wieder beim letzten Scan, nicht beim echten Datum)

✓ Oberfläche: Die Erkennung neuer Dateien baut keine riesigen Zeichenketten mehr zum Vergleichen der Listen (direkter Vergleich, Abbruch beim ersten Unterschied)

✓ Sicherheit: Gespeicherte Geheimnisse (Kontopasswörter, API-Schlüssel, Token) werden jetzt mit AES-256-GCM verschlüsselt, das jede Manipulation erkennt (vorher: AES-CFB ohne Authentifizierung). Vorhandene Geheimnisse bleiben lesbar und werden beim Start umgewandelt, nach einer Sicherheitskopie der Datenbank (stellio.db.avant-gcm). Kontopasswörter werden mit scrypt gehasht; alte Hashes werden weiter akzeptiert und bei der nächsten Anmeldung ersetzt. Achtung: Bei einer Rückkehr zu einer älteren Version sind umgewandelte Geheimnisse nicht mehr lesbar (neu eingeben oder die Kopie wiederherstellen)

✓ Geometrische Duplikate: Die Suche vergleicht jetzt auch die Oberfläche (zwei Formen mit gleichem Volumen und gleichen Maßen werden nicht mehr verwechselt), gruppiert Dateien in großen Bibliotheken viel schneller und ist nicht mehr auf die 250 größten Dateien beschränkt: Die Dateien werden in Etappen analysiert; bleiben welche übrig, nennt eine Meldung die Anzahl, und die Suche wird einfach erneut gestartet (bereits erfolgte Analysen bleiben erhalten). Einschränkung: Der Vergleich beruht auf Volumen, Oberfläche und sortierten Maßen, nicht auf der Netztopologie; ein um einen beliebigen Winkel (kein Vielfaches von 90°) gedrehtes Teil wird eventuell nicht erkannt

✓ Bambu-Lab-Drucker: Die neuen Modelle A2L, H2D Pro, H3C und P3C stehen in der Modellliste. Für A2L, H3C und P3C, deren Kameraprotokoll nicht bestätigt ist, versucht Stellio den RTSPS-Stream (Port 322, ffmpeg erforderlich) und fällt auf den Stream über Port 6000 zurück; H2D Pro nutzt RTSPS wie die anderen H2-Modelle. Der Verbindungshinweis erklärt außerdem, dass bei neuer Firmware der „Entwicklermodus“ (unter LAN-Only-Modus) aktiviert sein muss. Creality K3 (Klipper): Reagiert der LAN-Modus nicht, den Typ „Klipper (Moonraker)“ verwenden. Einschränkungen: nicht an diesen Druckern getestet (keiner verfügbar); der Detailstatus der Werkzeugwechsler (H3C, P3C, K3) wird nicht gelesen, abgedeckt sind nur Verbindung, Gesamtstatus und Kamera

✓ Bibliothek: drei Anzeigemodi zur Auswahl (Raster, kompakte Liste, Details), zwischen Besuchen gespeichert. Die Ordnersortierung zeigt einklappbare Abschnitte im Stil von „Meine Likes“, nur mit dem Ordnernamen; ihr Zustand wird gespeichert. Die Detailansicht erhält die Spalten Zeit, Gedruckt (ja/nein), An Slicer gesendet (ja/nein), Gesendet am, Gedruckt am, Gewicht und Filament, mit Pfeil in jeder Kopfzeile zum Sortieren (leere Felder am Ende; bei Ordnersortierung gilt die Sortierung innerhalb jedes Ordners). Zeit, Gewicht und Filament stammen aus dem zugeordneten G-Code (dem neuesten, der sie enthält), die Daten aus dem Druckverlauf; ohne G-Code bleiben die Felder leer. Die Hover-Vorschau (Maße, geschätztes Gewicht) wird durch diese Spalten ersetzt. Senden an den Slicer, Markieren als gesendet/gedruckt, Zurücknehmen des Sendens oder Hinzufügen/Entfernen eines G-Codes aktualisiert die Zeile sofort, ohne neuen Scan. Einschränkung: im Testbrowser (Chromium) mit Testdaten geprüft, nicht mit einer sehr großen echten Bibliothek, einem echten Slicer oder dem G-Code jedes Slicers

✓ Windows-Installer: Bei der Installation „nur für mich“ (ohne Administratorrechte) schlug das Erstellen der Verknüpfungen mit „IPersistFile::Save fehlgeschlagen; Code 0x80070005. Zugriff verweigert“ fehl, weil die Verknüpfungen immer in den Ordnern „Alle Benutzer“ angelegt wurden. Sie folgen jetzt dem gewählten Modus (eigenes Startmenü und eigener Desktop im Einzelbenutzermodus, gemeinsame im Administratormodus); der Standard-Installationsordner ist im Einzelbenutzermodus %LOCALAPPDATA%\Stellio-app (im Administratormodus unverändert). Während eines Scans zeigt die Miniaturanzeige nicht mehr „0/0“, sondern nur die Zahl der wartenden Elemente. Einschränkung: Korrektur nicht unter Windows getestet (der Installer konnte hier nicht kompiliert werden); bleibt der Fehler im Administratormodus bestehen, kann ein Virenscanner oder der „Überwachte Ordnerzugriff“ von Windows Defender das Schreiben blockieren
</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Rendimiento (bibliotecas con decenas de miles de archivos): el escaneo automático ya no reescribe toda la biblioteca cuando nada ha cambiado, y los navegadores abiertos ya no vuelven a descargar la lista completa cada 5 minutos para nada. Medido con 50 000 archivos de prueba: se evita una reescritura de 16 MB en cada escaneo, y la siguiente petición de la lista seguía siendo 2,4× más lenta hasta releer la caché (842 ms frente a 352 ms). Límite: medido en un disco de prueba, no en un NAS ni un recurso SMB reales

✓ Inicio: el servidor está listo unas 2× más rápido (medido: 1,6–1,9 s → 0,85 s, arranque en caliente con los archivos ya en la caché de disco; la diferencia es mayor en frío). La biblioteca 3D (trimesh) se carga en el primer uso en lugar de al arrancar, el informe de los 36 módulos de Python se genera en segundo plano 10 s después del inicio y, en una instalación desde el código fuente, la verificación completa de módulos se recuerda (se repite tras cualquier instalación de paquetes o al cabo de una semana). Límite: no medido en Windows ni en la versión empaquetada; el primer modelo 3D o miniatura abierto puede tardar 0,5 s más

✓ Descargas desde MakerWorld, Printables, Thingiverse y otros sitios: la ventana de progreso mostraba «0.0/0.0 MB» mientras el porcentaje subía; ahora muestra los MB descargados y el tamaño total del archivo en curso (corregido en las 5 rutas de descarga; verificado con una prueba de la transmisión de bytes, no con una descarga real desde esos sitios)

✓ Conversión: nuevos formatos de salida STEP (.step) y STP (.stp). La malla se escribe como un sólido facetado (cada triángulo se convierte en una cara): se abre en programas de CAD para intercambio, medición o impresión, pero no contiene cilindros, redondeos ni operaciones editables. Verificado releyendo el archivo con OpenCASCADE (mismo volumen y dimensiones); no probado en FreeCAD, Fusion ni SolidWorks. Máximo 200 000 facetas (unos 140 MB)

✓ Escaneo: el número de placas de cada archivo 3MF se recuerda mientras el archivo no cambie (se releía en cada escaneo, una lectura de red por archivo en SMB), y se accede una sola vez a cada archivo en disco en lugar de varias. Medido con 6 000 archivos locales: 0,05 s frente a 0,40 s en un escaneo sin cambios. No medido en SMB

✓ Miniaturas: las actualizaciones de la caché durante la generación masiva se espacian según su coste real (de 2 s a 30 s), con un último guardado garantizado al final; en una biblioteca pequeña no cambia nada

✓ «Añadido el» en la ficha de un archivo mostraba la fecha del último escaneo en lugar de la fecha real: un archivo conocido conserva ahora su fecha (los archivos ya registrados parten de su último escaneo, no de su fecha real)

✓ Interfaz: la detección de archivos nuevos ya no construye cadenas gigantes para comparar las listas (comparación directa, que se detiene en la primera diferencia)

✓ Seguridad: los secretos guardados (contraseñas de cuentas, claves API, tokens) ahora se cifran con AES-256-GCM, que detecta cualquier alteración (antes: AES-CFB sin autenticación). Los secretos existentes siguen siendo legibles y se convierten al iniciar, tras una copia de seguridad de la base (stellio.db.avant-gcm). Las contraseñas de las cuentas se almacenan con scrypt; los hashes antiguos se siguen aceptando y se sustituyen en el siguiente inicio de sesión. Atención: volver a una versión anterior hace ilegibles los secretos convertidos (hay que reintroducirlos o restaurar la copia)

✓ Duplicados geométricos: la búsqueda ahora también compara la superficie (dos formas con el mismo volumen y las mismas dimensiones ya no se confunden), agrupa los archivos mucho más rápido en una biblioteca grande y ya no se limita a los 250 archivos más grandes: los archivos se analizan por tandas; si quedan, un mensaje indica cuántos y basta con repetir la búsqueda (los análisis ya hechos se conservan). Límite: la comparación se basa en el volumen, la superficie y las dimensiones ordenadas, no en la topología de la malla; una pieza girada en un ángulo cualquiera (que no sea múltiplo de 90°) puede no reconocerse

✓ Impresoras Bambu Lab: los modelos recientes A2L, H2D Pro, H3C y P3C se añaden a la lista. Para A2L, H3C y P3C, cuyo protocolo de cámara no está confirmado, Stellio prueba el flujo RTSPS (puerto 322, requiere ffmpeg) y recurre al flujo del puerto 6000; H2D Pro usa RTSPS como los demás H2. El aviso de conexión también explica que hay que activar el «Modo desarrollador» (dentro del modo solo LAN) en firmwares recientes. Creality K3 (Klipper): si el modo LAN no responde, usa el tipo «Klipper (Moonraker)». Límites: no probado en estas impresoras (no hay ninguna disponible); no se lee el estado detallado de los cambiadores de herramienta (H3C, P3C, K3), solo la conexión, el estado general y la cámara

✓ Biblioteca: tres modos de visualización a elegir (cuadrícula, lista compacta, detalles), recordados entre visitas. La ordenación por carpeta muestra secciones plegables al estilo de «Mis me gusta», solo con el nombre de la carpeta, y se recuerda su estado. La vista detallada añade las columnas Tiempo, Impreso (sí/no), Enviado al slicer (sí/no), Fecha de envío, Fecha de impresión, Peso y Filamento, con una flecha en cada encabezado para ordenar (las celdas vacías van al final; al ordenar por carpeta, la ordenación se aplica dentro de cada carpeta). Tiempo, peso y filamento proceden del G-code asociado (el más reciente que los contiene), las fechas del historial de impresión; sin G-code las celdas quedan vacías. La vista previa al pasar el ratón (dimensiones, peso estimado) se sustituye por estas columnas. Enviar al slicer, marcar como enviado/impreso, quitar el envío o añadir/eliminar un G-code actualiza la fila al instante, sin esperar a un nuevo escaneo. Límite: comprobado en un navegador de prueba (Chromium) con datos de prueba, no con una biblioteca real muy grande ni con un slicer real o el G-code de cada slicer

✓ Instalador de Windows: al instalar «solo para mí» (sin permisos de administrador), la creación de accesos directos fallaba con «IPersistFile::Save falló; código 0x80070005. Acceso denegado» porque los accesos directos se colocaban siempre en las carpetas de «todos los usuarios». Ahora siguen el modo elegido (menú Inicio y Escritorio del usuario en modo usuario único, compartidos en modo administrador), y la carpeta de instalación por defecto pasa a ser %LOCALAPPDATA%\Stellio-app en modo usuario único (sin cambios en modo administrador). Durante un escaneo, el indicador de miniaturas ya no muestra «0/0»: solo indica el número en espera. Límite: corrección no probada en Windows (el instalador no pudo compilarse aquí); si el error persiste en modo administrador, un antivirus o el «acceso controlado a carpetas» de Windows Defender puede bloquear la escritura
</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Desempenho (bibliotecas com dezenas de milhares de ficheiros): a verificação automática já não reescreve toda a biblioteca quando nada mudou, e os navegadores abertos já não voltam a descarregar a lista completa de 5 em 5 minutos sem necessidade. Medido com 50 000 ficheiros de teste: evita-se uma reescrita de 16 MB em cada verificação, e o pedido seguinte da lista continuava 2,4× mais lento até reler a cache (842 ms contra 352 ms). Limite: medido num disco de teste, não num NAS nem numa partilha SMB reais

✓ Arranque: o servidor fica pronto cerca de 2× mais depressa (medido: 1,6–1,9 s → 0,85 s, arranque a quente com os ficheiros já na cache do disco; a diferença é maior a frio). A biblioteca 3D (trimesh) é carregada na primeira utilização em vez de no arranque, o relatório dos 36 módulos Python é produzido em segundo plano 10 s após o arranque e, numa instalação a partir do código-fonte, a verificação completa dos módulos fica memorizada (repetida após qualquer instalação de pacotes ou ao fim de uma semana). Limite: não medido no Windows nem na versão empacotada; o primeiro modelo 3D ou miniatura aberto pode demorar mais 0,5 s

✓ Transferências do MakerWorld, Printables, Thingiverse e outros sites: a janela de progresso mostrava «0.0/0.0 MB» enquanto a percentagem subia; agora mostra os MB transferidos e o tamanho total do ficheiro em curso (corrigido nos 5 caminhos de transferência; verificado por teste da transmissão de bytes, não com uma transferência real desses sites)

✓ Conversão: novos formatos de saída STEP (.step) e STP (.stp). A malha é escrita como um sólido facetado (cada triângulo torna-se uma face): abre em programas de CAD para troca, medição ou impressão, mas não contém cilindros, arredondamentos nem operações editáveis. Verificado relendo o ficheiro com o OpenCASCADE (mesmo volume e dimensões); não testado no FreeCAD, Fusion nem SolidWorks. Máximo de 200 000 facetas (cerca de 140 MB)

✓ Verificação: o número de placas de cada ficheiro 3MF fica memorizado enquanto o ficheiro não mudar (era relido em cada verificação, uma leitura de rede por ficheiro em SMB), e cada ficheiro é acedido uma só vez no disco em vez de várias. Medido com 6 000 ficheiros locais: 0,05 s contra 0,40 s numa verificação sem alterações. Não medido em SMB

✓ Miniaturas: as atualizações da cache durante a geração em massa são espaçadas conforme o seu custo real (de 2 s a 30 s), com uma última gravação garantida no fim; numa biblioteca pequena nada muda

✓ «Adicionado em» na ficha de um ficheiro mostrava a data da última verificação em vez da data real: um ficheiro já conhecido mantém agora a sua data (os ficheiros já registados partem da última verificação, não da data real)

✓ Interface: a deteção de ficheiros novos já não constrói cadeias gigantes para comparar as listas (comparação direta, que pára na primeira diferença)

✓ Segurança: os segredos guardados (palavras-passe de contas, chaves de API, tokens) agora são cifrados com AES-256-GCM, que deteta qualquer alteração (antes: AES-CFB sem autenticação). Os segredos existentes continuam legíveis e são convertidos ao iniciar, depois de uma cópia de segurança da base de dados (stellio.db.avant-gcm). As palavras-passe das contas usam scrypt; os hashes antigos continuam aceites e são substituídos no próximo início de sessão. Atenção: voltar a uma versão anterior torna ilegíveis os segredos convertidos (reintroduza-os ou restaure a cópia)

✓ Duplicados geométricos: a pesquisa agora também compara a superfície (duas formas com o mesmo volume e as mesmas dimensões deixam de ser confundidas), agrupa os ficheiros muito mais depressa numa biblioteca grande e já não se limita aos 250 maiores ficheiros: os ficheiros são analisados por lotes; se sobrarem, uma mensagem indica quantos e basta repetir a pesquisa (as análises já feitas são mantidas). Limite: a comparação baseia-se no volume, na superfície e nas dimensões ordenadas, não na topologia da malha; uma peça rodada num ângulo qualquer (que não seja múltiplo de 90°) pode não ser reconhecida

✓ Impressoras Bambu Lab: os modelos recentes A2L, H2D Pro, H3C e P3C foram adicionados à lista. Para A2L, H3C e P3C, cujo protocolo de câmara não está confirmado, o Stellio tenta o fluxo RTSPS (porta 322, requer ffmpeg) e recorre ao fluxo da porta 6000; o H2D Pro usa RTSPS como os outros H2. O aviso de ligação também explica que é preciso ativar o «Modo de programador» (dentro do modo apenas LAN) nos firmwares recentes. Creality K3 (Klipper): se o modo LAN não responder, use o tipo «Klipper (Moonraker)». Limites: não testado nestas impressoras (nenhuma disponível); o estado detalhado dos trocadores de ferramenta (H3C, P3C, K3) não é lido, apenas a ligação, o estado geral e a câmara

✓ Biblioteca: três modos de visualização à escolha (grelha, lista compacta, detalhes), memorizados entre visitas. A ordenação por pasta mostra secções recolhíveis ao estilo de «Os meus gostos», apenas com o nome da pasta, e o estado de cada uma é memorizado. A vista de detalhes ganha as colunas Tempo, Impresso (sim/não), Enviado para o slicer (sim/não), Data de envio, Data de impressão, Peso e Filamento, com uma seta em cada cabeçalho para ordenar (as células vazias ficam no fim; ao ordenar por pasta, a ordenação aplica-se dentro de cada pasta). Tempo, peso e filamento vêm do G-code associado (o mais recente que os contém), as datas do histórico de impressão; sem G-code as células ficam vazias. A pré-visualização ao passar o rato (dimensões, peso estimado) é substituída por estas colunas. Enviar para o slicer, marcar como enviado/impresso, retirar o envio ou adicionar/remover um G-code atualiza a linha de imediato, sem esperar por nova análise. Limite: verificado num navegador de teste (Chromium) com dados de teste, não com uma biblioteca real muito grande nem com um slicer real ou o G-code de cada slicer

✓ Instalador do Windows: ao instalar «só para mim» (sem direitos de administrador), a criação dos atalhos falhava com «IPersistFile::Save falhou; código 0x80070005. Acesso negado» porque os atalhos eram sempre colocados nas pastas de «todos os utilizadores». Agora seguem o modo escolhido (menu Iniciar e Ambiente de trabalho do utilizador no modo de utilizador único, comuns no modo de administrador), e a pasta de instalação predefinida passa a ser %LOCALAPPDATA%\Stellio-app no modo de utilizador único (inalterada no modo de administrador). Durante uma análise, o indicador de miniaturas já não mostra «0/0»: indica apenas o número em espera. Limite: correção não testada no Windows (o instalador não pôde ser compilado aqui); se o erro persistir em modo de administrador, um antivírus ou o «acesso controlado a pastas» do Windows Defender pode estar a bloquear a escrita
</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Prestazioni (librerie con decine di migliaia di file): la scansione automatica non riscrive più l'intera libreria quando non è cambiato nulla, e i browser aperti non riscaricano più inutilmente l'elenco completo ogni 5 minuti. Misurato su 50.000 file di prova: si evita una riscrittura da 16 MB a ogni scansione, e la richiesta successiva dell'elenco restava 2,4× più lenta finché la cache non veniva riletta (842 ms contro 352 ms). Limite: misurato su un disco di prova, non su un vero NAS o condivisione SMB

✓ Avvio: il server è pronto circa 2× più velocemente (misurato: 1,6–1,9 s → 0,85 s, avvio a caldo con i file già nella cache del disco; la differenza è maggiore a freddo). La libreria 3D (trimesh) viene caricata al primo utilizzo invece che all'avvio, il rapporto sui 36 moduli Python viene prodotto in background 10 s dopo l'avvio e, per un'installazione da sorgenti, la verifica completa dei moduli viene memorizzata (rifatta dopo ogni installazione di pacchetti o dopo una settimana). Limite: non misurato su Windows né sulla versione pacchettizzata; il primo modello 3D o miniatura aperto può richiedere 0,5 s in più

✓ Download da MakerWorld, Printables, Thingiverse e altri siti: la finestra di avanzamento mostrava «0.0/0.0 MB» mentre la percentuale saliva; ora mostra i MB scaricati e la dimensione totale del file in corso (corretto in tutti e 5 i percorsi di download; verificato con un test sulla trasmissione dei byte, non con un download reale da quei siti)

✓ Conversione: nuovi formati di uscita STEP (.step) e STP (.stp). La mesh viene scritta come solido sfaccettato (ogni triangolo diventa una faccia): si apre nei software CAD per scambio, misura o stampa, ma non contiene cilindri, raccordi né funzioni modificabili. Verificato rileggendo il file con OpenCASCADE (stesso volume e dimensioni); non provato in FreeCAD, Fusion o SolidWorks. Massimo 200.000 facce (circa 140 MB)

✓ Scansione: il numero di piatti di ogni file 3MF viene memorizzato finché il file non cambia (veniva riletto a ogni scansione, una lettura di rete per file su SMB), e ogni file viene interrogato una sola volta su disco invece di più volte. Misurato su 6.000 file locali: 0,05 s contro 0,40 s per una scansione senza modifiche. Non misurato su SMB

✓ Miniature: gli aggiornamenti della cache durante la generazione di massa sono distanziati in base al loro costo reale (da 2 s a 30 s), con un ultimo salvataggio garantito alla fine; su una libreria piccola non cambia nulla

✓ «Aggiunto il» nella scheda di un file mostrava la data dell'ultima scansione invece di quella reale: un file già noto mantiene ora la sua data (i file già registrati ripartono dall'ultima scansione, non dalla data reale)

✓ Interfaccia: il rilevamento dei nuovi file non costruisce più stringhe enormi per confrontare gli elenchi (confronto diretto, che si ferma alla prima differenza)

✓ Sicurezza: i segreti salvati (password degli account, chiavi API, token) ora sono cifrati con AES-256-GCM, che rileva qualsiasi manomissione (prima: AES-CFB senza autenticazione). I segreti esistenti restano leggibili e vengono convertiti all'avvio, dopo una copia di sicurezza del database (stellio.db.avant-gcm). Le password degli account usano scrypt; i vecchi hash sono ancora accettati e sostituiti al prossimo accesso. Attenzione: tornare a una versione precedente rende illeggibili i segreti convertiti (vanno reinseriti o va ripristinata la copia)

✓ Duplicati geometrici: la ricerca ora confronta anche la superficie (due forme con lo stesso volume e le stesse dimensioni non vengono più confuse), raggruppa i file molto più velocemente in una libreria grande e non si limita più ai 250 file più grandi: i file vengono analizzati a lotti; se ne restano, un messaggio indica quanti e basta rilanciare la ricerca (le analisi già fatte vengono mantenute). Limite: il confronto si basa su volume, superficie e dimensioni ordinate, non sulla topologia della mesh; un pezzo ruotato di un angolo qualsiasi (non multiplo di 90°) potrebbe non essere riconosciuto

✓ Stampanti Bambu Lab: i modelli recenti A2L, H2D Pro, H3C e P3C sono aggiunti all'elenco. Per A2L, H3C e P3C, il cui protocollo della fotocamera non è confermato, Stellio prova il flusso RTSPS (porta 322, richiede ffmpeg) e ripiega sul flusso della porta 6000; H2D Pro usa RTSPS come gli altri H2. L'avviso di connessione spiega anche che sui firmware recenti va attivata la «Modalità sviluppatore» (nella modalità solo LAN). Creality K3 (Klipper): se la modalità LAN non risponde, usa il tipo «Klipper (Moonraker)». Limiti: non testato su queste stampanti (nessuna disponibile); lo stato dettagliato dei cambia-utensile (H3C, P3C, K3) non viene letto, sono coperti solo connessione, stato generale e fotocamera

✓ Libreria: tre modalità di visualizzazione a scelta (griglia, elenco compatto, dettagli), memorizzate tra le visite. L'ordinamento per cartella mostra sezioni comprimibili nello stile di «I miei Mi piace», con il solo nome della cartella, e il loro stato viene memorizzato. La vista dettagli aggiunge le colonne Tempo, Stampato (sì/no), Inviato allo slicer (sì/no), Data invio, Data stampa, Peso e Filamento, con una freccia su ogni intestazione per ordinare (le celle vuote vanno in fondo; con l'ordinamento per cartella, si ordina all'interno di ogni cartella). Tempo, peso e filamento provengono dal G-code associato (il più recente che li contiene), le date dalla cronologia di stampa; senza G-code le celle restano vuote. L'anteprima al passaggio del mouse (dimensioni, peso stimato) è sostituita da queste colonne. Inviare allo slicer, segnare come inviato/stampato, annullare l'invio o aggiungere/rimuovere un G-code aggiorna subito la riga, senza attendere una nuova scansione. Limite: verificato in un browser di prova (Chromium) con dati di prova, non su una libreria reale molto grande né con uno slicer reale o il G-code di ogni slicer

✓ Installer di Windows: installando «solo per me» (senza diritti di amministratore), la creazione dei collegamenti falliva con «IPersistFile::Save non riuscito; codice 0x80070005. Accesso negato» perché i collegamenti venivano sempre messi nelle cartelle di «tutti gli utenti». Ora seguono la modalità scelta (menu Start e Desktop dell'utente in modalità utente singolo, comuni in modalità amministratore) e la cartella di installazione predefinita diventa %LOCALAPPDATA%\Stellio-app in modalità utente singolo (invariata in modalità amministratore). Durante una scansione, l'indicatore delle miniature non mostra più «0/0»: indica solo il numero in attesa. Limite: correzione non provata su Windows (l'installer non ha potuto essere compilato qui); se l'errore persiste in modalità amministratore, un antivirus o l'«accesso controllato alle cartelle» di Windows Defender può bloccare la scrittura
</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 性能（拥有数万个文件的库）：没有变化时，自动扫描不再重写整个库，已打开的浏览器也不再每 5 分钟白白重新下载完整列表。以 50,000 个测试文件测得：每次扫描避免一次 16 MB 的重写，且在缓存重新读取之前，下一次列表请求会慢 2.4 倍（842 毫秒对 352 毫秒）。局限：在测试磁盘上测得，未在真实 NAS 或 SMB 共享上测试

✓ 启动：服务器就绪速度约快 2 倍（实测：1.6–1.9 秒 → 0.85 秒，文件已在磁盘缓存中的热启动；冷启动差距更大）。3D 库（trimesh）改为首次使用时加载而不是启动时加载，36 个 Python 模块的报告在启动 10 秒后于后台生成；对于源码安装，完整的模块检查结果会被记住（任何软件包安装后或一周后重新检查）。局限：未在 Windows 和打包版本上测量；首次打开的 3D 模型或缩略图可能多花 0.5 秒

✓ 从 MakerWorld、Printables、Thingiverse 等网站下载时：进度窗口在百分比上升的同时一直显示“0.0/0.0 MB”；现在会显示已下载的 MB 数和当前文件的总大小（已在全部 5 条下载路径中修复；通过字节传递的测试验证，未在这些网站上实际下载验证）

✓ 转换：新增 STEP (.step) 和 STP (.stp) 输出格式。网格以多面体实体的形式写出（每个三角形成为一个面）：可在 CAD 软件中打开，用于交换、测量或打印，但不包含圆柱、圆角或可编辑特征。已用 OpenCASCADE 重新读取文件验证（体积和尺寸一致）；未在 FreeCAD、Fusion 或 SolidWorks 中测试。最多 200,000 个面片（约 140 MB）

✓ 扫描：每个 3MF 文件的盘数在文件未变化时会被记住（以前每次扫描都重新读取，SMB 上每个文件一次网络读取），并且每个文件只访问一次磁盘而不是多次。以 6,000 个本地文件测得：无变化的扫描 0.05 秒，之前为 0.40 秒。未在 SMB 上测量

✓ 缩略图：批量生成期间的缓存更新按其实际耗时间隔执行（2 秒到 30 秒），并保证结束时最后保存一次；小型库没有变化

✓ 文件详情中的“添加时间”以前显示的是上次扫描的日期而不是真实添加日期：已知文件现在保留其日期（已记录的文件从上次扫描时间重新开始，而非真实日期）

✓ 界面：新文件检测不再构造巨大的字符串来比较列表（直接比较，遇到第一个差异即停止）

✓ 安全：已保存的机密（账户密码、API 密钥、令牌）现在使用 AES-256-GCM 加密，可检测任何篡改（以前为无认证的 AES-CFB）。现有机密仍可读取，并在启动时转换，转换前会先备份数据库（stellio.db.avant-gcm）。账户密码改用 scrypt 哈希；旧哈希仍被接受，并在下次登录时替换。注意：回退到旧版本后，已转换的机密将无法读取（需重新输入或恢复备份）

✓ 几何重复：搜索现在还会比较表面积（体积和尺寸相同的两种形状不再被混淆），在大型库中分组快得多，并且不再只限于最大的 250 个文件：文件分批分析；如有剩余，会提示数量，只需再次运行搜索即可（已完成的分析会保留）。限制：比较依据体积、表面积和排序后的尺寸，而不是网格拓扑；旋转任意角度（非 90° 的倍数）的零件可能无法识别

✓ Bambu Lab 打印机：型号列表新增近期机型 A2L、H2D Pro、H3C 和 P3C。对于摄像头协议尚未确认的 A2L、H3C 和 P3C，Stellio 会先尝试 RTSPS 流（端口 322，需要 ffmpeg），失败则改用 6000 端口的流；H2D Pro 与其他 H2 一样使用 RTSPS。连接提示还说明，较新的固件需要启用“开发者模式”（位于仅局域网模式下）。Creality K3（Klipper）：若局域网模式无响应，请使用“Klipper (Moonraker)”类型。限制：未在这些打印机上测试（没有可用设备）；不读取换刀器（H3C、P3C、K3）的详细状态，仅覆盖连接、总体状态和摄像头

✓ 资料库：可选三种显示模式（网格、紧凑列表、详情），并在下次访问时保留。按文件夹排序时以「我的点赞」的样式显示可折叠分区，只显示文件夹名称，折叠/展开状态会被记住。详情视图新增「时间」「已打印（是/否）」「已发送到切片软件（是/否）」「发送日期」「打印日期」「重量」「耗材」列，每个表头都有箭头可排序（空白单元格排在最后；按文件夹排序时在每个文件夹内部排序）。时间、重量和耗材来自文件关联的 G-code（包含这些信息的最新一个），日期来自打印历史；没有 G-code 时单元格留空。悬停预览（尺寸、估算重量）由这些列取代。发送到切片软件、标记为已发送/已打印、撤销发送、添加或删除 G-code 后，该行会立即更新，无需等待重新扫描。限制：仅在测试浏览器（Chromium）中用测试数据验证，未在真实的超大资料库、真实切片软件或各切片软件的 G-code 上测试

✓ Windows 安装程序：以「仅为我安装」（无管理员权限）方式安装时，创建快捷方式会失败并提示「IPersistFile::Save 失败；代码 0x80070005。访问被拒绝」，因为快捷方式总是放在「所有用户」文件夹。现在快捷方式会跟随所选模式（单用户模式使用用户自己的开始菜单和桌面，管理员模式使用公共位置），单用户模式下默认安装文件夹改为 %LOCALAPPDATA%\Stellio-app（管理员模式不变）。扫描期间，缩略图提示不再显示「0/0」，只显示等待数量。限制：该修复未在 Windows 上测试（此处无法编译安装程序）；若在管理员模式下仍出错，可能是杀毒软件或 Windows Defender 的「受控文件夹访问」阻止了写入
</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ パフォーマンス（数万ファイルのライブラリ）：変更がないときは自動スキャンがライブラリ全体を書き直さなくなり、開いているブラウザも5分ごとに無駄に完全なリストを再ダウンロードしなくなりました。5万件のテストファイルで計測：スキャンごとに16 MBの書き直しを回避。キャッシュを読み直すまで、次のリスト取得は2.4倍遅いままでした（842 msに対し352 ms）。制限：テスト用ディスクでの計測であり、実際のNASやSMB共有では未計測

✓ 起動：サーバーの準備が約2倍速くなりました（計測：1.6〜1.9秒 → 0.85秒。ファイルがディスクキャッシュにある状態でのウォームスタート。コールドスタートでは差がさらに大きくなります）。3Dライブラリ（trimesh）は起動時ではなく初回使用時に読み込まれ、36個のPythonモジュールのレポートは起動10秒後にバックグラウンドで作成されます。ソースからのインストールでは、モジュールの完全チェックが記憶されます（パッケージのインストール後、または1週間後に再実行）。制限：Windowsおよびパッケージ版では未計測。最初に開く3Dモデルやサムネイルは0.5秒ほど長くかかることがあります

✓ MakerWorld、Printables、Thingiverseなどからのダウンロード：パーセンテージは上がるのに進捗ウィンドウが「0.0/0.0 MB」のままだった問題を修正し、ダウンロード済みMBと現在のファイルの合計サイズを表示するようにしました（5つのダウンロード経路すべてを修正。バイト数の受け渡しをテストで確認済みで、これらのサイトからの実ダウンロードでは未確認）

✓ 変換：出力形式にSTEP (.step) とSTP (.stp) を追加しました。メッシュはファセットソリッド（各三角形が1つの面）として書き出されます。CADソフトで開いてデータ交換・計測・印刷に使えますが、円柱やフィレット、編集可能なフィーチャは含まれません。OpenCASCADEでファイルを読み直して検証済み（体積と寸法が一致）。FreeCAD、Fusion、SolidWorksでは未テスト。最大20万面（約140 MB）

✓ スキャン：各3MFファイルのプレート数は、ファイルが変わるまで記憶されます（以前は毎回読み直しており、SMBではファイルごとにネットワーク読み取りが発生）。また、ディスクへのアクセスはファイルごとに複数回ではなく1回になりました。ローカル6,000ファイルで計測：変更なしのスキャンが0.40秒から0.05秒に。SMBでは未計測

✓ サムネイル：一括生成中のキャッシュ更新は実際のコストに応じて間隔を空け（2〜30秒）、最後に確実に保存します。小さなライブラリでは変化なし

✓ ファイル詳細の「追加日」が、実際の追加日ではなく最後のスキャン日を表示していた問題：既知のファイルは日付を保持するようになりました（すでに記録済みのファイルは実際の日付ではなく最後のスキャン日からの開始になります）

✓ インターフェース：新しいファイルの検出で、リスト比較のために巨大な文字列を作らなくなりました（直接比較し、最初の差異で停止）

✓ セキュリティ：保存済みの秘密情報（アカウントのパスワード、API キー、トークン）を AES-256-GCM で暗号化するようになりました。改ざんを検出できます（従来は認証なしの AES-CFB）。既存の情報は引き続き読み取れ、起動時に変換されます（変換前にデータベースを stellio.db.avant-gcm にコピー）。アカウントのパスワードは scrypt でハッシュ化され、古いハッシュは受け付けられ、次回のサインイン時に置き換えられます。注意：以前のバージョンに戻すと、変換済みの情報は読めなくなります（再入力するか、コピーを復元してください）

✓ 幾何学的な重複：検索で表面積も比較するようになり（体積と寸法が同じでも形が違うものを取り違えません）、大きなライブラリでの絞り込みがはるかに速くなり、最大の 250 ファイルに限定されなくなりました。ファイルは分けて分析され、残りがある場合は件数が表示されるので、検索をもう一度実行するだけです（完了済みの分析は保持されます）。制限：比較は体積・表面積・並べ替えた寸法に基づき、メッシュのトポロジーではありません。任意の角度（90° の倍数以外）に回転した部品は認識されないことがあります

✓ Bambu Lab プリンター：最近の機種 A2L、H2D Pro、H3C、P3C を機種リストに追加しました。カメラのプロトコルが未確認の A2L、H3C、P3C では、Stellio は RTSPS ストリーム（ポート 322、ffmpeg が必要）を試し、だめならポート 6000 のストリームに切り替えます。H2D Pro は他の H2 と同じく RTSPS を使用します。接続時の注意書きに、最近のファームウェアでは「開発者モード」（LAN Only モード内）を有効にする必要があることも追記しました。Creality K3（Klipper）：LAN モードが応答しない場合は「Klipper (Moonraker)」タイプを使ってください。制限：これらのプリンターでは未テストです（実機なし）。ツールチェンジャー（H3C、P3C、K3）の詳細状態は読み取らず、接続・全体状態・カメラのみ対応します

✓ ライブラリ：表示モードをグリッド・コンパクトリスト・詳細の3種類から選べ、次回以降も保持されます。フォルダ順の並べ替えは「マイいいね」と同じスタイルの折りたたみ式セクション（フォルダ名のみ表示）になり、開閉状態も記憶されます。詳細表示には、時間、印刷済み（はい/いいえ）、スライサー送信済み（はい/いいえ）、送信日、印刷日、重量、フィラメントの列を追加し、各見出しの矢印で並べ替えできます（空欄は最後。フォルダ順のときは各フォルダ内で並べ替え）。時間・重量・フィラメントは紐づけた G-code（それらを含む最新のもの）から、日付は印刷履歴から取得し、G-code がなければ空欄です。ホバー時のプレビュー（寸法、推定重量）はこれらの列に置き換わりました。スライサーへの送信、送信済み/印刷済みへの設定、送信の取り消し、G-code の追加・削除で、再スキャンを待たずに行がすぐ更新されます。制限：テスト用ブラウザ（Chromium）とテストデータでの確認のみで、実際の超大規模ライブラリ、実際のスライサー、各スライサーの G-code では未テストです

✓ Windows インストーラー：「自分だけ」にインストール（管理者権限なし）すると、ショートカットが常に「全ユーザー」フォルダに作成されるため、「IPersistFile::Save に失敗しました。コード 0x80070005。アクセスが拒否されました」で失敗していました。ショートカットは選択したモードに従うようになり（単一ユーザーではユーザー自身のスタートメニューとデスクトップ、管理者モードでは共通）、単一ユーザーモードの既定のインストール先は %LOCALAPPDATA%\Stellio-app になります（管理者モードは変更なし）。スキャン中、サムネイル表示は「0/0」ではなく待機数のみを表示します。制限：Windows では未テストです（ここではインストーラーをコンパイルできませんでした）。管理者モードでもエラーが続く場合は、ウイルス対策ソフトや Windows Defender の「コントロールされたフォルダー アクセス」が書き込みを妨げている可能性があります
</details>
