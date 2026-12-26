## Stellio v1.4.8
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Sécurité : un corps JSON invalide (absent, tronqué, ni objet, ou champ de chemin, de nom ou d'identifiant d'un type impossible) reçoit désormais une réponse 400 claire au lieu d'une erreur 500 sur toute l'API, y compris la connexion et la réinitialisation du mot de passe  
✓ Bibliothèque sur téléphone (portrait) : deux miniatures par ligne, cartes moins hautes, boutons étoile, étiquettes et suppression bien séparés et infobulle d'état (envoyé au slicer, imprimé, source) qui ne déborde plus  
✓ Slicer : l'envoi vers Cura lançait CuraEngine (le moteur de tranchage en ligne de commande) au lieu de l'application Cura, ce qui ne montrait rien ; Stellio ouvre maintenant l'interface de Cura (UltiMaker-Cura.exe, Cura.exe…), et les chemins réseau (\\NAS\partage) sont transmis au slicer avec des antislashs sous Windows  
✓ Slicer : l'envoi est journalisé (commande lancée, processus, code de sortie) dans la console de diagnostic ; un slicer qui se ferme aussitôt avec une erreur est signalé, et si le slicer choisi est introuvable un avertissement indique que le fichier a été ouvert avec l'application par défaut du système au lieu d'afficher un succès trompeur  
✓ Comptes : un jeton ou cookie Printables contenant des caractères invalides (par exemple « … » ou « → », signe d'une copie tronquée) est désormais signalé clairement au lieu de provoquer une erreur d'encodage  
✓ Comptes : à la création d'un compte, le champ de réponse à la question secrète est toujours visible (il n'apparaissait qu'après un changement dans la liste, ce qui bloquait le bouton en cas de remplissage automatique) et un message demande de choisir une question si aucune ne l'est  
✓ Fiabilité : la liste des modules de l'application est complétée (install_sync, slicer_defaults, slicer_project, slicer_schema) et les tests qui en dépendaient sont corrigés  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Security: an invalid JSON body (missing, truncated, not an object, or a path, name or identifier field of an impossible type) now gets a clear 400 response instead of a 500 error across the whole API, including sign-in and password reset  
✓ Library on phones (portrait): two thumbnails per row, shorter cards, star, tag and delete buttons clearly separated and the status tooltip (sent to slicer, printed, source) no longer overflows  
✓ Slicer: sending to Cura launched CuraEngine (the command-line slicing engine) instead of the Cura application, so nothing appeared; Stellio now opens the Cura interface (UltiMaker-Cura.exe, Cura.exe…), and network paths (\\NAS\share) are passed to the slicer with backslashes on Windows  
✓ Slicer: sending is now logged (command launched, process, exit code) in the diagnostic console; a slicer that closes immediately with an error is reported, and when the chosen slicer cannot be found a warning says the file was opened with the system default application instead of showing a misleading success  
✓ Accounts: a Printables token or cookie containing invalid characters (for example “…” or “→”, a sign of a truncated copy) is now reported clearly instead of causing an encoding error  
✓ Accounts: when creating an account, the secret-question answer field is always visible (it only appeared after the list changed, which blocked the button with autofill) and a message asks you to choose a question if none is selected  
✓ Reliability: the application's module list is completed (install_sync, slicer_defaults, slicer_project, slicer_schema) and the tests that depended on it are fixed  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sicherheit: Ein ungültiger JSON-Body (fehlend, abgeschnitten, kein Objekt oder ein Pfad-, Namens- oder Kennungsfeld mit unmöglichem Typ) erhält nun in der gesamten API, auch bei Anmeldung und Passwort-Zurücksetzung, eine klare Antwort 400 statt eines Fehlers 500  
✓ Bibliothek auf dem Smartphone (Hochformat): zwei Miniaturen pro Zeile, niedrigere Karten, Stern-, Tag- und Löschtasten klar getrennt und der Status-Tooltip (an Slicer gesendet, gedruckt, Quelle) läuft nicht mehr über  
✓ Slicer: Das Senden an Cura startete CuraEngine (die Kommandozeilen-Slicing-Engine) statt der Anwendung Cura, sodass nichts zu sehen war; Stellio öffnet jetzt die Oberfläche von Cura (UltiMaker-Cura.exe, Cura.exe …), und Netzwerkpfade (\\NAS\Freigabe) werden unter Windows mit Backslashes an den Slicer übergeben  
✓ Slicer: Das Senden wird in der Diagnosekonsole protokolliert (gestarteter Befehl, Prozess, Exit-Code); ein Slicer, der sofort mit einem Fehler endet, wird gemeldet, und wenn der gewählte Slicer nicht gefunden wird, weist eine Warnung darauf hin, dass die Datei mit der Standardanwendung des Systems geöffnet wurde, statt einen irreführenden Erfolg anzuzeigen  
✓ Konten: Ein Printables-Token oder -Cookie mit ungültigen Zeichen (zum Beispiel „…“ oder „→“, ein Zeichen für eine abgeschnittene Kopie) wird nun klar gemeldet, statt einen Kodierungsfehler auszulösen  
✓ Konten: Beim Anlegen eines Kontos ist das Antwortfeld der Sicherheitsfrage immer sichtbar (es erschien nur nach einer Änderung der Liste, was die Schaltfläche bei automatischem Ausfüllen blockierte), und eine Meldung fordert zur Auswahl einer Frage auf, wenn keine gewählt ist  
✓ Zuverlässigkeit: Die Modulliste der Anwendung ist vervollständigt (install_sync, slicer_defaults, slicer_project, slicer_schema), und die davon abhängigen Tests sind korrigiert  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Seguridad: un cuerpo JSON no válido (ausente, truncado, que no es un objeto, o con un campo de ruta, nombre o identificador de un tipo imposible) recibe ahora una respuesta 400 clara en lugar de un error 500 en toda la API, incluidos el inicio de sesión y el restablecimiento de la contraseña  
✓ Biblioteca en el teléfono (vertical): dos miniaturas por fila, tarjetas más bajas, botones de estrella, etiqueta y borrado bien separados y la información de estado (enviado al slicer, impreso, origen) ya no se desborda  
✓ Slicer: el envío a Cura lanzaba CuraEngine (el motor de laminado en línea de comandos) en lugar de la aplicación Cura, por lo que no se veía nada; Stellio abre ahora la interfaz de Cura (UltiMaker-Cura.exe, Cura.exe…) y las rutas de red (\\NAS\recurso) se pasan al slicer con barras invertidas en Windows  
✓ Slicer: el envío queda registrado (comando lanzado, proceso, código de salida) en la consola de diagnóstico; se avisa si un slicer se cierra enseguida con un error y, si el slicer elegido no se encuentra, una advertencia indica que el archivo se abrió con la aplicación predeterminada del sistema en lugar de mostrar un éxito engañoso  
✓ Cuentas: un token o cookie de Printables con caracteres no válidos (por ejemplo «…» o «→», señal de una copia truncada) se indica ahora con claridad en lugar de provocar un error de codificación  
✓ Cuentas: al crear una cuenta, el campo de respuesta a la pregunta secreta está siempre visible (solo aparecía tras cambiar la lista, lo que bloqueaba el botón con el autocompletado) y un mensaje pide elegir una pregunta si no hay ninguna seleccionada  
✓ Fiabilidad: se completa la lista de módulos de la aplicación (install_sync, slicer_defaults, slicer_project, slicer_schema) y se corrigen las pruebas que dependían de ella  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Segurança: um corpo JSON inválido (ausente, truncado, que não é um objeto, ou com um campo de caminho, nome ou identificador de um tipo impossível) recebe agora uma resposta 400 clara em vez de um erro 500 em toda a API, incluindo o início de sessão e a reposição da palavra-passe  
✓ Biblioteca no telemóvel (vertical): duas miniaturas por linha, cartões mais baixos, botões de estrela, etiqueta e eliminar bem separados e a dica de estado (enviado ao slicer, impresso, origem) deixa de transbordar  
✓ Slicer: o envio para o Cura executava o CuraEngine (o motor de fatiamento em linha de comandos) em vez da aplicação Cura, pelo que nada aparecia; o Stellio abre agora a interface do Cura (UltiMaker-Cura.exe, Cura.exe…) e os caminhos de rede (\\NAS\partilha) são passados ao slicer com barras invertidas no Windows  
✓ Slicer: o envio fica registado (comando executado, processo, código de saída) na consola de diagnóstico; um slicer que fecha logo com um erro é assinalado e, se o slicer escolhido não for encontrado, um aviso indica que o ficheiro foi aberto com a aplicação predefinida do sistema em vez de mostrar um sucesso enganador  
✓ Contas: um token ou cookie do Printables com carateres inválidos (por exemplo «…» ou «→», sinal de uma cópia truncada) é agora indicado claramente em vez de causar um erro de codificação  
✓ Contas: ao criar uma conta, o campo de resposta à pergunta secreta está sempre visível (só aparecia após alterar a lista, o que bloqueava o botão com o preenchimento automático) e uma mensagem pede para escolher uma pergunta se nenhuma estiver selecionada  
✓ Fiabilidade: a lista de módulos da aplicação foi completada (install_sync, slicer_defaults, slicer_project, slicer_schema) e os testes que dependiam dela foram corrigidos  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Sicurezza: un corpo JSON non valido (assente, troncato, non un oggetto, o con un campo di percorso, nome o identificativo di tipo impossibile) riceve ora una risposta 400 chiara invece di un errore 500 su tutta l'API, compresi l'accesso e il ripristino della password  
✓ Libreria su telefono (verticale): due miniature per riga, schede meno alte, pulsanti stella, etichetta ed elimina ben separati e il suggerimento di stato (inviato allo slicer, stampato, origine) non esce più dalla scheda  
✓ Slicer: l'invio a Cura avviava CuraEngine (il motore di slicing da riga di comando) invece dell'applicazione Cura, quindi non appariva nulla; Stellio ora apre l'interfaccia di Cura (UltiMaker-Cura.exe, Cura.exe…) e i percorsi di rete (\\NAS\condivisione) vengono passati allo slicer con backslash su Windows  
✓ Slicer: l'invio viene registrato (comando avviato, processo, codice di uscita) nella console di diagnostica; uno slicer che si chiude subito con un errore viene segnalato e, se lo slicer scelto non viene trovato, un avviso indica che il file è stato aperto con l'applicazione predefinita del sistema invece di mostrare un successo ingannevole  
✓ Account: un token o cookie di Printables con caratteri non validi (ad esempio «…» o «→», segno di una copia troncata) viene ora segnalato chiaramente invece di causare un errore di codifica  
✓ Account: alla creazione di un account il campo della risposta alla domanda segreta è sempre visibile (compariva solo dopo una modifica dell'elenco, bloccando il pulsante con la compilazione automatica) e un messaggio chiede di scegliere una domanda se non ne è selezionata nessuna  
✓ Affidabilità: l'elenco dei moduli dell'applicazione è completato (install_sync, slicer_defaults, slicer_project, slicer_schema) e i test che ne dipendevano sono corretti  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 安全：无效的 JSON 请求体（缺失、被截断、不是对象，或路径、名称、标识符字段类型不可能）现在在整个 API（包括登录和重置密码）中返回清晰的 400 响应，而不再是 500 错误  
✓ 手机竖屏下的资料库：每行两张缩略图、卡片高度更低，星标、标签和删除按钮清晰分开，状态提示（已发送到切片软件、已打印、来源）不再溢出  
✓ 切片软件：发送到 Cura 时启动的是 CuraEngine（命令行切片引擎）而不是 Cura 应用，因此没有任何显示；现在 Stellio 会打开 Cura 界面（UltiMaker-Cura.exe、Cura.exe 等），并且在 Windows 上网络路径（\\NAS\共享）会以反斜杠形式传给切片软件  
✓ 切片软件：发送过程现在会记录到诊断控制台（启动的命令、进程、退出代码）；切片软件启动后立即出错退出时会给出提示；找不到所选切片软件时，会提示文件已用系统默认应用打开，而不是显示具有误导性的成功信息  
✓ 账户：Printables 令牌或 Cookie 含有无效字符（例如“…”或“→”，通常是复制不完整）时，现在会给出明确提示，而不是引发编码错误  
✓ 账户：创建账户时，密保问题的答案输入框始终可见（以前只有在更改下拉列表后才出现，自动填充时会导致按钮无反应），并且在未选择问题时会提示选择一个问题  
✓ 可靠性：补全了应用的模块列表（install_sync、slicer_defaults、slicer_project、slicer_schema），并修复了依赖它的测试  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ セキュリティ：無効な JSON 本文（欠落、途切れ、オブジェクトでない、またはパス・名前・識別子フィールドの型が不正）に対して、ログインやパスワード再設定を含む API 全体で、500 エラーではなく明確な 400 応答を返すようにしました  
✓ スマートフォン縦向きのライブラリ：1行2枚のサムネイル、カードの高さを縮小、星・タグ・削除ボタンを明確に分離し、状態ツールチップ（スライサー送信済み、印刷済み、ソース）がはみ出さないようにしました  
✓ スライサー：Cura への送信時にアプリ本体ではなく CuraEngine（コマンドライン用のスライスエンジン）が起動していたため何も表示されませんでした。Cura 本体（UltiMaker-Cura.exe、Cura.exe など）を開くようになり、Windows ではネットワークパス（\\NAS\共有）をバックスラッシュ形式でスライサーに渡します  
✓ スライサー：送信時の動作（起動したコマンド、プロセス、終了コード）を診断コンソールに記録します。スライサーがエラーですぐに終了した場合は通知し、選択したスライサーが見つからない場合は、誤解を招く成功表示の代わりに、システム既定のアプリで開いたことを警告します  
✓ アカウント：Printables のトークンまたは Cookie に無効な文字（例：「…」や「→」。コピーが途中で切れているサイン）が含まれる場合、エンコードエラーではなく明確なメッセージを表示します  
✓ アカウント：アカウント作成時、秘密の質問の回答欄を常に表示するようにしました（以前は一覧を変更した後にしか表示されず、自動入力時にボタンが反応しませんでした）。質問が未選択の場合は選択を促すメッセージを表示します  
✓ 信頼性：アプリケーションのモジュール一覧（install_sync、slicer_defaults、slicer_project、slicer_schema）を補完し、それに依存するテストを修正しました  
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
