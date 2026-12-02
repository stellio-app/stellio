## Stellio v1.2.5
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Performances : l'interface (HTML, JavaScript, CSS, langues) est désormais envoyée compressée, compressée une seule fois puis gardée en mémoire : le script principal passe d'environ 1,5 Mo à 350 Ko, la page d'accueil de 520 Ko à 77 Ko. Le premier affichage est nettement plus rapide en Wi-Fi, à distance, sur mobile et sur Raspberry Pi

✓ Performances : la liste des fichiers s'affiche plus vite (environ 35 % de temps serveur en moins sur une bibliothèque de 20 000 fichiers) : plus d'expression régulière par fichier, dates des miniatures lues en une seule fois, noms de fichiers en UTF-8 direct (jusqu'à 3 fois plus léger en japonais ou chinois) ; les réponses de plus de 8 Ko sont compressées (au lieu de 64 Ko)

✓ Performances : la vérification des changements de la bibliothèque, interrogée toutes les 15 secondes par chaque navigateur ouvert, ne relit plus tout le fichier d'index quand rien n'a changé

✓ Performances : la base de données applique maintenant ses réglages à chaque connexion (écritures moins coûteuses sur carte SD et disque réseau) et gagne 4 index pour les requêtes de la bibliothèque (statut d'impression, étiquettes, photos)

✓ Performances : l'interface met en pause ses actualisations (imprimantes, atelier, notifications, détection de nouveaux fichiers) quand l'onglet est en arrière-plan et rattrape au retour ; le tri par étiquette n'est plus quadratique sur les grosses bibliothèques

✓ Nouveau : serveur MCP officiel (tools/stellio_mcp.py) : un assistant compatible MCP (Claude Desktop, Claude Code…) peut consulter vos fichiers, imprimantes, tâches, matières, historique et projets via l'API publique et un jeton que vous créez. Lecture seule par défaut, sans dépendance ; l'écriture doit être activée explicitement

✓ Nouveau : pagination facultative de la liste des fichiers (/api/files?limit=…&offset=…&q=…) pour les très grosses bibliothèques et les intégrations ; sans paramètre, la réponse reste identique

✓ Nouveau : notes Markdown par modèle (notice d'assemblage, réglages conseillés, liens) dans la fiche pièce, avec aperçu ; le texte est toujours échappé, seuls titres, gras, italique, code, listes, citations et liens http(s) sont rendus

✓ Nouveau : règles d'organisation avec NON, ET et OU : une condition supplémentaire par règle depuis l'écran (jusqu'à 4 par l'API) ; les règles existantes fonctionnent comme avant

✓ Plugins : nouveau bouton « Proposer un plugin » (page Plugins de l'application et du site) : une fiche à champs obligatoires (nom, identifiant, dépôt GitHub, description, licence, auteur, version testée, permissions, 4 engagements) qui prépare une proposition pré-remplie sur le dépôt officiel des plugins ; rien n'est envoyé avant votre validation sur GitHub

✓ Dépôt et site : deux fichiers .whl de 17 Mo retirés de la racine (et ignorés), README à jour dans les 8 langues, nouvelle page « Plugins » sur le site
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Performance: the interface (HTML, JavaScript, CSS, languages) is now sent compressed, compressed once and kept in memory: the main script goes from about 1.5 MB to 350 KB, the home page from 520 KB to 77 KB. First load is much faster over Wi-Fi, remotely, on mobile and on Raspberry Pi

✓ Performance: the file list loads faster (about 35% less server time on a 20,000-file library): no regular expression per file, thumbnail dates read in one pass, file names sent as direct UTF-8 (up to 3 times lighter in Japanese or Chinese); responses over 8 KB are compressed (instead of 64 KB)

✓ Performance: the library change check, polled every 15 seconds by each open browser, no longer rereads the whole index file when nothing has changed

✓ Performance: the database now applies its settings on every connection (cheaper writes on SD cards and network disks) and gains 4 indexes for library queries (print status, tags, photos)

✓ Performance: the interface pauses its refreshes (printers, workshop, notifications, new-file detection) while the tab is in the background and catches up on return; sorting by tag is no longer quadratic on large libraries

✓ New: official MCP server (tools/stellio_mcp.py): an MCP-compatible assistant (Claude Desktop, Claude Code…) can look up your files, printers, tasks, materials, history and projects through the public API and a token you create. Read-only by default, no dependencies; writing must be enabled explicitly

✓ New: optional pagination of the file list (/api/files?limit=…&offset=…&q=…) for very large libraries and integrations; without parameters the response is unchanged

✓ New: per-model Markdown notes (assembly notes, recommended settings, links) in the part sheet, with preview; the text is always escaped and only headings, bold, italic, code, lists, quotes and http(s) links are rendered

✓ New: organization rules with NOT, AND and OR: one extra condition per rule from the screen (up to 4 through the API); existing rules work as before

✓ Plugins: new « Suggest a plugin » button (Plugins page of the app and the website): a form with required fields (name, identifier, GitHub repository, description, license, author, tested version, permissions, 4 commitments) that prepares a pre-filled proposal on the official plugins repository; nothing is sent until you confirm on GitHub

✓ Repository and website: two 17 MB .whl files removed from the root (and ignored), READMEs updated in 8 languages, new « Plugins » page on the website
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Leistung: Die Oberfläche (HTML, JavaScript, CSS, Sprachen) wird jetzt komprimiert gesendet, einmal komprimiert und im Speicher gehalten: Das Hauptskript schrumpft von etwa 1,5 MB auf 350 KB, die Startseite von 520 KB auf 77 KB. Der erste Aufbau ist per WLAN, aus der Ferne, mobil und auf dem Raspberry Pi deutlich schneller

✓ Leistung: Die Dateiliste lädt schneller (rund 35 % weniger Serverzeit bei 20.000 Dateien): kein regulärer Ausdruck pro Datei, Vorschaubild-Daten in einem Durchgang, Dateinamen direkt als UTF-8 (bei Japanisch oder Chinesisch bis zu 3-mal kleiner); Antworten über 8 KB werden komprimiert (statt 64 KB)

✓ Leistung: Die Änderungsprüfung der Bibliothek, die jeder offene Browser alle 15 Sekunden abfragt, liest die Indexdatei nicht mehr komplett neu, wenn sich nichts geändert hat

✓ Leistung: Die Datenbank wendet ihre Einstellungen jetzt bei jeder Verbindung an (günstigere Schreibvorgänge auf SD-Karten und Netzlaufwerken) und erhält 4 Indizes für Bibliotheksabfragen (Druckstatus, Tags, Fotos)

✓ Leistung: Die Oberfläche pausiert ihre Aktualisierungen (Drucker, Werkstatt, Benachrichtigungen, Erkennung neuer Dateien), solange der Tab im Hintergrund ist, und holt sie bei der Rückkehr nach; die Sortierung nach Tag ist bei großen Bibliotheken nicht mehr quadratisch

✓ Neu: offizieller MCP-Server (tools/stellio_mcp.py): Ein MCP-fähiger Assistent (Claude Desktop, Claude Code …) kann Ihre Dateien, Drucker, Aufgaben, Materialien, den Verlauf und Projekte über die öffentliche API und einen selbst erstellten Token abfragen. Standardmäßig nur lesend, ohne Abhängigkeiten; Schreiben muss ausdrücklich aktiviert werden

✓ Neu: optionale Seitenaufteilung der Dateiliste (/api/files?limit=…&offset=…&q=…) für sehr große Bibliotheken und Integrationen; ohne Parameter bleibt die Antwort unverändert

✓ Neu: Markdown-Notizen pro Modell (Montageanleitung, empfohlene Einstellungen, Links) im Teileblatt, mit Vorschau; der Text wird stets maskiert, nur Überschriften, Fett, Kursiv, Code, Listen, Zitate und http(s)-Links werden dargestellt

✓ Neu: Organisationsregeln mit NICHT, UND und ODER: eine zusätzliche Bedingung pro Regel in der Oberfläche (bis zu 4 über die API); bestehende Regeln funktionieren wie bisher

✓ Plugins: neue Schaltfläche „Plugin vorschlagen“ (Plugins-Seite der App und der Website): ein Formular mit Pflichtfeldern (Name, Kennung, GitHub-Repository, Beschreibung, Lizenz, Autor, getestete Version, Berechtigungen, 4 Zusagen), das einen vorausgefüllten Vorschlag im offiziellen Plugin-Repository vorbereitet; erst nach Ihrer Bestätigung auf GitHub wird etwas gesendet

✓ Repository und Website: zwei 17-MB-.whl-Dateien aus dem Stammverzeichnis entfernt (und ignoriert), READMEs in 8 Sprachen aktualisiert, neue Seite „Plugins“ auf der Website
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Rendimiento: la interfaz (HTML, JavaScript, CSS, idiomas) ahora se envía comprimida, comprimida una sola vez y guardada en memoria: el script principal pasa de unos 1,5 MB a 350 KB y la página de inicio de 520 KB a 77 KB. La primera carga es mucho más rápida por Wi-Fi, en remoto, en móvil y en Raspberry Pi

✓ Rendimiento: la lista de archivos carga más rápido (alrededor de un 35 % menos de tiempo de servidor en una biblioteca de 20 000 archivos): sin expresión regular por archivo, fechas de miniaturas leídas de una vez, nombres en UTF-8 directo (hasta 3 veces más ligeros en japonés o chino); las respuestas de más de 8 KB se comprimen (antes 64 KB)

✓ Rendimiento: la comprobación de cambios de la biblioteca, consultada cada 15 segundos por cada navegador abierto, ya no relee todo el archivo de índice cuando nada ha cambiado

✓ Rendimiento: la base de datos aplica ahora sus ajustes en cada conexión (escrituras más baratas en tarjetas SD y discos de red) y gana 4 índices para las consultas de la biblioteca (estado de impresión, etiquetas, fotos)

✓ Rendimiento: la interfaz pausa sus actualizaciones (impresoras, taller, notificaciones, detección de archivos nuevos) cuando la pestaña está en segundo plano y se pone al día al volver; la ordenación por etiqueta ya no es cuadrática en bibliotecas grandes

✓ Novedad: servidor MCP oficial (tools/stellio_mcp.py): un asistente compatible con MCP (Claude Desktop, Claude Code…) puede consultar tus archivos, impresoras, tareas, materiales, historial y proyectos mediante la API pública y un token que tú creas. Solo lectura por defecto, sin dependencias; la escritura debe activarse explícitamente

✓ Novedad: paginación opcional de la lista de archivos (/api/files?limit=…&offset=…&q=…) para bibliotecas muy grandes e integraciones; sin parámetros la respuesta no cambia

✓ Novedad: notas Markdown por modelo (instrucciones de montaje, ajustes recomendados, enlaces) en la ficha de pieza, con vista previa; el texto siempre se escapa y solo se muestran títulos, negrita, cursiva, código, listas, citas y enlaces http(s)

✓ Novedad: reglas de organización con NO, Y y O: una condición adicional por regla desde la pantalla (hasta 4 por la API); las reglas existentes funcionan como antes

✓ Plugins: nuevo botón « Proponer un plugin » (página Plugins de la aplicación y del sitio): una ficha con campos obligatorios (nombre, identificador, repositorio de GitHub, descripción, licencia, autor, versión probada, permisos, 4 compromisos) que prepara una propuesta rellenada en el repositorio oficial de plugins; no se envía nada hasta que confirmes en GitHub

✓ Repositorio y sitio web: dos archivos .whl de 17 MB retirados de la raíz (e ignorados), README actualizados en 8 idiomas, nueva página « Plugins » en el sitio
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Desempenho: a interface (HTML, JavaScript, CSS, idiomas) agora é enviada comprimida, comprimida uma só vez e mantida em memória: o script principal passa de cerca de 1,5 MB para 350 KB e a página inicial de 520 KB para 77 KB. O primeiro carregamento é bem mais rápido em Wi-Fi, remotamente, no telemóvel e no Raspberry Pi

✓ Desempenho: a lista de ficheiros carrega mais depressa (cerca de 35 % menos tempo de servidor numa biblioteca de 20 000 ficheiros): sem expressão regular por ficheiro, datas das miniaturas lidas de uma vez, nomes em UTF-8 direto (até 3 vezes mais leves em japonês ou chinês); as respostas acima de 8 KB são comprimidas (antes 64 KB)

✓ Desempenho: a verificação de alterações da biblioteca, consultada a cada 15 segundos por cada navegador aberto, já não relê todo o ficheiro de índice quando nada mudou

✓ Desempenho: a base de dados aplica agora as suas definições em cada ligação (escritas mais baratas em cartões SD e discos de rede) e ganha 4 índices para as consultas da biblioteca (estado de impressão, etiquetas, fotos)

✓ Desempenho: a interface pausa as atualizações (impressoras, oficina, notificações, deteção de novos ficheiros) quando o separador está em segundo plano e recupera ao voltar; a ordenação por etiqueta deixa de ser quadrática em bibliotecas grandes

✓ Novo: servidor MCP oficial (tools/stellio_mcp.py): um assistente compatível com MCP (Claude Desktop, Claude Code…) pode consultar os seus ficheiros, impressoras, tarefas, materiais, histórico e projetos através da API pública e de um token que você cria. Só leitura por predefinição, sem dependências; a escrita tem de ser ativada explicitamente

✓ Novo: paginação opcional da lista de ficheiros (/api/files?limit=…&offset=…&q=…) para bibliotecas muito grandes e integrações; sem parâmetros a resposta não muda

✓ Novo: notas Markdown por modelo (instruções de montagem, definições recomendadas, ligações) na ficha da peça, com pré-visualização; o texto é sempre escapado e só títulos, negrito, itálico, código, listas, citações e ligações http(s) são apresentados

✓ Novo: regras de organização com NÃO, E e OU: uma condição adicional por regra no ecrã (até 4 pela API); as regras existentes funcionam como antes

✓ Plugins: novo botão « Propor um plugin » (página Plugins da aplicação e do site): uma ficha com campos obrigatórios (nome, identificador, repositório GitHub, descrição, licença, autor, versão testada, permissões, 4 compromissos) que prepara uma proposta pré-preenchida no repositório oficial de plugins; nada é enviado até confirmar no GitHub

✓ Repositório e site: dois ficheiros .whl de 17 MB retirados da raiz (e ignorados), README atualizados em 8 idiomas, nova página « Plugins » no site
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Prestazioni: l'interfaccia (HTML, JavaScript, CSS, lingue) viene ora inviata compressa, compressa una sola volta e tenuta in memoria: lo script principale passa da circa 1,5 MB a 350 KB e la pagina iniziale da 520 KB a 77 KB. Il primo caricamento è molto più rapido via Wi-Fi, da remoto, su mobile e su Raspberry Pi

✓ Prestazioni: l'elenco dei file si carica più in fretta (circa il 35 % di tempo server in meno su una libreria di 20 000 file): nessuna espressione regolare per file, date delle miniature lette in un solo passaggio, nomi in UTF-8 diretto (fino a 3 volte più leggeri in giapponese o cinese); le risposte oltre 8 KB sono compresse (prima 64 KB)

✓ Prestazioni: il controllo delle modifiche della libreria, interrogato ogni 15 secondi da ogni browser aperto, non rilegge più l'intero file indice se nulla è cambiato

✓ Prestazioni: il database applica ora le sue impostazioni a ogni connessione (scritture meno costose su schede SD e dischi di rete) e ottiene 4 indici per le query della libreria (stato di stampa, tag, foto)

✓ Prestazioni: l'interfaccia mette in pausa gli aggiornamenti (stampanti, officina, notifiche, rilevamento di nuovi file) quando la scheda è in background e recupera al ritorno; l'ordinamento per tag non è più quadratico sulle librerie grandi

✓ Novità: server MCP ufficiale (tools/stellio_mcp.py): un assistente compatibile con MCP (Claude Desktop, Claude Code…) può consultare file, stampanti, attività, materiali, cronologia e progetti tramite l'API pubblica e un token creato da te. Sola lettura per impostazione predefinita, senza dipendenze; la scrittura va attivata esplicitamente

✓ Novità: paginazione opzionale dell'elenco dei file (/api/files?limit=…&offset=…&q=…) per librerie molto grandi e integrazioni; senza parametri la risposta non cambia

✓ Novità: note Markdown per modello (istruzioni di montaggio, impostazioni consigliate, link) nella scheda del pezzo, con anteprima; il testo è sempre sottoposto a escape e vengono mostrati solo titoli, grassetto, corsivo, codice, elenchi, citazioni e link http(s)

✓ Novità: regole di organizzazione con NON, E e O: una condizione aggiuntiva per regola dalla schermata (fino a 4 tramite l'API); le regole esistenti funzionano come prima

✓ Plugin: nuovo pulsante « Proponi un plugin » (pagina Plugin dell'app e del sito): una scheda con campi obbligatori (nome, identificatore, repository GitHub, descrizione, licenza, autore, versione testata, permessi, 4 impegni) che prepara una proposta precompilata sul repository ufficiale dei plugin; non viene inviato nulla finché non confermi su GitHub

✓ Repository e sito: due file .whl da 17 MB rimossi dalla radice (e ignorati), README aggiornati in 8 lingue, nuova pagina « Plugin » sul sito
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 性能：界面（HTML、JavaScript、CSS、语言文件）现在以压缩方式发送，只压缩一次并缓存在内存中：主脚本由约 1.5 MB 降至 350 KB，首页由 520 KB 降至 77 KB。通过 Wi-Fi、远程、手机和树莓派首次加载明显更快

✓ 性能：文件列表加载更快（在 20,000 个文件的库中服务器耗时减少约 35%）：不再对每个文件执行正则、缩略图日期一次性读取、文件名直接使用 UTF-8（日文或中文最多缩小到三分之一）；超过 8 KB 的响应即压缩（原为 64 KB）

✓ 性能：每个打开的浏览器每 15 秒查询一次的库变更检查，在没有变化时不再重新读取整个索引文件

✓ 性能：数据库现在在每个连接上应用其设置（在 SD 卡和网络磁盘上写入更省），并为库查询（打印状态、标签、照片）新增 4 个索引

✓ 性能：标签页处于后台时，界面暂停刷新（打印机、工坊、通知、新文件检测），返回时立即补上；在大型库中按标签排序不再是二次复杂度

✓ 新增：官方 MCP 服务器（tools/stellio_mcp.py）：支持 MCP 的助手（Claude Desktop、Claude Code 等）可通过公共 API 和您创建的令牌查询文件、打印机、任务、材料、历史和项目。默认只读、无依赖；写入需明确开启

✓ 新增：文件列表可选分页（/api/files?limit=…&offset=…&q=…），适用于超大型库和集成；不带参数时响应不变

✓ 新增：每个模型的 Markdown 备注（装配说明、推荐设置、链接），位于零件卡中并带预览；文本始终经过转义，仅渲染标题、粗体、斜体、代码、列表、引用和 http(s) 链接

✓ 新增：整理规则支持“非”、“且”和“或”：界面中每条规则可加一个附加条件（通过 API 最多 4 个）；现有规则的行为不变

✓ 插件：新增“提交插件”按钮（应用和网站的插件页面）：带必填项的表单（名称、标识、GitHub 仓库、描述、许可证、作者、测试版本、权限、4 项承诺），在官方插件仓库中预先填写提案；在 GitHub 上确认之前不会发送任何内容

✓ 仓库和网站：根目录中两个 17 MB 的 .whl 文件已移除（并被忽略），8 种语言的 README 已更新，网站新增“插件”页面
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ パフォーマンス：画面（HTML、JavaScript、CSS、言語ファイル）を圧縮して送信するようになりました。圧縮は 1 回だけ行いメモリに保持します。メインスクリプトは約 1.5 MB から 350 KB、トップページは 520 KB から 77 KB に。Wi-Fi、リモート、モバイル、Raspberry Pi での初回表示が大幅に速くなります

✓ パフォーマンス：ファイル一覧の読み込みが高速化（20,000 ファイルのライブラリでサーバー時間が約 35% 減）：ファイルごとの正規表現を廃止、サムネイル日時を一括取得、ファイル名を直接 UTF-8 で送信（日本語・中国語で最大 3 分の 1）。8 KB を超える応答を圧縮（従来は 64 KB）

✓ パフォーマンス：開いている各ブラウザが 15 秒ごとに問い合わせるライブラリの変更確認が、変更がないときはインデックスファイル全体を再読み込みしなくなりました

✓ パフォーマンス：データベースの設定を接続ごとに適用（SD カードやネットワークディスクでの書き込みが軽く）、ライブラリのクエリ（印刷状況、タグ、写真）用に 4 つのインデックスを追加

✓ パフォーマンス：タブがバックグラウンドの間は更新（プリンター、ワークショップ、通知、新規ファイル検出）を一時停止し、戻ったときにすぐ追いつきます。大規模ライブラリでのタグ順ソートが二次時間でなくなりました

✓ 新機能：公式 MCP サーバー（tools/stellio_mcp.py）：MCP 対応アシスタント（Claude Desktop、Claude Code など）が、公開 API とご自身で作成したトークンを通じて、ファイル、プリンター、タスク、材料、履歴、プロジェクトを参照できます。既定は読み取り専用で依存関係なし。書き込みは明示的に有効にする必要があります

✓ 新機能：ファイル一覧の任意ページング（/api/files?limit=…&offset=…&q=…）。非常に大きなライブラリや連携向けで、パラメーターなしでは応答は従来どおりです

✓ 新機能：モデルごとの Markdown メモ（組み立て手順、推奨設定、リンク）をパーツシートに追加し、プレビュー付き。テキストは常にエスケープされ、見出し、太字、斜体、コード、リスト、引用、http(s) リンクのみ表示されます

✓ 新機能：整理ルールで NOT、AND、OR が使用可能に：画面からルールごとに追加条件を 1 つ（API では最大 4 つ）。既存のルールは従来どおり動作します

✓ プラグイン：新しい「プラグインを提案」ボタン（アプリとサイトのプラグインページ）：必須項目（名前、識別子、GitHub リポジトリ、説明、ライセンス、作者、動作確認バージョン、権限、4 つの確認事項）のフォームで、公式プラグインリポジトリに入力済みの提案を用意します。GitHub で確定するまで何も送信されません

✓ リポジトリとサイト：ルートにあった 17 MB の .whl ファイル 2 つを削除（今後は無視）、8 言語の README を更新、サイトに新しい「プラグイン」ページを追加
</details>

