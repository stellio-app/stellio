## Stellio v1.2.8
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Règles d'organisation : vous pouvez maintenant enchaîner jusqu'à 4 conditions supplémentaires, chacune reliée à la précédente par ET ou OU (avec NON au choix), ET étant prioritaire sur OU (A ET B OU C = (A ET B) OU C) ; les lignes se gèrent depuis l'écran (« + Ajouter une condition », « Retirer ») et les règles existantes fonctionnent comme avant

✓ Site : la page Plugins utilise désormais les fichiers de langue du site comme les autres pages (une seule source de traduction, plus de textes en double dans la page)

✓ Démarrage et poids : nouvel outil `tools/bench_startup.py` (temps de démarrage, mémoire, compilation JavaScript, poids brut et compressé de l'interface) ; des garde-fous de taille dans les tests évitent que l'interface grossisse sans qu'on le décide ; l'image Docker précompile le code de ses modules. Mesure : la compilation JavaScript de l'interface ne pèse que ≈ 20 ms sur un PC, le démarrage du serveur ≈ 3 s dont ≈ 1,5 s pour charger la bibliothèque 3D (trimesh), volontairement laissée telle quelle
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Organization rules: you can now chain up to 4 extra conditions, each linked to the previous one by AND or OR (with an optional NOT), AND taking priority over OR (A AND B OR C = (A AND B) OR C); rows are managed from the screen (“+ Add a condition”, “Remove”) and existing rules work as before

✓ Website: the Plugins page now uses the site's language files like the other pages (a single source of translation, no duplicated texts in the page)

✓ Startup and weight: new tool `tools/bench_startup.py` (startup time, memory, JavaScript compile time, raw and compressed interface size); size guards in the tests keep the interface from growing unnoticed; the Docker image precompiles its modules' code. Measured: the interface's JavaScript compile is only ≈ 20 ms on a PC, server startup ≈ 3 s of which ≈ 1.5 s loading the 3D library (trimesh), deliberately left as is
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Organisationsregeln: Sie können jetzt bis zu 4 weitere Bedingungen verketten, jede mit der vorherigen durch UND oder ODER verbunden (mit optionalem NICHT), wobei UND Vorrang vor ODER hat (A UND B ODER C = (A UND B) ODER C); die Zeilen werden in der Oberfläche verwaltet („+ Bedingung hinzufügen“, „Entfernen“), bestehende Regeln funktionieren wie bisher

✓ Website: Die Seite Plugins nutzt jetzt wie die anderen Seiten die Sprachdateien der Website (eine einzige Übersetzungsquelle, keine doppelten Texte in der Seite)

✓ Start und Gewicht: neues Werkzeug `tools/bench_startup.py` (Startzeit, Speicher, JavaScript-Kompilierung, Roh- und komprimierte Größe der Oberfläche); Größenwächter in den Tests verhindern unbemerktes Wachstum der Oberfläche; das Docker-Image kompiliert den Code seiner Module vor. Gemessen: Die JavaScript-Kompilierung der Oberfläche kostet nur ≈ 20 ms am PC, der Serverstart ≈ 3 s, davon ≈ 1,5 s für die 3D-Bibliothek (trimesh), bewusst unverändert gelassen
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Reglas de organización: ahora puedes encadenar hasta 4 condiciones adicionales, cada una unida a la anterior con Y u O (con NO opcional), con Y prioritario sobre O (A Y B O C = (A Y B) O C); las filas se gestionan desde la pantalla (« + Añadir una condición », « Quitar ») y las reglas existentes funcionan como antes

✓ Sitio web: la página Plugins usa ahora los archivos de idioma del sitio como las demás páginas (una sola fuente de traducción, sin textos duplicados en la página)

✓ Arranque y peso: nueva herramienta `tools/bench_startup.py` (tiempo de arranque, memoria, compilación de JavaScript, peso bruto y comprimido de la interfaz); límites de tamaño en las pruebas evitan que la interfaz crezca sin decidirlo; la imagen Docker precompila el código de sus módulos. Medido: la compilación de JavaScript de la interfaz solo cuesta ≈ 20 ms en un PC, el arranque del servidor ≈ 3 s, de los cuales ≈ 1,5 s para cargar la biblioteca 3D (trimesh), dejada así a propósito
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Regras de organização: pode agora encadear até 4 condições adicionais, cada uma ligada à anterior por E ou OU (com NÃO opcional), com E prioritário sobre OU (A E B OU C = (A E B) OU C); as linhas gerem-se no ecrã (« + Adicionar uma condição », « Remover ») e as regras existentes funcionam como antes

✓ Site: a página Plugins usa agora os ficheiros de idioma do site como as outras páginas (uma única fonte de tradução, sem textos duplicados na página)

✓ Arranque e peso: nova ferramenta `tools/bench_startup.py` (tempo de arranque, memória, compilação de JavaScript, peso bruto e comprimido da interface); limites de tamanho nos testes evitam que a interface cresça sem se decidir; a imagem Docker pré-compila o código dos seus módulos. Medido: a compilação de JavaScript da interface custa apenas ≈ 20 ms num PC, o arranque do servidor ≈ 3 s, dos quais ≈ 1,5 s para carregar a biblioteca 3D (trimesh), deixada propositadamente como está
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Regole di organizzazione: ora puoi concatenare fino a 4 condizioni aggiuntive, ciascuna collegata alla precedente da E oppure O (con NON facoltativo), con E prioritario su O (A E B O C = (A E B) O C); le righe si gestiscono dalla schermata (« + Aggiungi una condizione », « Rimuovi ») e le regole esistenti funzionano come prima

✓ Sito: la pagina Plugin usa ora i file di lingua del sito come le altre pagine (un'unica fonte di traduzione, nessun testo duplicato nella pagina)

✓ Avvio e peso: nuovo strumento `tools/bench_startup.py` (tempo di avvio, memoria, compilazione JavaScript, peso grezzo e compresso dell'interfaccia); limiti di dimensione nei test evitano che l'interfaccia cresca senza deciderlo; l'immagine Docker precompila il codice dei suoi moduli. Misurato: la compilazione JavaScript dell'interfaccia costa solo ≈ 20 ms su un PC, l'avvio del server ≈ 3 s di cui ≈ 1,5 s per caricare la libreria 3D (trimesh), lasciata volutamente così
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 整理规则：现在可串联最多 4 个附加条件，每个与前一个以“且”或“或”连接（可选“非”），“且”优先于“或”（A 且 B 或 C = (A 且 B) 或 C）；在界面中管理各行（“+ 添加条件”、“移除”），现有规则行为不变

✓ 网站：插件页面现在和其他页面一样使用网站的语言文件（只有一个翻译来源，页面内不再有重复文本）

✓ 启动与体积：新增工具 `tools/bench_startup.py`（启动时间、内存、JavaScript 编译时间、界面原始与压缩体积）；测试中的体积护栏防止界面在无人察觉时变大；Docker 镜像预编译其模块代码。实测：界面的 JavaScript 编译在电脑上仅约 20 毫秒，服务器启动约 3 秒，其中约 1.5 秒用于加载 3D 库（trimesh），有意保持不变
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 整理ルール：追加条件を最大 4 つまで連結でき、それぞれ直前の条件と AND または OR で結べます（NOT も任意）。AND は OR より優先されます（A AND B OR C = (A AND B) OR C）。行は画面から管理でき（「+ 条件を追加」「削除」）、既存のルールは従来どおり動作します

✓ サイト：プラグインページが他のページと同様にサイトの言語ファイルを使うようになりました（翻訳の出所は 1 つで、ページ内の重複テキストはなくなりました）

✓ 起動とサイズ：新ツール `tools/bench_startup.py`（起動時間、メモリ、JavaScript コンパイル時間、画面の生サイズと圧縮サイズ）を追加。テストのサイズ上限で、画面が気づかないうちに肥大化するのを防ぎます。Docker イメージはモジュールのコードを事前コンパイルします。計測結果：画面の JavaScript コンパイルは PC で約 20 ミリ秒、サーバー起動は約 3 秒（うち約 1.5 秒が 3D ライブラリ trimesh の読み込み）で、意図的にそのままにしています
</details>

