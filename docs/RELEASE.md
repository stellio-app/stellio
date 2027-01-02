## Stellio v1.5.2
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Sécurité : la réception d'un fichier envoyé par une autre instance n'accepte plus qu'un lien de partage Stellio (/share/…) sans identifiants, refuse les adresses sensibles (lien local, métadonnées cloud), ne suit plus les redirections et limite la taille (4 Gio, réglable par STELLIO_PEER_MAX_BYTES) et la durée du transfert.  
✓ Connexion : derrière un proxy ou un tunnel (Cloudflare, nginx…), la vraie adresse du visiteur est utilisée (STELLIO_TRUSTED_PROXIES pour déclarer vos proxys). Le blocage après échecs se fait par nom + adresse : un tiers ne peut plus verrouiller votre compte depuis une autre adresse, et un plafond global de 30 échecs protège contre les attaques réparties.  
✓ Mot de passe oublié : la question secrète d'un nom inconnu peut maintenant être une question personnalisée vraisemblable, ce qui ne permet plus de deviner qu'un compte existe.  
✓ Mises à jour : une archive sans signature valide ni somme de contrôle est refusée (STELLIO_UPDATE_ALLOW_UNSIGNED=1 pour l'autoriser).  
✓ Divers sécurité : comparaison à temps constant du code de récupération, jeton Thingiverse absent des journaux, texte du test SMB échappé, empreinte SHA1 des profils .opc déclarée non cryptographique, Docker : STELLIO_HOST_BIND=127.0.0.1 pour n'exposer Stellio qu'en local.  
✓ Tests : suite de tests remise d'aplomb (fichier de test temporaire hors du dépôt, test navigateur du catalogue, documentation des versions).  
✓ Stellio Manager : nouvelles options 6 et 7 pour publier la release sur stellio-app/stellio (commit, push, attente du build) puis signer les fichiers de mise à jour et le tag, et envoyer les .sig sur la release.  
✓ Plugins : enregistrement des modèles et historique communs à tous les plugins qui créent des fichiers (stockés hors de la bibliothèque, par utilisateur). En quittant un plugin avec des modifications non enregistrées, une fenêtre propose d'enregistrer (Oui / Non / Rester) pour rouvrir, modifier ou supprimer le modèle plus tard. Les plugins doivent être à jour.  
✓ BigPrint : coupes manuelles. Pour chaque axe (X largeur, Y profondeur, Z hauteur) : Automatique (selon le plateau), Au milieu (50 %) ou positions en % de la longueur du modèle (ex. 33, 66). Chaque coupe traverse tout le modèle sur toute sa largeur, quel que soit le nombre de pièces ; les fragments ne sont pas fusionnés dans ce mode; en mode automatique, les coupes d'un axe sont symétriques par rapport à l'axe central : nombre de pièces pair = une coupe au centre (ex. 2 pièces : une de chaque côté de l'axe), nombre impair = la pièce du milieu est centrée sur l'axe
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Security: receiving a file sent by another instance now only accepts a Stellio share link (/share/…) without credentials, refuses sensitive addresses (link-local, cloud metadata), no longer follows redirects and limits the transfer size (4 GiB, adjustable with STELLIO_PEER_MAX_BYTES) and duration.  
✓ Sign-in: behind a proxy or tunnel (Cloudflare, nginx…) the visitor's real address is used (STELLIO_TRUSTED_PROXIES to declare your proxies). Lockout after failures is now per name + address: a third party can no longer lock your account from another address, and a global cap of 30 failures protects against distributed attacks.  
✓ Forgotten password: the security question for an unknown name can now be a believable custom question, so it no longer reveals whether an account exists.  
✓ Updates: an archive without a valid signature or checksum is refused (STELLIO_UPDATE_ALLOW_UNSIGNED=1 to allow it).  
✓ Other security: constant-time comparison of the recovery code, Thingiverse token removed from the logs, SMB test message escaped, SHA1 of .opc profiles declared non-cryptographic, Docker: STELLIO_HOST_BIND=127.0.0.1 to expose Stellio locally only.  
✓ Tests: test suite cleaned up (temporary test folder outside the repository, catalog browser test, version docs).  
✓ Stellio Manager: new options 6 and 7 to publish the release on stellio-app/stellio (commit, push, wait for the build), then sign the update files and the tag and upload the .sig files to the release.  
✓ Plugins: models and history shared by every plugin that creates files (stored outside the library, per user). When you leave a plugin with unsaved changes, a dialog offers to save them (Yes / No / Stay) so you can reopen, edit or delete the model later. Plugins must be up to date.  
✓ BigPrint: manual cuts. For each axis (X width, Y depth, Z height): Automatic (fits the bed), In the middle (50 %) or positions as % of the model length (e.g. 33, 66). Each cut runs through the whole model across its full width, whatever the number of pieces; fragments are not merged in this mode; in automatic mode, the cuts on an axis are symmetric about the central axis: an even number of pieces puts one cut at the centre (e.g. 2 pieces: one each side of the axis), an odd number centres the middle piece on the axis
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sicherheit: Der Empfang einer von einer anderen Instanz gesendeten Datei akzeptiert nur noch einen Stellio-Freigabelink (/share/…) ohne Zugangsdaten, lehnt sensible Adressen ab (Link-Local, Cloud-Metadaten), folgt keinen Weiterleitungen mehr und begrenzt Größe (4 GiB, per STELLIO_PEER_MAX_BYTES einstellbar) und Dauer.  
✓ Anmeldung: Hinter Proxy oder Tunnel (Cloudflare, nginx …) wird die echte Adresse des Besuchers verwendet (STELLIO_TRUSTED_PROXIES für Ihre Proxys). Die Sperre nach Fehlversuchen gilt pro Name + Adresse: Dritte können Ihr Konto nicht mehr von einer anderen Adresse sperren; eine globale Grenze von 30 Fehlversuchen schützt vor verteilten Angriffen.  
✓ Passwort vergessen: Die Sicherheitsfrage eines unbekannten Namens kann jetzt eine glaubwürdige eigene Frage sein und verrät nicht mehr, ob ein Konto existiert.  
✓ Updates: Ein Archiv ohne gültige Signatur oder Prüfsumme wird abgelehnt (STELLIO_UPDATE_ALLOW_UNSIGNED=1 erlaubt es).  
✓ Weitere Sicherheit: Wiederherstellungscode in konstanter Zeit verglichen, Thingiverse-Token nicht mehr im Log, SMB-Testmeldung maskiert, SHA1 der .opc-Profile als nicht kryptografisch deklariert, Docker: STELLIO_HOST_BIND=127.0.0.1, um Stellio nur lokal zu veröffentlichen.  
✓ Tests: Testsuite bereinigt (temporärer Testordner außerhalb des Repositorys, Katalog-Browsertest, Versionsdokumentation).  
✓ Stellio Manager: neue Optionen 6 und 7, um das Release auf stellio-app/stellio zu veröffentlichen (Commit, Push, Build abwarten), dann Update-Dateien und Tag zu signieren und die .sig-Dateien am Release hochzuladen.  
✓ Plugins: Modelle und Verlauf für alle Plugins, die Dateien erzeugen (außerhalb der Bibliothek, pro Benutzer gespeichert). Beim Verlassen eines Plugins mit nicht gespeicherten Änderungen fragt ein Dialog, ob gespeichert werden soll (Ja / Nein / Bleiben), damit das Modell später wieder geöffnet, bearbeitet oder gelöscht werden kann. Die Plugins müssen aktuell sein.  
✓ BigPrint: manuelle Schnitte. Pro Achse (X Breite, Y Tiefe, Z Höhe): Automatisch (passend zum Druckbett), In der Mitte (50 %) oder Positionen in % der Modelllänge (z. B. 33, 66). Jeder Schnitt geht in voller Breite durch das ganze Modell, unabhängig von der Teilezahl; in diesem Modus werden Fragmente nicht zusammengeführt; im Automatikmodus sind die Schnitte einer Achse symmetrisch zur Mittelachse: gerade Teilezahl = ein Schnitt in der Mitte (z. B. 2 Teile: je eines auf jeder Seite der Achse), ungerade Teilezahl = das mittlere Teil liegt zentriert auf der Achse
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Seguridad: la recepción de un archivo enviado por otra instancia solo acepta un enlace de uso compartido de Stellio (/share/…) sin credenciales, rechaza direcciones sensibles (enlace local, metadatos de la nube), ya no sigue redirecciones y limita el tamaño (4 GiB, ajustable con STELLIO_PEER_MAX_BYTES) y la duración.  
✓ Inicio de sesión: detrás de un proxy o túnel (Cloudflare, nginx…) se usa la dirección real del visitante (STELLIO_TRUSTED_PROXIES para declarar sus proxys). El bloqueo tras fallos se aplica por nombre + dirección: un tercero ya no puede bloquear su cuenta desde otra dirección, y un tope global de 30 fallos protege contra ataques distribuidos.  
✓ Contraseña olvidada: la pregunta secreta de un nombre desconocido puede ser ahora una pregunta personalizada verosímil, por lo que ya no revela si una cuenta existe.  
✓ Actualizaciones: un archivo sin firma válida ni suma de verificación se rechaza (STELLIO_UPDATE_ALLOW_UNSIGNED=1 para permitirlo).  
✓ Otras mejoras de seguridad: comparación en tiempo constante del código de recuperación, token de Thingiverse fuera de los registros, mensaje de la prueba SMB escapado, SHA1 de los perfiles .opc declarado no criptográfico, Docker: STELLIO_HOST_BIND=127.0.0.1 para exponer Stellio solo en local.  
✓ Pruebas: suite de pruebas saneada (carpeta temporal fuera del repositorio, prueba de navegador del catálogo, documentación de versiones).  
✓ Stellio Manager: nuevas opciones 6 y 7 para publicar la versión en stellio-app/stellio (commit, push, esperar la compilación), firmar después los archivos de actualización y la etiqueta y subir los .sig a la versión.  
✓ Plugins: modelos e historial comunes a todos los plugins que crean archivos (guardados fuera de la biblioteca, por usuario). Al salir de un plugin con cambios sin guardar, una ventana propone guardarlos (Sí / No / Quedarse) para reabrir, modificar o eliminar el modelo más tarde. Los plugins deben estar actualizados.  
✓ BigPrint: cortes manuales. Para cada eje (X ancho, Y profundidad, Z altura): Automático (según la cama), En el medio (50 %) o posiciones en % de la longitud del modelo (p. ej. 33, 66). Cada corte atraviesa todo el modelo en todo su ancho, sea cual sea el número de piezas; en este modo no se fusionan los fragmentos; en modo automático, los cortes de un eje son simétricos respecto al eje central: número par de piezas = un corte en el centro (p. ej. 2 piezas: una a cada lado del eje), número impar = la pieza del medio queda centrada en el eje
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Segurança: a receção de um ficheiro enviado por outra instância só aceita uma ligação de partilha do Stellio (/share/…) sem credenciais, recusa endereços sensíveis (ligação local, metadados da cloud), já não segue redirecionamentos e limita o tamanho (4 GiB, ajustável com STELLIO_PEER_MAX_BYTES) e a duração.  
✓ Início de sessão: atrás de um proxy ou túnel (Cloudflare, nginx…) usa-se o endereço real do visitante (STELLIO_TRUSTED_PROXIES para declarar os seus proxies). O bloqueio após falhas é feito por nome + endereço: um terceiro já não consegue bloquear a sua conta a partir de outro endereço, e um limite global de 30 falhas protege contra ataques distribuídos.  
✓ Palavra-passe esquecida: a pergunta secreta de um nome desconhecido pode agora ser uma pergunta personalizada verosímil, pelo que já não revela se uma conta existe.  
✓ Atualizações: um arquivo sem assinatura válida nem soma de verificação é recusado (STELLIO_UPDATE_ALLOW_UNSIGNED=1 para o permitir).  
✓ Outras melhorias de segurança: comparação em tempo constante do código de recuperação, token do Thingiverse fora dos registos, mensagem do teste SMB escapada, SHA1 dos perfis .opc declarado não criptográfico, Docker: STELLIO_HOST_BIND=127.0.0.1 para expor o Stellio só localmente.  
✓ Testes: conjunto de testes arrumado (pasta temporária fora do repositório, teste de navegador do catálogo, documentação de versões).  
✓ Stellio Manager: novas opções 6 e 7 para publicar a versão em stellio-app/stellio (commit, push, aguardar a compilação), assinar depois os ficheiros de atualização e a etiqueta e enviar os .sig para a versão.  
✓ Plugins: modelos e histórico comuns a todos os plugins que criam ficheiros (guardados fora da biblioteca, por utilizador). Ao sair de um plugin com alterações não guardadas, uma janela propõe guardá-las (Sim / Não / Ficar) para reabrir, alterar ou eliminar o modelo mais tarde. Os plugins têm de estar atualizados.  
✓ BigPrint: cortes manuais. Para cada eixo (X largura, Y profundidade, Z altura): Automático (conforme a mesa), No meio (50 %) ou posições em % do comprimento do modelo (ex. 33, 66). Cada corte atravessa todo o modelo em toda a sua largura, qualquer que seja o número de peças; neste modo os fragmentos não são fundidos; no modo automático, os cortes de um eixo são simétricos em relação ao eixo central: número par de peças = um corte no centro (ex. 2 peças: uma de cada lado do eixo), número ímpar = a peça do meio fica centrada no eixo
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Sicurezza: la ricezione di un file inviato da un'altra istanza accetta solo un link di condivisione Stellio (/share/…) senza credenziali, rifiuta indirizzi sensibili (link-local, metadati cloud), non segue più i reindirizzamenti e limita dimensione (4 GiB, regolabile con STELLIO_PEER_MAX_BYTES) e durata.  
✓ Accesso: dietro un proxy o un tunnel (Cloudflare, nginx…) viene usato l'indirizzo reale del visitatore (STELLIO_TRUSTED_PROXIES per dichiarare i vostri proxy). Il blocco dopo i tentativi falliti è per nome + indirizzo: un terzo non può più bloccare il vostro account da un altro indirizzo, e un tetto globale di 30 errori protegge dagli attacchi distribuiti.  
✓ Password dimenticata: la domanda segreta di un nome sconosciuto può ora essere una domanda personalizzata verosimile, quindi non rivela più se un account esiste.  
✓ Aggiornamenti: un archivio senza firma valida né checksum viene rifiutato (STELLIO_UPDATE_ALLOW_UNSIGNED=1 per consentirlo).  
✓ Altre misure di sicurezza: confronto a tempo costante del codice di recupero, token Thingiverse rimosso dai log, messaggio del test SMB con escape, SHA1 dei profili .opc dichiarato non crittografico, Docker: STELLIO_HOST_BIND=127.0.0.1 per esporre Stellio solo in locale.  
✓ Test: suite di test sistemata (cartella temporanea fuori dal repository, test browser del catalogo, documentazione delle versioni).  
✓ Stellio Manager: nuove opzioni 6 e 7 per pubblicare la release su stellio-app/stellio (commit, push, attesa della build), poi firmare i file di aggiornamento e il tag e caricare i .sig sulla release.  
✓ Plugin: modelli e cronologia comuni a tutti i plugin che creano file (salvati fuori dalla libreria, per utente). Uscendo da un plugin con modifiche non salvate, una finestra propone di salvarle (Sì / No / Resta) per riaprire, modificare o eliminare il modello in seguito. I plugin devono essere aggiornati.  
✓ BigPrint: tagli manuali. Per ogni asse (X larghezza, Y profondità, Z altezza): Automatico (in base al piano), A metà (50 %) o posizioni in % della lunghezza del modello (es. 33, 66). Ogni taglio attraversa tutto il modello per l'intera larghezza, qualunque sia il numero di pezzi; in questa modalità i frammenti non vengono uniti; in modalità automatica, i tagli di un asse sono simmetrici rispetto all'asse centrale: numero pari di pezzi = un taglio al centro (es. 2 pezzi: uno per lato dell'asse), numero dispari = il pezzo centrale è centrato sull'asse
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 安全：接收其他实例发送的文件时，只接受不含凭据的 Stellio 共享链接（/share/…），拒绝敏感地址（链路本地、云元数据），不再跟随重定向，并限制大小（4 GiB，可用 STELLIO_PEER_MAX_BYTES 调整）和传输时长。  
✓ 登录：在代理或隧道（Cloudflare、nginx 等）之后使用访客的真实地址（用 STELLIO_TRUSTED_PROXIES 声明您的代理）。失败后的锁定按用户名 + 地址计算：第三方无法再从其他地址锁定您的账户，并以 30 次失败的全局上限防御分布式攻击。  
✓ 忘记密码：未知用户名的密保问题现在可能是看似真实的自定义问题，不再泄露账户是否存在。  
✓ 更新：没有有效签名或校验和的压缩包将被拒绝（可设置 STELLIO_UPDATE_ALLOW_UNSIGNED=1 允许）。  
✓ 其他安全改进：恢复码以恒定时间比较，Thingiverse 令牌不再写入日志，SMB 测试消息已转义，.opc 配置文件的 SHA1 声明为非加密用途，Docker：用 STELLIO_HOST_BIND=127.0.0.1 仅在本地开放 Stellio。  
✓ 测试：整理测试套件（临时测试文件夹移出仓库、目录浏览器测试、版本文档）。  
✓ Stellio Manager：新增选项 6 和 7，可将版本发布到 stellio-app/stellio（提交、推送、等待构建），然后对更新文件和标签签名，并把 .sig 文件上传到该版本。  
✓ 插件：所有创建文件的插件共用模型与历史记录（按用户保存在库之外）。离开带有未保存更改的插件时，会弹出窗口询问是否保存（是 / 否 / 留下），以便日后重新打开、修改或删除该模型。插件需要更新到最新版本。  
✓ BigPrint：手动切割。每个轴（X 宽度、Y 深度、Z 高度）可选：自动（按打印床）、正中间（50 %）或按模型长度百分比指定位置（如 33, 66）。每个切割面都贯穿整个模型的全宽，与零件数量无关；此模式下不会合并碎片；自动模式下，同一轴上的切割关于中轴对称：零件数为偶数时中间有一刀（如 2 个零件：轴两侧各一个），为奇数时中间的零件居中于轴上
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ セキュリティ：他のインスタンスから送られたファイルの受信は、認証情報を含まない Stellio の共有リンク（/share/…）のみ受け付け、機密性の高いアドレス（リンクローカル、クラウドメタデータ）を拒否し、リダイレクトを追わず、サイズ（4 GiB、STELLIO_PEER_MAX_BYTES で変更可）と所要時間を制限します。  
✓ ログイン：プロキシやトンネル（Cloudflare、nginx など）の背後では訪問者の実際のアドレスを使用します（プロキシは STELLIO_TRUSTED_PROXIES で指定）。失敗後のロックは名前＋アドレス単位になり、第三者が別のアドレスからアカウントをロックすることはできなくなりました。30 回の全体上限で分散攻撃も防ぎます。  
✓ パスワードを忘れた場合：存在しない名前の秘密の質問がそれらしいカスタム質問になり得るため、アカウントの有無が分からなくなりました。  
✓ アップデート：有効な署名もチェックサムもないアーカイブは拒否されます（許可するには STELLIO_UPDATE_ALLOW_UNSIGNED=1）。  
✓ その他のセキュリティ：回復コードを定数時間で比較、Thingiverse トークンをログから削除、SMB テストのメッセージをエスケープ、.opc プロファイルの SHA1 を非暗号用途として明示、Docker：STELLIO_HOST_BIND=127.0.0.1 で Stellio をローカルのみに公開。  
✓ テスト：テストスイートを整理（一時テストフォルダをリポジトリ外へ、カタログのブラウザテスト、バージョン文書）。  
✓ Stellio Manager：オプション 6 と 7 を追加。stellio-app/stellio へのリリース公開（コミット、プッシュ、ビルド待ち）、更新ファイルとタグの署名、.sig ファイルのリリースへのアップロードを行います。  
✓ プラグイン：ファイルを作成するすべてのプラグインで共通のモデルと履歴（ライブラリの外にユーザーごとに保存）。未保存の変更があるプラグインを離れるとき、保存するか確認するウィンドウ（はい / いいえ / 留まる）が表示され、後でモデルを開き直し、編集、削除できます。プラグインを最新にしてください。  
✓ BigPrint：手動カット。各軸（X 幅、Y 奥行き、Z 高さ）で「自動」（ベッドに合わせる）、「中央（50 %）」、またはモデル長に対する％での位置（例：33, 66）を選べます。各カットはパーツ数に関係なくモデルの全幅を貫通します。このモードでは小さな断片は結合されません。自動モードでは、軸ごとのカットは中心軸に対して対称になります：パーツ数が偶数なら中央に1本（例：2パーツなら軸の左右に1つずつ）、奇数なら中央のパーツが軸上に中心を合わせて配置されます
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
