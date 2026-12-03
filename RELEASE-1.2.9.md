## Stellio v1.2.9
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Grosses bibliothèques : la liste des fichiers évite de relire et de réanalyser l'index tant qu'il n'a pas changé, et ne recalcule plus l'empreinte de chaque chemin à chaque requête. Mesuré avec le nouvel outil `tools/bench_library.py` : 100 000 fichiers, liste complète 844 → 654 ms, première page 590 → 435 ms ; 20 000 fichiers, première page 113 → 49 ms. La mémoire (≈ 610 Mo pour 100 000 fichiers) n'a pas baissé

✓ Propositions de plugins : nouveau contrôle automatique (`tools/validate_plugin_proposal.py` et un workflow à copier dans le dépôt stellio-plugins) qui vérifie les champs, les 4 engagements, plugin.json, README et LICENSE du dépôt proposé, commente l'issue et pose l'étiquette `proposal-valid` ou `needs-changes` ; la relecture du code reste humaine

✓ Signatures : exécutables Windows signés (Authenticode) si vous ajoutez le certificat en secret (sinon rien ne change), `SHA256SUMS.txt` joint à chaque release, `plugin_sign.py batch` pour signer un dossier d'archives de plugins, workflow de signature pour le dépôt de plugins ; aucune clé n'est fournie, voir `docs/SIGNING.md`
</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Large libraries: the file list no longer re-reads and re-parses the index while it is unchanged, and no longer recomputes the hash of every path on each request. Measured with the new `tools/bench_library.py`: 100,000 files, full list 844 → 654 ms, first page 590 → 435 ms; 20,000 files, first page 113 → 49 ms. Memory (≈ 610 MB for 100,000 files) did not go down

✓ Plugin proposals: new automatic check (`tools/validate_plugin_proposal.py` and a workflow to copy into the stellio-plugins repository) that verifies the fields, the 4 commitments, and the proposed repository's plugin.json, README and LICENSE, comments on the issue and sets the `proposal-valid` or `needs-changes` label; code review remains human

✓ Signatures: Windows executables signed (Authenticode) if you add the certificate as a secret (otherwise nothing changes), `SHA256SUMS.txt` attached to every release, `plugin_sign.py batch` to sign a folder of plugin archives, signing workflow for the plugins repository; no key is provided, see `docs/SIGNING.md`
</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Große Bibliotheken: Die Dateiliste liest und analysiert den Index nicht mehr neu, solange er unverändert ist, und berechnet nicht mehr bei jeder Anfrage den Hash jedes Pfads. Gemessen mit dem neuen `tools/bench_library.py`: 100.000 Dateien, vollständige Liste 844 → 654 ms, erste Seite 590 → 435 ms; 20.000 Dateien, erste Seite 113 → 49 ms. Der Speicher (≈ 610 MB bei 100.000 Dateien) ging nicht zurück

✓ Plugin-Vorschläge: neue automatische Prüfung (`tools/validate_plugin_proposal.py` und ein Workflow zum Kopieren ins Repository stellio-plugins), die Felder, die 4 Zusagen sowie plugin.json, README und LICENSE des vorgeschlagenen Repositorys prüft, die Issue kommentiert und das Label `proposal-valid` oder `needs-changes` setzt; die Code-Durchsicht bleibt menschlich

✓ Signaturen: Windows-Programme werden signiert (Authenticode), wenn Sie das Zertifikat als Secret hinzufügen (sonst ändert sich nichts), `SHA256SUMS.txt` bei jedem Release, `plugin_sign.py batch` zum Signieren eines Ordners mit Plugin-Archiven, Signatur-Workflow für das Plugin-Repository; es wird kein Schlüssel mitgeliefert, siehe `docs/SIGNING.md`
</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Bibliotecas grandes: la lista de archivos ya no vuelve a leer ni analizar el índice mientras no cambie, y ya no recalcula el hash de cada ruta en cada petición. Medido con la nueva herramienta `tools/bench_library.py`: 100 000 archivos, lista completa 844 → 654 ms, primera página 590 → 435 ms; 20 000 archivos, primera página 113 → 49 ms. La memoria (≈ 610 MB con 100 000 archivos) no bajó

✓ Propuestas de plugins: nuevo control automático (`tools/validate_plugin_proposal.py` y un workflow para copiar en el repositorio stellio-plugins) que verifica los campos, los 4 compromisos y el plugin.json, README y LICENSE del repositorio propuesto, comenta la issue y pone la etiqueta `proposal-valid` o `needs-changes`; la revisión del código sigue siendo humana

✓ Firmas: ejecutables de Windows firmados (Authenticode) si añades el certificado como secreto (si no, nada cambia), `SHA256SUMS.txt` adjunto a cada release, `plugin_sign.py batch` para firmar una carpeta de archivos de plugins, workflow de firma para el repositorio de plugins; no se entrega ninguna clave, ver `docs/SIGNING.md`
</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Bibliotecas grandes: a lista de ficheiros deixa de reler e reanalisar o índice enquanto não muda e deixa de recalcular o hash de cada caminho em cada pedido. Medido com a nova ferramenta `tools/bench_library.py`: 100 000 ficheiros, lista completa 844 → 654 ms, primeira página 590 → 435 ms; 20 000 ficheiros, primeira página 113 → 49 ms. A memória (≈ 610 MB com 100 000 ficheiros) não diminuiu

✓ Propostas de plugins: novo controlo automático (`tools/validate_plugin_proposal.py` e um workflow para copiar para o repositório stellio-plugins) que verifica os campos, os 4 compromissos e o plugin.json, README e LICENSE do repositório proposto, comenta a issue e coloca a etiqueta `proposal-valid` ou `needs-changes`; a revisão do código continua humana

✓ Assinaturas: executáveis Windows assinados (Authenticode) se adicionar o certificado como segredo (caso contrário nada muda), `SHA256SUMS.txt` junto a cada release, `plugin_sign.py batch` para assinar uma pasta de arquivos de plugins, workflow de assinatura para o repositório de plugins; nenhuma chave é fornecida, ver `docs/SIGNING.md`
</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Librerie grandi: l'elenco dei file non rilegge né rianalizza l'indice finché non cambia e non ricalcola più l'hash di ogni percorso a ogni richiesta. Misurato con il nuovo strumento `tools/bench_library.py`: 100 000 file, elenco completo 844 → 654 ms, prima pagina 590 → 435 ms; 20 000 file, prima pagina 113 → 49 ms. La memoria (≈ 610 MB con 100 000 file) non è scesa

✓ Proposte di plugin: nuovo controllo automatico (`tools/validate_plugin_proposal.py` e un workflow da copiare nel repository stellio-plugins) che verifica i campi, i 4 impegni e plugin.json, README e LICENSE del repository proposto, commenta l'issue e applica l'etichetta `proposal-valid` o `needs-changes`; la revisione del codice resta umana

✓ Firme: eseguibili Windows firmati (Authenticode) se aggiungi il certificato come secret (altrimenti nulla cambia), `SHA256SUMS.txt` allegato a ogni release, `plugin_sign.py batch` per firmare una cartella di archivi di plugin, workflow di firma per il repository dei plugin; nessuna chiave è fornita, vedi `docs/SIGNING.md`
</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 大型库：文件列表在索引未变化时不再重复读取和解析索引，也不再在每次请求时重新计算每个路径的哈希。用新工具 `tools/bench_library.py` 实测：10 万个文件，完整列表 844 → 654 毫秒，首页 590 → 435 毫秒；2 万个文件，首页 113 → 49 毫秒。内存（10 万个文件约 610 MB）没有下降

✓ 插件提议：新增自动检查（`tools/validate_plugin_proposal.py` 以及可复制到 stellio-plugins 仓库的工作流），校验字段、4 项承诺以及所提议仓库的 plugin.json、README 和 LICENSE，在 issue 中评论并添加 `proposal-valid` 或 `needs-changes` 标签；代码审查仍由人工完成

✓ 签名：若将证书添加为 secret，则对 Windows 可执行文件进行签名（Authenticode），否则不变；每个发布附带 `SHA256SUMS.txt`；`plugin_sign.py batch` 可签名整个插件压缩包文件夹；为插件仓库提供签名工作流；不提供任何密钥，见 `docs/SIGNING.md`
</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 大規模ライブラリ：ファイル一覧は、インデックスが変わらない間は再読込・再解析をせず、リクエストごとに全パスのハッシュを再計算することもなくなりました。新ツール `tools/bench_library.py` での実測：10 万ファイルで全件一覧 844 → 654 ms、最初のページ 590 → 435 ms、2 万ファイルで最初のページ 113 → 49 ms。メモリ（10 万ファイルで約 610 MB）は減っていません

✓ プラグインの提案：自動チェックを追加（`tools/validate_plugin_proposal.py` と、stellio-plugins リポジトリにコピーするワークフロー）。項目、4 つの確認事項、提案リポジトリの plugin.json・README・LICENSE を検証し、issue にコメントして `proposal-valid` または `needs-changes` ラベルを付けます。コードの確認は引き続き人が行います

✓ 署名：証明書をシークレットとして追加すると Windows 実行ファイルに署名（Authenticode）、追加しなければ従来どおり。各リリースに `SHA256SUMS.txt` を添付、`plugin_sign.py batch` でプラグインのアーカイブフォルダを一括署名、プラグイン用リポジトリ向けの署名ワークフロー。鍵は同梱されません。`docs/SIGNING.md` を参照
</details>
