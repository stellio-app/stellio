## Stellio v1.5.1
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Fenêtre « Mise à jour disponible » : les volets de langues sont désormais tous fermés à l'ouverture (ouvrez celui de votre langue).  
✓ Plugins : chaque plugin peut fournir un journal des modifications (changelog.json). À la première ouverture d'un plugin après sa mise à jour, une fenêtre affiche les nouveautés (dans la langue de l'interface), et le bouton « Nouveautés » d'un plugin installé affiche tout son historique.  
✓ Plugins : le bouton « Redémarrer Stellio » des plugins intégrés est plus visible (il clignote quand un redémarrage est nécessaire) et un second bouton apparaît dans le catalogue, seulement quand un plugin attend un redémarrage.  
✓ Suppression d'un fichier : la bibliothèque se rafraîchit immédiatement (le fichier disparaît de l'affichage) et un double clic sur « Supprimer » n'affiche plus l'erreur « Fichier introuvable ».  
✓ Interface : le badge « Nouveau » du Catalogue ne déborde plus de la barre latérale, les boutons « Envoyer vers [plugin] » du menu Actions d'un fichier s'affichent sur deux colonnes, et le bloc inutile « Source du catalogue » est retiré de la page Plugins.  
✓ Redémarrage : Stellio se relance désormais seul après une mise à jour de plugin ou une restauration, y compris avec la version installée sous Windows (relance directe de l'application qui attend la fermeture de l'ancienne). La fenêtre se masque dès le clic et la fermeture est plus rapide.  
✓ Plugins : nouveau bouton « Tout mettre à jour » dans le catalogue, affiché quand des mises à jour sont disponibles. Il met à jour tous les plugins l'un après l'autre et ne propose le redémarrage de Stellio qu'une seule fois, à la fin, si un plugin en a besoin.  
✓ Sécurité : une source ne peut plus être la racine du disque, un dossier système, le dossier de données de Stellio ni un dossier de secrets (clés, bases, .ssh…), et ces fichiers ne sont plus jamais servis par l'aperçu. Corrige une lecture possible des clés et de la base par un compte non propriétaire sur l'édition serveur.  
✓ Sécurité : les mises à jour de Stellio sont maintenant signées (Ed25519, comme les plugins). Une archive ou une version git sans signature valide est refusée et supprimée ; variable STELLIO_UPDATE_ALLOW_UNSIGNED=1 pour les installations qui ne publient pas de signature. Nouvelles commandes « update » et « gitupdate » dans tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ “Update available” window: the language sections are now all closed when it opens (open the one for your language).  
✓ Plugins: each plugin can ship a change log (changelog.json). The first time you open a plugin after it was updated, a window shows what's new (in the interface language), and the “What's new” button of an installed plugin shows its whole history.  
✓ Plugins: the “Restart Stellio” button of built-in plugins is more visible (it pulses when a restart is needed) and a second button appears in the catalog, only when a plugin is waiting for a restart.  
✓ Deleting a file: the library now refreshes immediately (the file disappears from the view) and a double click on "Delete" no longer shows the "File not found" error.  
✓ Interface: the Catalogue "New" badge no longer overflows the sidebar, the "Send to [plugin]" buttons in a file's Actions menu now show in two columns, and the unneeded "Catalogue source" block is removed from the Plugins page.  
✓ Restart: Stellio now relaunches itself after a plugin update or a restore, including with the installed Windows version (direct relaunch that waits for the old instance to close). The window hides as soon as you click and closing is faster.  
✓ Plugins: new “Update all” button in the catalog, shown when updates are available. It updates every plugin one after the other and offers to restart Stellio only once, at the end, if a plugin needs it.  
✓ Security: a source can no longer be the disk root, a system folder, Stellio's data folder or a folder of secrets (keys, databases, .ssh…), and those files are never served by the preview any more. Fixes a possible read of the keys and database by a non-owner account on the server edition.  
✓ Security: Stellio updates are now signed (Ed25519, like plugins). An archive or git version without a valid signature is refused and deleted; set STELLIO_UPDATE_ALLOW_UNSIGNED=1 for setups that do not publish signatures. New “update” and “gitupdate” commands in tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Fenster „Update verfügbar“: Die Sprachbereiche sind beim Öffnen jetzt alle geschlossen (öffnen Sie den Ihrer Sprache).  
✓ Plugins: Jedes Plugin kann einen Änderungsverlauf (changelog.json) mitliefern. Beim ersten Öffnen eines Plugins nach seinem Update zeigt ein Fenster die Neuigkeiten (in der Sprache der Oberfläche), und die Schaltfläche „Neuigkeiten“ eines installierten Plugins zeigt den gesamten Verlauf.  
✓ Plugins: Die Schaltfläche „Stellio neu starten“ der integrierten Plugins ist besser sichtbar (sie pulsiert, wenn ein Neustart nötig ist), und im Katalog erscheint eine zweite Schaltfläche, nur wenn ein Plugin auf einen Neustart wartet.  
✓ Datei löschen: Die Bibliothek wird sofort aktualisiert (die Datei verschwindet aus der Ansicht) und ein Doppelklick auf „Löschen“ zeigt nicht mehr den Fehler „Datei nicht gefunden“.  
✓ Oberfläche: Das „Neu“-Badge des Katalogs läuft nicht mehr aus der Seitenleiste, die Schaltflächen „An [Plugin] senden“ im Aktionsmenü einer Datei erscheinen in zwei Spalten, und der überflüssige Block „Katalogquelle“ wurde von der Plugin-Seite entfernt.  
✓ Neustart: Stellio startet sich nach einem Plugin-Update oder einer Wiederherstellung jetzt selbst neu, auch mit der unter Windows installierten Version (direkter Neustart, der auf das Ende der alten Instanz wartet). Das Fenster verschwindet sofort nach dem Klick und das Beenden geht schneller.  
✓ Plugins: neue Schaltfläche „Alle aktualisieren“ im Katalog, sichtbar bei verfügbaren Updates. Sie aktualisiert alle Plugins nacheinander und bietet den Neustart von Stellio nur einmal am Ende an, falls ein Plugin ihn braucht.  
✓ Sicherheit: Eine Quelle darf nicht mehr die Laufwerkswurzel, ein Systemordner, der Datenordner von Stellio oder ein Ordner mit Geheimnissen (Schlüssel, Datenbanken, .ssh …) sein, und diese Dateien werden von der Vorschau nie mehr ausgeliefert. Behebt ein mögliches Auslesen von Schlüsseln und Datenbank durch ein Nicht-Eigentümerkonto in der Server-Edition.  
✓ Sicherheit: Stellio-Updates sind jetzt signiert (Ed25519, wie Plugins). Ein Archiv oder eine Git-Version ohne gültige Signatur wird abgelehnt und gelöscht; STELLIO_UPDATE_ALLOW_UNSIGNED=1 für Installationen ohne Signaturen. Neue Befehle „update“ und „gitupdate“ in tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Ventana «Actualización disponible»: las secciones de idiomas aparecen ahora todas cerradas (abra la de su idioma).  
✓ Plugins: cada plugin puede incluir un historial de cambios (changelog.json). La primera vez que abres un plugin tras actualizarlo, una ventana muestra las novedades (en el idioma de la interfaz), y el botón «Novedades» de un plugin instalado muestra todo su historial.  
✓ Plugins: el botón «Reiniciar Stellio» de los plugins integrados es más visible (parpadea cuando hace falta reiniciar) y aparece un segundo botón en el catálogo, solo cuando un plugin espera un reinicio.  
✓ Eliminar un archivo: la biblioteca se actualiza al instante (el archivo desaparece de la vista) y un doble clic en «Eliminar» ya no muestra el error «Archivo no encontrado».  
✓ Interfaz: la insignia «Nuevo» del Catálogo ya no desborda la barra lateral, los botones «Enviar a [plugin]» del menú Acciones de un archivo se muestran en dos columnas y se ha quitado de la página de plugins el bloque innecesario «Origen del catálogo».  
✓ Reinicio: Stellio ahora se relanza solo tras actualizar un plugin o restaurar una copia, también con la versión instalada en Windows (relanzamiento directo que espera el cierre de la instancia anterior). La ventana se oculta al hacer clic y el cierre es más rápido.  
✓ Plugins: nuevo botón «Actualizar todo» en el catálogo, visible cuando hay actualizaciones. Actualiza todos los plugins uno tras otro y solo propone reiniciar Stellio una vez, al final, si algún plugin lo necesita.  
✓ Seguridad: una fuente ya no puede ser la raíz del disco, una carpeta del sistema, la carpeta de datos de Stellio ni una carpeta de secretos (claves, bases de datos, .ssh…), y esos archivos nunca se sirven en la vista previa. Corrige una posible lectura de las claves y la base de datos por una cuenta no propietaria en la edición servidor.  
✓ Seguridad: las actualizaciones de Stellio ahora están firmadas (Ed25519, como los plugins). Un archivo o versión git sin firma válida se rechaza y se elimina; STELLIO_UPDATE_ALLOW_UNSIGNED=1 para instalaciones que no publican firmas. Nuevos comandos «update» y «gitupdate» en tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Janela «Atualização disponível»: as secções de idiomas aparecem agora todas fechadas (abra a do seu idioma).  
✓ Plugins: cada plugin pode incluir um histórico de alterações (changelog.json). Na primeira abertura de um plugin depois de atualizado, uma janela mostra as novidades (no idioma da interface), e o botão «Novidades» de um plugin instalado mostra todo o seu histórico.  
✓ Plugins: o botão «Reiniciar o Stellio» dos plugins integrados está mais visível (pulsa quando é preciso reiniciar) e surge um segundo botão no catálogo, apenas quando um plugin aguarda um reinício.  
✓ Eliminar um ficheiro: a biblioteca atualiza-se de imediato (o ficheiro desaparece da vista) e um duplo clique em «Eliminar» já não mostra o erro «Ficheiro não encontrado».  
✓ Interface: o distintivo «Novo» do Catálogo já não sai da barra lateral, os botões «Enviar para [plugin]» do menu Ações de um ficheiro aparecem em duas colunas e o bloco desnecessário «Origem do catálogo» foi removido da página de plugins.  
✓ Reinício: o Stellio agora relança-se sozinho após atualizar um plugin ou restaurar uma cópia, inclusive com a versão instalada no Windows (relançamento direto que espera o fecho da instância anterior). A janela esconde-se logo ao clicar e o fecho é mais rápido.  
✓ Plugins: novo botão «Atualizar tudo» no catálogo, visível quando há atualizações. Atualiza todos os plugins um a um e só propõe reiniciar o Stellio uma vez, no fim, se algum plugin precisar.  
✓ Segurança: uma fonte já não pode ser a raiz do disco, uma pasta do sistema, a pasta de dados do Stellio nem uma pasta de segredos (chaves, bases de dados, .ssh…), e esses ficheiros nunca são servidos pela pré-visualização. Corrige uma possível leitura das chaves e da base de dados por uma conta não proprietária na edição servidor.  
✓ Segurança: as atualizações do Stellio estão agora assinadas (Ed25519, como os plugins). Um arquivo ou versão git sem assinatura válida é recusado e apagado; STELLIO_UPDATE_ALLOW_UNSIGNED=1 para instalações que não publicam assinaturas. Novos comandos «update» e «gitupdate» em tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Finestra «Aggiornamento disponibile»: le sezioni delle lingue ora sono tutte chiuse all'apertura (apri quella della tua lingua).  
✓ Plugin: ogni plugin può includere una cronologia delle modifiche (changelog.json). Alla prima apertura di un plugin dopo l'aggiornamento, una finestra mostra le novità (nella lingua dell'interfaccia) e il pulsante «Novità» di un plugin installato mostra tutta la cronologia.  
✓ Plugin: il pulsante «Riavvia Stellio» dei plugin integrati è più visibile (pulsa quando serve un riavvio) e nel catalogo compare un secondo pulsante, solo quando un plugin attende un riavvio.  
✓ Eliminazione di un file: la libreria si aggiorna subito (il file scompare dalla vista) e un doppio clic su «Elimina» non mostra più l'errore «File non trovato».  
✓ Interfaccia: il badge «Nuovo» del Catalogo non esce più dalla barra laterale, i pulsanti «Invia a [plugin]» del menu Azioni di un file appaiono su due colonne e il blocco superfluo «Origine del catalogo» è stato rimosso dalla pagina dei plugin.  
✓ Riavvio: Stellio ora si riavvia da solo dopo l'aggiornamento di un plugin o un ripristino, anche con la versione installata su Windows (riavvio diretto che attende la chiusura dell'istanza precedente). La finestra si nasconde subito al clic e la chiusura è più rapida.  
✓ Plugin: nuovo pulsante «Aggiorna tutto» nel catalogo, visibile quando ci sono aggiornamenti. Aggiorna tutti i plugin uno dopo l'altro e propone il riavvio di Stellio una sola volta, alla fine, se un plugin ne ha bisogno.  
✓ Sicurezza: una sorgente non può più essere la radice del disco, una cartella di sistema, la cartella dati di Stellio né una cartella di segreti (chiavi, database, .ssh…), e questi file non vengono più serviti dall'anteprima. Corregge una possibile lettura di chiavi e database da parte di un account non proprietario nell'edizione server.  
✓ Sicurezza: gli aggiornamenti di Stellio sono ora firmati (Ed25519, come i plugin). Un archivio o una versione git senza firma valida viene rifiutato ed eliminato; STELLIO_UPDATE_ALLOW_UNSIGNED=1 per le installazioni che non pubblicano firme. Nuovi comandi «update» e «gitupdate» in tools/plugin_sign.py.  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ “有可用更新”窗口：打开时所有语言分组默认折叠（请展开您的语言）。  
✓ 插件：每个插件可以附带更改日志（changelog.json）。插件更新后首次打开时，会弹出窗口以界面语言显示新内容；已安装插件的“新内容”按钮可查看完整历史。  
✓ 插件：内置插件的“重启 Stellio”按钮更醒目（需要重启时会闪烁），目录中也新增一个按钮，仅在有插件等待重启时显示。  
✓ 删除文件：资料库会立即刷新（文件从视图中消失），双击“删除”也不再显示“找不到文件”错误。  
✓ 界面：目录的“新”徽章不再溢出侧边栏，文件“操作”菜单中的“发送到 [插件]”按钮现在分两列显示，并从插件页面移除了无用的“目录来源”区块。  
✓ 重启：更新插件或恢复备份后，Stellio 现在会自行重新启动，包括 Windows 安装版（直接重新启动应用并等待旧实例退出）。点击后窗口立即隐藏，关闭也更快。  
✓ 插件:目录中新增“全部更新”按钮,有可用更新时显示。它会依次更新所有插件,只有在某个插件需要时,才在最后提示一次重启 Stellio。  
✓ 安全：数据源不能再是磁盘根目录、系统文件夹、Stellio 数据文件夹或机密文件夹（密钥、数据库、.ssh 等），预览也不再提供这些文件。修复了服务器版中非所有者账户可能读取密钥和数据库的问题。  
✓ 安全：Stellio 更新现已签名（Ed25519，与插件相同）。没有有效签名的压缩包或 git 版本将被拒绝并删除；不发布签名的安装可设置 STELLIO_UPDATE_ALLOW_UNSIGNED=1。tools/plugin_sign.py 新增 “update” 和 “gitupdate” 命令。  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 「アップデートがあります」ウィンドウ：言語ごとのセクションは、開いた時点ですべて閉じた状態になりました（ご自身の言語を開いてください）。  
✓ プラグイン：各プラグインに変更履歴（changelog.json）を同梱できます。更新後にプラグインを初めて開いたとき、新機能がインターフェース言語でウィンドウに表示され、インストール済みプラグインの「新機能」ボタンで全履歴を確認できます。  
✓ プラグイン：内蔵プラグインの「Stellio を再起動」ボタンが目立つようになり（再起動が必要なときは点滅）、プラグインが再起動待ちのときだけカタログにもう一つボタンが表示されます。  
✓ ファイルの削除：ライブラリが即座に更新され（ファイルが表示から消えます）、「削除」をダブルクリックしても「ファイルが見つかりません」エラーが出なくなりました。  
✓ UI：カタログの「新着」バッジがサイドバーからはみ出さなくなり、ファイルの操作メニューの「[プラグイン]へ送信」ボタンが2列で表示され、プラグインページから不要な「カタログのソース」ブロックを削除しました。  
✓ 再起動：プラグインの更新やバックアップの復元後、Windows のインストール版でも Stellio が自動で再起動するようになりました（旧インスタンスの終了を待つ直接再起動）。クリックするとすぐにウィンドウが隠れ、終了も速くなります。  
✓ プラグイン:更新があるときにカタログに表示される「すべて更新」ボタンを追加しました。すべてのプラグインを順に更新し、再起動が必要な場合だけ、最後に一度だけ Stellio の再起動を確認します。  
✓ セキュリティ：ソースにディスクのルート、システムフォルダ、Stellio のデータフォルダ、機密フォルダ（鍵、データベース、.ssh など）を指定できなくなり、これらのファイルはプレビューでも提供されません。サーバー版で所有者以外のアカウントが鍵やデータベースを読める可能性を修正しました。  
✓ セキュリティ：Stellio のアップデートに署名（プラグインと同じ Ed25519）が付くようになりました。有効な署名のないアーカイブや git バージョンは拒否・削除されます。署名を公開しない環境では STELLIO_UPDATE_ALLOW_UNSIGNED=1 を設定してください。tools/plugin_sign.py に「update」「gitupdate」コマンドを追加。  
</details>

Full changelog / Historique complet : https://github.com/stellio-app/stellio/blob/main/changelog.json
