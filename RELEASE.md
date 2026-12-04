## Stellio v1.3.0
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Très grosses bibliothèques : au-delà de 30 000 fichiers (réglable), la grille de la Bibliothèque ne charge plus tout d'un coup : elle demande la première page au serveur, puis les suivantes quand vous approchez du bas de l'écran ; le tri (nom, taille, date) et la recherche (nom ou chemin) sont faits par le serveur. Mesure dans un vrai navigateur avec 100 000 fichiers : 0,2 Mo transférés au lieu de 66 Mo, mémoire JavaScript ≈ 13 Mo au lieu de ≈ 40 à 100 Mo. Les fonctions qui ont besoin de toute la bibliothèque (filtres de type, taille, poids, statut ou étiquette, favoris, tri par dossier ou étiquette, recherche IA, ajout à un projet) déclenchent un seul chargement complet, puis tout fonctionne comme avant. En dessous du seuil, rien ne change

✓ Serveur : une page de la liste ne coûte plus que la page elle-même (100 000 fichiers : ≈ 5 ms au lieu de 435 ms), avec le tri `sort=name|size|date|folder-asc|desc` ; nouvelles routes `GET /api/files/summary` (totaux par extension et par source) et `POST /api/files/lookup` (entrées complètes pour une liste de chemins, 500 au plus) ; le tableau de bord n'appelle plus la liste entière pour ses récents et ses favoris

✓ Tests : premiers essais de l'interface dans un vrai navigateur (Chromium) sur une bibliothèque simulée : défilement par pages, recherche, tri, bascule vers le chargement complet et bibliothèque sous le seuil. Limites : affichage par pages non essayé sur écran tactile ou mobile, ni avec de vraies miniatures ; la recherche par page ne regarde que les noms et les chemins (pas les étiquettes)
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Very large libraries: above 30,000 files (adjustable), the Library grid no longer loads everything at once: it asks the server for the first page, then the next ones as you approach the bottom of the screen; sorting (name, size, date) and search (name or path) are done by the server. Measured in a real browser with 100,000 files: 0.2 MB transferred instead of 66 MB, JavaScript memory ≈ 13 MB instead of ≈ 40 to 100 MB. Features that need the whole library (type, size, weight, status or tag filters, favorites, sorting by folder or tag, AI search, adding to a project) trigger a single full load, after which everything works as before. Below the threshold nothing changes

✓ Server: a page of the list now costs only the page itself (100,000 files: ≈ 5 ms instead of 435 ms), with sorting `sort=name|size|date|folder-asc|desc`; new routes `GET /api/files/summary` (totals by extension and by source) and `POST /api/files/lookup` (full entries for a list of paths, 500 at most); the dashboard no longer calls the whole list for its recent files and favorites

✓ Tests: first tests of the interface in a real browser (Chromium) on a simulated library: paged scrolling, search, sorting, switch to the full load and a library under the threshold. Limits: paged display not tried on touch screens or mobile, nor with real thumbnails; paged search only looks at names and paths (not tags)
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sehr große Bibliotheken: Ab 30.000 Dateien (einstellbar) lädt das Raster der Bibliothek nicht mehr alles auf einmal: Es fragt beim Server die erste Seite an, dann die folgenden, wenn Sie sich dem unteren Bildschirmrand nähern; Sortierung (Name, Größe, Datum) und Suche (Name oder Pfad) übernimmt der Server. Gemessen in einem echten Browser mit 100.000 Dateien: 0,2 MB übertragen statt 66 MB, JavaScript-Speicher ≈ 13 MB statt ≈ 40 bis 100 MB. Funktionen, die die ganze Bibliothek brauchen (Filter nach Typ, Größe, Gewicht, Status oder Tag, Favoriten, Sortierung nach Ordner oder Tag, KI-Suche, Hinzufügen zu einem Projekt), lösen einmalig ein vollständiges Laden aus, danach funktioniert alles wie bisher. Unter der Schwelle ändert sich nichts

✓ Server: Eine Seite der Liste kostet nur noch die Seite selbst (100.000 Dateien: ≈ 5 ms statt 435 ms), mit Sortierung `sort=name|size|date|folder-asc|desc`; neue Routen `GET /api/files/summary` (Summen nach Endung und Quelle) und `POST /api/files/lookup` (vollständige Einträge für eine Pfadliste, höchstens 500); das Dashboard ruft für seine letzten Dateien und Favoriten nicht mehr die ganze Liste ab

✓ Tests: erste Tests der Oberfläche in einem echten Browser (Chromium) mit simulierter Bibliothek: seitenweises Scrollen, Suche, Sortierung, Wechsel zum vollständigen Laden und eine Bibliothek unter der Schwelle. Grenzen: seitenweise Anzeige nicht auf Touchscreens oder Mobilgeräten und nicht mit echten Vorschaubildern erprobt; die seitenweise Suche prüft nur Namen und Pfade (keine Tags)
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Bibliotecas muy grandes: a partir de 30 000 archivos (ajustable), la cuadrícula de la Biblioteca ya no carga todo de golpe: pide al servidor la primera página y luego las siguientes al acercarte al final de la pantalla; el orden (nombre, tamaño, fecha) y la búsqueda (nombre o ruta) los hace el servidor. Medido en un navegador real con 100 000 archivos: 0,2 MB transferidos en lugar de 66 MB, memoria JavaScript ≈ 13 MB en lugar de ≈ 40 a 100 MB. Las funciones que necesitan toda la biblioteca (filtros de tipo, tamaño, peso, estado o etiqueta, favoritos, orden por carpeta o etiqueta, búsqueda con IA, añadir a un proyecto) provocan una sola carga completa y después todo funciona como antes. Por debajo del umbral no cambia nada

✓ Servidor: una página de la lista cuesta solo la propia página (100 000 archivos: ≈ 5 ms en lugar de 435 ms), con el orden `sort=name|size|date|folder-asc|desc`; nuevas rutas `GET /api/files/summary` (totales por extensión y por origen) y `POST /api/files/lookup` (entradas completas para una lista de rutas, 500 como máximo); el panel ya no llama a la lista entera para sus recientes y favoritos

✓ Pruebas: primeras pruebas de la interfaz en un navegador real (Chromium) con una biblioteca simulada: desplazamiento por páginas, búsqueda, orden, paso a la carga completa y biblioteca por debajo del umbral. Límites: visualización por páginas no probada en pantallas táctiles ni móviles, ni con miniaturas reales; la búsqueda por páginas solo mira nombres y rutas (no etiquetas)
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Bibliotecas muito grandes: a partir de 30 000 ficheiros (ajustável), a grelha da Biblioteca deixa de carregar tudo de uma vez: pede ao servidor a primeira página e depois as seguintes à medida que se aproxima do fim do ecrã; a ordenação (nome, tamanho, data) e a pesquisa (nome ou caminho) são feitas pelo servidor. Medido num navegador real com 100 000 ficheiros: 0,2 MB transferidos em vez de 66 MB, memória JavaScript ≈ 13 MB em vez de ≈ 40 a 100 MB. As funções que precisam de toda a biblioteca (filtros de tipo, tamanho, peso, estado ou etiqueta, favoritos, ordenação por pasta ou etiqueta, pesquisa com IA, adicionar a um projeto) desencadeiam um único carregamento completo e depois tudo funciona como antes. Abaixo do limite nada muda

✓ Servidor: uma página da lista custa apenas a própria página (100 000 ficheiros: ≈ 5 ms em vez de 435 ms), com a ordenação `sort=name|size|date|folder-asc|desc`; novas rotas `GET /api/files/summary` (totais por extensão e por origem) e `POST /api/files/lookup` (entradas completas para uma lista de caminhos, 500 no máximo); o painel deixa de chamar a lista inteira para os recentes e favoritos

✓ Testes: primeiros testes da interface num navegador real (Chromium) com uma biblioteca simulada: deslocação por páginas, pesquisa, ordenação, passagem ao carregamento completo e biblioteca abaixo do limite. Limites: apresentação por páginas não testada em ecrãs táteis nem em telemóveis, nem com miniaturas reais; a pesquisa por páginas só olha para nomes e caminhos (não etiquetas)
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Librerie molto grandi: oltre 30 000 file (regolabile), la griglia della Libreria non carica più tutto in una volta: chiede al server la prima pagina, poi le successive quando ti avvicini al fondo dello schermo; ordinamento (nome, dimensione, data) e ricerca (nome o percorso) sono eseguiti dal server. Misurato in un browser reale con 100 000 file: 0,2 MB trasferiti invece di 66 MB, memoria JavaScript ≈ 13 MB invece di ≈ 40-100 MB. Le funzioni che richiedono l'intera libreria (filtri per tipo, dimensione, peso, stato o etichetta, preferiti, ordinamento per cartella o etichetta, ricerca IA, aggiunta a un progetto) avviano un solo caricamento completo, poi tutto funziona come prima. Sotto la soglia non cambia nulla

✓ Server: una pagina dell'elenco costa solo la pagina stessa (100 000 file: ≈ 5 ms invece di 435 ms), con l'ordinamento `sort=name|size|date|folder-asc|desc`; nuove rotte `GET /api/files/summary` (totali per estensione e per origine) e `POST /api/files/lookup` (voci complete per un elenco di percorsi, al massimo 500); la dashboard non richiama più l'intero elenco per i recenti e i preferiti

✓ Test: primi test dell'interfaccia in un browser reale (Chromium) su una libreria simulata: scorrimento a pagine, ricerca, ordinamento, passaggio al caricamento completo e libreria sotto la soglia. Limiti: visualizzazione a pagine non provata su schermi tattili o mobili, né con miniature reali; la ricerca a pagine considera solo nomi e percorsi (non le etichette)
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 超大库：超过 30,000 个文件（可调整）时，库的网格不再一次性加载全部内容：先向服务器请求第一页，在接近屏幕底部时再请求后续页面；排序（名称、大小、日期）和搜索（名称或路径）由服务器完成。在真实浏览器中用 100,000 个文件实测：传输 0.2 MB（原为 66 MB），JavaScript 内存约 13 MB（原为约 40 至 100 MB）。需要整个库的功能（按类型、大小、重量、状态或标签筛选、收藏、按文件夹或标签排序、AI 搜索、添加到项目）会触发一次完整加载，之后一切照常。低于阈值时没有任何变化

✓ 服务器：列表的一页只需处理这一页本身（100,000 个文件：约 5 毫秒，原为 435 毫秒），支持排序 `sort=name|size|date|folder-asc|desc`；新增路由 `GET /api/files/summary`（按扩展名和来源的总数）与 `POST /api/files/lookup`（按路径列表返回完整条目，最多 500 个）；仪表板的最近文件和收藏不再调用完整列表

✓ 测试：首次在真实浏览器（Chromium）中用模拟库测试界面：分页滚动、搜索、排序、切换到完整加载以及低于阈值的库。局限：分页显示未在触屏或手机上试过，也未用真实缩略图试过；分页搜索只检查名称和路径（不含标签）
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 超大規模ライブラリ：30,000 ファイルを超えると（変更可）、ライブラリのグリッドは一度に全件を読み込まなくなります。サーバーに最初のページを要求し、画面の下端に近づくと次のページを取得します。並べ替え（名前・サイズ・日付）と検索（名前またはパス）はサーバーが行います。実ブラウザーで 100,000 ファイルを実測：転送量は 66 MB から 0.2 MB に、JavaScript のメモリは約 40〜100 MB から約 13 MB になりました。ライブラリ全体を必要とする機能（種類・サイズ・重さ・状態・タグの絞り込み、お気に入り、フォルダー・タグ順、AI 検索、プロジェクトへの追加）は一度だけ全件読み込みを行い、その後は従来どおり動作します。しきい値未満では何も変わりません

✓ サーバー：一覧の 1 ページはそのページ分だけの処理になりました（100,000 ファイルで 435 ms から約 5 ms）。並べ替え `sort=name|size|date|folder-asc|desc` に対応。新しいルート `GET /api/files/summary`（拡張子別・ソース別の合計）と `POST /api/files/lookup`（パス一覧の完全なエントリ、最大 500 件）を追加。ダッシュボードは最近のファイルとお気に入りのために一覧全体を呼び出さなくなりました

✓ テスト：模擬ライブラリで、実ブラウザー（Chromium）による初めてのインターフェーステストを追加（ページ単位のスクロール、検索、並べ替え、全件読み込みへの切り替え、しきい値未満のライブラリ）。制限：ページ表示はタッチ画面やスマートフォン、実際のサムネイルでは未確認。ページ単位の検索は名前とパスのみ（タグは対象外）
</details>
