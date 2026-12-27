## Stellio v1.4.9
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Sécurité : le chargement des routes des modules et des plugins n'évalue plus de texte (table de décorateurs explicite).  
✓ Sécurité : lecture des archives 3MF/AMF plafonnée par entrée (256 Mo, 1 Go pour les G-code) pour éviter la saturation mémoire.  
✓ Sécurité : la page de connexion ne reçoit plus l'adresse d'accès distant ; /api/network-info ne la renvoie qu'une fois connecté.  
✓ Sécurité : cookie de session sécurisé détecté aussi derrière un proxy (Forwarded, X-Forwarded-Ssl) ; durée de session réglable avec STELLIO_SESSION_DAYS (1 à 90 jours).  
✓ Corbeille : le nom de table d'un élément restauré est contrôlé avant toute requête ; test qui bloque l'ajout non relu de SQL construit en texte.  
✓ Redémarrage de Stellio (après mise à jour d'un plugin) : la relance passe maintenant par un script relais comme la mise à jour de Stellio, avec journal dans le dossier temporaire (stellio_restart_relay.log).  
✓ Imprimantes Bambu Lab : lecture corrigée des bobines AMS (AMS, AMS HT, AMS 3H de la H3C : unités, humidité, bobine active et bobine externe) ; dimensions H2C, H3C et P3C ajoutées.  
✓ Envoi au slicer avec réglages : les fichiers par plaque d'un 3MF Bambu/Orca (machine_settings_N, process_settings_N, filament_settings_N) sont retirés quand tu choisis tes propres profils, sinon le slicer gardait l'imprimante d'origine (ex. H3C) à la place de la tienne.  
✓ Envoi au slicer d'un 3MF Bambu avec un profil de réglages : si le profil est prévu pour une autre imprimante (compatible_printers), l'imprimante de ce profil remplace celle du fichier au lieu de garder la Bambu d'origine.  
✓ Envoyer au slicer : indicateur de travail (bouton avec roue, curseur d'attente, message « Préparation du fichier… ») ; recherche des profils parents Orca/Bambu améliorée (index des fournisseurs comme « Custom » et profils dont le nom est en fin de fichier).  
✓ Profils parents Orca/Bambu introuvables : la console affiche maintenant un diagnostic (état des dossiers parcourus, fichiers au nom proche) pour retrouver le profil manquant.  
✓ Profils système OrcaSlicer récents (archives .opc, ex. « Custom » avec MyKlipper) : leurs profils parents sont maintenant lus, ce qui complète les réglages et l'imprimante envoyés au slicer.  
✓ Slicers dérivés d'Orca (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca…) : dossiers de profils système mieux détectés, y compris les dossiers utilisateur numérotés (user123…).  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Security: module and plugin routes are no longer registered by evaluating text (explicit decorator table).  
✓ Security: 3MF/AMF archive reads are capped per entry (256 MB, 1 GB for G-code) to avoid memory exhaustion.  
✓ Security: the login page no longer receives the remote access address; /api/network-info only returns it once signed in.  
✓ Security: secure session cookie is also detected behind a proxy (Forwarded, X-Forwarded-Ssl); session length adjustable with STELLIO_SESSION_DAYS (1 to 90 days).  
✓ Trash: the table name of a restored item is checked before any query; a test now blocks unreviewed additions of text-built SQL.  
✓ Stellio restart (after a plugin update): relaunch now goes through a relay script like the Stellio update, with a log in the temp folder (stellio_restart_relay.log).  
✓ Bambu Lab printers: fixed reading of AMS spools (AMS, AMS HT, the H3C's AMS 3H: units, humidity, active spool and external spool); H2C, H3C and P3C bed sizes added.  
✓ Send to slicer with settings: per-plate files of a Bambu/Orca 3MF (machine_settings_N, process_settings_N, filament_settings_N) are removed when you pick your own profiles; the slicer used to keep the original printer (e.g. H3C) instead of yours.  
✓ Send a Bambu 3MF to the slicer with a process profile: if the profile targets another printer (compatible_printers), that printer replaces the file's one instead of keeping the original Bambu.  
✓ Send to slicer: working indicator (spinner button, wait cursor, “Preparing the file…” message); better lookup of Orca/Bambu parent profiles (vendor indexes such as “Custom” and profiles whose name sits late in the file).  
✓ Missing Orca/Bambu parent profiles: the console now prints a diagnostic (state of the searched folders, similarly named files) to locate the missing profile.  
✓ Recent OrcaSlicer system profiles (.opc archives, e.g. “Custom” with MyKlipper): their parent profiles are now read, completing the settings and printer sent to the slicer.  
✓ Orca-based slicers (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca…): system profile folders better detected, including numbered user folders (user123…).  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sicherheit: Routen von Modulen und Plugins werden nicht mehr über ausgewerteten Text registriert (explizite Dekorator-Tabelle).  
✓ Sicherheit: Das Lesen von 3MF/AMF-Archiven ist pro Eintrag begrenzt (256 MB, 1 GB für G-Code), um Speicherüberlauf zu vermeiden.  
✓ Sicherheit: Die Anmeldeseite erhält die Adresse des Fernzugriffs nicht mehr; /api/network-info liefert sie erst nach der Anmeldung.  
✓ Sicherheit: Sicheres Sitzungs-Cookie wird auch hinter einem Proxy erkannt (Forwarded, X-Forwarded-Ssl); Sitzungsdauer über STELLIO_SESSION_DAYS einstellbar (1 bis 90 Tage).  
✓ Papierkorb: Der Tabellenname eines wiederhergestellten Elements wird vor jeder Abfrage geprüft; ein Test blockiert ungeprüfte neue, als Text gebaute SQL-Abfragen.  
✓ Neustart von Stellio (nach einem Plugin-Update): Der Neustart läuft jetzt wie das Stellio-Update über ein Relais-Skript, mit Protokoll im Temp-Ordner (stellio_restart_relay.log).  
✓ Bambu-Lab-Drucker: Auslesen der AMS-Spulen korrigiert (AMS, AMS HT, AMS 3H der H3C: Einheiten, Feuchtigkeit, aktive und externe Spule); Druckbettgrößen von H2C, H3C und P3C ergänzt.  
✓ An Slicer senden mit Einstellungen: Plattenspezifische Dateien eines Bambu/Orca-3MF (machine_settings_N, process_settings_N, filament_settings_N) werden entfernt, wenn du eigene Profile wählst; zuvor behielt der Slicer den ursprünglichen Drucker (z. B. H3C).  
✓ Bambu-3MF mit Prozessprofil an den Slicer senden: Ist das Profil für einen anderen Drucker vorgesehen (compatible_printers), ersetzt dieser Drucker den der Datei, statt den ursprünglichen Bambu zu behalten.  
✓ An Slicer senden: Fortschrittsanzeige (Button mit Spinner, Warte-Cursor, Meldung „Datei wird vorbereitet…“); bessere Suche nach Orca/Bambu-Elternprofilen (Hersteller-Indizes wie „Custom“ und Profile mit spät stehendem Namen).  
✓ Fehlende Orca/Bambu-Elternprofile: Die Konsole zeigt jetzt eine Diagnose (Zustand der durchsuchten Ordner, ähnlich benannte Dateien), um das fehlende Profil zu finden.  
✓ Neuere OrcaSlicer-Systemprofile (.opc-Archive, z. B. „Custom“ mit MyKlipper): Deren Elternprofile werden jetzt gelesen und vervollständigen Einstellungen und Drucker für den Slicer.  
✓ Orca-basierte Slicer (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca …): Systemprofil-Ordner werden besser erkannt, auch nummerierte Benutzerordner (user123 …).  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Seguridad: las rutas de módulos y plugins ya no se registran evaluando texto (tabla explícita de decoradores).  
✓ Seguridad: la lectura de archivos 3MF/AMF está limitada por entrada (256 MB, 1 GB para G-code) para evitar saturar la memoria.  
✓ Seguridad: la página de inicio de sesión ya no recibe la dirección de acceso remoto; /api/network-info solo la devuelve con la sesión iniciada.  
✓ Seguridad: la cookie de sesión segura también se detecta tras un proxy (Forwarded, X-Forwarded-Ssl); duración de sesión ajustable con STELLIO_SESSION_DAYS (1 a 90 días).  
✓ Papelera: el nombre de tabla de un elemento restaurado se comprueba antes de cualquier consulta; una prueba bloquea añadir SQL construido con texto sin revisar.  
✓ Reinicio de Stellio (tras actualizar un plugin): el reinicio pasa ahora por un script de relevo como la actualización de Stellio, con registro en la carpeta temporal (stellio_restart_relay.log).  
✓ Impresoras Bambu Lab: corregida la lectura de las bobinas AMS (AMS, AMS HT, AMS 3H de la H3C: unidades, humedad, bobina activa y externa); añadidas las dimensiones de H2C, H3C y P3C.  
✓ Envío al slicer con ajustes: los archivos por placa de un 3MF Bambu/Orca (machine_settings_N, process_settings_N, filament_settings_N) se eliminan al elegir tus perfiles; antes el slicer conservaba la impresora original (p. ej. H3C) en lugar de la tuya.  
✓ Envío de un 3MF Bambu al slicer con un perfil de proceso: si el perfil es para otra impresora (compatible_printers), esa impresora sustituye a la del archivo en lugar de conservar la Bambu original.  
✓ Enviar al slicer: indicador de trabajo (botón con rueda, cursor de espera, mensaje «Preparando el archivo…»); mejor búsqueda de perfiles padre Orca/Bambu (índices de fabricante como «Custom» y perfiles con el nombre al final del archivo).  
✓ Perfiles padre Orca/Bambu no encontrados: la consola muestra ahora un diagnóstico (estado de las carpetas recorridas, archivos de nombre parecido) para localizar el perfil que falta.  
✓ Perfiles de sistema recientes de OrcaSlicer (archivos .opc, p. ej. «Custom» con MyKlipper): ahora se leen sus perfiles padre, completando los ajustes y la impresora enviados al slicer.  
✓ Slicers derivados de Orca (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca…): mejor detección de las carpetas de perfiles del sistema, incluidas las carpetas de usuario numeradas (user123…).  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Segurança: as rotas de módulos e plugins já não são registadas avaliando texto (tabela explícita de decoradores).  
✓ Segurança: a leitura de arquivos 3MF/AMF é limitada por entrada (256 MB, 1 GB para G-code) para evitar saturar a memória.  
✓ Segurança: a página de início de sessão já não recebe o endereço de acesso remoto; /api/network-info só o devolve com a sessão iniciada.  
✓ Segurança: o cookie de sessão seguro também é detetado atrás de um proxy (Forwarded, X-Forwarded-Ssl); duração da sessão ajustável com STELLIO_SESSION_DAYS (1 a 90 dias).  
✓ Lixeira: o nome da tabela de um item restaurado é verificado antes de qualquer consulta; um teste bloqueia a adição de SQL construído com texto sem revisão.  
✓ Reinício do Stellio (após atualizar um plugin): o reinício passa agora por um script de relé como a atualização do Stellio, com registo na pasta temporária (stellio_restart_relay.log).  
✓ Impressoras Bambu Lab: corrigida a leitura das bobinas AMS (AMS, AMS HT, AMS 3H da H3C: unidades, humidade, bobina ativa e externa); adicionadas as dimensões da H2C, H3C e P3C.  
✓ Envio ao slicer com definições: os ficheiros por placa de um 3MF Bambu/Orca (machine_settings_N, process_settings_N, filament_settings_N) são removidos ao escolher os teus perfis; antes o slicer mantinha a impressora original (ex. H3C) em vez da tua.  
✓ Envio de um 3MF Bambu ao slicer com um perfil de processo: se o perfil é para outra impressora (compatible_printers), essa impressora substitui a do ficheiro em vez de manter a Bambu original.  
✓ Enviar ao slicer: indicador de trabalho (botão com roda, cursor de espera, mensagem «A preparar o ficheiro…»); melhor pesquisa de perfis pai Orca/Bambu (índices de fabricante como «Custom» e perfis com o nome no fim do ficheiro).  
✓ Perfis pai Orca/Bambu não encontrados: a consola mostra agora um diagnóstico (estado das pastas pesquisadas, ficheiros com nome parecido) para localizar o perfil em falta.  
✓ Perfis de sistema recentes do OrcaSlicer (arquivos .opc, ex. «Custom» com MyKlipper): os perfis pai são agora lidos, completando as definições e a impressora enviadas ao slicer.  
✓ Slicers derivados do Orca (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca…): melhor deteção das pastas de perfis do sistema, incluindo pastas de utilizador numeradas (user123…).  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Sicurezza: le route di moduli e plugin non vengono più registrate valutando testo (tabella esplicita di decoratori).  
✓ Sicurezza: la lettura degli archivi 3MF/AMF è limitata per voce (256 MB, 1 GB per il G-code) per evitare la saturazione della memoria.  
✓ Sicurezza: la pagina di accesso non riceve più l'indirizzo di accesso remoto; /api/network-info lo restituisce solo dopo l'accesso.  
✓ Sicurezza: il cookie di sessione sicuro viene rilevato anche dietro un proxy (Forwarded, X-Forwarded-Ssl); durata della sessione regolabile con STELLIO_SESSION_DAYS (da 1 a 90 giorni).  
✓ Cestino: il nome della tabella di un elemento ripristinato viene verificato prima di ogni query; un test blocca l'aggiunta non rivista di SQL costruito con testo.  
✓ Riavvio di Stellio (dopo l'aggiornamento di un plugin): il riavvio passa ora da uno script di inoltro come l'aggiornamento di Stellio, con log nella cartella temporanea (stellio_restart_relay.log).  
✓ Stampanti Bambu Lab: corretta la lettura delle bobine AMS (AMS, AMS HT, AMS 3H della H3C: unità, umidità, bobina attiva ed esterna); aggiunte le dimensioni di H2C, H3C e P3C.  
✓ Invio allo slicer con impostazioni: i file per piatto di un 3MF Bambu/Orca (machine_settings_N, process_settings_N, filament_settings_N) vengono rimossi quando scegli i tuoi profili; prima lo slicer manteneva la stampante originale (es. H3C) al posto della tua.  
✓ Invio di un 3MF Bambu allo slicer con un profilo di processo: se il profilo è per un'altra stampante (compatible_printers), quella stampante sostituisce quella del file invece di mantenere la Bambu originale.  
✓ Invia allo slicer: indicatore di lavoro (pulsante con rotella, cursore di attesa, messaggio «Preparazione del file…»); migliore ricerca dei profili genitore Orca/Bambu (indici dei produttori come «Custom» e profili con il nome a fine file).  
✓ Profili genitore Orca/Bambu non trovati: la console mostra ora una diagnostica (stato delle cartelle esaminate, file con nome simile) per individuare il profilo mancante.  
✓ Profili di sistema recenti di OrcaSlicer (archivi .opc, es. «Custom» con MyKlipper): i profili genitore vengono ora letti, completando le impostazioni e la stampante inviate allo slicer.  
✓ Slicer derivati da Orca (Snapmaker Orca, Creality Print, Elegoo, Anycubic, Sovol, QIDI, Flashforge Orca…): migliore rilevamento delle cartelle dei profili di sistema, comprese le cartelle utente numerate (user123…).  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 安全：模块和插件的路由不再通过求值文本注册（明确的装饰器表）。  
✓ 安全：3MF/AMF 压缩包按条目限制读取大小（256 MB，G-code 为 1 GB），避免内存耗尽。  
✓ 安全：登录页面不再收到远程访问地址；/api/network-info 仅在登录后返回该地址。  
✓ 安全：在代理（Forwarded、X-Forwarded-Ssl）后也能识别安全会话 Cookie；可通过 STELLIO_SESSION_DAYS 设置会话时长（1 至 90 天）。  
✓ 回收站：还原项目前会检查表名；新增测试，阻止未经审查新增以文本拼接的 SQL。  
✓ Stellio 重启（插件更新后）：现在与 Stellio 更新一样通过中继脚本重新启动，并在临时文件夹中记录日志（stellio_restart_relay.log）。  
✓ Bambu Lab 打印机：修正 AMS 料盘读取（AMS、AMS HT、H3C 的 AMS 3H：单元、湿度、当前料盘和外挂料盘）；新增 H2C、H3C、P3C 的打印尺寸。  
✓ 带设置发送到切片软件：选择自己的配置时，会移除 Bambu/Orca 3MF 中按盘保存的文件（machine_settings_N、process_settings_N、filament_settings_N）；此前切片软件会沿用原打印机（如 H3C）而非你的打印机。  
✓ 将 Bambu 3MF 与工艺配置一并发送到切片软件：若该配置针对其他打印机（compatible_printers），则用该打印机替换文件中的打印机，而不是保留原来的 Bambu。  
✓ 发送到切片软件：增加处理中提示（带转圈的按钮、等待光标、“正在准备文件…”消息）；改进 Orca/Bambu 父配置的查找（如“Custom”的厂商索引，以及名称位于文件末尾的配置）。  
✓ 找不到 Orca/Bambu 父配置时：控制台现在会输出诊断信息（已搜索文件夹的状态、名称相近的文件），便于定位缺失的配置。  
✓ 较新的 OrcaSlicer 系统配置（.opc 压缩包，例如带 MyKlipper 的“Custom”）：现在会读取其父配置，使发送到切片软件的设置和打印机完整。  
✓ 基于 Orca 的切片软件（Snapmaker Orca、Creality Print、Elegoo、Anycubic、Sovol、QIDI、Flashforge Orca 等）：更好地识别系统配置文件夹，包括带编号的用户文件夹（user123…）。  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ セキュリティ：モジュールとプラグインのルートをテキストの評価で登録しなくなりました（明示的なデコレータ表）。  
✓ セキュリティ：3MF/AMF アーカイブの読み込みをエントリごとに制限（256 MB、G-code は 1 GB）し、メモリ枯渇を防ぎます。  
✓ セキュリティ：ログイン画面にリモートアクセスのアドレスを渡さなくなりました。/api/network-info はログイン後のみ返します。  
✓ セキュリティ：プロキシ（Forwarded、X-Forwarded-Ssl）の背後でもセキュアなセッション Cookie を検出。STELLIO_SESSION_DAYS でセッション期間を設定可能（1〜90 日）。  
✓ ごみ箱：復元する項目のテーブル名をクエリ前に検証。テキストで組み立てた SQL の未確認の追加をテストで阻止します。  
✓ Stellio の再起動（プラグイン更新後）：Stellio 本体の更新と同様にリレースクリプト経由で再起動し、一時フォルダーにログ（stellio_restart_relay.log）を残します。  
✓ Bambu Lab プリンター：AMS スプールの読み取りを修正（AMS、AMS HT、H3C の AMS 3H：ユニット、湿度、使用中スプール、外部スプール）。H2C、H3C、P3C のサイズを追加。  
✓ 設定付きでスライサーへ送信：自分のプロファイルを選ぶと、Bambu/Orca 3MF のプレート別ファイル（machine_settings_N、process_settings_N、filament_settings_N）を削除します。以前はスライサーが元のプリンター（例：H3C）を使い続けていました。  
✓ Bambu の 3MF をプロセスプロファイル付きでスライサーへ送信：プロファイルが別のプリンター（compatible_printers）向けなら、元の Bambu ではなくそのプリンターでファイルの設定を置き換えます。  
✓ スライサーへ送信：処理中の表示（スピナー付きボタン、待機カーソル、「ファイルを準備しています…」メッセージ）を追加。Orca/Bambu の親プロファイル検索を改善（「Custom」などのベンダー索引、名前がファイル末尾にあるプロファイル）。  
✓ Orca/Bambu の親プロファイルが見つからない場合：コンソールに診断（検索したフォルダーの状態、名前の近いファイル）を表示し、不足しているプロファイルを特定しやすくしました。  
✓ 最近の OrcaSlicer システムプロファイル（.opc アーカイブ。例：MyKlipper を含む「Custom」）：親プロファイルを読み込み、スライサーへ送る設定とプリンターを補完します。  
✓ Orca 派生のスライサー（Snapmaker Orca、Creality Print、Elegoo、Anycubic、Sovol、QIDI、Flashforge Orca など）：システムプロファイルのフォルダー検出を改善し、番号付きユーザーフォルダー（user123…）にも対応。  
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
