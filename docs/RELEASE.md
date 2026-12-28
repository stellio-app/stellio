## Stellio v1.5.0
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Mise à jour par le bouton sous Linux / Raspberry Pi / LXC (installation par git) : git est retrouvé même quand le service systemd n'a qu'un PATH réduit, le dépôt est reconnu comme sûr (safe.directory) et le dossier personnel de git est géré ; la proposition de mise à jour apparaît donc de nouveau et s'installe en un clic.  
✓ Mise à jour par git : si le dossier de Stellio n'appartient pas à l'utilisateur qui exécute le service, le message d'échec indique l'utilisateur et la commande « chown -R » à lancer ; si git est absent, le journal le signale (sudo apt install git).  
✓ Mise à jour par git : retour arrière automatique — si la nouvelle version ne démarre pas (3 essais), Stellio remet le dépôt sur la version précédente (git reset) et restaure la base de données, comme pour les autres types de mise à jour.  
✓ Outils de développement : tree-manifest.json (empreinte de chaque fichier livré) et nouvelle option « Nettoyer le dossier test » dans stellio_manager.bat (tools/nettoyer_test.py) qui vérifie tout le dossier test et met de côté les fichiers obsolètes sans rien supprimer.  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Update by button on Linux / Raspberry Pi / LXC (git installs): git is now found even when the systemd service has a reduced PATH, the repository is trusted (safe.directory) and git's home folder is handled; the update offer shows up again and installs in one click.  
✓ Git update: when the Stellio folder does not belong to the user running the service, the failure message names that user and the “chown -R” command to run; when git is missing, the log says so (sudo apt install git).  
✓ Git update: automatic rollback — if the new version fails to start (3 attempts), Stellio puts the repository back on the previous version (git reset) and restores the database, like the other update types.  
✓ Development tools: tree-manifest.json (fingerprint of every shipped file) and a new “Clean the test folder” option in stellio_manager.bat (tools/nettoyer_test.py) that checks the whole test folder and sets obsolete files aside without deleting anything.  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Update per Schaltfläche unter Linux / Raspberry Pi / LXC (Git-Installation): Git wird jetzt auch gefunden, wenn der systemd-Dienst einen verkürzten PATH hat, das Repository gilt als vertrauenswürdig (safe.directory) und das Home-Verzeichnis von Git wird behandelt; das Update-Angebot erscheint wieder und lässt sich mit einem Klick installieren.  
✓ Git-Update: gehört der Stellio-Ordner nicht dem Benutzer, der den Dienst ausführt, nennt die Fehlermeldung diesen Benutzer und den auszuführenden Befehl „chown -R“; fehlt Git, weist das Protokoll darauf hin (sudo apt install git).  
✓ Git-Update: automatisches Zurückrollen — startet die neue Version nicht (3 Versuche), setzt Stellio das Repository auf die vorherige Version zurück (git reset) und stellt die Datenbank wieder her, wie bei den anderen Update-Arten.  
✓ Entwicklungswerkzeuge: tree-manifest.json (Prüfsumme jeder ausgelieferten Datei) und neue Option „Testordner bereinigen“ in stellio_manager.bat (tools/nettoyer_test.py), die den gesamten Testordner prüft und veraltete Dateien beiseitelegt, ohne etwas zu löschen.  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Actualización con el botón en Linux / Raspberry Pi / LXC (instalación con git): git se encuentra ahora aunque el servicio systemd tenga un PATH reducido, el repositorio se reconoce como seguro (safe.directory) y se gestiona la carpeta personal de git; la oferta de actualización vuelve a aparecer y se instala con un clic.  
✓ Actualización por git: si la carpeta de Stellio no pertenece al usuario que ejecuta el servicio, el mensaje de error indica ese usuario y el comando «chown -R» que hay que ejecutar; si falta git, el registro lo señala (sudo apt install git).  
✓ Actualización por git: vuelta atrás automática — si la nueva versión no arranca (3 intentos), Stellio devuelve el repositorio a la versión anterior (git reset) y restaura la base de datos, como en los demás tipos de actualización.  
✓ Herramientas de desarrollo: tree-manifest.json (huella de cada archivo entregado) y nueva opción «Limpiar la carpeta test» en stellio_manager.bat (tools/nettoyer_test.py), que comprueba toda la carpeta test y aparta los archivos obsoletos sin borrar nada.  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Atualização pelo botão no Linux / Raspberry Pi / LXC (instalação por git): o git é agora encontrado mesmo quando o serviço systemd tem um PATH reduzido, o repositório é reconhecido como seguro (safe.directory) e a pasta pessoal do git é tratada; a oferta de atualização volta a aparecer e instala-se com um clique.  
✓ Atualização por git: se a pasta do Stellio não pertencer ao utilizador que executa o serviço, a mensagem de falha indica esse utilizador e o comando «chown -R» a executar; se o git não existir, o registo assinala-o (sudo apt install git).  
✓ Atualização por git: reversão automática — se a nova versão não arrancar (3 tentativas), o Stellio repõe o repositório na versão anterior (git reset) e restaura a base de dados, como nos outros tipos de atualização.  
✓ Ferramentas de desenvolvimento: tree-manifest.json (impressão digital de cada ficheiro entregue) e nova opção «Limpar a pasta test» no stellio_manager.bat (tools/nettoyer_test.py), que verifica toda a pasta test e põe de lado os ficheiros obsoletos sem apagar nada.  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Aggiornamento con il pulsante su Linux / Raspberry Pi / LXC (installazione con git): git viene ora trovato anche quando il servizio systemd ha un PATH ridotto, il repository è riconosciuto come sicuro (safe.directory) e la cartella personale di git è gestita; l'offerta di aggiornamento ricompare e si installa con un clic.  
✓ Aggiornamento con git: se la cartella di Stellio non appartiene all'utente che esegue il servizio, il messaggio di errore indica quell'utente e il comando «chown -R» da eseguire; se git manca, il registro lo segnala (sudo apt install git).  
✓ Aggiornamento con git: ripristino automatico — se la nuova versione non si avvia (3 tentativi), Stellio riporta il repository alla versione precedente (git reset) e ripristina il database, come negli altri tipi di aggiornamento.  
✓ Strumenti di sviluppo: tree-manifest.json (impronta di ogni file distribuito) e nuova opzione «Pulisci la cartella test» in stellio_manager.bat (tools/nettoyer_test.py), che controlla l'intera cartella test e mette da parte i file obsoleti senza eliminare nulla.  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ Linux / Raspberry Pi / LXC（git 安装）上通过按钮更新：即使 systemd 服务的 PATH 精简，也能找到 git；仓库被视为可信（safe.directory），并处理 git 的主目录；更新提示重新出现，一键即可安装。  
✓ git 更新：如果 Stellio 文件夹不属于运行服务的用户，失败消息会指出该用户以及需要执行的“chown -R”命令；如果缺少 git，日志会提示（sudo apt install git）。  
✓ git 更新：自动回滚——如果新版本无法启动（3 次尝试），Stellio 会将仓库恢复到上一版本（git reset）并还原数据库，与其他更新方式一致。  
✓ 开发工具：tree-manifest.json（每个发布文件的指纹），以及 stellio_manager.bat 中新增的“清理 test 文件夹”选项（tools/nettoyer_test.py），可检查整个 test 文件夹并将过时文件移到一旁，不会删除任何内容。  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ Linux / Raspberry Pi / LXC（git インストール）でのボタンによる更新：systemd サービスの PATH が限定されていても git を検出し、リポジトリを信頼済み（safe.directory）として扱い、git のホームフォルダーも処理します。更新の案内が再び表示され、ワンクリックでインストールできます。  
✓ git 更新：Stellio のフォルダーがサービスを実行するユーザーの所有でない場合、失敗メッセージにそのユーザーと実行すべき「chown -R」コマンドを表示します。git がない場合はログでお知らせします（sudo apt install git）。  
✓ git 更新：自動ロールバック。新バージョンが起動しない場合（3 回の試行）、Stellio はリポジトリを前のバージョンに戻し（git reset）、データベースも復元します。他の更新方式と同じ動作です。  
✓ 開発ツール：tree-manifest.json（配布される各ファイルのフィンガープリント）と、stellio_manager.bat の新オプション「test フォルダーを整理」（tools/nettoyer_test.py）。test フォルダー全体を検証し、古いファイルは削除せず別の場所に退避します。  
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
