## Stellio v1.4.7
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Sécurité : sur Windows et macOS, une nouvelle installation n'est plus accessible que depuis l'ordinateur lui-même ; le réglage « Accès depuis le réseau local » (Paramètres › Démarrage) permet d'ouvrir Stellio à un téléphone ou à un autre appareil (il reste activé pour les installations existantes, et le changement s'applique au redémarrage) ; l'édition serveur (Linux, Raspberry Pi, Docker) n'est pas modifiée et la variable STELLIO_BIND garde la priorité  
✓ Sécurité : la question secrète affichée à « Mot de passe oublié » ne révèle plus si un compte existe (un identifiant inconnu reçoit une question de remplacement toujours identique) et les demandes sont limitées par adresse IP  
✓ Sécurité : en-têtes renforcés (form-action, Permissions-Policy) et mode strict facultatif STELLIO_CSP_STRICT=1 qui limite images, connexions et médias à l'application ; dans ce mode, le navigateur ne joint plus directement les adresses http:// externes, dont les imprimantes du réseau local  
✓ Plugins : une clé de signature compromise peut être révoquée (variable STELLIO_PLUGIN_REVOKED_KEYS ou fichier plugins/revoked_keys.json) ; si toutes les clés de confiance sont révoquées, plus aucun plugin signé n'est accepté ; procédure de rotation documentée dans SECURITY.md et SIGNING.md  
✓ Mises à jour : la proposition de mise à jour s'affiche dès l'écran d'authentification passé, avant les autres vérifications de démarrage, et la recherche est lancée en arrière-plan au démarrage de Stellio et à la connexion pour ne plus attendre GitHub  
✓ Plugins : lancer plusieurs installations ou mises à jour de plugin à la suite n'ouvre plus plusieurs fenêtres « Redémarrer Stellio » qui ne répondaient pas ; une nouvelle installation est refusée avec un avertissement tant que la précédente n'est pas terminée, et le redémarrage n'est proposé qu'une fois  
✓ Réseau (SMB) : l'hôte et le partage saisis avec des antislashs (par exemple « \\NAS » et « \Partage ») sont nettoyés à l'ajout d'une source ; les sources déjà enregistrées avec des séparateurs en double sont réparées au démarrage, avec leurs étiquettes, favoris et historique — le visualiseur 3D et l'envoi au slicer ne répondent plus « Fichier non trouvé » pour ces sources  
✓ Comptes : quand l'installation compte au moins deux comptes, un clic sur l'icône du compte (en bas du menu) propose « Changer d'utilisateur » ; « Oui » déconnecte et ramène à l'écran d'authentification, « Non » ferme simplement le message ; avec un seul compte, l'icône reste inactive  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Security: on Windows and macOS, a new installation is now reachable only from the computer itself; the “Access from the local network” setting (Settings › Startup) lets a phone or another device open Stellio (it stays on for existing installations, and the change applies at restart); the server edition (Linux, Raspberry Pi, Docker) is unchanged and the STELLIO_BIND variable still takes priority  
✓ Security: the secret question shown at “Forgot password” no longer reveals whether an account exists (an unknown username gets a replacement question that is always the same) and requests are limited per IP address  
✓ Security: hardened headers (form-action, Permissions-Policy) and an optional strict mode STELLIO_CSP_STRICT=1 that limits images, connections and media to the app; in that mode the browser no longer reaches external http:// addresses directly, including printers on the local network  
✓ Plugins: a compromised signing key can be revoked (STELLIO_PLUGIN_REVOKED_KEYS variable or plugins/revoked_keys.json file); if every trusted key is revoked, no signed plugin is accepted any more; rotation procedure documented in SECURITY.md and SIGNING.md  
✓ Updates: the update prompt now appears right after the sign-in screen, ahead of the other startup checks, and the lookup runs in the background when Stellio starts and when you sign in so it no longer waits for GitHub  
✓ Plugins: starting several plugin installs or updates in a row no longer opens several unresponsive “Restart Stellio” dialogs; a new install is refused with a warning while the previous one is still running, and the restart is offered only once  
✓ Network (SMB): the host and share typed with backslashes (for example “\\NAS” and “\Share”) are cleaned when a source is added; sources already saved with doubled separators are repaired at startup, along with their tags, favorites and history — the 3D viewer and send-to-slicer no longer answer “File not found” for these sources  
✓ Accounts: when the installation has at least two accounts, clicking the account icon (bottom of the menu) offers “Switch user”; “Yes” signs out and returns to the sign-in screen, “No” simply closes the message; with a single account the icon stays inactive  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sicherheit: Unter Windows und macOS ist eine neue Installation nur noch vom Computer selbst erreichbar; die Einstellung „Zugriff aus dem lokalen Netzwerk“ (Einstellungen › Start) erlaubt einem Telefon oder anderen Gerät, Stellio zu öffnen (bei bestehenden Installationen bleibt sie aktiv, die Änderung gilt nach einem Neustart); die Server-Edition (Linux, Raspberry Pi, Docker) bleibt unverändert, und die Variable STELLIO_BIND hat weiterhin Vorrang  
✓ Sicherheit: Die Sicherheitsfrage bei „Passwort vergessen“ verrät nicht mehr, ob ein Konto existiert (ein unbekannter Benutzername erhält eine stets gleiche Ersatzfrage), und Anfragen werden pro IP-Adresse begrenzt  
✓ Sicherheit: Verstärkte Header (form-action, Permissions-Policy) und ein optionaler strenger Modus STELLIO_CSP_STRICT=1, der Bilder, Verbindungen und Medien auf die App beschränkt; in diesem Modus erreicht der Browser externe http://-Adressen, auch Drucker im lokalen Netzwerk, nicht mehr direkt  
✓ Plugins: Ein kompromittierter Signaturschlüssel kann widerrufen werden (Variable STELLIO_PLUGIN_REVOKED_KEYS oder Datei plugins/revoked_keys.json); sind alle vertrauenswürdigen Schlüssel widerrufen, wird kein signiertes Plugin mehr akzeptiert; Rotationsverfahren in SECURITY.md und SIGNING.md dokumentiert  
✓ Updates: Das Update-Angebot erscheint jetzt direkt nach dem Anmeldebildschirm, vor den übrigen Startprüfungen, und die Suche läuft beim Start von Stellio und bei der Anmeldung im Hintergrund, sodass nicht mehr auf GitHub gewartet wird  
✓ Plugins: Wenn mehrere Plugin-Installationen oder -Updates hintereinander gestartet werden, öffnen sich keine mehreren nicht reagierenden Dialoge „Stellio neu starten“ mehr; eine neue Installation wird mit einer Warnung abgelehnt, solange die vorherige läuft, und der Neustart wird nur einmal angeboten  
✓ Netzwerk (SMB): Mit Backslashes eingegebener Host und Freigabename (zum Beispiel „\\NAS“ und „\Freigabe“) werden beim Hinzufügen einer Quelle bereinigt; bereits mit doppelten Trennzeichen gespeicherte Quellen werden beim Start repariert, samt Tags, Favoriten und Verlauf — der 3D-Viewer und „An Slicer senden“ melden für diese Quellen nicht mehr „Datei nicht gefunden“  
✓ Konten: Hat die Installation mindestens zwei Konten, bietet ein Klick auf das Konto-Symbol (unten im Menü) „Benutzer wechseln“ an; „Ja“ meldet ab und führt zum Anmeldebildschirm, „Nein“ schließt die Meldung nur; bei nur einem Konto bleibt das Symbol inaktiv  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Seguridad: en Windows y macOS, una instalación nueva solo es accesible desde el propio ordenador; el ajuste «Acceso desde la red local» (Ajustes › Inicio) permite que un teléfono u otro dispositivo abra Stellio (sigue activado en las instalaciones existentes y el cambio se aplica al reiniciar); la edición servidor (Linux, Raspberry Pi, Docker) no cambia y la variable STELLIO_BIND mantiene la prioridad  
✓ Seguridad: la pregunta secreta de «Contraseña olvidada» ya no revela si existe una cuenta (un usuario desconocido recibe una pregunta sustitutiva siempre igual) y las solicitudes se limitan por dirección IP  
✓ Seguridad: cabeceras reforzadas (form-action, Permissions-Policy) y modo estricto opcional STELLIO_CSP_STRICT=1 que limita imágenes, conexiones y medios a la aplicación; en ese modo el navegador ya no alcanza directamente direcciones http:// externas, incluidas las impresoras de la red local  
✓ Plugins: una clave de firma comprometida puede revocarse (variable STELLIO_PLUGIN_REVOKED_KEYS o archivo plugins/revoked_keys.json); si se revocan todas las claves de confianza, no se acepta ningún plugin firmado; procedimiento de rotación documentado en SECURITY.md y SIGNING.md  
✓ Actualizaciones: la propuesta de actualización aparece justo después de la pantalla de autenticación, antes de las demás comprobaciones de inicio, y la búsqueda se lanza en segundo plano al arrancar Stellio y al iniciar sesión para no esperar a GitHub  
✓ Plugins: lanzar varias instalaciones o actualizaciones de plugins seguidas ya no abre varias ventanas « Reiniciar Stellio » que no respondían; una nueva instalación se rechaza con un aviso mientras la anterior no haya terminado, y el reinicio se propone una sola vez  
✓ Red (SMB): el host y el recurso compartido escritos con barras invertidas (por ejemplo « \\NAS » y « \Recurso ») se limpian al añadir una fuente; las fuentes ya guardadas con separadores duplicados se reparan al arrancar, junto con sus etiquetas, favoritos e historial — el visor 3D y el envío al slicer ya no responden « Archivo no encontrado » para esas fuentes  
✓ Cuentas: cuando la instalación tiene al menos dos cuentas, al hacer clic en el icono de la cuenta (abajo del menú) se ofrece « Cambiar de usuario »; « Sí » cierra la sesión y vuelve a la pantalla de autenticación, « No » solo cierra el mensaje; con una sola cuenta el icono permanece inactivo  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Segurança: no Windows e no macOS, uma instalação nova só é acessível a partir do próprio computador; a definição «Acesso a partir da rede local» (Definições › Arranque) permite que um telemóvel ou outro dispositivo abra o Stellio (continua ativa nas instalações existentes e a alteração aplica-se ao reiniciar); a edição servidor (Linux, Raspberry Pi, Docker) não muda e a variável STELLIO_BIND mantém a prioridade  
✓ Segurança: a pergunta secreta de «Esqueci a palavra-passe» deixa de revelar se uma conta existe (um utilizador desconhecido recebe uma pergunta de substituição sempre igual) e os pedidos são limitados por endereço IP  
✓ Segurança: cabeçalhos reforçados (form-action, Permissions-Policy) e modo estrito opcional STELLIO_CSP_STRICT=1 que limita imagens, ligações e multimédia à aplicação; nesse modo o navegador deixa de alcançar diretamente endereços http:// externos, incluindo impressoras da rede local  
✓ Plugins: uma chave de assinatura comprometida pode ser revogada (variável STELLIO_PLUGIN_REVOKED_KEYS ou ficheiro plugins/revoked_keys.json); se todas as chaves de confiança forem revogadas, nenhum plugin assinado é aceite; procedimento de rotação documentado em SECURITY.md e SIGNING.md  
✓ Atualizações: a proposta de atualização aparece logo após o ecrã de autenticação, antes das outras verificações de arranque, e a pesquisa é feita em segundo plano ao iniciar o Stellio e ao iniciar sessão, sem esperar pelo GitHub  
✓ Plugins: iniciar várias instalações ou atualizações de plugins seguidas já não abre várias janelas « Reiniciar o Stellio » que não respondiam; uma nova instalação é recusada com um aviso enquanto a anterior não terminar, e o reinício é proposto apenas uma vez  
✓ Rede (SMB): o anfitrião e a partilha introduzidos com barras invertidas (por exemplo « \\NAS » e « \Partilha ») são limpos ao adicionar uma fonte; as fontes já guardadas com separadores duplicados são reparadas ao iniciar, com as etiquetas, favoritos e histórico — o visualizador 3D e o envio para o slicer deixam de responder « Ficheiro não encontrado » para essas fontes  
✓ Contas: quando a instalação tem pelo menos duas contas, clicar no ícone da conta (em baixo no menu) propõe « Mudar de utilizador »; « Sim » termina a sessão e volta ao ecrã de autenticação, « Não » apenas fecha a mensagem; com uma só conta o ícone fica inativo  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Sicurezza: su Windows e macOS, una nuova installazione è raggiungibile solo dal computer stesso; l'impostazione «Accesso dalla rete locale» (Impostazioni › Avvio) consente a un telefono o a un altro dispositivo di aprire Stellio (resta attiva per le installazioni esistenti e la modifica si applica al riavvio); l'edizione server (Linux, Raspberry Pi, Docker) non cambia e la variabile STELLIO_BIND mantiene la priorità  
✓ Sicurezza: la domanda segreta di «Password dimenticata» non rivela più se un account esiste (un nome utente sconosciuto riceve una domanda sostitutiva sempre uguale) e le richieste sono limitate per indirizzo IP  
✓ Sicurezza: intestazioni rafforzate (form-action, Permissions-Policy) e modalità rigorosa facoltativa STELLIO_CSP_STRICT=1 che limita immagini, connessioni e contenuti multimediali all'app; in questa modalità il browser non raggiunge più direttamente indirizzi http:// esterni, comprese le stampanti della rete locale  
✓ Plugin: una chiave di firma compromessa può essere revocata (variabile STELLIO_PLUGIN_REVOKED_KEYS o file plugins/revoked_keys.json); se tutte le chiavi attendibili sono revocate, nessun plugin firmato viene accettato; procedura di rotazione documentata in SECURITY.md e SIGNING.md  
✓ Aggiornamenti: la proposta di aggiornamento compare subito dopo la schermata di autenticazione, prima degli altri controlli all'avvio, e la ricerca parte in background all'avvio di Stellio e all'accesso, senza attendere GitHub  
✓ Plugin: avviare più installazioni o aggiornamenti di plugin di seguito non apre più diverse finestre « Riavvia Stellio » che non rispondevano; una nuova installazione viene rifiutata con un avviso finché la precedente non è terminata, e il riavvio viene proposto una sola volta  
✓ Rete (SMB): host e condivisione inseriti con barre rovesciate (per esempio « \\NAS » e « \Condivisione ») vengono ripuliti all'aggiunta di una sorgente; le sorgenti già salvate con separatori doppi vengono riparate all'avvio, insieme a tag, preferiti e cronologia — il visualizzatore 3D e l'invio allo slicer non rispondono più « File non trovato » per queste sorgenti  
✓ Account: quando l'installazione ha almeno due account, un clic sull'icona dell'account (in basso nel menu) propone « Cambia utente »; « Sì » disconnette e riporta alla schermata di autenticazione, « No » chiude solo il messaggio; con un solo account l'icona resta inattiva  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 安全：在 Windows 和 macOS 上，全新安装默认只能从本机访问；新增设置“允许局域网访问”（设置 › 启动），可让手机或其他设备打开 Stellio（已有安装保持开启，更改在重启后生效）；服务器版（Linux、树莓派、Docker）不变，STELLIO_BIND 变量仍然优先  
✓ 安全：“忘记密码”中显示的安全问题不再泄露账户是否存在（未知用户名会得到始终相同的替代问题），并按 IP 地址限制请求次数  
✓ 安全：加强响应头（form-action、Permissions-Policy），并新增可选严格模式 STELLIO_CSP_STRICT=1，将图片、连接和媒体限制在应用自身；该模式下浏览器不再直接访问外部 http:// 地址，包括局域网内的打印机  
✓ 插件：被泄露的签名密钥可以吊销（环境变量 STELLIO_PLUGIN_REVOKED_KEYS 或文件 plugins/revoked_keys.json）；若所有受信任密钥都被吊销，则不再接受任何已签名插件；密钥轮换流程已写入 SECURITY.md 和 SIGNING.md  
✓ 更新：通过登录界面后立即提示可用更新，先于其他启动检查；Stellio 启动和登录时在后台查询，不再等待 GitHub  
✓ 插件：连续启动多个插件安装或更新时，不再弹出多个无响应的“重启 Stellio”窗口；上一个尚未完成时，新的安装会被拒绝并给出警告，重启提示只出现一次  
✓ 网络 (SMB)：添加来源时，会清理带反斜杠输入的主机和共享名（例如“\\NAS”和“\共享”）；已用重复分隔符保存的来源会在启动时连同其标签、收藏和历史记录一起修复——3D 查看器和发送到切片软件不再对这些来源提示“找不到文件”  
✓ 账户：当安装中至少有两个账户时，点击账户图标（菜单底部）会提示“切换用户”；选“是”将退出登录并返回登录界面，选“否”仅关闭提示；只有一个账户时该图标不可用  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ セキュリティ：Windows と macOS では、新規インストールはそのコンピューター自身からのみアクセス可能になりました。設定「ローカルネットワークからのアクセス」（設定 › 起動）で、スマートフォンなど他のデバイスから Stellio を開けます（既存のインストールではオンのままで、変更は再起動後に反映）。サーバー版（Linux、Raspberry Pi、Docker）は変更なしで、STELLIO_BIND 変数が引き続き優先されます  
✓ セキュリティ：「パスワードを忘れた場合」に表示される秘密の質問から、アカウントの有無が分からなくなりました（存在しないユーザー名には常に同じ代替の質問を返します）。リクエストは IP アドレスごとに制限されます  
✓ セキュリティ：ヘッダーを強化（form-action、Permissions-Policy）し、画像・接続・メディアをアプリ自身に限定する任意の厳格モード STELLIO_CSP_STRICT=1 を追加しました。このモードでは、ブラウザーはローカルネットワークのプリンターを含む外部の http:// アドレスに直接接続しません  
✓ プラグイン：漏えいした署名鍵を失効できます（環境変数 STELLIO_PLUGIN_REVOKED_KEYS またはファイル plugins/revoked_keys.json）。信頼する鍵がすべて失効した場合、署名付きプラグインは一切受け付けません。鍵のローテーション手順を SECURITY.md と SIGNING.md に記載しました  
✓ アップデート：認証画面を通過した直後に、他の起動時チェックより先にアップデートの案内を表示します。検索は Stellio の起動時とログイン時にバックグラウンドで実行され、GitHub を待たなくなりました  
✓ プラグイン：プラグインのインストールや更新を続けて開始しても、応答しない「Stellio を再起動」ダイアログが複数開かなくなりました。前の処理が完了するまで新しいインストールは警告付きで拒否され、再起動の案内は1回だけ表示されます  
✓ ネットワーク (SMB)：バックスラッシュ付きで入力したホストと共有名（例：「\\NAS」「\共有」）はソース追加時に整形されます。区切り文字が重複した状態で保存済みのソースは、タグ・お気に入り・履歴とともに起動時に修復され、3D ビューアとスライサー送信で「ファイルが見つかりません」と表示されなくなります  
✓ アカウント：インストールにアカウントが2つ以上ある場合、アカウントアイコン（メニュー下部）をクリックすると「ユーザーを切り替え」が表示されます。「はい」でログアウトして認証画面に戻り、「いいえ」はメッセージを閉じるだけです。アカウントが1つの場合、アイコンは無効のままです  
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
