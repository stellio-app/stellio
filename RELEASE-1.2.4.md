## Stellio v1.2.4
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Fédération minimale entre instances publiques (désactivée par défaut) : flux en lecture seule et signé (Ed25519) des modèles que vous choisissez de partager — nom, type, taille, date et, en option, miniature ; jamais le fichier ni son chemin. Vous pouvez suivre une autre instance et parcourir ses modèles (page Plugins › Fédération entre instances). Le suivi est protégé : adresses locales refusées, pas de redirection, 1 Mo et 8 s maximum, clé de signature mémorisée au premier contact  
✓ Plugins tiers : nouvel outil `python tools/plugin_new.py new <id>` (squelette prêt à publier avec LICENSE, README et workflow GitHub de release) et `pack` (contrôle du manifeste, archive .zip, sha256 et entrée de catalogue) ; plugin d'exemple « Export comptable CSV » ; guide de publication pas à pas dans la documentation et modèle de demande d'ajout au catalogue  
✓ macOS : si le port 5000 est pris par le récepteur AirPlay, Stellio le dit clairement dans la console (Réglages Système › Général › AirDrop et Handoff) et choisit automatiquement un port libre ; question ajoutée à la FAQ  
✓ Plugins : la clé de signature de l'éditeur est intégrée (le catalogue officiel et ses plugins s'affichent « signature vérifiée » au lieu de « non vérifiable ») ; si l'empreinte SHA-256 diffère juste après une publication (cache de GitHub), l'installation relit le catalogue et retélécharge l'archive avant de refuser  
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Minimal federation between public instances (off by default): a read-only, signed (Ed25519) feed of the models you choose to share — name, type, size, date and optionally a thumbnail; never the file or its path. You can follow another instance and browse its models (Plugins › Instance federation). Following is hardened: local addresses refused, no redirects, 1 MB and 8 s limits, signing key pinned on first contact  
✓ Third-party plugins: new `python tools/plugin_new.py new <id>` tool (publish-ready skeleton with LICENSE, README and a GitHub release workflow) and `pack` (manifest check, .zip archive, sha256 and catalog entry); “Accounting CSV export” example plugin; step-by-step publishing guide in the documentation and a catalog submission template  
✓ macOS: when port 5000 is taken by the AirPlay receiver, Stellio now says so clearly in the console (System Settings › General › AirDrop & Handoff) and picks a free port automatically; FAQ entry added  
✓ Plugins: the publisher's signing key is built in (the official catalog and its plugins show “signature verified” instead of “unverifiable”); if the SHA-256 differs right after a publication (GitHub cache), installing re-reads the catalog and downloads the archive again before refusing  
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Minimale Föderation zwischen öffentlichen Instanzen (standardmäßig aus): schreibgeschützter, signierter (Ed25519) Feed der Modelle, die Sie freigeben — Name, Typ, Größe, Datum und optional Vorschaubild; nie die Datei oder ihr Pfad. Sie können einer anderen Instanz folgen und ihre Modelle durchsuchen (Plugins › Instanz-Föderation). Abgesichert: lokale Adressen abgelehnt, keine Weiterleitungen, 1 MB und 8 s Limit, Signaturschlüssel beim ersten Kontakt gemerkt  
✓ Plugins von Dritten: neues Werkzeug `python tools/plugin_new.py new <id>` (veröffentlichungsfertiges Gerüst mit LICENSE, README und GitHub-Release-Workflow) und `pack` (Manifestprüfung, .zip-Archiv, sha256 und Katalogeintrag); Beispiel-Plugin „Buchhaltungs-CSV-Export“; Schritt-für-Schritt-Anleitung zur Veröffentlichung in der Dokumentation und Vorlage für Katalogeinreichungen  
✓ macOS: Ist Port 5000 vom AirPlay-Empfänger belegt, sagt Stellio das jetzt deutlich in der Konsole (Systemeinstellungen › Allgemein › AirDrop & Handoff) und wählt automatisch einen freien Port; FAQ-Eintrag ergänzt  
✓ Plugins: Der Signaturschlüssel des Herausgebers ist eingebaut (der offizielle Katalog und seine Plugins zeigen „Signatur geprüft“ statt „nicht prüfbar“); weicht der SHA-256 direkt nach einer Veröffentlichung ab (GitHub-Cache), liest die Installation den Katalog neu und lädt das Archiv erneut, bevor sie ablehnt  
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Federación mínima entre instancias públicas (desactivada por defecto): feed de solo lectura y firmado (Ed25519) con los modelos que decida compartir — nombre, tipo, tamaño, fecha y, opcionalmente, miniatura; nunca el archivo ni su ruta. Puede seguir otra instancia y explorar sus modelos (Plugins › Federación entre instancias). Seguimiento protegido: direcciones locales rechazadas, sin redirecciones, límites de 1 MB y 8 s, clave de firma memorizada en el primer contacto  
✓ Plugins de terceros: nueva herramienta `python tools/plugin_new.py new <id>` (esqueleto listo para publicar con LICENSE, README y workflow de release de GitHub) y `pack` (control del manifiesto, archivo .zip, sha256 y entrada de catálogo); plugin de ejemplo «Exportación contable CSV»; guía de publicación paso a paso en la documentación y plantilla de solicitud al catálogo  
✓ macOS: si el puerto 5000 está ocupado por el receptor AirPlay, Stellio lo indica claramente en la consola (Ajustes del Sistema › General › AirDrop y Handoff) y elige automáticamente un puerto libre; entrada añadida a la FAQ  
✓ Plugins: la clave de firma del editor está integrada (el catálogo oficial y sus plugins muestran «firma verificada» en lugar de «no verificable»); si el SHA-256 difiere justo tras una publicación (caché de GitHub), la instalación relee el catálogo y vuelve a descargar el archivo antes de rechazar  
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Federação mínima entre instâncias públicas (desativada por predefinição): feed só de leitura e assinado (Ed25519) dos modelos que escolher partilhar — nome, tipo, tamanho, data e, opcionalmente, miniatura; nunca o ficheiro nem o seu caminho. Pode seguir outra instância e explorar os seus modelos (Plugins › Federação entre instâncias). Seguimento protegido: endereços locais recusados, sem redirecionamentos, limites de 1 MB e 8 s, chave de assinatura memorizada no primeiro contacto  
✓ Plugins de terceiros: nova ferramenta `python tools/plugin_new.py new <id>` (esqueleto pronto a publicar com LICENSE, README e workflow de release do GitHub) e `pack` (verificação do manifesto, arquivo .zip, sha256 e entrada de catálogo); plugin de exemplo «Exportação contabilística CSV»; guia de publicação passo a passo na documentação e modelo de pedido ao catálogo  
✓ macOS: se a porta 5000 estiver ocupada pelo recetor AirPlay, o Stellio di-lo claramente na consola (Definições do Sistema › Geral › AirDrop e Handoff) e escolhe automaticamente uma porta livre; entrada adicionada à FAQ  
✓ Plugins: a chave de assinatura do editor está integrada (o catálogo oficial e os seus plugins mostram «assinatura verificada» em vez de «não verificável»); se o SHA-256 diferir logo após uma publicação (cache do GitHub), a instalação volta a ler o catálogo e descarrega o arquivo de novo antes de recusar  
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Federazione minima tra istanze pubbliche (disattivata di default): feed in sola lettura e firmato (Ed25519) dei modelli che scegli di condividere — nome, tipo, dimensione, data e, facoltativamente, miniatura; mai il file né il suo percorso. Puoi seguire un’altra istanza e sfogliarne i modelli (Plugin › Federazione tra istanze). Seguire è protetto: indirizzi locali rifiutati, nessun reindirizzamento, limiti di 1 MB e 8 s, chiave di firma memorizzata al primo contatto  
✓ Plugin di terze parti: nuovo strumento `python tools/plugin_new.py new <id>` (scheletro pronto da pubblicare con LICENSE, README e workflow di release GitHub) e `pack` (controllo del manifesto, archivio .zip, sha256 e voce di catalogo); plugin di esempio «Esportazione contabile CSV»; guida alla pubblicazione passo per passo nella documentazione e modello di richiesta al catalogo  
✓ macOS: se la porta 5000 è occupata dal ricevitore AirPlay, Stellio lo dice chiaramente nella console (Impostazioni di Sistema › Generali › AirDrop e Handoff) e sceglie automaticamente una porta libera; voce aggiunta alle FAQ  
✓ Plugin: la chiave di firma dell'editore è integrata (il catalogo ufficiale e i suoi plugin mostrano «firma verificata» invece di «non verificabile»); se lo SHA-256 differisce subito dopo una pubblicazione (cache di GitHub), l'installazione rilegge il catalogo e riscarica l'archivio prima di rifiutare  
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 公开实例之间的最小联合（默认关闭）：只读且经 Ed25519 签名的订阅源，仅包含您选择分享的模型——名称、类型、大小、日期，可选缩略图；绝不包含文件本身或其路径。您可以关注其他实例并浏览其模型（插件 › 实例联合）。关注受到保护：拒绝本地地址、不跟随重定向、限制 1 MB 和 8 秒、首次联系时记住签名密钥  
✓ 第三方插件：新工具 `python tools/plugin_new.py new <id>`（含 LICENSE、README 和 GitHub 发布工作流的可发布模板）以及 `pack`（检查清单、生成 .zip、sha256 和目录条目）；示例插件“会计 CSV 导出”；文档中的分步发布指南和目录提交模板  
✓ macOS：当 5000 端口被 AirPlay 接收器占用时，Stellio 会在控制台明确提示（系统设置 › 通用 › 隔空投送与接力）并自动选择空闲端口；常见问题新增条目  
✓ 插件：已内置发布者的签名密钥（官方目录及其插件显示“签名已验证”，而不是“无法验证”）；若刚发布后 SHA-256 不一致（GitHub 缓存），安装会重新读取目录并重新下载压缩包，之后才拒绝  
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 公開インスタンス間の最小限のフェデレーション（初期状態は無効）：共有を選んだモデルの名前・種類・サイズ・日付（任意でサムネイル）だけを、Ed25519 署名付きの読み取り専用フィードとして公開します。ファイルやパスは含まれません。他のインスタンスをフォローしてモデルを閲覧できます（プラグイン › インスタンス間フェデレーション）。フォローは保護されています：ローカルアドレス拒否、リダイレクトなし、1 MB・8 秒の上限、初回接続時に署名鍵を記憶  
✓ サードパーティ製プラグイン：新ツール `python tools/plugin_new.py new <id>`（LICENSE・README・GitHub リリースのワークフロー付き、公開できる雛形）と `pack`（マニフェスト検査、.zip 作成、sha256、カタログ項目）；サンプルプラグイン「会計 CSV エクスポート」；ドキュメントに公開手順ガイドとカタログ申請テンプレートを追加  
✓ macOS：ポート 5000 が AirPlay レシーバーに使われている場合、コンソールで明示し（システム設定 › 一般 › AirDrop と Handoff）、空きポートを自動選択します；FAQ に項目を追加  
✓ プラグイン：発行元の署名鍵を内蔵しました（公式カタログとそのプラグインが「検証不可」ではなく「署名検証済み」と表示されます）。公開直後に SHA-256 が一致しない場合（GitHub のキャッシュ）、拒否する前にカタログを再取得し、アーカイブを再ダウンロードします  
</details>

