## Stellio v1.4.5
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Mise à jour : une carte de l'arborescence (manifest.json) est livrée avec chaque version ; au démarrage, les fichiers en trop (supprimés ou déplacés d'une version à l'autre) sont mis de côté dans le dossier _quarantine (conservés 30 jours) et un fichier déplacé, par exemple de modules vers un plugin, est remis à sa place, sans jamais toucher aux réglages, à la base ni aux plugins installés
✓ Paramètres › Diagnostic : nouveau contrôle « Intégrité des fichiers » qui compare l'installation à la carte et détaille chaque fichier (OK, à supprimer, à déplacer, modifié, manquant), avec un bouton « Réparer » qui corrige tous les défauts du rapport (fichiers manquants ou modifiés restaurés depuis l'archive de la version après vérification de leur empreinte)
✓ Tableau de bord : correction de l'affichage après une rotation de l'écran (paysage vers portrait) où une colonne étroite parasite apparaissait à droite des widgets
✓ Éditeur de plateau : annuler / rétablir (boutons et Ctrl+Z / Ctrl+Y) et brouillon automatique 15 s après une modification, proposé à la réouverture de l'onglet
✓ BigPrint : annuler / rétablir les réglages (Ctrl+Z / Ctrl+Y), brouillon automatique avec restauration (le modèle de la bibliothèque est rechargé ; un fichier envoyé depuis le navigateur doit être réimporté)
✓ BigPrint : nouveau « Contrôle avant export » (pièces valides, pièces qui tiennent sur le plateau, volume, interfaces de découpe, goujons, fragments ignorés) avec avertissements clairs et rappel que l'ajustement réel et l'impression ne sont pas validés
✓ BigPrint : alerte avant un calcul lourd (mémoire libre estimée, limite de triangles réglable) et suggestion de tolérances (jeu du trou, coque minimale, goujon) selon la buse et l'ajustement visé
✓ Envoi au slicer : un profil de réglages personnalisé est maintenant complété par les profils dont il hérite (profil système, profil commun) avant d'être embarqué, ce qui évite les réglages à 0 dans le slicer ; l'imprimante citée par le profil est sélectionnée, et un « seam_gap » négatif, refusé par le slicer, est ramené à 0; les tableaux écrits en texte dans les profils exportés (« 250,250,250 ») sont convertis au format du slicer; si le profil parent est introuvable, des réglages de base de secours sont appliqués et l'absence est notée dans le journal ; un modèle STL, OBJ, PLY, AMF ou STEP est converti en projet 3MF au format Bambu/Orca (objet, plateau, réglages), posé au centre du plateau
✓ Convertisseur : quand la sortie est « 3MF », une nouvelle option permet d'intégrer ses réglages dans le fichier (imprimante, profil de réglages, matière et couleur du filament choisis parmi les profils importés dans Stellio) ; le slicer les retrouve à l'ouverture, et si aucun profil n'est exploitable le 3MF est créé normalement avec un avertissement
✓ Envoi au slicer et convertisseur 3MF : les profils utilisateur d'OrcaSlicer qui n'ont pas de champ « type » sont maintenant reconnus (réglages complets, largeurs de ligne et valeurs de base au lieu de zéros) ; sans profil imprimante, une imprimante générique (buse 0,4 mm) est utilisée et une remarque l'indique ; les profils parents (système) sont aussi cherchés dans les dossiers d'installation d'OrcaSlicer et de Bambu Studio, la couleur du filament est reprise du profil et l'imprimante est déduite du profil de réglages choisi
✓ Convertisseur 3MF : on peut choisir directement un profil d'imprimante et un profil de filament parmi ceux importés (en plus de l'imprimante, du profil de réglages et de la matière) ; les profils parents sont aussi retrouvés par le nom inscrit dans le profil, pas seulement par le nom du fichier
✓ Convertisseur 3MF : nouvelle liste « Réglages d'un 3MF existant » pour reprendre à l'identique la configuration complète d'un 3MF enregistré depuis OrcaSlicer ou Bambu Studio (imprimante, procédé et filament sans aucune différence) ; la remarque affichée après conversion indique les dossiers parcourus quand un profil parent est introuvable
✓ Envoi au slicer : même liste « Réglages d'un 3MF existant » pour ouvrir le modèle dans le slicer avec la configuration exacte d'un 3MF enregistré depuis celui-ci (envoi simple et par lot)

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Updates: a file map (manifest.json) now ships with every version; at startup, extra files (removed or moved between versions) are set aside in the _quarantine folder (kept 30 days) and a moved file, for instance from modules to a plugin, is put back in its place, never touching settings, the database or installed plugins
✓ Settings › Diagnostic: new "File integrity" check that compares the installation with the map and details every file (OK, to delete, to move, modified, missing), with a "Repair" button that fixes every defect in the report (missing or modified files are restored from the version's archive after their fingerprint is verified)
✓ Dashboard: fixed the layout after rotating the screen (landscape to portrait), where a narrow stray column appeared to the right of the widgets
✓ Plate editor: undo / redo (buttons and Ctrl+Z / Ctrl+Y) and an automatic draft 15 s after a change, offered when the tab is reopened
✓ BigPrint: undo / redo of settings (Ctrl+Z / Ctrl+Y), automatic draft with restore (a library model is reloaded; a file uploaded from the browser must be re-imported)
✓ BigPrint: new "Pre-export check" (valid parts, parts that fit the bed, volume, cut interfaces, dowels, ignored fragments) with clear warnings and a reminder that real fit and printing are not validated
✓ BigPrint: warning before a heavy calculation (estimated free memory, adjustable triangle limit) and tolerance suggestions (hole clearance, minimum shell, dowel) based on the nozzle and the target fit
✓ Send to slicer: a custom settings profile is now completed with the profiles it inherits from (system profile, common profile) before being embedded, which avoids settings set to 0 in the slicer; the printer named by the profile is selected, and a negative "seam_gap", rejected by the slicer, is brought back to 0; arrays written as text in exported profiles ("250,250,250") are converted to the slicer's format; if the parent profile cannot be found, fallback base settings are applied and the absence is noted in the log; an STL, OBJ, PLY, AMF or STEP model is converted into a Bambu/Orca-format 3MF project (object, plate, settings), placed at the bed centre
✓ Converter: when the output is “3MF”, a new option embeds your settings in the file (printer, settings profile, material and filament colour chosen from the profiles imported in Stellio); the slicer finds them when opening it, and if no profile can be used the 3MF is created as usual with a warning
✓ Send to slicer and 3MF converter: OrcaSlicer user profiles that have no “type” field are now recognised (complete settings, line widths and base values instead of zeros); without a printer profile a generic printer (0.4 mm nozzle) is used and a note says so; parent (system) profiles are also looked up in the OrcaSlicer and Bambu Studio install folders, the filament colour is taken from the profile and the printer is deduced from the chosen settings profile
✓ 3MF converter: you can now pick a printer profile and a filament profile directly among the imported ones (in addition to the printer, settings profile and material); parent profiles are also found by the name written in the profile, not only by file name
✓ 3MF converter: new “Settings from an existing 3MF” list to reuse the complete configuration of a 3MF saved from OrcaSlicer or Bambu Studio exactly as is (printer, process and filament with no difference); the note shown after conversion lists the folders searched when a parent profile cannot be found
✓ Send to slicer: same “Settings from an existing 3MF” list to open the model in the slicer with the exact configuration of a 3MF saved from it (single and batch send)

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Updates: Mit jeder Version wird eine Dateikarte (manifest.json) ausgeliefert; beim Start werden überzählige Dateien (zwischen Versionen entfernt oder verschoben) im Ordner _quarantine beiseitegelegt (30 Tage aufbewahrt) und eine verschobene Datei, z. B. von modules in ein Plugin, wird wieder an ihren Platz gelegt – Einstellungen, Datenbank und installierte Plugins bleiben unberührt
✓ Einstellungen › Diagnose: neue Prüfung „Dateiintegrität“, die die Installation mit der Karte vergleicht und jede Datei auflistet (OK, zu löschen, zu verschieben, geändert, fehlt), mit einer Schaltfläche „Reparieren“, die alle Mängel des Berichts behebt (fehlende oder geänderte Dateien werden nach Prüfung ihres Fingerabdrucks aus dem Archiv der Version wiederhergestellt)
✓ Dashboard: Darstellung nach dem Drehen des Bildschirms (Querformat zu Hochformat) korrigiert, bei dem rechts neben den Widgets eine schmale Fehlspalte erschien
✓ Plattenbearbeitung: Rückgängig / Wiederholen (Schaltflächen und Strg+Z / Strg+Y) und automatischer Entwurf 15 s nach einer Änderung, beim erneuten Öffnen des Tabs angeboten
✓ BigPrint: Einstellungen rückgängig / wiederholen (Strg+Z / Strg+Y), automatischer Entwurf mit Wiederherstellung (ein Bibliotheksmodell wird neu geladen; eine im Browser hochgeladene Datei muss erneut importiert werden)
✓ BigPrint: neue „Prüfung vor dem Export“ (gültige Teile, Teile, die aufs Druckbett passen, Volumen, Schnittflächen, Dübel, ignorierte Fragmente) mit klaren Warnungen und dem Hinweis, dass reale Passung und Druck nicht validiert sind
✓ BigPrint: Warnung vor einer aufwendigen Berechnung (geschätzter freier Speicher, einstellbares Dreieckslimit) und Toleranzvorschläge (Lochspiel, minimale Wand, Dübel) nach Düse und gewünschter Passung
✓ An den Slicer senden: Ein eigenes Einstellungsprofil wird vor dem Einbetten um die Profile ergänzt, von denen es erbt (Systemprofil, gemeinsames Profil); so stehen im Slicer keine Werte mehr auf 0. Der im Profil genannte Drucker wird ausgewählt, und ein vom Slicer abgelehntes negatives „seam_gap“ wird auf 0 gesetzt; in exportierten Profilen als Text geschriebene Listen („250,250,250“) werden ins Slicer-Format umgewandelt; fehlt das Elternprofil, werden Ersatz-Basiswerte verwendet und der Mangel im Protokoll vermerkt; ein STL-, OBJ-, PLY-, AMF- oder STEP-Modell wird in ein 3MF-Projekt im Bambu/Orca-Format (Objekt, Platte, Einstellungen) umgewandelt und in der Mitte des Druckbetts platziert
✓ Konverter: Bei der Ausgabe „3MF“ bettet eine neue Option Ihre Einstellungen in die Datei ein (Drucker, Einstellungsprofil, Material und Filamentfarbe aus den in Stellio importierten Profilen); der Slicer findet sie beim Öffnen, und lässt sich kein Profil verwenden, wird die 3MF wie gewohnt mit einer Warnung erstellt
✓ An Slicer senden und 3MF-Konverter: Benutzerprofile von OrcaSlicer ohne Feld „type“ werden jetzt erkannt (vollständige Einstellungen, Linienbreiten und Basiswerte statt Nullen); ohne Druckerprofil wird ein generischer Drucker (Düse 0,4 mm) verwendet und ein Hinweis weist darauf hin; übergeordnete (System-)Profile werden auch in den Installationsordnern von OrcaSlicer und Bambu Studio gesucht, die Filamentfarbe wird aus dem Profil übernommen und der Drucker aus dem gewählten Einstellungsprofil abgeleitet
✓ 3MF-Konverter: Ein Druckerprofil und ein Filamentprofil lassen sich jetzt direkt aus den importierten auswählen (zusätzlich zu Drucker, Einstellungsprofil und Material); übergeordnete Profile werden auch über den im Profil stehenden Namen gefunden, nicht nur über den Dateinamen
✓ 3MF-Konverter: Neue Liste „Einstellungen aus vorhandener 3MF“, um die vollständige Konfiguration einer aus OrcaSlicer oder Bambu Studio gespeicherten 3MF unverändert zu übernehmen (Drucker, Prozess und Filament ohne Abweichung); der Hinweis nach der Konvertierung nennt die durchsuchten Ordner, wenn ein übergeordnetes Profil fehlt
✓ An Slicer senden: gleiche Liste „Einstellungen aus vorhandener 3MF“, um das Modell mit der exakten Konfiguration einer daraus gespeicherten 3MF zu öffnen (einzeln und im Stapel)

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Actualización: con cada versión se entrega un mapa de archivos (manifest.json); al iniciar, los archivos sobrantes (eliminados o movidos entre versiones) se apartan en la carpeta _quarantine (30 días) y un archivo movido, por ejemplo de modules a un plugin, vuelve a su sitio, sin tocar nunca los ajustes, la base de datos ni los plugins instalados
✓ Ajustes › Diagnóstico: nuevo control «Integridad de archivos» que compara la instalación con el mapa y detalla cada archivo (OK, por eliminar, por mover, modificado, falta), con un botón «Reparar» que corrige todos los defectos del informe (los archivos que faltan o están modificados se restauran desde el archivo de la versión tras verificar su huella)
✓ Panel: corregida la visualización tras girar la pantalla (de horizontal a vertical), donde aparecía una columna estrecha sobrante a la derecha de los widgets
✓ Editor de placa: deshacer / rehacer (botones y Ctrl+Z / Ctrl+Y) y borrador automático 15 s después de un cambio, ofrecido al reabrir la pestaña
✓ BigPrint: deshacer / rehacer los ajustes (Ctrl+Z / Ctrl+Y), borrador automático con restauración (el modelo de la biblioteca se recarga; un archivo subido desde el navegador debe importarse de nuevo)
✓ BigPrint: nuevo «Control antes de exportar» (piezas válidas, piezas que caben en la cama, volumen, interfaces de corte, pasadores, fragmentos ignorados) con avisos claros y el recordatorio de que el ajuste real y la impresión no están validados
✓ BigPrint: aviso antes de un cálculo pesado (memoria libre estimada, límite de triángulos ajustable) y sugerencia de tolerancias (holgura del agujero, pared mínima, pasador) según la boquilla y el ajuste buscado
✓ Envío al slicer: un perfil de ajustes personalizado se completa ahora con los perfiles de los que hereda (perfil de sistema, perfil común) antes de incrustarse, lo que evita ajustes a 0 en el slicer; se selecciona la impresora citada por el perfil y un «seam_gap» negativo, rechazado por el slicer, se lleva a 0; las listas escritas como texto en los perfiles exportados («250,250,250») se convierten al formato del slicer; si no se encuentra el perfil padre, se aplican ajustes base de respaldo y se anota en el registro; un modelo STL, OBJ, PLY, AMF o STEP se convierte en un proyecto 3MF en formato Bambu/Orca (objeto, placa, ajustes), colocado en el centro de la cama
✓ Conversor: cuando la salida es «3MF», una nueva opción incluye tus ajustes en el archivo (impresora, perfil de ajustes, material y color del filamento elegidos entre los perfiles importados en Stellio); el slicer los encuentra al abrirlo y, si ningún perfil es utilizable, el 3MF se crea como siempre con un aviso
✓ Envío al slicer y conversor 3MF: los perfiles de usuario de OrcaSlicer sin campo «type» ahora se reconocen (ajustes completos, anchuras de línea y valores base en lugar de ceros); sin perfil de impresora se usa una impresora genérica (boquilla de 0,4 mm) y una nota lo indica; los perfiles padre (del sistema) también se buscan en las carpetas de instalación de OrcaSlicer y Bambu Studio, el color del filamento se toma del perfil y la impresora se deduce del perfil de ajustes elegido
✓ Conversor 3MF: ahora se puede elegir directamente un perfil de impresora y un perfil de filamento entre los importados (además de la impresora, el perfil de ajustes y el material); los perfiles padre también se encuentran por el nombre escrito en el perfil, no solo por el nombre del archivo
✓ Conversor 3MF: nueva lista «Ajustes de un 3MF existente» para reutilizar tal cual la configuración completa de un 3MF guardado desde OrcaSlicer o Bambu Studio (impresora, proceso y filamento sin ninguna diferencia); la nota tras la conversión indica las carpetas exploradas cuando no se encuentra un perfil padre
✓ Envío al slicer: misma lista «Ajustes de un 3MF existente» para abrir el modelo con la configuración exacta de un 3MF guardado desde él (envío simple y por lotes)

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Atualização: um mapa de ficheiros (manifest.json) é entregue com cada versão; ao iniciar, os ficheiros a mais (removidos ou movidos entre versões) são postos de lado na pasta _quarantine (30 dias) e um ficheiro movido, por exemplo de modules para um plugin, volta ao seu lugar, sem nunca tocar nas definições, na base de dados nem nos plugins instalados
✓ Definições › Diagnóstico: novo controlo «Integridade dos ficheiros» que compara a instalação com o mapa e detalha cada ficheiro (OK, a eliminar, a mover, modificado, em falta), com um botão «Reparar» que corrige todos os defeitos do relatório (os ficheiros em falta ou modificados são restaurados a partir do arquivo da versão após verificação da impressão digital)
✓ Painel: corrigida a apresentação após rodar o ecrã (de horizontal para vertical), em que surgia uma coluna estreita indesejada à direita dos widgets
✓ Editor de mesa: anular / refazer (botões e Ctrl+Z / Ctrl+Y) e rascunho automático 15 s após uma alteração, proposto ao reabrir o separador
✓ BigPrint: anular / refazer as definições (Ctrl+Z / Ctrl+Y), rascunho automático com restauro (o modelo da biblioteca é recarregado; um ficheiro enviado pelo navegador tem de ser importado de novo)
✓ BigPrint: novo «Verificação antes de exportar» (peças válidas, peças que cabem na mesa, volume, interfaces de corte, cavilhas, fragmentos ignorados) com avisos claros e a lembrança de que o ajuste real e a impressão não estão validados
✓ BigPrint: aviso antes de um cálculo pesado (memória livre estimada, limite de triângulos ajustável) e sugestão de tolerâncias (folga do furo, parede mínima, cavilha) conforme o bico e o ajuste pretendido
✓ Envio para o slicer: um perfil de definições personalizado é agora completado com os perfis de que herda (perfil do sistema, perfil comum) antes de ser incorporado, o que evita definições a 0 no slicer; a impressora indicada pelo perfil é selecionada e um «seam_gap» negativo, recusado pelo slicer, passa a 0; as listas escritas como texto nos perfis exportados («250,250,250») são convertidas para o formato do slicer; se o perfil pai não for encontrado, aplicam-se definições base de reserva e a falta fica registada no registo; um modelo STL, OBJ, PLY, AMF ou STEP é convertido num projeto 3MF no formato Bambu/Orca (objeto, placa, definições), colocado no centro da mesa
✓ Conversor: quando a saída é «3MF», uma nova opção inclui as suas definições no ficheiro (impressora, perfil de definições, material e cor do filamento escolhidos entre os perfis importados no Stellio); o slicer encontra-os ao abri-lo e, se nenhum perfil for utilizável, o 3MF é criado normalmente com um aviso
✓ Envio ao slicer e conversor 3MF: os perfis de utilizador do OrcaSlicer sem campo «type» passam a ser reconhecidos (definições completas, larguras de linha e valores base em vez de zeros); sem perfil de impressora é usada uma impressora genérica (bico de 0,4 mm) e uma nota indica-o; os perfis pai (do sistema) também são procurados nas pastas de instalação do OrcaSlicer e do Bambu Studio, a cor do filamento é tirada do perfil e a impressora é deduzida do perfil de definições escolhido
✓ Conversor 3MF: agora é possível escolher diretamente um perfil de impressora e um perfil de filamento entre os importados (além da impressora, do perfil de definições e do material); os perfis pai também são encontrados pelo nome escrito no perfil, não só pelo nome do ficheiro
✓ Conversor 3MF: nova lista «Definições de um 3MF existente» para reutilizar tal e qual a configuração completa de um 3MF guardado a partir do OrcaSlicer ou do Bambu Studio (impressora, processo e filamento sem qualquer diferença); a nota após a conversão indica as pastas pesquisadas quando um perfil pai não é encontrado
✓ Envio para o slicer: mesma lista «Definições de um 3MF existente» para abrir o modelo com a configuração exata de um 3MF guardado a partir dele (envio simples e em lote)

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Aggiornamento: con ogni versione viene fornita una mappa dei file (manifest.json); all'avvio i file in eccesso (rimossi o spostati tra versioni) sono messi da parte nella cartella _quarantine (30 giorni) e un file spostato, ad esempio da modules a un plugin, torna al suo posto, senza mai toccare impostazioni, database e plugin installati
✓ Impostazioni › Diagnostica: nuovo controllo «Integrità dei file» che confronta l'installazione con la mappa e dettaglia ogni file (OK, da eliminare, da spostare, modificato, mancante), con un pulsante «Ripara» che corregge tutti i difetti del rapporto (i file mancanti o modificati sono ripristinati dall'archivio della versione dopo la verifica dell'impronta)
✓ Dashboard: corretta la visualizzazione dopo la rotazione dello schermo (da orizzontale a verticale), in cui compariva una colonna stretta indesiderata a destra dei widget
✓ Editor del piatto: annulla / ripeti (pulsanti e Ctrl+Z / Ctrl+Y) e bozza automatica 15 s dopo una modifica, proposta alla riapertura della scheda
✓ BigPrint: annulla / ripeti le impostazioni (Ctrl+Z / Ctrl+Y), bozza automatica con ripristino (il modello della libreria viene ricaricato; un file caricato dal browser va reimportato)
✓ BigPrint: nuovo «Controllo prima dell'esportazione» (pezzi validi, pezzi che stanno sul piatto, volume, interfacce di taglio, spine, frammenti ignorati) con avvisi chiari e il promemoria che l'accoppiamento reale e la stampa non sono validati
✓ BigPrint: avviso prima di un calcolo pesante (memoria libera stimata, limite di triangoli regolabile) e suggerimento di tolleranze (gioco del foro, guscio minimo, spina) in base all'ugello e all'accoppiamento voluto
✓ Invio allo slicer: un profilo di impostazioni personalizzato viene ora completato con i profili da cui eredita (profilo di sistema, profilo comune) prima di essere incorporato, evitando impostazioni a 0 nello slicer; la stampante indicata dal profilo viene selezionata e un «seam_gap» negativo, rifiutato dallo slicer, viene portato a 0; gli elenchi scritti come testo nei profili esportati («250,250,250») vengono convertiti nel formato dello slicer; se il profilo padre non viene trovato, si applicano impostazioni base di riserva e la mancanza è annotata nel registro; un modello STL, OBJ, PLY, AMF o STEP viene convertito in un progetto 3MF in formato Bambu/Orca (oggetto, piatto, impostazioni), posto al centro del piano
✓ Convertitore: quando l'uscita è «3MF», una nuova opzione include le tue impostazioni nel file (stampante, profilo di impostazioni, materiale e colore del filamento scelti tra i profili importati in Stellio); lo slicer le trova all'apertura e, se nessun profilo è utilizzabile, il 3MF viene creato come al solito con un avviso
✓ Invio allo slicer e convertitore 3MF: i profili utente di OrcaSlicer senza campo «type» ora vengono riconosciuti (impostazioni complete, larghezze di linea e valori base al posto degli zeri); senza profilo stampante si usa una stampante generica (ugello 0,4 mm) e una nota lo segnala; i profili padre (di sistema) vengono cercati anche nelle cartelle di installazione di OrcaSlicer e Bambu Studio, il colore del filamento è preso dal profilo e la stampante è dedotta dal profilo di impostazioni scelto
✓ Convertitore 3MF: ora si può scegliere direttamente un profilo stampante e un profilo filamento tra quelli importati (oltre a stampante, profilo di impostazioni e materiale); i profili padre vengono trovati anche dal nome scritto nel profilo, non solo dal nome del file
✓ Convertitore 3MF: nuovo elenco «Impostazioni da un 3MF esistente» per riusare così com'è la configurazione completa di un 3MF salvato da OrcaSlicer o Bambu Studio (stampante, processo e filamento senza alcuna differenza); la nota dopo la conversione indica le cartelle esaminate quando un profilo padre non viene trovato
✓ Invio allo slicer: stesso elenco «Impostazioni da un 3MF esistente» per aprire il modello con la configurazione esatta di un 3MF salvato dallo slicer (invio singolo e in blocco)

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 更新:每个版本都附带文件清单(manifest.json);启动时,多余的文件(在版本之间被删除或移动)会被移到 _quarantine 文件夹(保留 30 天),被移动的文件(例如从 modules 移到插件)会放回原位,绝不触碰设置、数据库和已安装的插件
✓ 设置 › 诊断:新增“文件完整性”检查,将安装与清单对比并逐一列出每个文件(正常、待删除、待移动、已修改、缺失),“修复”按钮可修复报告中的所有问题(缺失或已修改的文件在校验指纹后从该版本的压缩包中恢复)
✓ 仪表板:修复屏幕旋转(横屏转竖屏)后小组件右侧出现多余窄列的显示问题
✓ 打印板编辑器:撤销 / 重做(按钮和 Ctrl+Z / Ctrl+Y),修改 15 秒后自动保存草稿,重新打开标签页时提示恢复
✓ BigPrint:可撤销 / 重做设置(Ctrl+Z / Ctrl+Y),自动草稿并可恢复(资料库中的模型会重新加载;从浏览器上传的文件需重新导入)
✓ BigPrint:新增“导出前检查”(有效零件、能放入打印板的零件、体积、切割接合面、定位销、被忽略的碎片),提供清晰警告,并提醒实际配合与打印尚未验证
✓ BigPrint:大计算前给出提醒(估算可用内存、可调的三角面上限),并根据喷嘴和目标配合给出公差建议(孔间隙、最小壁厚、定位销)
✓ 发送到切片软件:自定义参数配置现在会先补全其继承的配置(系统配置、通用配置)再嵌入,避免切片软件中出现全为 0 的参数;会选中配置中指定的打印机,并将被切片软件拒绝的负值 seam_gap 改为 0;导出配置中以文本书写的数组(“250,250,250”)会转换为切片软件的格式;若找不到父配置,则使用备用基础参数并在日志中记录;STL、OBJ、PLY、AMF 或 STEP 模型会转换为 Bambu/Orca 格式的 3MF 项目(对象、盘、参数),并放置在热床中央
✓ 转换器：输出为“3MF”时，新增选项可将你的设置嵌入文件（从 Stellio 已导入的配置文件中选择打印机、设置配置文件、材料和耗材颜色）；切片软件打开时即可读取，若没有可用的配置文件，则照常创建 3MF 并给出提示；还会在 OrcaSlicer 和 Bambu Studio 的安装文件夹中查找父级（系统）配置文件，耗材颜色取自配置文件，打印机则根据所选设置配置文件推断
✓ 发送到切片软件与 3MF 转换器：现在可识别没有“type”字段的 OrcaSlicer 用户配置文件（完整设置、线宽和基础值，不再是 0）；没有打印机配置文件时使用通用打印机（0.4 mm 喷嘴）并给出提示；还会在 OrcaSlicer 和 Bambu Studio 的安装文件夹中查找父级（系统）配置文件，耗材颜色取自配置文件，打印机则根据所选设置配置文件推断
✓ 3MF 转换器：现在可直接从已导入的配置文件中选择打印机配置文件和耗材配置文件（除打印机、设置配置文件和材料外）；父级配置文件也可通过配置文件内写明的名称找到，而不仅是文件名
✓ 3MF 转换器：新增“沿用现有 3MF 的设置”列表，可原样沿用从 OrcaSlicer 或 Bambu Studio 保存的 3MF 的完整配置（打印机、工艺和耗材完全一致）；找不到父级配置文件时，转换后的提示会列出已搜索的文件夹
✓ 发送到切片软件：同样的“沿用现有 3MF 的设置”列表，可用从切片软件保存的 3MF 的完整配置打开模型（单个和批量发送）

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ アップデート:各バージョンにファイルマップ(manifest.json)を同梱。起動時、余分なファイル(バージョン間で削除・移動されたもの)は _quarantine フォルダーに30日間退避され、移動されたファイル(例:modules からプラグインへ)は正しい場所に戻されます。設定・データベース・インストール済みプラグインには一切触れません
✓ 設定 › 診断:新しい「ファイルの整合性」チェックでインストールをマップと照合し、各ファイルを詳細表示(OK・削除対象・移動対象・変更あり・欠落)。「修復」ボタンでレポートのすべての問題を修復します(欠落・変更されたファイルは、指紋を検証したうえでそのバージョンのアーカイブから復元)
✓ ダッシュボード:画面を回転(横向き→縦向き)した後、ウィジェットの右側に細い余分な列が表示される問題を修正
✓ プレートエディター:元に戻す/やり直し(ボタンと Ctrl+Z / Ctrl+Y)、変更の15秒後に自動下書きを保存し、タブを開き直したときに復元を提案
✓ BigPrint:設定の元に戻す/やり直し(Ctrl+Z / Ctrl+Y)、復元できる自動下書き(ライブラリのモデルは再読み込み、ブラウザーからアップロードしたファイルは再インポートが必要)
✓ BigPrint:新しい「エクスポート前チェック」(有効なパーツ、ベッドに収まるパーツ、体積、分割面、ダボ、無視された断片)。わかりやすい警告と、実際の嵌合や印刷は検証されていないという注意つき
✓ BigPrint:重い計算の前に警告(推定空きメモリ、調整できる三角形数の上限)、ノズルと目標のはめあいに応じた公差の提案(穴のクリアランス、最小壁厚、ダボ)
✓ スライサーへ送信:カスタム設定プロファイルは、埋め込む前に継承元のプロファイル(システム、共通)で補完されるようになり、スライサー側で設定が0になる問題を回避。プロファイルが指定するプリンターを選択し、スライサーが拒否する負の seam_gap は0に補正。書き出したプロファイルでテキストとして書かれた配列(「250,250,250」)をスライサーの形式に変換。親プロファイルが見つからない場合は予備の基本設定を適用し、ログに記録。STL・OBJ・PLY・AMF・STEPモデルは Bambu/Orca 形式の3MFプロジェクト(オブジェクト・プレート・設定)に変換し、ベッド中央に配置
✓ コンバーター:出力が「3MF」のとき、新しいオプションで設定(Stellio に取り込んだプロファイルから選んだプリンター、設定プロファイル、材料、フィラメントの色)をファイルに埋め込めます。スライサーは開いたときにそれらを読み込みます。使えるプロファイルがない場合は、通常どおり警告付きで 3MF を作成します
✓ スライサーへ送信と 3MF コンバーター:「type」フィールドのない OrcaSlicer のユーザープロファイルを認識するようになりました(設定一式、線幅、基本値が 0 にならない)。プリンタープロファイルがない場合は汎用プリンター(ノズル 0.4 mm)を使い、注意を表示します。親(システム)プロファイルは OrcaSlicer と Bambu Studio のインストールフォルダーからも探し、フィラメントの色はプロファイルから取得し、プリンターは選んだ設定プロファイルから推定します
✓ 3MF コンバーター:取り込んだプロファイルから、プリンタープロファイルとフィラメントプロファイルを直接選べるようになりました(プリンター、設定プロファイル、材料に加えて)。親プロファイルは、ファイル名だけでなくプロファイル内に書かれた名前でも見つかります
✓ 3MF コンバーター:新しい「既存の 3MF の設定」リストで、OrcaSlicer や Bambu Studio から保存した 3MF の設定一式(プリンター、プロセス、フィラメント)をそのまま使えます。親プロファイルが見つからない場合、変換後の注意に検索したフォルダーが表示されます
✓ スライサーへ送信:同じ「既存の 3MF の設定」リストで、スライサーから保存した 3MF の設定そのままでモデルを開けます(単体・一括送信)

</details></details>

## Stellio v1.4.4
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ BigPrint : couleurs encore plus propres sur les pièces d'un 3MF peint : lissage adapté à la taille des triangles d'origine (les bords en dents de scie disparaissent), frontières découpées jusqu'à 0,8 mm et nettoyage des triangles isolés en 6 passes
✓ Modules Python : le contrôle au démarrage vérifie maintenant que les fonctions réellement utilisées existent (manifold3d, scipy, scikit-image), se relance dès qu'un paquet change de version et au moins une fois par jour ; un paquet devenu incompatible est réinstallé automatiquement
✓ Plugins intégrés : quand un plugin activé n'a pas pu se charger, la raison s'affiche sur sa carte (Plugins) et dans le message de BigPrint, au lieu d'un simple « non chargé »
✓ Mise à jour : les fichiers d'anciennes versions devenus des plugins intégrés (BigPrint) sont retirés au démarrage, et le plugin est toujours chargé depuis son propre dossier ; corrige le « 404 » de BigPrint après une mise à jour par-dessus une ancienne installation

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ BigPrint: cleaner colours on the pieces of a painted 3MF: smoothing adapted to the size of the original triangles (saw-tooth edges disappear), boundaries split down to 0.8 mm and isolated triangles cleaned up in 6 passes
✓ Python modules: the startup check now verifies that the functions actually used exist (manifold3d, scipy, scikit-image), reruns as soon as a package changes version and at least once a day; a package that became incompatible is reinstalled automatically
✓ Built-in plugins: when an enabled plugin could not load, the reason is shown on its card (Plugins) and in the BigPrint message, instead of a plain "not loaded"
✓ Updates: files from old versions that became bundled plugins (BigPrint) are removed at startup, and the plugin is always loaded from its own folder; fixes BigPrint's "404" after updating over an old installation

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ BigPrint: sauberere Farben auf den Teilen eines bemalten 3MF: Glättung passend zur Größe der Ausgangsdreiecke (Sägezahnkanten verschwinden), Grenzen bis auf 0,8 mm unterteilt und vereinzelte Dreiecke in 6 Durchgängen bereinigt
✓ Python-Module: Die Startprüfung kontrolliert jetzt, dass die tatsächlich verwendeten Funktionen existieren (manifold3d, scipy, scikit-image), läuft bei jeder Versionsänderung eines Pakets und mindestens einmal täglich erneut; ein inkompatibel gewordenes Paket wird automatisch neu installiert
✓ Integrierte Plugins: Konnte ein aktiviertes Plugin nicht geladen werden, wird der Grund auf seiner Karte (Plugins) und in der BigPrint-Meldung angezeigt statt nur „nicht geladen“
✓ Updates: Dateien alter Versionen, die zu integrierten Plugins wurden (BigPrint), werden beim Start entfernt, und das Plugin wird immer aus seinem eigenen Ordner geladen; behebt den „404“ von BigPrint nach einem Update über eine alte Installation

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ BigPrint: colores aún más limpios en las piezas de un 3MF pintado: suavizado adaptado al tamaño de los triángulos originales (desaparecen los bordes en diente de sierra), fronteras subdivididas hasta 0,8 mm y limpieza de triángulos aislados en 6 pasadas
✓ Módulos de Python: la comprobación al arrancar verifica ahora que existen las funciones realmente usadas (manifold3d, scipy, scikit-image), se repite en cuanto un paquete cambia de versión y al menos una vez al día; un paquete que se vuelve incompatible se reinstala automáticamente
✓ Plugins integrados: cuando un plugin activado no ha podido cargarse, el motivo se muestra en su tarjeta (Plugins) y en el mensaje de BigPrint, en lugar de un simple «no cargado»
✓ Actualizaciones: los archivos de versiones antiguas que pasaron a ser plugins integrados (BigPrint) se eliminan al arrancar y el plugin se carga siempre desde su propia carpeta; corrige el «404» de BigPrint tras actualizar sobre una instalación antigua

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ BigPrint: cores ainda mais limpas nas peças de um 3MF pintado: suavização adaptada ao tamanho dos triângulos originais (as bordas em dente de serra desaparecem), fronteiras subdivididas até 0,8 mm e limpeza de triângulos isolados em 6 passagens
✓ Módulos Python: a verificação no arranque confirma agora que as funções realmente usadas existem (manifold3d, scipy, scikit-image), repete-se assim que um pacote muda de versão e pelo menos uma vez por dia; um pacote que se torne incompatível é reinstalado automaticamente
✓ Plugins integrados: quando um plugin ativado não conseguiu carregar, o motivo aparece no seu cartão (Plugins) e na mensagem do BigPrint, em vez de um simples «não carregado»
✓ Atualizações: os ficheiros de versões antigas que passaram a plugins integrados (BigPrint) são removidos no arranque e o plugin é sempre carregado a partir da sua própria pasta; corrige o «404» do BigPrint após atualizar sobre uma instalação antiga

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ BigPrint: colori ancora più puliti sui pezzi di un 3MF dipinto: levigatura adattata alla dimensione dei triangoli originali (i bordi a dente di sega scompaiono), confini suddivisi fino a 0,8 mm e pulizia dei triangoli isolati in 6 passaggi
✓ Moduli Python: il controllo all'avvio verifica ora che esistano le funzioni realmente usate (manifold3d, scipy, scikit-image), si ripete appena un pacchetto cambia versione e almeno una volta al giorno; un pacchetto diventato incompatibile viene reinstallato automaticamente
✓ Plugin integrati: quando un plugin attivato non è riuscito a caricarsi, il motivo compare sulla sua scheda (Plugin) e nel messaggio di BigPrint, invece di un semplice «non caricato»
✓ Aggiornamenti: i file di vecchie versioni diventati plugin integrati (BigPrint) vengono rimossi all'avvio e il plugin viene sempre caricato dalla propria cartella; corregge il «404» di BigPrint dopo un aggiornamento su una vecchia installazione

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ BigPrint：彩绘 3MF 分片上的颜色更干净：平滑强度根据原始三角形大小自适应（锯齿边缘消失），分界处最细细分到 0.8 毫米，并分 6 轮清除孤立三角形
✓ Python 模块：启动检查现在会验证实际用到的函数是否存在（manifold3d、scipy、scikit-image），任一软件包版本变化时立即重新检查，并且至少每天检查一次；变得不兼容的软件包会被自动重新安装
✓ 内置插件：已启用的插件加载失败时，原因会显示在其卡片（插件页）和 BigPrint 的提示中，而不再只是“未加载”
✓ 更新：旧版本中后来变成内置插件（BigPrint）的文件会在启动时被清除，并且插件始终从自己的文件夹加载；修复在旧安装上直接更新后 BigPrint 出现 404 的问题

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ BigPrint：ペイントした 3MF のパーツの色がさらにきれいに：元の三角形の大きさに合わせた平滑化（ギザギザの縁が消えます）、境界を 0.8 mm まで細分化し、孤立した三角形を 6 回に分けて除去
✓ Python モジュール：起動時のチェックで、実際に使う関数が存在するかを確認するようになりました（manifold3d、scipy、scikit-image）。パッケージのバージョンが変わるたび、また最低でも 1 日 1 回再チェックし、互換性がなくなったパッケージは自動的に再インストールされます
✓ 内蔵プラグイン：有効にしたプラグインが読み込めなかった場合、単なる「未読み込み」ではなく、その理由がカード（プラグイン）と BigPrint のメッセージに表示されます
✓ アップデート：旧バージョンから内蔵プラグイン（BigPrint）になったファイルを起動時に削除し、プラグインは常に自身のフォルダーから読み込みます。古いインストールに上書き更新した後の BigPrint の 404 を修正

</details>

## Stellio v1.4.3
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Bibliothèque : nouveaux filtres par dimensions (boîte L × l × H), nombre de couleurs, temps d'impression estimé, slicer d'origine du 3MF et maillage défectueux ; un bouton « Analyser la bibliothèque » calcule ces informations en arrière-plan (les fichiers non encore analysés sont exclus tant qu'un de ces filtres est actif)

✓ Slicers : la fiche d'un fichier indique le nombre de couleurs et le slicer d'origine d'un 3MF, et Stellio prévient avant de l'ouvrir dans un slicer qui perdrait les couleurs ou les réglages (ex. 3MF Bambu Studio vers PrusaSlicer ou Cura), avec possibilité de continuer

✓ Organisation automatique : nouveaux critères de règles : plus grande dimension, nombre de couleurs, nombre de triangles, temps d'impression estimé, slicer d'origine et maillage défectueux

✓ Réparation de maillage : un 3MF reste un 3MF après réparation, avec ses couleurs (il n'est plus exporté en STL), et le comblement avancé des trous fonctionne aussi avec les versions récentes de pymeshfix

✓ Redémarrage : sous Windows, « Redémarrer Stellio » (par exemple après une mise à jour de plugin) rouvre bien Stellio au lieu de seulement le fermer
✓ Plugins : un plugin peut maintenant en ouvrir un autre avec un fichier (par exemple Filament painter vers 3D cutter), à condition que ce dernier soit installé et activé
✓ Envoi au slicer : Stellio crée maintenant une copie temporaire du modèle (3MF) qui embarque les réglages imprimante, process et filament choisis, pour que le slicer les prenne en compte ; la copie est supprimée automatiquement et n'apparaît jamais dans la bibliothèque (le fichier d'origine n'est pas modifié) ; l'envoi groupé de plusieurs fichiers en profite aussi
✓ BigPrint : « Choisir dans la bibliothèque » et « Envoyer à BigPrint » affichent désormais un message clair au lieu de ne rien faire quand BigPrint ne se charge pas ou que le modèle est refusé
✓ BigPrint : la lecture de la configuration a maintenant un délai maximal de 30 s, et quand le script de la page ne se charge pas le message indique le code HTTP reçu (plus simple à diagnostiquer); BigPrint fonctionne de nouveau avec manifold3d 4 (« FillRule » n'existe plus dans cette version)
✓ Mise à jour : relancer Stellio plusieurs fois de suite dans les 3 minutes ne déclenche plus un faux retour à la version précédente quand la nouvelle version avait bien démarré
✓ Documentation des plugins : nouvelle page Color lab, nouveau mode d'emploi du catalogue (installer, activer, mettre à jour, retirer) et pages mises à jour (cube de navigation, envoi au slicer et ouverture dans 3D cutter depuis Filament painter)
✓ BigPrint : les limites entre deux couleurs d'un 3MF peint sont maintenant lisses dans le slicer (triangles de frontière subdivisés, couleur choisie par vote des faces voisines, triangles isolés supprimés)

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Library: new filters by dimensions (L × W × H box), number of colours, estimated print time, source slicer of the 3MF and defective mesh; an "Analyse the library" button computes this information in the background (files not yet analysed are excluded while one of these filters is active)

✓ Slicers: the file details show the number of colours and the source slicer of a 3MF, and Stellio warns before opening it in a slicer that would lose the colours or settings (e.g. a Bambu Studio 3MF into PrusaSlicer or Cura), with the option to continue

✓ Auto-organize: new rule criteria: largest dimension, number of colours, number of triangles, estimated print time, source slicer and defective mesh

✓ Mesh repair: a 3MF stays a 3MF after repair, with its colours (it is no longer exported as an STL), and the advanced hole filling also works with recent pymeshfix versions

✓ Restart: on Windows, “Restart Stellio” (for example after a plugin update) now reopens Stellio instead of only closing it
✓ Plugins: a plugin can now open another one with a file (for example Filament painter to 3D cutter), as long as the latter is installed and enabled
✓ Send to slicer: Stellio now creates a temporary copy of the model (3MF) that embeds the selected printer, process and filament settings so the slicer applies them; the copy is deleted automatically and never shows up in the library (the original file is not modified); sending several files at once benefits too
✓ BigPrint: "Choose from library" and "Send to BigPrint" now show a clear message instead of doing nothing when BigPrint fails to load or the model is rejected
✓ BigPrint: reading the configuration now times out after 30 s, and when the page script fails to load the message shows the HTTP code received (easier to diagnose); BigPrint works again with manifold3d 4 ("FillRule" no longer exists in that version)
✓ Updates: restarting Stellio several times within 3 minutes no longer triggers a false rollback to the previous version when the new version had started correctly
✓ Plugin documentation: new Color lab page, new catalog guide (install, enable, update, remove) and updated pages (navigation cube, send to slicer and open in 3D cutter from Filament painter)
✓ BigPrint: the boundaries between two colours of a painted 3MF are now smooth in the slicer (boundary triangles subdivided, colour chosen by a vote of nearby faces, isolated triangles removed)

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Bibliothek: neue Filter nach Abmessungen (Box L × B × H), Anzahl der Farben, geschätzter Druckzeit, Ursprungs-Slicer der 3MF und fehlerhaftem Netz; die Schaltfläche „Bibliothek analysieren“ berechnet diese Angaben im Hintergrund (noch nicht analysierte Dateien werden ausgeschlossen, solange einer dieser Filter aktiv ist)

✓ Slicer: Die Dateidetails zeigen die Anzahl der Farben und den Ursprungs-Slicer einer 3MF, und Stellio warnt vor dem Öffnen in einem Slicer, der Farben oder Einstellungen verlieren würde (z. B. eine Bambu-Studio-3MF in PrusaSlicer oder Cura), mit der Möglichkeit fortzufahren

✓ Automatisch organisieren: neue Regelkriterien: größte Abmessung, Anzahl der Farben, Anzahl der Dreiecke, geschätzte Druckzeit, Ursprungs-Slicer und fehlerhaftes Netz

✓ Netzreparatur: Eine 3MF bleibt nach der Reparatur eine 3MF, mit ihren Farben (kein STL-Export mehr); die erweiterte Lochfüllung funktioniert auch mit neueren pymeshfix-Versionen

✓ Neustart: Unter Windows öffnet „Stellio neu starten“ (z. B. nach einem Plugin-Update) Stellio jetzt wieder, statt es nur zu schließen
✓ Plugins: Ein Plugin kann jetzt ein anderes mit einer Datei öffnen (z. B. Filament painter zu 3D cutter), sofern dieses installiert und aktiviert ist
✓ An Slicer senden: Stellio erstellt jetzt eine temporäre Kopie des Modells (3MF) mit den gewählten Drucker-, Prozess- und Filamenteinstellungen, damit der Slicer sie übernimmt; die Kopie wird automatisch gelöscht und erscheint nie in der Bibliothek (die Originaldatei bleibt unverändert); auch das gleichzeitige Senden mehrerer Dateien nutzt dies
✓ BigPrint: „Aus Bibliothek wählen“ und „An BigPrint senden“ zeigen jetzt eine klare Meldung, statt nichts zu tun, wenn BigPrint nicht lädt oder das Modell abgelehnt wird
✓ BigPrint: Das Lesen der Konfiguration bricht jetzt nach 30 s ab, und wenn das Seitenskript nicht lädt, nennt die Meldung den empfangenen HTTP-Code (einfachere Diagnose); BigPrint funktioniert wieder mit manifold3d 4 („FillRule“ gibt es in dieser Version nicht mehr)
✓ Updates: Mehrfaches Neustarten von Stellio innerhalb von 3 Minuten löst keinen falschen Rückfall auf die vorherige Version mehr aus, wenn die neue Version korrekt gestartet war
✓ Plugin-Dokumentation: neue Seite zu Color lab, neue Katalog-Anleitung (installieren, aktivieren, aktualisieren, entfernen) und aktualisierte Seiten (Navigationswürfel, Senden an den Slicer und Öffnen in 3D cutter aus Filament painter)
✓ BigPrint: Die Grenzen zwischen zwei Farben eines bemalten 3MF sind im Slicer jetzt glatt (Grenzdreiecke unterteilt, Farbe per Abstimmung benachbarter Flächen, vereinzelte Dreiecke entfernt)

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Biblioteca: nuevos filtros por dimensiones (caja L × An × Al), número de colores, tiempo de impresión estimado, slicer de origen del 3MF y malla defectuosa; un botón «Analizar la biblioteca» calcula esta información en segundo plano (los archivos aún no analizados se excluyen mientras haya un filtro de este tipo activo)

✓ Slicers: la ficha de un archivo muestra el número de colores y el slicer de origen de un 3MF, y Stellio avisa antes de abrirlo en un slicer que perdería los colores o los ajustes (p. ej. un 3MF de Bambu Studio en PrusaSlicer o Cura), con la posibilidad de continuar

✓ Organización automática: nuevos criterios de reglas: dimensión mayor, número de colores, número de triángulos, tiempo de impresión estimado, slicer de origen y malla defectuosa

✓ Reparación de malla: un 3MF sigue siendo 3MF tras repararlo, con sus colores (ya no se exporta a STL), y el relleno avanzado de agujeros también funciona con las versiones recientes de pymeshfix

✓ Reinicio: en Windows, «Reiniciar Stellio» (por ejemplo tras actualizar un plugin) vuelve a abrir Stellio en lugar de solo cerrarlo
✓ Plugins: un plugin ahora puede abrir otro con un archivo (por ejemplo, Filament painter hacia 3D cutter), siempre que este esté instalado y activado
✓ Envío al slicer: Stellio crea ahora una copia temporal del modelo (3MF) que incluye los ajustes de impresora, proceso y filamento elegidos para que el slicer los aplique; la copia se elimina automáticamente y nunca aparece en la biblioteca (el archivo original no se modifica); el envío de varios archivos a la vez también se beneficia
✓ BigPrint: «Elegir de la biblioteca» y «Enviar a BigPrint» muestran ahora un mensaje claro en lugar de no hacer nada cuando BigPrint no se carga o el modelo es rechazado
✓ BigPrint: la lectura de la configuración tiene ahora un tiempo máximo de 30 s y, si el script de la página no se carga, el mensaje indica el código HTTP recibido (más fácil de diagnosticar); BigPrint vuelve a funcionar con manifold3d 4 («FillRule» ya no existe en esa versión)
✓ Actualizaciones: reiniciar Stellio varias veces en 3 minutos ya no provoca una vuelta atrás falsa a la versión anterior cuando la nueva versión había arrancado correctamente
✓ Documentación de plugins: nueva página de Color lab, nueva guía del catálogo (instalar, activar, actualizar, retirar) y páginas actualizadas (cubo de navegación, envío al slicer y apertura en 3D cutter desde Filament painter)
✓ BigPrint: los límites entre dos colores de un 3MF pintado ahora son suaves en el slicer (triángulos de frontera subdivididos, color elegido por votación de las caras cercanas, triángulos aislados eliminados)

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Biblioteca: novos filtros por dimensões (caixa C × L × A), número de cores, tempo de impressão estimado, slicer de origem do 3MF e malha defeituosa; um botão «Analisar a biblioteca» calcula estas informações em segundo plano (os ficheiros ainda não analisados ficam excluídos enquanto um destes filtros estiver ativo)

✓ Slicers: a ficha de um ficheiro mostra o número de cores e o slicer de origem de um 3MF, e o Stellio avisa antes de o abrir num slicer que perderia as cores ou as definições (ex. um 3MF do Bambu Studio no PrusaSlicer ou Cura), com a possibilidade de continuar

✓ Organização automática: novos critérios de regras: maior dimensão, número de cores, número de triângulos, tempo de impressão estimado, slicer de origem e malha defeituosa

✓ Reparação de malha: um 3MF continua 3MF após a reparação, com as suas cores (já não é exportado para STL), e o preenchimento avançado de buracos também funciona com as versões recentes do pymeshfix

✓ Reinício: no Windows, «Reiniciar o Stellio» (por exemplo após atualizar um plugin) volta a abrir o Stellio em vez de apenas o fechar
✓ Plugins: um plugin pode agora abrir outro com um ficheiro (por exemplo, Filament painter para 3D cutter), desde que este esteja instalado e ativado
✓ Envio para o slicer: o Stellio cria agora uma cópia temporária do modelo (3MF) com as definições de impressora, processo e filamento escolhidas, para que o slicer as aplique; a cópia é apagada automaticamente e nunca aparece na biblioteca (o ficheiro original não é alterado); o envio de vários ficheiros de uma só vez também beneficia
✓ BigPrint: «Escolher da biblioteca» e «Enviar para o BigPrint» mostram agora uma mensagem clara em vez de não fazer nada quando o BigPrint não carrega ou o modelo é recusado
✓ BigPrint: a leitura da configuração tem agora um tempo limite de 30 s e, quando o script da página não carrega, a mensagem indica o código HTTP recebido (mais fácil de diagnosticar); o BigPrint volta a funcionar com o manifold3d 4 («FillRule» já não existe nessa versão)
✓ Atualizações: reiniciar o Stellio várias vezes em 3 minutos já não provoca um falso regresso à versão anterior quando a nova versão tinha arrancado corretamente
✓ Documentação dos plugins: nova página do Color lab, novo guia do catálogo (instalar, ativar, atualizar, remover) e páginas atualizadas (cubo de navegação, envio para o slicer e abertura no 3D cutter a partir do Filament painter)
✓ BigPrint: os limites entre duas cores de um 3MF pintado ficam agora suaves no slicer (triângulos de fronteira subdivididos, cor escolhida por votação das faces vizinhas, triângulos isolados removidos)

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Libreria: nuovi filtri per dimensioni (box L × P × A), numero di colori, tempo di stampa stimato, slicer di origine del 3MF e mesh difettosa; un pulsante «Analizza la libreria» calcola queste informazioni in background (i file non ancora analizzati vengono esclusi finché è attivo uno di questi filtri)

✓ Slicer: la scheda di un file mostra il numero di colori e lo slicer di origine di un 3MF, e Stellio avvisa prima di aprirlo in uno slicer che perderebbe i colori o le impostazioni (es. un 3MF di Bambu Studio in PrusaSlicer o Cura), con la possibilità di continuare

✓ Organizzazione automatica: nuovi criteri per le regole: dimensione maggiore, numero di colori, numero di triangoli, tempo di stampa stimato, slicer di origine e mesh difettosa

✓ Riparazione della mesh: un 3MF resta un 3MF dopo la riparazione, con i suoi colori (non viene più esportato in STL), e il riempimento avanzato dei buchi funziona anche con le versioni recenti di pymeshfix

✓ Riavvio: su Windows, «Riavvia Stellio» (ad esempio dopo l'aggiornamento di un plugin) riapre Stellio invece di limitarsi a chiuderlo
✓ Plugin: un plugin può ora aprirne un altro con un file (ad esempio da Filament painter a 3D cutter), purché quest'ultimo sia installato e attivo
✓ Invio allo slicer: Stellio crea ora una copia temporanea del modello (3MF) che incorpora le impostazioni di stampante, processo e filamento scelte, così lo slicer le applica; la copia viene eliminata automaticamente e non compare mai nella libreria (il file originale non viene modificato); ne beneficia anche l'invio di più file insieme
✓ BigPrint: «Scegli dalla libreria» e «Invia a BigPrint» ora mostrano un messaggio chiaro invece di non fare nulla quando BigPrint non si carica o il modello viene rifiutato
✓ BigPrint: la lettura della configurazione ha ora un timeout di 30 s e, se lo script della pagina non si carica, il messaggio indica il codice HTTP ricevuto (più facile da diagnosticare); BigPrint torna a funzionare con manifold3d 4 («FillRule» non esiste più in quella versione)
✓ Aggiornamenti: riavviare Stellio più volte entro 3 minuti non provoca più un falso ritorno alla versione precedente quando la nuova versione si era avviata correttamente
✓ Documentazione dei plugin: nuova pagina Color lab, nuova guida del catalogo (installare, attivare, aggiornare, rimuovere) e pagine aggiornate (cubo di navigazione, invio allo slicer e apertura in 3D cutter da Filament painter)
✓ BigPrint: i confini tra due colori di un 3MF dipinto ora sono morbidi nello slicer (triangoli di confine suddivisi, colore scelto con un voto delle facce vicine, triangoli isolati rimossi)

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 资料库:新增按尺寸(长 × 宽 × 高包围盒)、颜色数量、预计打印时间、3MF 来源切片软件和网格缺陷进行筛选;“分析资料库”按钮会在后台计算这些信息(筛选条件启用期间,尚未分析的文件会被排除)

✓ 切片软件:文件详情显示 3MF 的颜色数量和来源切片软件,在用会丢失颜色或设置的切片软件打开前(例如将 Bambu Studio 的 3MF 用 PrusaSlicer 或 Cura 打开),Stellio 会先发出警告,并可选择继续

✓ 自动整理:规则新增条件:最大尺寸、颜色数量、三角形数量、预计打印时间、来源切片软件和网格缺陷

✓ 网格修复：3MF 修复后仍保持 3MF 格式并保留颜色（不再导出为 STL），高级补洞功能也支持较新版本的 pymeshfix

✓ 重启：在 Windows 上，“重启 Stellio”（例如更新插件后）现在会重新打开 Stellio，而不是只关闭它
✓ 插件：插件现在可以带着文件打开另一个插件（例如从 Filament painter 打开 3D cutter），前提是后者已安装并启用
✓ 发送到切片软件：Stellio 现在会创建模型的临时副本（3MF），其中嵌入所选的打印机、工艺和耗材设置，使切片软件能够应用这些设置；该副本会自动删除，也不会出现在库中（原文件不会被修改）；一次发送多个文件时同样适用
✓ BigPrint：当 BigPrint 无法加载或模型被拒绝时，“从库中选择”和“发送到 BigPrint”现在会显示明确的提示，而不是毫无反应
✓ BigPrint：读取配置现在最长等待 30 秒；页面脚本加载失败时，提示会显示收到的 HTTP 代码，便于排查；BigPrint 现在可配合 manifold3d 4 使用（该版本已不再提供“FillRule”）
✓ 更新：新版本已正常启动后，3 分钟内多次重启 Stellio 不再误触发回退到上一版本
✓ 插件文档：新增 Color lab 页面和目录使用指南（安装、启用、更新、移除），并更新了相关页面（导航立方体、从 Filament painter 发送到切片软件并在 3D cutter 中打开）
✓ BigPrint：彩绘 3MF 中两种颜色的分界在切片软件中现在更平滑（分界三角形被细分，颜色由邻近面投票决定，孤立三角形被清除）

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ ライブラリ:寸法(縦 × 横 × 高さのボックス)、色数、推定印刷時間、3MF の元スライサー、不良メッシュによる絞り込みを追加。「ライブラリを分析」ボタンでバックグラウンドで情報を計算します(これらのフィルターが有効な間、未分析のファイルは除外されます)

✓ スライサー:ファイル詳細に 3MF の色数と元スライサーを表示し、色や設定が失われるスライサー(例:Bambu Studio の 3MF を PrusaSlicer や Cura で開く場合)で開く前に警告します。続行も可能です

✓ 自動整理:ルールの条件を追加:最大寸法、色数、三角形の数、推定印刷時間、元スライサー、不良メッシュ

✓ メッシュ修復：3MF は修復後も 3MF のまま色を保持します（STL への書き出しは行いません）。高度な穴埋めは新しい pymeshfix でも動作します

✓ 再起動：Windows で「Stellio を再起動」（プラグイン更新後など）を押すと、閉じるだけでなく Stellio が再び開くようになりました
✓ プラグイン：プラグインから別のプラグインをファイル付きで開けるようになりました（例：Filament painter から 3D cutter）。相手側がインストール済みで有効である必要があります
✓ スライサーへの送信：選択したプリンター・プロセス・フィラメントの設定を埋め込んだモデルの一時コピー（3MF）を Stellio が作成し、スライサーが設定を反映するようになりました。コピーは自動的に削除され、ライブラリには表示されません（元のファイルは変更されません）。複数ファイルの一括送信にも対応します
✓ BigPrint：BigPrint が読み込めない場合やモデルが拒否された場合に、「ライブラリから選択」と「BigPrint に送信」が何も起きない代わりに明確なメッセージを表示するようになりました
✓ BigPrint：設定の読み込みは 30 秒でタイムアウトし、ページのスクリプトが読み込めない場合は受信した HTTP コードがメッセージに表示されます（原因の特定が容易に）。BigPrint が manifold3d 4 で再び動作します（このバージョンでは「FillRule」が廃止されました）
✓ アップデート：新バージョンが正常に起動していた場合、3 分以内に Stellio を何度か再起動しても、誤って前のバージョンに戻らなくなりました
✓ プラグインのドキュメント：Color lab の新ページ、カタログの使い方ガイド（インストール・有効化・更新・削除）を追加し、関連ページ（ナビゲーションキューブ、Filament painter からスライサーへの送信と 3D cutter で開く）を更新
✓ BigPrint：ペイントした 3MF の色の境界がスライサーで滑らかになりました（境界の三角形を細分化、近傍の面の投票で色を決定、孤立した三角形を除去）

</details>

## Stellio v1.4.2
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Miniatures : au survol de la souris, la miniature d'un fichier s'agrandit en aperçu, aussi bien sur le tableau de bord (fichiers récents, téléchargements, G-code) que dans les projets / assemblages (cartes et liste des pièces), les files d'impression et les listes de fichiers des plugins, et plus seulement dans la bibliothèque

✓ BigPrint : un 3MF coloré (peint) garde ses couleurs sur les pièces découpées : les couleurs sont reportées sur chaque pièce du project.3mf avec les filaments correspondants, et l'imprimante du 3MF d'origine (modèle, profil, buse, type de plateau) est conservée

✓ Filaments : profils de filament partageables, avec export / import d'un fichier (nom, marque, matière, couleur exacte, diamètre) dans la fenêtre du catalogue Open Filament Database ; prix, stock et emplacement ne sont pas inclus

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Thumbnails: hovering a file thumbnail with the mouse now enlarges it into a preview, on the dashboard (recent files, downloads, G-code) as well as in projects / assemblies (cards and parts list), print queues and plugin file lists, and no longer only in the library

✓ BigPrint: a coloured (painted) 3MF keeps its colours on the cut pieces: colours are carried over to each piece of project.3mf with the matching filaments, and the printer of the source 3MF (model, profile, nozzle, bed type) is kept

✓ Filaments: shareable filament profiles, with export / import of a file (name, brand, material, exact colour, diameter) in the Open Filament Database catalogue window; price, stock and location are not included

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Miniaturansichten: Beim Überfahren mit der Maus wird die Miniatur einer Datei jetzt als Vorschau vergrößert, auf dem Dashboard (zuletzt verwendete Dateien, Downloads, G-Code) ebenso wie in Projekten / Baugruppen (Karten und Teileliste), Druckwarteschlangen und Dateilisten der Plugins, nicht mehr nur in der Bibliothek

✓ BigPrint: Ein farbiges (bemaltes) 3MF behält seine Farben auf den geschnittenen Teilen: Die Farben werden mit den passenden Filamenten auf jedes Teil der project.3mf übertragen, und der Drucker der Quell-3MF (Modell, Profil, Düse, Plattentyp) bleibt erhalten

✓ Filamente: teilbare Filamentprofile mit Export / Import einer Datei (Name, Marke, Material, genaue Farbe, Durchmesser) im Fenster des Open-Filament-Database-Katalogs; Preis, Bestand und Lagerort sind nicht enthalten

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Miniaturas: al pasar el ratón por la miniatura de un archivo, esta se amplía como vista previa, tanto en el panel (archivos recientes, descargas, G-code) como en los proyectos / ensamblajes (tarjetas y lista de piezas), las colas de impresión y las listas de archivos de los plugins, y no solo en la biblioteca

✓ BigPrint: un 3MF en color (pintado) conserva sus colores en las piezas cortadas: los colores se trasladan a cada pieza del project.3mf con los filamentos correspondientes, y se conserva la impresora del 3MF de origen (modelo, perfil, boquilla, tipo de cama)

✓ Filamentos: perfiles de filamento compartibles, con exportación / importación de un archivo (nombre, marca, material, color exacto, diámetro) en la ventana del catálogo Open Filament Database; el precio, el stock y la ubicación no se incluyen

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Miniaturas: ao passar o rato sobre a miniatura de um ficheiro, esta é ampliada como pré-visualização, tanto no painel (ficheiros recentes, transferências, G-code) como nos projetos / montagens (cartões e lista de peças), nas filas de impressão e nas listas de ficheiros dos plugins, e já não apenas na biblioteca

✓ BigPrint: um 3MF a cores (pintado) mantém as cores nas peças cortadas: as cores são transferidas para cada peça do project.3mf com os filamentos correspondentes, e a impressora do 3MF de origem (modelo, perfil, bocal, tipo de mesa) é mantida

✓ Filamentos: perfis de filamento partilháveis, com exportação / importação de um ficheiro (nome, marca, material, cor exata, diâmetro) na janela do catálogo Open Filament Database; o preço, o stock e a localização não estão incluídos

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Miniature: passando il mouse sulla miniatura di un file, questa si ingrandisce in anteprima, sia nella dashboard (file recenti, download, G-code) sia nei progetti / assiemi (schede ed elenco dei pezzi), nelle code di stampa e negli elenchi di file dei plugin, e non più solo nella libreria

✓ BigPrint: un 3MF a colori (dipinto) mantiene i colori sui pezzi tagliati: i colori vengono riportati su ogni pezzo del project.3mf con i filamenti corrispondenti, e la stampante del 3MF di origine (modello, profilo, ugello, tipo di piatto) viene mantenuta

✓ Filamenti: profili di filamento condivisibili, con esportazione / importazione di un file (nome, marca, materiale, colore esatto, diametro) nella finestra del catalogo Open Filament Database; prezzo, scorta e posizione non sono inclusi

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 缩略图：鼠标悬停在文件缩略图上时会放大为预览，仪表板（最近文件、下载、G-code）、项目/装配（卡片和零件列表）、打印队列和插件文件列表均支持，不再仅限于文件库

✓ BigPrint：彩色（已上色）的 3MF 在切割后的部件上保留颜色：颜色会连同对应的耗材一起写入 project.3mf 的每个部件，并保留来源 3MF 的打印机信息（型号、配置、喷嘴、热床类型）

✓ 耗材：可分享的耗材配置，可在 Open Filament Database 目录窗口中导出 / 导入文件（名称、品牌、材料、精确颜色、直径）；不包含价格、库存和存放位置

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ サムネイル：ファイルのサムネイルにマウスを重ねると拡大プレビューが表示されます。ライブラリだけでなく、ダッシュボード（最近のファイル、ダウンロード、G-code）、プロジェクト／アセンブリ（カードとパーツ一覧）、印刷キュー、プラグインのファイル一覧でも使えます

✓ BigPrint：色付き（ペイント済み）の 3MF は、分割後のパーツでも色を保持します。色は対応するフィラメントとともに project.3mf の各パーツに引き継がれます。元の 3MF のプリンター情報（機種、プロファイル、ノズル、ベッドの種類）も引き継がれます

✓ フィラメント：共有できるフィラメントプロファイル。Open Filament Database カタログのウィンドウでファイル（名前、ブランド、素材、正確な色、直径）を書き出し / 読み込みできます。価格・在庫・保管場所は含まれません

</details>
## Stellio v1.4.1
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Fiche d'une bobine : la zone « Températures d'impression recommandées » n'est plus tronquée (les valeurs de buse et de plateau étaient coupées quand la fenêtre était basse)

✓ Mise à jour sous Windows : Stellio n'annonce plus à tort « La mise à jour a échoué » (le contrôle de démarrage lancé après l'installation était refusé par la protection « pas de navigateur PC » ; /api/ping est maintenant accessible à ce contrôle)

✓ Redémarrage de Stellio (après installation d'un plugin, restauration ou mode debug) : la relance est plus fiable (le programme est retrouvé même hors installation classique, le nouveau processus démarre dans le bon dossier), Stellio est arrêté de force si le nettoyage reste bloqué plus de 8 secondes au lieu de rester ouvert sans rien faire, et un message clair indique de relancer à la main quand la relance automatique est impossible

✓ Slicers : prise en charge de Sovol Slicer (la version d'OrcaSlicer des imprimantes Sovol). Stellio retrouve le programme, l'ajoute à la liste « Slicer par défaut » et à l'envoi vers un slicer, lit ses profils utilisateur (procédés, filaments, machines) et lui envoie les modèles et les profils comme à OrcaSlicer

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Spool details: the "Recommended print temperatures" block is no longer truncated (nozzle and bed values were cut off when the window was short)

✓ Update on Windows: Stellio no longer wrongly reports “The update failed” (the post-install startup check was refused by the “no PC browser” protection; /api/ping is now reachable by that check)

✓ Restarting Stellio (after installing a plugin, restoring a backup or debug mode): the relaunch is more reliable (the program is found even outside a standard install, the new process starts in the right folder), Stellio is force-stopped if cleanup stays blocked for more than 8 seconds instead of staying open doing nothing, and a clear message asks you to restart manually when automatic relaunch is impossible

✓ Slicers: support for Sovol Slicer (the OrcaSlicer build shipped for Sovol printers). Stellio finds the program, adds it to the "Default slicer" list and to the send-to-slicer choices, reads its user profiles (process, filament, machine) and sends it models and profiles the same way as OrcaSlicer

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Spulendetails: Der Bereich „Empfohlene Drucktemperaturen“ wird nicht mehr abgeschnitten (Düsen- und Betttemperatur waren bei niedrigem Fenster verdeckt)

✓ Update unter Windows: Stellio meldet nicht mehr fälschlich „Das Update ist fehlgeschlagen“ (die Startprüfung nach der Installation wurde vom Schutz „kein PC-Browser“ abgewiesen; /api/ping ist für diese Prüfung jetzt erreichbar)

✓ Neustart von Stellio (nach Plugin-Installation, Wiederherstellung oder Debug-Modus): Der Neustart ist zuverlässiger (das Programm wird auch außerhalb einer Standardinstallation gefunden, der neue Prozess startet im richtigen Ordner), Stellio wird zwangsweise beendet, wenn das Aufräumen länger als 8 Sekunden hängt, statt untätig geöffnet zu bleiben, und eine klare Meldung fordert zum manuellen Neustart auf, wenn ein automatischer Neustart nicht möglich ist

✓ Slicer: Unterstützung für Sovol Slicer (die OrcaSlicer-Version für Sovol-Drucker). Stellio findet das Programm, nimmt es in die Liste „Standard-Slicer“ und in die Auswahl für „An Slicer senden“ auf, liest seine Benutzerprofile (Prozess, Filament, Maschine) und sendet Modelle und Profile wie an OrcaSlicer

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Ficha de bobina: el bloque «Temperaturas de impresión recomendadas» ya no se corta (los valores de boquilla y cama quedaban truncados con la ventana baja)

✓ Actualización en Windows: Stellio ya no indica por error «La actualización ha fallado» (la comprobación de arranque posterior a la instalación era rechazada por la protección «sin navegador de PC»; /api/ping ahora es accesible para esa comprobación)

✓ Reinicio de Stellio (tras instalar un plugin, restaurar una copia o activar el modo depuración): el relanzamiento es más fiable (se encuentra el programa incluso fuera de una instalación estándar y el nuevo proceso arranca en la carpeta correcta), Stellio se detiene a la fuerza si la limpieza queda bloqueada más de 8 segundos en lugar de quedar abierto sin hacer nada, y un mensaje claro pide reiniciar a mano cuando el relanzamiento automático es imposible

✓ Slicers: compatibilidad con Sovol Slicer (la versión de OrcaSlicer de las impresoras Sovol). Stellio encuentra el programa, lo añade a la lista «Slicer predeterminado» y a las opciones de envío a un slicer, lee sus perfiles de usuario (proceso, filamento, máquina) y le envía modelos y perfiles igual que a OrcaSlicer

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Detalhes da bobina: o bloco «Temperaturas de impressão recomendadas» deixa de ser cortado (os valores do bico e da mesa ficavam truncados com a janela baixa)

✓ Atualização no Windows: o Stellio deixa de indicar por engano «A atualização falhou» (a verificação de arranque após a instalação era recusada pela proteção «sem navegador de PC»; /api/ping passa a ser acessível a essa verificação)

✓ Reinício do Stellio (após instalar um plugin, restaurar uma cópia ou ativar o modo de depuração): o relançamento é mais fiável (o programa é encontrado mesmo fora de uma instalação padrão e o novo processo arranca na pasta certa), o Stellio é encerrado à força se a limpeza ficar bloqueada mais de 8 segundos em vez de ficar aberto sem fazer nada, e uma mensagem clara pede para reiniciar manualmente quando o relançamento automático é impossível

✓ Slicers: suporte para o Sovol Slicer (a versão do OrcaSlicer das impressoras Sovol). O Stellio encontra o programa, adiciona-o à lista «Slicer predefinido» e às opções de envio para um slicer, lê os seus perfis de utilizador (processo, filamento, máquina) e envia-lhe modelos e perfis como ao OrcaSlicer

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Dettagli bobina: il blocco «Temperature di stampa consigliate» non viene più tagliato (i valori di ugello e piatto risultavano troncati con la finestra bassa)

✓ Aggiornamento su Windows: Stellio non segnala più per errore «L'aggiornamento non è riuscito» (il controllo di avvio dopo l'installazione veniva rifiutato dalla protezione «nessun browser PC»; /api/ping ora è raggiungibile da quel controllo)

✓ Riavvio di Stellio (dopo l'installazione di un plugin, un ripristino o la modalità debug): il rilancio è più affidabile (il programma viene trovato anche fuori da un'installazione standard e il nuovo processo parte nella cartella giusta), Stellio viene chiuso forzatamente se la pulizia resta bloccata per più di 8 secondi invece di restare aperto senza fare nulla, e un messaggio chiaro chiede di riavviare a mano quando il rilancio automatico non è possibile

✓ Slicer: supporto per Sovol Slicer (la versione di OrcaSlicer delle stampanti Sovol). Stellio trova il programma, lo aggiunge all'elenco «Slicer predefinito» e alle scelte di invio a uno slicer, legge i suoi profili utente (processo, filamento, macchina) e gli invia modelli e profili come a OrcaSlicer

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 线轴详情：“推荐打印温度”区域不再被截断（窗口较矮时喷嘴和热床温度会被裁掉）

✓ Windows 更新：Stellio 不再错误提示“更新失败”（安装后的启动检查曾被“禁止电脑浏览器”保护拒绝；现在该检查可访问 /api/ping）

✓ Stellio 重启（安装插件、恢复备份或调试模式之后）：重新启动更可靠（即使不是标准安装也能找到程序，新进程在正确的文件夹中启动）；如果清理卡住超过 8 秒，Stellio 会被强制结束，而不是一直开着没有反应；无法自动重启时会明确提示手动重新启动

✓ 切片软件：支持 Sovol Slicer（Sovol 打印机附带的 OrcaSlicer 版本）。Stellio 会找到该程序，将其加入“默认切片软件”列表和发送到切片软件的选项，读取其用户配置（工艺、耗材、机器），并像对 OrcaSlicer 一样向其发送模型和配置

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ スプール詳細：「推奨印刷温度」の欄が切れなくなりました（ウィンドウが低いとノズルとベッドの温度が欠けていました）

✓ Windows の更新：「更新に失敗しました」と誤って表示されなくなりました（インストール後の起動確認が「PCブラウザ禁止」保護に拒否されていました。/api/ping に確認がアクセスできるようになりました）

✓ Stellio の再起動（プラグインのインストール、バックアップの復元、デバッグモードの後）：再起動がより確実になりました（通常のインストール以外でもプログラムを見つけ、新しいプロセスが正しいフォルダーで起動します）。終了処理が8秒以上止まった場合は、何もせず開いたままにならず強制終了します。自動再起動ができない場合は、手動で再起動するよう分かりやすく表示します

✓ スライサー：Sovol Slicer（Sovol プリンター向けの OrcaSlicer 版）に対応しました。Stellio がプログラムを検出し、「既定のスライサー」の一覧とスライサーへの送信先に追加し、ユーザープロファイル（プロセス、フィラメント、マシン）を読み取り、OrcaSlicer と同じようにモデルとプロファイルを送ります

</details>

## Stellio v1.4.0
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Plugins : le catalogue se met à jour plus vite. Quand la copie locale a plus de 90 secondes, Stellio relit le catalogue en arrière-plan sans bloquer l'affichage, si bien que les nouveaux plugins et les mises à jour apparaissent sans attendre

✓ Plugins : le badge de mises à jour est vérifié toutes les 5 minutes (au lieu de 30) et dès que vous revenez sur la fenêtre ; si le catalogue est en cours de relecture, la vérification est relancée au bout de 8 secondes

✓ Plugins : le magasin de plugins ouvert se rafraîchit toutes les minutes (au lieu de 5) et se met en pause quand la fenêtre est masquée

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Plugins: the catalogue now updates faster. When the local copy is more than 90 seconds old, Stellio re-reads the catalogue in the background without blocking the display, so new plugins and updates show up without waiting

✓ Plugins: the update badge is now checked every 5 minutes (instead of 30) and as soon as you return to the window; if the catalogue is being re-read, the check is retried after 8 seconds

✓ Plugins: the open plugin store refreshes every minute (instead of 5) and pauses while the window is hidden

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Plugins: Der Katalog wird jetzt schneller aktualisiert. Ist die lokale Kopie älter als 90 Sekunden, liest Stellio den Katalog im Hintergrund neu ein, ohne die Anzeige zu blockieren – neue Plugins und Updates erscheinen ohne Wartezeit

✓ Plugins: Das Update-Badge wird jetzt alle 5 Minuten (statt 30) und sofort bei der Rückkehr zum Fenster geprüft; wird der Katalog gerade neu eingelesen, wird die Prüfung nach 8 Sekunden wiederholt

✓ Plugins: Der geöffnete Plugin-Store aktualisiert sich jede Minute (statt alle 5) und pausiert, solange das Fenster verborgen ist

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Plugins: el catálogo se actualiza más rápido. Cuando la copia local tiene más de 90 segundos, Stellio vuelve a leer el catálogo en segundo plano sin bloquear la pantalla, de modo que los plugins nuevos y las actualizaciones aparecen sin esperar

✓ Plugins: la insignia de actualizaciones se comprueba cada 5 minutos (en lugar de 30) y en cuanto vuelve a la ventana; si el catálogo se está releyendo, la comprobación se repite a los 8 segundos

✓ Plugins: la tienda de plugins abierta se actualiza cada minuto (en lugar de cada 5) y se pausa mientras la ventana está oculta

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Plugins: o catálogo é atualizado mais depressa. Quando a cópia local tem mais de 90 segundos, o Stellio volta a ler o catálogo em segundo plano sem bloquear a exibição, e os novos plugins e atualizações aparecem sem espera

✓ Plugins: o selo de atualizações é verificado a cada 5 minutos (em vez de 30) e assim que você volta à janela; se o catálogo estiver sendo relido, a verificação é repetida após 8 segundos

✓ Plugins: a loja de plugins aberta é atualizada a cada minuto (em vez de 5) e pausa enquanto a janela está oculta

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Plugin: il catalogo si aggiorna più in fretta. Quando la copia locale ha più di 90 secondi, Stellio rilegge il catalogo in background senza bloccare la visualizzazione, così i nuovi plugin e gli aggiornamenti compaiono senza attese

✓ Plugin: il badge degli aggiornamenti viene controllato ogni 5 minuti (invece di 30) e appena si torna alla finestra; se il catalogo è in corso di rilettura, il controllo viene ripetuto dopo 8 secondi

✓ Plugin: il negozio di plugin aperto si aggiorna ogni minuto (invece di 5) e si mette in pausa quando la finestra è nascosta

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 插件：目录更新更快。当本地副本超过 90 秒时，Stellio 会在后台重新读取目录而不阻塞界面，新插件和更新无需等待即可显示

✓ 插件：更新徽章现在每 5 分钟检查一次（原为 30 分钟），并在您返回窗口时立即检查；如果目录正在重新读取，8 秒后会再次检查

✓ 插件：已打开的插件商店每分钟刷新一次（原为 5 分钟），窗口隐藏时暂停

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ プラグイン：カタログの更新が速くなりました。ローカルのコピーが90秒より古い場合、Stellio は表示を止めずにバックグラウンドでカタログを再読み込みするため、新しいプラグインや更新を待たずに表示できます

✓ プラグイン：更新バッジの確認が30分ごとから5分ごとになり、ウィンドウに戻った時にもすぐ確認します。カタログを再読み込み中の場合は8秒後に再確認します

✓ プラグイン：開いているプラグインストアは5分ごとではなく1分ごとに更新され、ウィンドウが非表示の間は停止します

</details>


## Stellio v1.3.9
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Tableau de bord : les cartes ne s'affichent plus dépliées un court instant avant de se replier au démarrage ou au retour sur la page, et les cartes ajoutées après coup (plugins) reçoivent bien leur bouton de repli

✓ Windows : correctif d'arrêts brutaux au démarrage (« la mise à jour a échoué » avec retour à la version précédente alors que la nouvelle version était installée). Les miniatures 3D ne sont plus dessinées avant que la fenêtre de Stellio soit chargée : le rendu OpenGL lancé en même temps que l'ouverture de la fenêtre faisait planter l'application

✓ Plugins : un badge « Nouveau » apparaît sur le bouton Plugins de la barre latérale quand un nouveau plugin est ajouté au catalogue ; une fois le volet déplié, il passe sur l'entrée « Catalogue » et disparaît dès que vous l'ouvrez

✓ Windows : en mode debug, les messages de journal contenant des symboles (→, ✅, 🔍) ne provoquent plus d'erreurs « charmap » dans la console (mise à jour impossible à vérifier, synchronisations des likes en erreur, rapport de démarrage manquant)

✓ Réseau (SMB) : les miniatures et lectures de fichiers 3MF sur un partage réseau enregistrent maintenant la session avec les identifiants de la source (au démarrage et avant lecture), ce qui corrige « Failed to authenticate with server » et « Impossible de charger le mesh » sur Linux / LXC

✓ Tableau de bord : les cartes se replient toutes quand vous quittez la page, pour les retrouver repliées au retour

✓ Réseau : les mises à jour de plugins et autres téléchargements ne sont plus refusés (« Adresse refusée : elle doit pointer vers un site public ») quand l'ordinateur est en partage de connexion d'un téléphone ou sur un réseau IPv6 seul (DNS64 / NAT64) ; une adresse NAT64 vers une adresse privée reste refusée

✓ SOS Print : le diagnostic tient maintenant compte de l'environnement de l'imprimante choisie : marque et réglages connus, heures d'impression, entretien en retard ou à jour, pièces suivies, dernières impressions et pièces ratées, séchage du filament, et état en direct (températures, filament chargé) quand l'imprimante répond. L'IA ne repose plus de question sur ce que Stellio sait déjà et demande seulement ce qui manque (humidité, courants d'air, type de buse, plateau)

✓ SOS Print : les questions de l'investigation ne se répètent plus et restent cohérentes. Stellio compare chaque nouvelle question à toutes celles déjà posées (même reformulées), redemande à l'IA une question différente si besoin, et conclut plutôt que de reposer la même question ; la question est limitée à une seule phrase et doit respecter les réponses et réglages déjà connus

✓ SOS Print : vous pouvez ajouter le fichier G-code (ou un .gcode.3mf) de l'impression ratée. Stellio l'analyse sans le conserver (slicer, températures, vitesses par type de ligne, débit volumétrique maximal, rétractions, ventilateur, temps par couche, accélération, avance de pression…), préremplit les réglages avec les valeurs mesurées et croise le tout avec vos réponses, la photo et l'environnement de l'imprimante ; l'IA signale les contradictions entre le G-code et ce que vous avez saisi

✓ SOS Print : l'IA propose maintenant une solution concrète au lieu de questionner indéfiniment. Dès qu'une cause ressort nettement (au moins 55 %) après trois questions, ou au plus tard après quatre questions, elle conclut et propose le correctif à essayer ; si la solution échoue, l'enquête reprend et une nouvelle solution est proposée après quelques questions de plus, en privilégiant une autre piste

✓ Métadonnées complètes : le chemin du fichier affiche une infobulle avec le chemin complet au survol, et deux boutons permettent d'afficher le chemin complet (sélectionnable, sur plusieurs lignes) et de le copier

✓ SOS Print : sur une machine fermée (capteur de caisson, modèle reconnu ou réglage de l'imprimante), l'IA ne pose plus de questions sur la température de la pièce, les courants d'air ou l'humidité ambiante

✓ Imprimantes : nouvelle case « Machine fermée (caisson) » dans le formulaire ; SOS Print s'en sert en priorité pour ne pas poser de questions sur l'ambiance de la pièce; SOS Print rappelle où cocher la case (paramètres de l'imprimante)

✓ Formulaire d'imprimante : fenêtre plus large sur 3 colonnes, tous les paramètres sont visibles sans défilement sur un écran standard (adaptée aux petits écrans)

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Dashboard: widgets no longer show expanded for a moment before collapsing at startup or when coming back to the page, and widgets added later (plugins) now get their collapse button

✓ Windows: fixes abrupt crashes at startup ("the update failed" with a rollback to the previous version although the new one was installed). 3D thumbnails are no longer rendered before Stellio's window has loaded: OpenGL rendering started while the window was opening made the application crash

✓ Plugins: a "New" badge appears on the Plugins button of the sidebar when a new plugin is added to the catalogue; once the panel is expanded it moves to the "Catalogue" entry and disappears as soon as you open it

✓ Windows: in debug mode, log messages containing symbols (→, ✅, 🔍) no longer raise "charmap" errors in the console (update check failing, likes synchronisation errors, missing startup report)

✓ Network (SMB): thumbnails and 3MF reads on a network share now register the session with the source's credentials (at startup and before reading), fixing "Failed to authenticate with server" and "Impossible de charger le mesh" on Linux / LXC

✓ Dashboard: all widgets collapse when you leave the page, so they are collapsed when you come back

✓ Network: plugin updates and other downloads are no longer refused ("Address refused: it must point to a public site") when the computer uses a phone's connection sharing or an IPv6-only network (DNS64 / NAT64); a NAT64 address mapping to a private address is still refused

✓ SOS Print: the diagnosis now takes the selected printer's environment into account: brand and known settings, print hours, overdue or up-to-date maintenance, tracked parts, recent jobs and scrapped pieces, filament drying, and live state (temperatures, loaded filament) when the printer answers. The AI no longer asks about what Stellio already knows and only asks for what is missing (humidity, drafts, nozzle type, build plate)

✓ SOS Print: investigation questions are no longer repeated and stay consistent. Stellio compares each new question with all those already asked (even reworded), asks the AI for a different one when needed, and concludes rather than asking the same question again; each question is limited to a single sentence and must respect the answers and settings already known

✓ SOS Print: you can add the G-code file (or a .gcode.3mf) of the failed print. Stellio analyses it without keeping it (slicer, temperatures, speeds per line type, peak volumetric flow, retractions, fan, layer times, acceleration, pressure advance…), prefills the settings with the measured values and cross-checks everything with your answers, the photo and the printer environment; the AI flags contradictions between the G-code and what you entered

✓ SOS Print: the AI now proposes a concrete solution instead of questioning endlessly. As soon as one cause clearly stands out (at least 55 %) after three questions, or after four questions at the latest, it concludes and proposes the fix to try; if the fix fails, the investigation resumes and a new solution is proposed after a few more questions, favouring a different lead

✓ Full metadata: the file path shows a tooltip with the full path on hover, and two buttons let you show the full path (selectable, wrapped on several lines) and copy it

✓ SOS Print: on an enclosed machine (chamber sensor, recognised model or printer setting), the AI no longer asks about room temperature, drafts or ambient humidity

✓ Printers: new "Enclosed machine (chamber)" checkbox in the form; SOS Print uses it first so it does not ask about the room environment; SOS Print reminds you where to tick it (printer settings)

✓ Printer form: wider window on 3 columns, all settings are visible without scrolling on a standard screen (adapted to small screens)

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Dashboard: Die Kacheln erscheinen beim Start oder bei der Rückkehr zur Seite nicht mehr kurz aufgeklappt, bevor sie sich zuklappen, und nachträglich hinzugefügte Kacheln (Plugins) erhalten ihre Zuklapp-Schaltfläche

✓ Windows: behebt abrupte Abstürze beim Start ("Das Update ist fehlgeschlagen" mit Rückkehr zur vorherigen Version, obwohl die neue installiert war). 3D-Vorschaubilder werden erst erzeugt, wenn das Stellio-Fenster geladen ist: OpenGL-Rendering während des Öffnens des Fensters ließ die Anwendung abstürzen

✓ Plugins: Ein Badge „Neu“ erscheint auf der Plugins-Schaltfläche der Seitenleiste, wenn ein neues Plugin zum Katalog hinzukommt; bei ausgeklapptem Bereich wechselt es auf den Eintrag „Katalog“ und verschwindet, sobald Sie ihn öffnen

✓ Windows: Im Debug-Modus lösen Protokollmeldungen mit Symbolen (→, ✅, 🔍) in der Konsole keine „charmap“-Fehler mehr aus (Update-Prüfung schlägt fehl, Fehler bei der Likes-Synchronisierung, fehlender Startbericht)

✓ Netzwerk (SMB): Miniaturen und 3MF-Lesezugriffe auf Netzwerkfreigaben registrieren die Sitzung nun mit den Zugangsdaten der Quelle (beim Start und vor dem Lesen); behebt „Failed to authenticate with server“ und „Impossible de charger le mesh“ unter Linux / LXC

✓ Dashboard: Alle Kacheln klappen zu, sobald Sie die Seite verlassen, und sind bei der Rückkehr zugeklappt

✓ Netzwerk: Plugin-Updates und andere Downloads werden nicht mehr abgelehnt („Adresse abgelehnt: Sie muss auf eine öffentliche Website zeigen“), wenn der Computer die Verbindung eines Telefons mitnutzt oder in einem reinen IPv6-Netz (DNS64 / NAT64) arbeitet; eine NAT64-Adresse auf eine private Adresse bleibt abgelehnt

✓ SOS Print: Die Diagnose berücksichtigt jetzt die Umgebung des gewählten Druckers: Marke und bekannte Einstellungen, Druckstunden, überfällige oder aktuelle Wartung, verfolgte Teile, letzte Aufträge und Ausschuss, Filamenttrocknung sowie den Live-Zustand (Temperaturen, geladenes Filament), wenn der Drucker antwortet. Die KI fragt nicht mehr nach dem, was Stellio bereits weiß, sondern nur nach Fehlendem (Feuchtigkeit, Zugluft, Düsentyp, Druckplatte)

✓ SOS Print: Die Fragen der Untersuchung wiederholen sich nicht mehr und bleiben konsistent. Stellio vergleicht jede neue Frage mit allen bereits gestellten (auch umformulierten), fordert bei Bedarf eine andere Frage von der KI an und schließt lieber ab, als dieselbe Frage erneut zu stellen; jede Frage besteht aus einem einzigen Satz und muss die bekannten Antworten und Einstellungen berücksichtigen

✓ SOS Print: Sie können die G-Code-Datei (oder eine .gcode.3mf) des fehlgeschlagenen Drucks hinzufügen. Stellio analysiert sie, ohne sie zu speichern (Slicer, Temperaturen, Geschwindigkeiten je Linientyp, maximaler Volumenfluss, Rückzüge, Lüfter, Schichtzeiten, Beschleunigung, Pressure Advance …), füllt die Einstellungen mit den gemessenen Werten vor und gleicht alles mit Ihren Antworten, dem Foto und der Druckerumgebung ab; die KI weist auf Widersprüche zwischen G-Code und Ihren Angaben hin

✓ SOS Print: Die KI schlägt jetzt eine konkrete Lösung vor, statt endlos zu fragen. Sobald nach drei Fragen eine Ursache klar hervorsticht (mindestens 55 %), spätestens aber nach vier Fragen, schließt sie ab und schlägt die Korrektur vor; scheitert sie, geht die Untersuchung weiter und nach einigen weiteren Fragen folgt eine neue Lösung, mit Vorrang für eine andere Spur

✓ Vollständige Metadaten: Der Dateipfad zeigt beim Darüberfahren einen Tooltip mit dem vollständigen Pfad, und zwei Schaltflächen zeigen den vollständigen Pfad an (auswählbar, mehrzeilig) und kopieren ihn

✓ SOS Print: Bei einer geschlossenen Maschine (Kammersensor, erkanntes Modell oder Druckereinstellung) fragt die KI nicht mehr nach Raumtemperatur, Zugluft oder Umgebungsfeuchtigkeit

✓ Drucker: neues Kontrollkästchen „Geschlossene Maschine (Gehäuse)“ im Formular; SOS Print nutzt es vorrangig, um keine Fragen zur Raumumgebung zu stellen; SOS Print weist darauf hin, wo es aktiviert wird (Druckereinstellungen)

✓ Druckerformular: breiteres Fenster mit 3 Spalten, alle Einstellungen sind auf einem normalen Bildschirm ohne Scrollen sichtbar (für kleine Bildschirme angepasst)

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Panel: las tarjetas ya no se muestran desplegadas un instante antes de plegarse al iniciar o al volver a la página, y las tarjetas añadidas después (plugins) reciben su botón de plegado

✓ Windows: corrige cierres bruscos al iniciar ("la actualización falló" con vuelta a la versión anterior aunque la nueva estaba instalada). Las miniaturas 3D ya no se generan antes de que cargue la ventana de Stellio: el renderizado OpenGL lanzado mientras se abría la ventana hacía fallar la aplicación

✓ Plugins: aparece una insignia «Nuevo» en el botón Plugins de la barra lateral cuando se añade un plugin nuevo al catálogo; con el panel desplegado pasa a la entrada «Catálogo» y desaparece en cuanto la abre

✓ Windows: en modo depuración, los mensajes del registro con símbolos (→, ✅, 🔍) ya no provocan errores «charmap» en la consola (comprobación de actualizaciones fallida, errores de sincronización de likes, informe de inicio ausente)

✓ Red (SMB): las miniaturas y lecturas de 3MF en un recurso de red registran ahora la sesión con las credenciales de la fuente (al iniciar y antes de leer), lo que corrige «Failed to authenticate with server» e «Impossible de charger le mesh» en Linux / LXC

✓ Panel: todas las tarjetas se pliegan al salir de la página, para encontrarlas plegadas al volver

✓ Red: las actualizaciones de plugins y otras descargas ya no se rechazan («Dirección rechazada: debe apuntar a un sitio público») cuando el ordenador usa la conexión compartida de un teléfono o una red solo IPv6 (DNS64 / NAT64); una dirección NAT64 que apunte a una dirección privada sigue rechazándose

✓ SOS Print: el diagnóstico tiene ahora en cuenta el entorno de la impresora elegida: marca y ajustes conocidos, horas de impresión, mantenimiento vencido o al día, piezas seguidas, últimos trabajos y piezas fallidas, secado del filamento y estado en directo (temperaturas, filamento cargado) cuando la impresora responde. La IA ya no pregunta lo que Stellio ya sabe y solo pide lo que falta (humedad, corrientes de aire, tipo de boquilla, placa)

✓ SOS Print: las preguntas de la investigación ya no se repiten y se mantienen coherentes. Stellio compara cada pregunta nueva con todas las ya formuladas (aunque estén reformuladas), pide a la IA otra distinta si hace falta y concluye en vez de repetir la misma pregunta; cada pregunta se limita a una sola frase y debe respetar las respuestas y ajustes ya conocidos

✓ SOS Print: puede añadir el archivo G-code (o un .gcode.3mf) de la impresión fallida. Stellio lo analiza sin conservarlo (slicer, temperaturas, velocidades por tipo de línea, caudal volumétrico máximo, retracciones, ventilador, tiempos por capa, aceleración, avance de presión…), rellena los ajustes con los valores medidos y lo cruza todo con sus respuestas, la foto y el entorno de la impresora; la IA señala las contradicciones entre el G-code y lo que usted introdujo

✓ SOS Print: la IA propone ahora una solución concreta en lugar de preguntar sin fin. En cuanto una causa destaca claramente (al menos 55 %) tras tres preguntas, o como mucho tras cuatro, concluye y propone la corrección a probar; si falla, la investigación se reanuda y tras algunas preguntas más se propone una nueva solución, priorizando otra pista

✓ Metadatos completos: la ruta del archivo muestra un globo con la ruta completa al pasar el ratón, y dos botones permiten mostrar la ruta completa (seleccionable, en varias líneas) y copiarla

✓ SOS Print: en una máquina cerrada (sensor de cámara, modelo reconocido o ajuste de la impresora), la IA ya no pregunta por la temperatura de la sala, las corrientes de aire ni la humedad ambiente

✓ Impresoras: nueva casilla «Máquina cerrada (cámara)» en el formulario; SOS Print la usa en prioridad para no preguntar por el entorno de la sala; SOS Print recuerda dónde marcarla (ajustes de la impresora)

✓ Formulario de impresora: ventana más ancha en 3 columnas, todos los ajustes son visibles sin desplazarse en una pantalla estándar (adaptada a pantallas pequeñas)

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Painel: os cartões já não aparecem expandidos por um instante antes de recolherem ao iniciar ou ao voltar à página, e os cartões adicionados depois (plugins) recebem o botão de recolher

✓ Windows: corrige encerramentos bruscos ao iniciar ("a atualização falhou" com regresso à versão anterior embora a nova estivesse instalada). As miniaturas 3D deixam de ser geradas antes de a janela do Stellio carregar: a renderização OpenGL iniciada enquanto a janela abria fazia a aplicação falhar

✓ Plugins: aparece um selo «Novo» no botão Plugins da barra lateral quando um novo plugin é adicionado ao catálogo; com o painel aberto passa para a entrada «Catálogo» e desaparece assim que o abrir

✓ Windows: no modo de depuração, as mensagens do registo com símbolos (→, ✅, 🔍) já não provocam erros «charmap» na consola (verificação de atualizações falhada, erros na sincronização de likes, relatório de arranque em falta)

✓ Rede (SMB): as miniaturas e leituras de 3MF numa partilha de rede registam agora a sessão com as credenciais da fonte (ao iniciar e antes de ler), corrigindo «Failed to authenticate with server» e «Impossible de charger le mesh» em Linux / LXC

✓ Painel: todos os cartões recolhem ao sair da página, para os encontrar recolhidos ao voltar

✓ Rede: as atualizações de plugins e outras transferências deixam de ser recusadas («Endereço recusado: deve apontar para um site público») quando o computador usa a partilha de ligação de um telemóvel ou uma rede só IPv6 (DNS64 / NAT64); um endereço NAT64 que aponte para um endereço privado continua a ser recusado

✓ SOS Print: o diagnóstico passa a ter em conta o ambiente da impressora escolhida: marca e definições conhecidas, horas de impressão, manutenção em atraso ou em dia, peças acompanhadas, últimos trabalhos e peças falhadas, secagem do filamento e estado em direto (temperaturas, filamento carregado) quando a impressora responde. A IA deixa de perguntar o que o Stellio já sabe e só pede o que falta (humidade, correntes de ar, tipo de bico, mesa)

✓ SOS Print: as perguntas da investigação já não se repetem e mantêm-se coerentes. O Stellio compara cada nova pergunta com todas as já feitas (mesmo reformuladas), pede à IA outra diferente se necessário e conclui em vez de repetir a mesma pergunta; cada pergunta limita-se a uma só frase e tem de respeitar as respostas e definições já conhecidas

✓ SOS Print: pode adicionar o ficheiro G-code (ou um .gcode.3mf) da impressão falhada. O Stellio analisa-o sem o guardar (slicer, temperaturas, velocidades por tipo de linha, fluxo volumétrico máximo, retrações, ventoinha, tempos por camada, aceleração, avanço de pressão…), preenche as definições com os valores medidos e cruza tudo com as suas respostas, a foto e o ambiente da impressora; a IA assinala contradições entre o G-code e o que introduziu

✓ SOS Print: a IA passa a propor uma solução concreta em vez de perguntar indefinidamente. Assim que uma causa se destaca claramente (pelo menos 55 %) após três perguntas, ou no máximo após quatro, conclui e propõe a correção a experimentar; se falhar, a investigação retoma e, após mais algumas perguntas, é proposta uma nova solução, privilegiando outra pista

✓ Metadados completos: o caminho do ficheiro mostra uma dica com o caminho completo ao passar o rato, e dois botões permitem mostrar o caminho completo (selecionável, em várias linhas) e copiá-lo

✓ SOS Print: numa máquina fechada (sensor de câmara, modelo reconhecido ou definição da impressora), a IA já não pergunta pela temperatura da sala, correntes de ar ou humidade ambiente

✓ Impressoras: nova caixa «Máquina fechada (câmara)» no formulário; o SOS Print usa-a em prioridade para não perguntar pelo ambiente da sala; o SOS Print lembra onde a marcar (definições da impressora)

✓ Formulário de impressora: janela mais larga em 3 colunas, todas as definições ficam visíveis sem deslocar num ecrã normal (adaptada a ecrãs pequenos)

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Dashboard: le schede non appaiono più espanse per un attimo prima di richiudersi all'avvio o al ritorno sulla pagina, e le schede aggiunte in seguito (plugin) ricevono il pulsante di chiusura

✓ Windows: corregge le chiusure improvvise all'avvio ("aggiornamento non riuscito" con ritorno alla versione precedente anche se la nuova era installata). Le miniature 3D non vengono più generate prima che la finestra di Stellio sia caricata: il rendering OpenGL avviato mentre la finestra si apriva faceva bloccare l'applicazione

✓ Plugin: compare un badge «Nuovo» sul pulsante Plugin della barra laterale quando viene aggiunto un nuovo plugin al catalogo; con il pannello aperto passa sulla voce «Catalogo» e scompare appena lo apri

✓ Windows: in modalità debug, i messaggi di log con simboli (→, ✅, 🔍) non causano più errori «charmap» nella console (controllo aggiornamenti non riuscito, errori di sincronizzazione dei like, rapporto di avvio mancante)

✓ Rete (SMB): miniature e letture di 3MF su una condivisione di rete registrano ora la sessione con le credenziali della sorgente (all'avvio e prima della lettura), correggendo «Failed to authenticate with server» e «Impossible de charger le mesh» su Linux / LXC

✓ Dashboard: tutte le schede si richiudono quando lasci la pagina, così le ritrovi chiuse al ritorno

✓ Rete: gli aggiornamenti dei plugin e altri download non vengono più rifiutati («Indirizzo rifiutato: deve puntare a un sito pubblico») quando il computer usa la connessione condivisa di un telefono o una rete solo IPv6 (DNS64 / NAT64); un indirizzo NAT64 verso un indirizzo privato resta rifiutato

✓ SOS Print: la diagnosi tiene ora conto dell'ambiente della stampante scelta: marca e impostazioni note, ore di stampa, manutenzione in ritardo o aggiornata, parti monitorate, ultimi lavori e pezzi falliti, essiccazione del filamento e stato in tempo reale (temperature, filamento caricato) quando la stampante risponde. L'IA non chiede più ciò che Stellio già sa e domanda solo ciò che manca (umidità, correnti d'aria, tipo di ugello, piano)

✓ SOS Print: le domande dell'indagine non si ripetono più e restano coerenti. Stellio confronta ogni nuova domanda con tutte quelle già poste (anche riformulate), chiede all'IA una domanda diversa se serve e conclude invece di riproporre la stessa domanda; ogni domanda è limitata a una sola frase e deve rispettare le risposte e le impostazioni già note

✓ SOS Print: puoi aggiungere il file G-code (o un .gcode.3mf) della stampa fallita. Stellio lo analizza senza conservarlo (slicer, temperature, velocità per tipo di linea, flusso volumetrico massimo, retrazioni, ventola, tempi per strato, accelerazione, pressure advance…), precompila le impostazioni con i valori misurati e incrocia tutto con le tue risposte, la foto e l'ambiente della stampante; l'IA segnala le contraddizioni tra il G-code e ciò che hai inserito

✓ SOS Print: l'IA ora propone una soluzione concreta invece di fare domande all'infinito. Non appena una causa emerge chiaramente (almeno 55 %) dopo tre domande, o al massimo dopo quattro, conclude e propone la correzione da provare; se fallisce, l'indagine riprende e dopo qualche domanda in più viene proposta una nuova soluzione, privilegiando un'altra pista

✓ Metadati completi: il percorso del file mostra un suggerimento con il percorso completo al passaggio del mouse, e due pulsanti permettono di mostrare il percorso completo (selezionabile, su più righe) e di copiarlo

✓ SOS Print: su una macchina chiusa (sensore della camera, modello riconosciuto o impostazione della stampante), l'IA non chiede più la temperatura della stanza, le correnti d'aria o l'umidità ambientale

✓ Stampanti: nuova casella «Macchina chiusa (camera)» nel modulo; SOS Print la usa con priorità per non chiedere dell'ambiente della stanza; SOS Print ricorda dove spuntarla (impostazioni della stampante)

✓ Modulo stampante: finestra più larga su 3 colonne, tutte le impostazioni sono visibili senza scorrere su uno schermo standard (adattata agli schermi piccoli)

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 仪表板：启动或返回页面时，卡片不再先短暂展开再折叠；之后添加的卡片（插件）也会获得折叠按钮

✓ Windows：修复启动时的突然崩溃（新版本已安装，却提示“更新失败”并回退到旧版本）。在 Stellio 窗口加载完成之前不再生成 3D 缩略图：窗口打开时同时进行的 OpenGL 渲染会导致程序崩溃

✓ 插件：当目录中新增插件时，侧边栏的“插件”按钮上会显示“新”徽标；展开面板后，徽标会移到“目录”条目上，打开目录后即消失

✓ Windows：在调试模式下，包含符号（→、✅、🔍）的日志消息不再在控制台引发“charmap”错误（无法检查更新、点赞同步出错、缺少启动报告）

✓ 网络（SMB）：网络共享上的缩略图和 3MF 读取现在会使用来源的凭据注册会话（启动时及读取前），修复了 Linux / LXC 上的“Failed to authenticate with server”和“Impossible de charger le mesh”

✓ 仪表板：离开页面时所有卡片都会折叠，返回时保持折叠状态

✓ 网络：当电脑使用手机共享网络或纯 IPv6 网络（DNS64 / NAT64）时，插件更新和其他下载不再被拒绝（“地址被拒绝：必须指向公共站点”）；指向私有地址的 NAT64 地址仍会被拒绝

✓ SOS Print：诊断现在会考虑所选打印机的环境：品牌和已知设置、打印时长、逾期或已完成的保养、已跟踪的零件、最近的任务和废品、耗材干燥情况，以及打印机在线时的实时状态（温度、已装载耗材）。AI 不再询问 Stellio 已经掌握的信息，只询问缺少的内容（湿度、气流、喷嘴类型、打印板）

✓ SOS Print：排查中的问题不再重复，并保持前后一致。Stellio 会将每个新问题与已提出的所有问题（包括改写的）进行比较，必要时让 AI 重新给出不同的问题，并在无法提出新问题时直接得出结论；每个问题仅限一句话，且必须符合已知的回答和设置

✓ SOS Print：可以添加失败打印的 G-code 文件（或 .gcode.3mf）。Stellio 会在不保存文件的情况下进行分析（切片软件、温度、各线型速度、峰值体积流量、回抽、风扇、单层时间、加速度、压力提前等），用测得的值预填设置，并与您的回答、照片和打印机环境交叉比对；AI 会指出 G-code 与您输入内容之间的矛盾

✓ SOS Print：AI 现在会给出具体的解决方案，而不是无休止地提问。三个问题后只要有一个原因明显突出（至少 55%），或最迟在四个问题后，它就会得出结论并提出可尝试的修复；若修复失败，排查会继续，再问几个问题后会提出新的方案，并优先考虑另一条线索

✓ 完整元数据：鼠标悬停在文件路径上会显示包含完整路径的提示，并提供两个按钮，可显示完整路径（可选中、多行显示）和复制路径

✓ SOS Print：对于封闭式机器（腔体传感器、已识别的型号或打印机设置），AI 不再询问室温、穿堂风或环境湿度

✓ 打印机：表单新增“封闭式机器（腔体）”复选框；SOS Print 优先使用该选项，不再询问房间环境；SOS Print 会提示在打印机设置中勾选

✓ 打印机表单：窗口更宽并分为 3 列，在标准屏幕上无需滚动即可看到所有设置（并适配小屏幕）

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ ダッシュボード：起動時やページに戻った時に、カードが一瞬展開されてから折りたたまれることがなくなり、後から追加されたカード（プラグイン）にも折りたたみボタンが付くようになりました

✓ Windows：起動時の突然のクラッシュ（新バージョンがインストールされているのに「更新に失敗しました」と表示され前のバージョンに戻る問題）を修正。Stellio のウィンドウが読み込まれる前に 3D サムネイルを生成しないようにしました。ウィンドウを開く間の OpenGL 描画がクラッシュの原因でした

✓ プラグイン：カタログに新しいプラグインが追加されると、サイドバーの「プラグイン」ボタンに「新着」バッジが表示されます。パネルを開くとバッジは「カタログ」項目に移り、カタログを開くと消えます

✓ Windows：デバッグモードで、記号（→、✅、🔍）を含むログメッセージがコンソールで「charmap」エラーを起こさなくなりました（更新確認の失敗、いいね同期のエラー、起動レポートの欠落）

✓ ネットワーク（SMB）：ネットワーク共有上のサムネイルと 3MF の読み込みで、ソースの認証情報でセッションを登録するようになりました（起動時と読み込み前）。Linux / LXC での「Failed to authenticate with server」「Impossible de charger le mesh」を修正

✓ ダッシュボード：ページを離れるとすべてのカードが折りたたまれ、戻ったときも折りたたまれた状態になります

✓ ネットワーク：スマートフォンのテザリングや IPv6 専用ネットワーク（DNS64 / NAT64）を使っていても、プラグインの更新やその他のダウンロードが拒否されなくなりました（「アドレスが拒否されました：公開サイトを指す必要があります」）。プライベートアドレスに変換される NAT64 アドレスは引き続き拒否されます

✓ SOS Print：診断で、選択したプリンターの環境が考慮されるようになりました：ブランドと既知の設定、印刷時間、期限切れまたは最新のメンテナンス、管理中の部品、最近のジョブと失敗した造形物、フィラメントの乾燥、プリンターが応答する場合はリアルタイムの状態（温度、装填中のフィラメント）。Stellio がすでに把握している内容は AI が再度尋ねず、不足している情報（湿度、すきま風、ノズルの種類、ビルドプレート）だけを尋ねます

✓ SOS Print：調査中の質問が繰り返されなくなり、一貫性が保たれます。Stellio は新しい質問をこれまでの質問すべて（言い換えを含む）と比較し、必要に応じて AI に別の質問を求め、同じ質問を繰り返す代わりに結論を出します。質問は一文のみで、既知の回答と設定に反しないものになります

✓ SOS Print：失敗した造形の G-code ファイル（または .gcode.3mf）を追加できます。Stellio はファイルを保存せずに解析し（スライサー、温度、線種別の速度、最大体積流量、リトラクション、ファン、層ごとの時間、加速度、プレッシャーアドバンスなど）、測定値で設定を自動入力し、回答・写真・プリンター環境と突き合わせます。G-code と入力内容の食い違いは AI が指摘します

✓ SOS Print：AI が延々と質問を続けず、具体的な解決策を提案するようになりました。3 つの質問の後に原因が明確に浮かび上がった場合（55 % 以上）、遅くとも 4 つの質問の後に結論を出して試すべき対処を提案します。失敗した場合は調査を再開し、さらに数問の後に別の手がかりを優先した新しい解決策を提案します

✓ 詳細メタデータ：ファイルパスにマウスを重ねると完全なパスがツールチップで表示され、完全なパス（選択可能・複数行）を表示するボタンとコピーするボタンが追加されました

✓ SOS Print：密閉型の機種（チャンバーセンサー、認識されたモデル、またはプリンター設定）では、AIが室温・隙間風・周囲の湿度について質問しなくなりました

✓ プリンター：フォームに「密閉型の機種（チャンバー）」のチェックボックスを追加。SOS Printはこれを優先し、部屋の環境について質問しなくなりました。SOS Printが、チェックする場所（プリンター設定）を案内します

✓ プリンターフォーム：3列の広いウィンドウになり、標準的な画面ではスクロールせずにすべての設定が表示されます（小さい画面にも対応）

</details>

## Stellio v1.3.8
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Sécurité (important pour les serveurs) : la mise à jour est verrouillée. Seul le compte propriétaire du serveur peut la lancer, l'adresse de téléchargement est choisie par Stellio (jamais par le navigateur), le fichier est gardé dans un dossier privé, limité en taille, et son empreinte est revérifiée juste avant l'installation. Un compte ordinaire ne peut plus faire installer un fichier de son choix

✓ Sécurité : sur l'édition serveur, les inscriptions sont fermées dès qu'un compte existe. Pour accepter de nouvelles inscriptions, démarrez Stellio avec STELLIO_ALLOW_REGISTRATION=1. Les comptes existants et les invités ne changent pas ; rien ne change sur l'application de bureau

✓ Sécurité : extraction d'archives durcie. Un fichier de plus de 8 Go décompressé, un taux de compression anormal (bombe de décompression) et les entrées spéciales d'un TAR (périphériques, FIFO) sont maintenant refusés

✓ Sécurité : les nouveaux mots de passe doivent contenir au moins 10 caractères (8 avant). Les mots de passe existants continuent de fonctionner

✓ Comptes : le compte propriétaire (le premier créé) dispose d'une section « Comptes » dans les Réglages pour ajouter des comptes, même quand les inscriptions sont fermées sur l'édition serveur. Chaque compte a sa propre bibliothèque, ses imprimantes et ses réglages ; un code de récupération est affiché une seule fois. Créer un compte active automatiquement le plugin Administration. À sa première connexion, la personne doit choisir un nouveau mot de passe, et un nouveau code de récupération lui est donné

✓ Sécurité : les chemins sont vérifiés plus strictement. Un chemin réseau contenant « .. », un chemin avec un caractère nul, ou (sous Linux) une casse différente de celle de la source sont maintenant refusés. Les liens symboliques sortant d'une source l'étaient déjà

✓ Sécurité : une politique CSP stricte peut être testée sans rien casser. Avec la variable STELLIO_CSP_REPORT_ONLY=1, le navigateur signale (dans le journal, 30 par minute au plus) ce que bloquerait une politique sans « unsafe-inline » ; la politique actuelle ne change pas

✓ Dépendances : nouveau fichier constraints.txt (versions exactes testées avec Python 3.11), audit des vulnérabilités (pip-audit) chaque semaine, mises à jour proposées par Dependabot et inventaire SBOM CycloneDX joint à chaque release

✓ Redémarrage : le bouton « Redémarrer Stellio » relance maintenant vraiment l'application sur Windows, macOS et AppImage au lieu de la fermer simplement. Sur serveur (systemd, Docker), rien ne change

✓ Plugins : un plugin peut déclarer une page de documentation (champ « homepage » du plugin.json) ; la carte du plugin installé affiche alors un bouton « Docs », même s'il n'est pas officiel (SVG to 3D)

✓ Réseau : si une source réseau est indisponible (NAS éteint, ordinateur portable hors de chez vous), Stellio ne bloque plus : l'analyse de fond saute ses fichiers, le serveur est mis en pause, et un avertissement « La source « nom » est indisponible » s'affiche

✓ README : Snapmaker Orca ajouté aux slicers pris en charge et Snapmaker U1 aux imprimantes Klipper

✓ Documentation : la page du plugin SVG to 3D est ajoutée à la documentation des plugins du catalogue (8 langues)

✓ Plugin SVG to 3D 1.0.2 : conversion d'une image (PNG, JPG, WebP, BMP, GIF) en SVG avec aperçu en direct ; porte-clés : anneau placé où l'on veut (au clic sur l'aperçu ou par boutons) ; fond d'épaisseur réglable sous le dessin

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Security (important for servers): updating is locked down. Only the server's owner account can start it, the download address is chosen by Stellio (never by the browser), the file is kept in a private folder, size-limited, and its checksum is re-verified right before installation. A regular account can no longer have a file of its choice installed

✓ Security: on the server edition, sign-ups are closed as soon as an account exists. To accept new sign-ups, start Stellio with STELLIO_ALLOW_REGISTRATION=1. Existing accounts and guests are unchanged; nothing changes on the desktop app

✓ Security: archive extraction hardened. A file over 8 GB uncompressed, an abnormal compression ratio (decompression bomb) and special TAR entries (devices, FIFOs) are now refused

✓ Security: new passwords must be at least 10 characters (8 before). Existing passwords keep working

✓ Accounts: the owner account (the first one created) gets an “Accounts” section in Settings to add accounts, even when sign-ups are closed on the server edition. Each account has its own library, printers and settings; a recovery code is shown once. Creating an account automatically enables the Administration plugin. At first sign-in the person must choose a new password and is given a new recovery code

✓ Security: paths are checked more strictly. A network path containing “..”, a path with a null character or (on Linux) a different letter case than the source is now refused. Symbolic links leaving a source were already refused

✓ Security: a strict CSP can now be tried without breaking anything. With STELLIO_CSP_REPORT_ONLY=1 the browser reports (to the log, at most 30 per minute) what a policy without “unsafe-inline” would block; the current policy is unchanged

✓ Dependencies: new constraints.txt file (exact versions tested with Python 3.11), weekly vulnerability audit (pip-audit), Dependabot update proposals and a CycloneDX SBOM attached to every release

✓ Restart: the “Restart Stellio” button now really relaunches the app on Windows, macOS and AppImage instead of just closing it. Nothing changes on servers (systemd, Docker)

✓ Plugins: a plugin can declare a documentation page (“homepage” field of plugin.json); the installed plugin's card then shows a “Docs” button, even if it is not official (SVG to 3D)

✓ Network: when a network source is unavailable (NAS off, laptop away from home), Stellio no longer stalls: background analysis skips its files, the server is paused, and a “The source “name” is unavailable” warning is shown

✓ README: Snapmaker Orca added to the supported slicers and Snapmaker U1 to the Klipper printers

✓ Documentation: the SVG to 3D plugin page is added to the catalogue plugins documentation (8 languages)

✓ SVG to 3D plugin 1.0.2: convert an image (PNG, JPG, WebP, BMP, GIF) to SVG with a live preview; keychains: a ring placed wherever you want (click on the preview or use the buttons); a backing of adjustable thickness under the drawing

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Sicherheit (wichtig für Server): Das Update ist abgesichert. Nur das Besitzerkonto des Servers kann es starten, die Download-Adresse wählt Stellio (nie der Browser), die Datei liegt in einem privaten Ordner, ist in der Größe begrenzt und ihre Prüfsumme wird direkt vor der Installation erneut geprüft. Ein normales Konto kann keine beliebige Datei mehr installieren lassen

✓ Sicherheit: In der Server-Edition sind Registrierungen geschlossen, sobald ein Konto existiert. Um neue Registrierungen zuzulassen, starten Sie Stellio mit STELLIO_ALLOW_REGISTRATION=1. Bestehende Konten und Gäste bleiben unverändert; in der Desktop-App ändert sich nichts

✓ Sicherheit: Archiv-Extraktion gehärtet. Eine Datei über 8 GB entpackt, ein auffälliges Kompressionsverhältnis (Dekompressionsbombe) und spezielle TAR-Einträge (Geräte, FIFOs) werden jetzt abgelehnt

✓ Sicherheit: Neue Passwörter müssen mindestens 10 Zeichen lang sein (vorher 8). Bestehende Passwörter funktionieren weiter

✓ Konten: Das Besitzerkonto (das zuerst erstellte) erhält in den Einstellungen einen Abschnitt „Konten“, um Konten hinzuzufügen – auch wenn die Registrierung in der Server-Edition geschlossen ist. Jedes Konto hat seine eigene Bibliothek, Drucker und Einstellungen; ein Wiederherstellungscode wird einmalig angezeigt. Beim Anlegen eines Kontos wird das Plugin Administration automatisch aktiviert. Bei der ersten Anmeldung muss die Person ein neues Passwort wählen und erhält einen neuen Wiederherstellungscode

✓ Sicherheit: Pfade werden strenger geprüft. Ein Netzwerkpfad mit „..“, ein Pfad mit Nullzeichen oder (unter Linux) eine andere Groß-/Kleinschreibung als die Quelle werden jetzt abgelehnt. Symbolische Links aus einer Quelle heraus wurden bereits abgelehnt

✓ Sicherheit: Eine strenge CSP lässt sich jetzt gefahrlos testen. Mit STELLIO_CSP_REPORT_ONLY=1 meldet der Browser (ins Protokoll, höchstens 30 pro Minute), was eine Richtlinie ohne „unsafe-inline“ blockieren würde; die aktuelle Richtlinie bleibt unverändert

✓ Abhängigkeiten: neue Datei constraints.txt (exakte, mit Python 3.11 getestete Versionen), wöchentliche Schwachstellenprüfung (pip-audit), Update-Vorschläge von Dependabot und eine CycloneDX-SBOM an jeder Release

✓ Neustart: Die Schaltfläche „Stellio neu starten“ startet die App unter Windows, macOS und AppImage jetzt wirklich neu, statt sie nur zu schließen. Auf Servern (systemd, Docker) ändert sich nichts

✓ Plugins: Ein Plugin kann eine Dokumentationsseite angeben (Feld „homepage“ in plugin.json); die Karte des installierten Plugins zeigt dann eine Schaltfläche „Docs“, auch wenn es nicht offiziell ist (SVG to 3D)

✓ Netzwerk: Ist eine Netzwerkquelle nicht verfügbar (NAS aus, Laptop nicht zu Hause), blockiert Stellio nicht mehr: Die Hintergrundanalyse überspringt ihre Dateien, der Server wird pausiert und eine Warnung „Die Quelle „Name“ ist nicht verfügbar“ erscheint

✓ README: Snapmaker Orca zu den unterstützten Slicern und Snapmaker U1 zu den Klipper-Druckern hinzugefügt

✓ Dokumentation: Die Seite des Plugins SVG to 3D wurde zur Dokumentation der Katalog-Plugins hinzugefügt (8 Sprachen)

✓ Plugin SVG to 3D 1.0.2: Umwandlung eines Bildes (PNG, JPG, WebP, BMP, GIF) in SVG mit Live-Vorschau; Schlüsselanhänger: Ring an beliebiger Stelle (per Klick auf die Vorschau oder mit Schaltflächen); Unterlage mit einstellbarer Dicke unter der Zeichnung

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Seguridad (importante para servidores): la actualización queda protegida. Solo la cuenta propietaria del servidor puede iniciarla, la dirección de descarga la elige Stellio (nunca el navegador), el archivo se guarda en una carpeta privada, con tamaño limitado, y su huella se vuelve a verificar justo antes de instalar. Una cuenta normal ya no puede hacer instalar un archivo a su elección

✓ Seguridad: en la edición servidor, las inscripciones se cierran en cuanto existe una cuenta. Para aceptar nuevas inscripciones, inicie Stellio con STELLIO_ALLOW_REGISTRATION=1. Las cuentas existentes y los invitados no cambian; la aplicación de escritorio no cambia

✓ Seguridad: extracción de archivos reforzada. Se rechazan ahora un archivo de más de 8 GB descomprimido, una tasa de compresión anómala (bomba de descompresión) y las entradas especiales de TAR (dispositivos, FIFO)

✓ Seguridad: las contraseñas nuevas deben tener al menos 10 caracteres (antes 8). Las contraseñas existentes siguen funcionando

✓ Cuentas: la cuenta propietaria (la primera creada) dispone de una sección «Cuentas» en Ajustes para añadir cuentas, incluso cuando las inscripciones están cerradas en la edición servidor. Cada cuenta tiene su propia biblioteca, impresoras y ajustes; se muestra una sola vez un código de recuperación. Crear una cuenta activa automáticamente el plugin Administración. En su primer inicio de sesión, la persona debe elegir una nueva contraseña y recibe un nuevo código de recuperación

✓ Seguridad: las rutas se comprueban con más rigor. Ahora se rechaza una ruta de red que contenga «..», una ruta con carácter nulo o (en Linux) una combinación de mayúsculas y minúsculas distinta de la de la fuente. Los enlaces simbólicos que salían de una fuente ya se rechazaban

✓ Seguridad: ya se puede probar una CSP estricta sin romper nada. Con STELLIO_CSP_REPORT_ONLY=1 el navegador informa (en el registro, 30 por minuto como máximo) de lo que bloquearía una política sin «unsafe-inline»; la política actual no cambia

✓ Dependencias: nuevo archivo constraints.txt (versiones exactas probadas con Python 3.11), auditoría semanal de vulnerabilidades (pip-audit), propuestas de actualización de Dependabot y una SBOM CycloneDX adjunta a cada versión

✓ Reinicio: el botón «Reiniciar Stellio» ahora relanza de verdad la aplicación en Windows, macOS y AppImage en lugar de cerrarla sin más. En servidores (systemd, Docker) no cambia nada

✓ Plugins: un plugin puede declarar una página de documentación (campo «homepage» de plugin.json); la tarjeta del plugin instalado muestra entonces un botón «Docs», aunque no sea oficial (SVG to 3D)

✓ Red: si una fuente de red no está disponible (NAS apagado, portátil fuera de casa), Stellio ya no se bloquea: el análisis en segundo plano omite sus archivos, el servidor se pausa y se muestra el aviso «La fuente «nombre» no está disponible»

✓ README: Snapmaker Orca añadido a los slicers compatibles y Snapmaker U1 a las impresoras Klipper

✓ Documentación: la página del plugin SVG to 3D se añade a la documentación de los plugins del catálogo (8 idiomas)

✓ Plugin SVG to 3D 1.0.2: conversión de una imagen (PNG, JPG, WebP, BMP, GIF) a SVG con vista previa en directo; llaveros: anilla colocada donde se quiera (con un clic en la vista previa o con botones); base de grosor ajustable bajo el dibujo

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Segurança (importante para servidores): a atualização fica protegida. Só a conta proprietária do servidor a pode iniciar, o endereço de transferência é escolhido pelo Stellio (nunca pelo navegador), o ficheiro fica numa pasta privada, com tamanho limitado, e a sua impressão digital é verificada de novo mesmo antes da instalação. Uma conta normal já não pode mandar instalar um ficheiro à sua escolha

✓ Segurança: na edição servidor, as inscrições fecham assim que existe uma conta. Para aceitar novas inscrições, inicie o Stellio com STELLIO_ALLOW_REGISTRATION=1. As contas existentes e os convidados não mudam; a aplicação de ambiente de trabalho não muda

✓ Segurança: extração de arquivos reforçada. Passam a ser recusados um ficheiro com mais de 8 GB descomprimido, uma taxa de compressão anormal (bomba de descompressão) e as entradas especiais de TAR (dispositivos, FIFO)

✓ Segurança: as novas palavras-passe devem ter pelo menos 10 carateres (antes 8). As palavras-passe existentes continuam a funcionar

✓ Contas: a conta proprietária (a primeira criada) tem uma secção «Contas» nas Definições para adicionar contas, mesmo quando as inscrições estão fechadas na edição servidor. Cada conta tem a sua própria biblioteca, impressoras e definições; é mostrado uma só vez um código de recuperação. Criar uma conta ativa automaticamente o plugin Administração. No primeiro início de sessão, a pessoa tem de escolher uma nova palavra-passe e recebe um novo código de recuperação

✓ Segurança: os caminhos são verificados com mais rigor. Um caminho de rede com «..», um caminho com caráter nulo ou (em Linux) uma capitalização diferente da da fonte são agora recusados. As ligações simbólicas que saíam de uma fonte já eram recusadas

✓ Segurança: já é possível testar uma CSP estrita sem estragar nada. Com STELLIO_CSP_REPORT_ONLY=1, o navegador comunica (no registo, no máximo 30 por minuto) o que uma política sem «unsafe-inline» bloquearia; a política atual não muda

✓ Dependências: novo ficheiro constraints.txt (versões exatas testadas com Python 3.11), auditoria semanal de vulnerabilidades (pip-audit), propostas de atualização do Dependabot e uma SBOM CycloneDX anexada a cada versão

✓ Reinício: o botão «Reiniciar o Stellio» relança agora mesmo a aplicação em Windows, macOS e AppImage, em vez de a fechar. Nos servidores (systemd, Docker) nada muda

✓ Plugins: um plugin pode declarar uma página de documentação (campo «homepage» do plugin.json); o cartão do plugin instalado mostra então um botão «Docs», mesmo que não seja oficial (SVG to 3D)

✓ Rede: se uma fonte de rede não estiver disponível (NAS desligado, portátil fora de casa), o Stellio já não bloqueia: a análise em segundo plano ignora os seus ficheiros, o servidor é posto em pausa e é mostrado o aviso «A fonte «nome» não está disponível»

✓ README: Snapmaker Orca adicionado aos slicers suportados e Snapmaker U1 às impressoras Klipper

✓ Documentação: a página do plugin SVG to 3D foi adicionada à documentação dos plugins do catálogo (8 idiomas)

✓ Plugin SVG to 3D 1.0.2: conversão de uma imagem (PNG, JPG, WebP, BMP, GIF) em SVG com pré-visualização em direto; porta-chaves: argola colocada onde quiser (com um clique na pré-visualização ou com botões); base de espessura ajustável sob o desenho

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Sicurezza (importante per i server): l'aggiornamento è protetto. Solo l'account proprietario del server può avviarlo, l'indirizzo di download è scelto da Stellio (mai dal browser), il file è conservato in una cartella privata, con dimensione limitata, e la sua impronta viene ricontrollata subito prima dell'installazione. Un account normale non può più far installare un file a sua scelta

✓ Sicurezza: nell'edizione server le registrazioni si chiudono appena esiste un account. Per accettare nuove registrazioni, avvia Stellio con STELLIO_ALLOW_REGISTRATION=1. Gli account esistenti e gli ospiti non cambiano; l'app desktop non cambia

✓ Sicurezza: estrazione degli archivi rafforzata. Vengono ora rifiutati un file di oltre 8 GB decompresso, un rapporto di compressione anomalo (bomba di decompressione) e le voci speciali TAR (dispositivi, FIFO)

✓ Sicurezza: le nuove password devono avere almeno 10 caratteri (prima 8). Le password esistenti continuano a funzionare

✓ Account: l'account proprietario (il primo creato) dispone di una sezione «Account» nelle Impostazioni per aggiungere account, anche quando le registrazioni sono chiuse nell'edizione server. Ogni account ha la propria libreria, stampanti e impostazioni; un codice di recupero viene mostrato una sola volta. Creare un account attiva automaticamente il plugin Amministrazione. Al primo accesso la persona deve scegliere una nuova password e riceve un nuovo codice di recupero

✓ Sicurezza: i percorsi sono verificati più rigorosamente. Un percorso di rete con «..», un percorso con carattere nullo o (su Linux) maiuscole/minuscole diverse da quelle della fonte vengono ora rifiutati. I collegamenti simbolici che uscivano da una fonte erano già rifiutati

✓ Sicurezza: ora si può provare una CSP rigorosa senza rompere nulla. Con STELLIO_CSP_REPORT_ONLY=1 il browser segnala (nel registro, al massimo 30 al minuto) ciò che una politica senza «unsafe-inline» bloccherebbe; la politica attuale non cambia

✓ Dipendenze: nuovo file constraints.txt (versioni esatte testate con Python 3.11), audit settimanale delle vulnerabilità (pip-audit), proposte di aggiornamento di Dependabot e una SBOM CycloneDX allegata a ogni release

✓ Riavvio: il pulsante «Riavvia Stellio» ora riavvia davvero l'app su Windows, macOS e AppImage invece di chiuderla soltanto. Sui server (systemd, Docker) non cambia nulla

✓ Plugin: un plugin può dichiarare una pagina di documentazione (campo «homepage» di plugin.json); la scheda del plugin installato mostra allora un pulsante «Docs», anche se non è ufficiale (SVG to 3D)

✓ Rete: se una sorgente di rete non è disponibile (NAS spento, portatile fuori casa), Stellio non si blocca più: l'analisi in background salta i suoi file, il server viene messo in pausa e compare l'avviso «La sorgente «nome» non è disponibile»

✓ README: Snapmaker Orca aggiunto agli slicer supportati e Snapmaker U1 alle stampanti Klipper

✓ Documentazione: la pagina del plugin SVG to 3D è aggiunta alla documentazione dei plugin del catalogo (8 lingue)

✓ Plugin SVG to 3D 1.0.2: conversione di un'immagine (PNG, JPG, WebP, BMP, GIF) in SVG con anteprima dal vivo; portachiavi: anello posizionato dove si vuole (con un clic sull'anteprima o con i pulsanti); fondo di spessore regolabile sotto il disegno

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 安全（对服务器很重要）：更新已被锁定。只有服务器的所有者账户才能启动更新，下载地址由 Stellio 选择（绝不由浏览器提供），文件保存在私有文件夹中并限制大小，安装前会再次校验其哈希值。普通账户不能再让服务器安装任意文件

✓ 安全：在服务器版中，只要已有账户，注册即关闭。若要接受新的注册，请使用 STELLIO_ALLOW_REGISTRATION=1 启动 Stellio。现有账户和访客不受影响；桌面应用没有变化

✓ 安全：加强了压缩包解压。解压后超过 8 GB 的文件、异常的压缩比（解压炸弹）以及 TAR 的特殊条目（设备、FIFO）现在会被拒绝

✓ 安全：新密码至少需要 10 个字符（以前为 8 个）。现有密码仍可使用

✓ 账户：所有者账户（最先创建的账户）在“设置”中拥有“账户”部分，可添加账户，即使服务器版已关闭注册。每个账户都有自己的库、打印机和设置；恢复码只显示一次。创建账户会自动启用“管理”插件。首次登录时，对方必须设置新密码，并会获得新的恢复码

✓ 安全：路径检查更严格。包含“..”的网络路径、含空字符的路径，或（在 Linux 上）大小写与来源不同的路径现在会被拒绝。指向来源之外的符号链接此前已被拒绝

✓ 安全：现在可以在不破坏任何功能的情况下试用严格的 CSP。设置 STELLIO_CSP_REPORT_ONLY=1 后，浏览器会将不含“unsafe-inline”的策略会阻止的内容报告到日志（每分钟最多 30 条）；当前策略不变

✓ 依赖：新增 constraints.txt 文件（经 Python 3.11 测试的精确版本）、每周漏洞审计（pip-audit）、Dependabot 更新建议，以及随每个版本附带的 CycloneDX SBOM

✓ 重启：“重启 Stellio”按钮现在会在 Windows、macOS 和 AppImage 上真正重新启动应用，而不是只关闭。服务器（systemd、Docker）上没有变化

✓ 插件：插件可以声明文档页面（plugin.json 的“homepage”字段）；已安装插件的卡片随即显示“Docs”按钮，即使它不是官方插件（SVG to 3D）

✓ 网络：当网络来源不可用时（NAS 关机、笔记本不在家），Stellio 不再卡住：后台分析会跳过其文件，服务器被暂停，并显示“来源“名称”不可用”的警告

✓ README：在支持的切片软件中加入 Snapmaker Orca，并在 Klipper 打印机中加入 Snapmaker U1

✓ 文档：SVG to 3D 插件页面已加入目录插件文档（8 种语言）

✓ SVG to 3D 插件 1.0.2：将图片（PNG、JPG、WebP、BMP、GIF）转换为 SVG 并实时预览；钥匙扣：可把挂环放在任意位置（点击预览或使用按钮）；可在图案下方添加厚度可调的底板

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ セキュリティ（サーバーでは重要）：アップデートを保護しました。開始できるのはサーバーの所有者アカウントのみで、ダウンロード先は Stellio が決め（ブラウザからは指定不可）、ファイルは専用フォルダに保存されてサイズ制限があり、インストール直前にハッシュを再確認します。一般アカウントが任意のファイルをインストールさせることはできなくなりました

✓ セキュリティ：サーバー版では、アカウントが1つでも存在すると新規登録を閉じます。新規登録を受け付けるには STELLIO_ALLOW_REGISTRATION=1 で Stellio を起動してください。既存アカウントとゲストは変わらず、デスクトップアプリにも変更はありません

✓ セキュリティ：アーカイブの展開を強化しました。展開後 8 GB を超えるファイル、異常な圧縮率（解凍爆弾）、TAR の特殊エントリ（デバイス、FIFO）は拒否されます

✓ セキュリティ：新しいパスワードは 10 文字以上が必要です（以前は 8 文字）。既存のパスワードはそのまま使えます

✓ アカウント：所有者アカウント（最初に作成したアカウント）は、サーバー版で新規登録が閉じていても、設定の「アカウント」セクションからアカウントを追加できます。各アカウントには専用のライブラリ、プリンター、設定があり、リカバリーコードは一度だけ表示されます。アカウントを作成すると「管理」プラグインが自動的に有効になります。初回ログイン時に本人が新しいパスワードを設定し、新しいリカバリーコードが発行されます

✓ セキュリティ：パスの検査を厳格化しました。「..」を含むネットワークパス、ヌル文字を含むパス、（Linux では）ソースと大文字小文字が異なるパスは拒否されます。ソース外へ出るシンボリックリンクは以前から拒否されていました

✓ セキュリティ：厳格な CSP を何も壊さずに試せます。STELLIO_CSP_REPORT_ONLY=1 を設定すると、「unsafe-inline」なしのポリシーがブロックする内容をブラウザがログに報告します（1 分あたり最大 30 件）。現在のポリシーは変わりません

✓ 依存関係：新しい constraints.txt ファイル（Python 3.11 でテスト済みの正確なバージョン）、毎週の脆弱性監査（pip-audit）、Dependabot による更新提案、各リリースに添付される CycloneDX SBOM

✓ 再起動：「Stellio を再起動」ボタンが、Windows・macOS・AppImage で単に閉じるのではなく実際にアプリを再起動するようになりました。サーバー（systemd、Docker）では変更ありません

✓ プラグイン：プラグインはドキュメントページを宣言できます（plugin.json の「homepage」フィールド）。インストール済みプラグインのカードに、公式でなくても「Docs」ボタンが表示されます（SVG to 3D）

✓ ネットワーク：ネットワークソースが利用できない場合（NAS の電源オフ、自宅外のノートPC）でも Stellio が固まらなくなりました。バックグラウンド解析はそのファイルを飛ばし、サーバーは一時停止され、「ソース「名前」は利用できません」という警告が表示されます

✓ README：対応スライサーに Snapmaker Orca、Klipper プリンターに Snapmaker U1 を追加

✓ ドキュメント：SVG to 3D プラグインのページをカタログプラグインのドキュメントに追加（8 言語）

✓ SVG to 3D プラグイン 1.0.2：画像（PNG、JPG、WebP、BMP、GIF）を SVG に変換しライブプレビュー。キーホルダー：好きな位置にリングを配置（プレビューをクリックまたはボタン）。図柄の下に厚さを調整できる土台を追加

</details>

## Stellio v1.3.7
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Bibliothèque : le bouton « Afficher » (Mes likes, tableau de bord, historiques…) retrouve maintenant n'importe quel fichier, même quand il se trouve loin dans une grosse bibliothèque. Avant, seuls les ~1000 premiers fichiers affichés étaient trouvés ; les autres ouvraient la bibliothèque sans montrer le fichier

✓ Elegoo Centauri Carbon 2 : la caméra s'affiche enfin (flux MJPEG de l'imprimante, port 8080) dans la page Imprimantes et le tableau de bord, au lieu de rester noire. Une adresse de caméra personnalisée reste possible

✓ Plugins : plus de double redémarrage. L'installation d'un nouveau plugin ne redémarre plus Stellio, et son activation le charge tout de suite. Un redémarrage n'est demandé que pour mettre à jour un plugin déjà chargé

✓ Plugins : le bouton « Catalogue » reste tout en haut du menu Plugins et reste visible quand on fait défiler la liste, même avec un ordre de menu personnalisé

✓ Bibliothèque (NAS, Linux) : l'analyse d'un dossier ignore maintenant les fichiers macOS ._*, les dossiers cachés et les dossiers système de Synology (@eaDir, #recycle, #snapshot). Fini les faux modèles, les erreurs de chargement répétées et les doublons venant de la corbeille (merci à Xavier06fr pour le diagnostic)

✓ Bibliothèque SVG : Stellio reconnaît maintenant les fichiers .svg des sources (dossiers, partages réseau, fichiers ajoutés un par un) dans une bibliothèque à part, sans les mélanger aux modèles 3D. Elle n'apparaît dans le menu que si le plugin SVG to 3D est installé et activé et qu'il y a au moins un SVG. Grille d'aperçus avec recherche, filtre par dossier et étiquette, favoris, étiquettes, renommage, suppression (corbeille) et bouton « Ouvrir dans SVG to 3D »

✓ SVG to 3D 1.0.1 : bouton « Choisir dans la bibliothèque SVG » dans le plugin, et ouverture directe d'un SVG depuis la bibliothèque SVG

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Library: the “Show” button (My likes, dashboard, histories…) now finds any file, even one far down a large library. Before, only the first ~1000 displayed files were found; the others opened the library without showing the file

✓ Elegoo Centauri Carbon 2: the camera now shows up (the printer's MJPEG stream on port 8080) on the Printers page and dashboard instead of staying black. A custom camera address is still possible

✓ Plugins: no more double restart. Installing a new plugin no longer restarts Stellio, and enabling it loads it right away. A restart is only requested to update a plugin that is already loaded

✓ Plugins: the “Catalogue” button stays at the very top of the Plugins menu and remains visible while scrolling the list, even with a custom menu order

✓ Library (NAS, Linux): folder scanning now ignores macOS ._* files, hidden folders and Synology system folders (@eaDir, #recycle, #snapshot). No more fake models, repeated load errors or duplicates from the recycle bin (thanks to Xavier06fr for the diagnosis)

✓ SVG library: Stellio now recognizes the .svg files of your sources (folders, network shares, single files) in a separate library, never mixed with 3D models. It only shows in the menu when the SVG to 3D plugin is installed and enabled and there is at least one SVG. Preview grid with search, folder and tag filters, favorites, tags, rename, delete (trash) and an “Open in SVG to 3D” button

✓ SVG to 3D 1.0.1: “Choose from the SVG library” button in the plugin, and direct opening of an SVG from the SVG library

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Bibliothek: Die Schaltfläche „Anzeigen“ (Meine Likes, Dashboard, Verläufe …) findet jetzt jede Datei, auch weit hinten in einer großen Bibliothek. Zuvor wurden nur die ersten ~1000 angezeigten Dateien gefunden; bei den übrigen öffnete sich die Bibliothek, ohne die Datei zu zeigen

✓ Elegoo Centauri Carbon 2: Die Kamera wird jetzt angezeigt (MJPEG-Stream des Druckers auf Port 8080) – auf der Druckerseite und im Dashboard statt schwarz zu bleiben. Eine eigene Kameraadresse bleibt möglich

✓ Plugins: kein doppelter Neustart mehr. Beim Installieren eines neuen Plugins wird Stellio nicht mehr neu gestartet, und beim Aktivieren wird es sofort geladen. Ein Neustart wird nur noch für die Aktualisierung eines bereits geladenen Plugins verlangt

✓ Plugins: Die Schaltfläche „Katalog“ bleibt ganz oben im Plugins-Menü und beim Scrollen der Liste sichtbar, auch mit eigener Menüreihenfolge

✓ Bibliothek (NAS, Linux): Das Scannen von Ordnern ignoriert jetzt macOS-Dateien ._*, versteckte Ordner und Synology-Systemordner (@eaDir, #recycle, #snapshot). Keine falschen Modelle, wiederholten Ladefehler oder Duplikate aus dem Papierkorb mehr (danke an Xavier06fr für die Diagnose)

✓ SVG-Bibliothek: Stellio erkennt jetzt die .svg-Dateien Ihrer Quellen (Ordner, Netzwerkfreigaben, einzelne Dateien) in einer eigenen Bibliothek, getrennt von den 3D-Modellen. Sie erscheint im Menü nur, wenn das Plugin SVG to 3D installiert und aktiviert ist und mindestens eine SVG vorhanden ist. Vorschau-Raster mit Suche, Ordner- und Tag-Filter, Favoriten, Tags, Umbenennen, Löschen (Papierkorb) und der Schaltfläche „In SVG to 3D öffnen“

✓ SVG to 3D 1.0.1: Schaltfläche „Aus der SVG-Bibliothek wählen“ im Plugin und direktes Öffnen einer SVG aus der SVG-Bibliothek

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Biblioteca: el botón « Mostrar » (Mis likes, panel, historiales…) ahora encuentra cualquier archivo, incluso lejos en una biblioteca grande. Antes solo se encontraban los ~1000 primeros archivos mostrados; los demás abrían la biblioteca sin mostrar el archivo

✓ Elegoo Centauri Carbon 2: la cámara por fin se muestra (flujo MJPEG de la impresora, puerto 8080) en la página de impresoras y en el panel, en lugar de quedarse negra. Sigue siendo posible una dirección de cámara personalizada

✓ Plugins: se acabó el doble reinicio. Instalar un plugin nuevo ya no reinicia Stellio y al activarlo se carga de inmediato. Solo se pide reiniciar para actualizar un plugin que ya está cargado

✓ Plugins: el botón « Catálogo » se queda arriba del todo en el menú Plugins y sigue visible al desplazar la lista, incluso con un orden de menú personalizado

✓ Biblioteca (NAS, Linux): el análisis de carpetas ahora ignora los archivos ._* de macOS, las carpetas ocultas y las carpetas del sistema de Synology (@eaDir, #recycle, #snapshot). Se acabaron los modelos falsos, los errores de carga repetidos y los duplicados de la papelera (gracias a Xavier06fr por el diagnóstico)

✓ Biblioteca SVG: Stellio reconoce ahora los archivos .svg de sus fuentes (carpetas, recursos de red, archivos sueltos) en una biblioteca aparte, sin mezclarlos con los modelos 3D. Solo aparece en el menú si el plugin SVG to 3D está instalado y activado y hay al menos un SVG. Cuadrícula de vistas previas con búsqueda, filtros por carpeta y etiqueta, favoritos, etiquetas, renombrar, eliminar (papelera) y botón « Abrir en SVG to 3D »

✓ SVG to 3D 1.0.1: botón « Elegir en la biblioteca SVG » en el plugin y apertura directa de un SVG desde la biblioteca SVG

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Biblioteca: o botão « Mostrar » (Meus likes, painel, históricos…) agora encontra qualquer ficheiro, mesmo muito abaixo numa biblioteca grande. Antes só os ~1000 primeiros ficheiros apresentados eram encontrados; os outros abriam a biblioteca sem mostrar o ficheiro

✓ Elegoo Centauri Carbon 2: a câmara passa finalmente a aparecer (fluxo MJPEG da impressora, porta 8080) na página de impressoras e no painel, em vez de ficar preta. Continua possível um endereço de câmara personalizado

✓ Plugins: acabou o reinício duplo. Instalar um plugin novo já não reinicia o Stellio e, ao ativá-lo, ele é carregado de imediato. Só é pedido um reinício para atualizar um plugin que já está carregado

✓ Plugins: o botão « Catálogo » fica no topo do menu Plugins e permanece visível ao percorrer a lista, mesmo com uma ordem de menu personalizada

✓ Biblioteca (NAS, Linux): a análise de pastas agora ignora os ficheiros ._* do macOS, as pastas ocultas e as pastas de sistema da Synology (@eaDir, #recycle, #snapshot). Chega de modelos falsos, erros de carregamento repetidos e duplicados vindos da reciclagem (obrigado a Xavier06fr pelo diagnóstico)

✓ Biblioteca SVG: o Stellio reconhece agora os ficheiros .svg das suas fontes (pastas, partilhas de rede, ficheiros avulso) numa biblioteca à parte, sem os misturar com os modelos 3D. Só aparece no menu se o plugin SVG to 3D estiver instalado e ativado e houver pelo menos um SVG. Grelha de pré-visualizações com pesquisa, filtros por pasta e etiqueta, favoritos, etiquetas, mudar o nome, eliminar (reciclagem) e botão « Abrir no SVG to 3D »

✓ SVG to 3D 1.0.1: botão « Escolher na biblioteca SVG » no plugin e abertura direta de um SVG a partir da biblioteca SVG

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Libreria: il pulsante « Mostra » (Miei like, dashboard, cronologie…) ora trova qualsiasi file, anche molto in basso in una libreria grande. Prima venivano trovati solo i primi ~1000 file mostrati; gli altri aprivano la libreria senza mostrare il file

✓ Elegoo Centauri Carbon 2: la camera ora viene mostrata (flusso MJPEG della stampante, porta 8080) nella pagina stampanti e nella dashboard invece di restare nera. Resta possibile un indirizzo camera personalizzato

✓ Plugin: niente più doppio riavvio. L'installazione di un nuovo plugin non riavvia più Stellio e l'attivazione lo carica subito. Il riavvio viene richiesto solo per aggiornare un plugin già caricato

✓ Plugin: il pulsante « Catalogo » resta in cima al menu Plugin e rimane visibile scorrendo l'elenco, anche con un ordine del menu personalizzato

✓ Libreria (NAS, Linux): la scansione delle cartelle ora ignora i file ._* di macOS, le cartelle nascoste e le cartelle di sistema Synology (@eaDir, #recycle, #snapshot). Basta falsi modelli, errori di caricamento ripetuti e duplicati dal cestino (grazie a Xavier06fr per la diagnosi)

✓ Libreria SVG: Stellio riconosce ora i file .svg delle fonti (cartelle, condivisioni di rete, file singoli) in una libreria separata, senza mescolarli ai modelli 3D. Compare nel menu solo se il plugin SVG to 3D è installato e attivo e c'è almeno un SVG. Griglia di anteprime con ricerca, filtri per cartella ed etichetta, preferiti, etichette, rinomina, eliminazione (cestino) e pulsante « Apri in SVG to 3D »

✓ SVG to 3D 1.0.1: pulsante « Scegli dalla libreria SVG » nel plugin e apertura diretta di un SVG dalla libreria SVG

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 资料库：“显示”按钮（我的点赞、仪表板、历史记录等）现在可以找到任何文件，即使它位于大型资料库的很靠后位置。此前只能找到最先显示的约 1000 个文件，其余文件只会打开资料库而不显示该文件

✓ Elegoo Centauri Carbon 2：摄像头现在可以在打印机页面和仪表板中显示（打印机 8080 端口的 MJPEG 视频流），不再一片漆黑。仍可使用自定义摄像头地址

✓ 插件：不再需要重启两次。安装新插件不再重启 Stellio，启用后立即加载。只有更新已加载的插件时才会要求重启

✓ 插件：「目录」按钮固定在插件菜单最上方，滚动列表时也始终可见，即使自定义了菜单顺序

✓ 资料库（NAS、Linux）：扫描文件夹时现在会忽略 macOS 的 ._* 文件、隐藏文件夹和群晖系统文件夹（@eaDir、#recycle、#snapshot）。不再出现虚假模型、重复的加载错误和回收站造成的重复项（感谢 Xavier06fr 的诊断）

✓ SVG 库：Stellio 现在会在独立的库中识别来源（文件夹、网络共享、单个文件）里的 .svg 文件，不与 3D 模型混在一起。只有在已安装并启用 SVG to 3D 插件且至少有一个 SVG 时，菜单中才会显示。提供预览网格、搜索、文件夹和标签筛选、收藏、标签、重命名、删除（回收站）以及“在 SVG to 3D 中打开”按钮

✓ SVG to 3D 1.0.1：插件新增“从 SVG 库选择”按钮，并可直接从 SVG 库打开 SVG

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ ライブラリ：「表示」ボタン（いいね、ダッシュボード、履歴など）が、大きなライブラリの奥にあるファイルも見つけられるようになりました。以前は最初に表示される約 1000 件しか見つからず、それ以外はライブラリが開くだけでファイルが表示されませんでした

✓ Elegoo Centauri Carbon 2：プリンターページとダッシュボードでカメラが表示されるようになりました（プリンターのポート 8080 の MJPEG ストリーム）。黒いままにはなりません。カスタムのカメラ URL も引き続き使えます

✓ プラグイン：再起動が2回必要だった問題を解消しました。新しいプラグインのインストールで Stellio は再起動せず、有効にするとすぐに読み込まれます。再起動が必要なのは、読み込み済みプラグインの更新時だけです

✓ プラグイン：「カタログ」ボタンはプラグインメニューの最上部に固定され、一覧をスクロールしても表示されたままです（メニューの並び順をカスタマイズしていても同様）

✓ ライブラリ（NAS、Linux）：フォルダのスキャンで、macOS の ._* ファイル、隠しフォルダ、Synology のシステムフォルダ（@eaDir、#recycle、#snapshot）を無視するようにしました。偽のモデル、繰り返しの読み込みエラー、ゴミ箱による重複がなくなります（診断してくれた Xavier06fr さんに感謝）

✓ SVG ライブラリ：ソース（フォルダ、ネットワーク共有、個別ファイル）にある .svg ファイルを、3D モデルとは別のライブラリとして認識するようになりました。SVG to 3D プラグインがインストール・有効化されていて、SVG が1つ以上あるときだけメニューに表示されます。プレビューグリッド、検索、フォルダ・タグの絞り込み、お気に入り、タグ、名前変更、削除（ゴミ箱）、「SVG to 3D で開く」ボタンに対応

✓ SVG to 3D 1.0.1：プラグインに「SVG ライブラリから選択」ボタンを追加し、SVG ライブラリから直接開けるようにしました

</details>

## Stellio v1.3.6
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Suggestions & bugs : vous pouvez maintenant répondre depuis Stellio aux réponses de l'équipe sur vos demandes. Un champ « Répondre » apparaît dans le détail de la demande ; votre message est publié sur l'issue GitHub (repéré par le badge « Vous ») sans compte GitHub nécessaire. Nécessite le relais d'envoi à jour

✓ Mise à jour LXC / Linux : si des fichiers du dossier de Stellio n'appartiennent pas à l'utilisateur « stellio » (par exemple après une manipulation en root), la mise à jour corrige maintenant les droits elle-même au lieu d'échouer avec des « Permission denied » et de laisser une installation à moitié mise à jour

✓ Mises à jour sécurisées sur toutes les versions : avant de mettre à jour, Stellio sauvegarde les fichiers qu'il va remplacer et la base de données ; il vérifie ensuite que la nouvelle version démarre et répond. Si elle échoue (copie incomplète, code invalide, démarrages en boucle, plus de réponse), la version précédente et les données sont restaurées automatiquement et un message explique la cause. Si tout s'est bien passé, la sauvegarde est supprimée. Le script Linux / LXC fait de même et renvoie le code 3 quand il a dû revenir en arrière

✓ Bouton Timelapse masqué quand le plugin Timelapse est inactif : plus de fenêtre « Erreur de connexion » inutile sur la page Imprimantes (l'option du formulaire d'imprimante est masquée aussi)

✓ Linux / Raspberry Pi : les miniatures dont le rendu dépasse le délai ne peuvent plus figer le serveur à 100 % CPU. Tous les fichiers passent maintenant par le rendu isolé (un processus qu'on peut vraiment arrêter) au lieu d'un thread abandonné ; en cas d'échec la miniature est simplement abandonnée. Désactivable avec STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Suggestions & bugs: you can now reply from Stellio to the team's answers on your requests. A “Reply” field appears in the request details; your message is posted on the GitHub issue (marked with a “You” badge) with no GitHub account needed. Requires the up-to-date sending relay

✓ LXC / Linux update: if files in Stellio's folder are not owned by the “stellio” user (for example after a manual operation as root), the update now fixes the permissions itself instead of failing with “Permission denied” errors and leaving a half-updated install

✓ Safer updates on every version: before updating, Stellio backs up the files it will replace and the database; it then checks that the new version starts and answers. If it fails (incomplete copy, invalid code, boot loop, no response), the previous version and your data are restored automatically and a message explains the cause. When everything goes well, the backup is deleted. The Linux / LXC script does the same and returns exit code 3 when it had to roll back

✓ Timelapse button hidden when the Timelapse plugin is inactive: no more useless “Connection error” window on the Printers page (the printer form option is hidden too)

✓ Linux / Raspberry Pi: thumbnails whose rendering exceeds the time limit can no longer freeze the server at 100% CPU. Every file now goes through isolated rendering (a process that can really be stopped) instead of an abandoned thread; on failure the thumbnail is simply skipped. Can be disabled with STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Vorschläge & Bugs: Sie können jetzt direkt in Stellio auf die Antworten des Teams zu Ihren Anfragen antworten. In den Details der Anfrage erscheint ein Feld „Antworten“; Ihre Nachricht wird im GitHub-Issue veröffentlicht (mit dem Abzeichen „Sie“), ganz ohne GitHub-Konto. Erfordert das aktualisierte Sende-Relay

✓ LXC-/Linux-Update: Gehören Dateien im Stellio-Ordner nicht dem Benutzer „stellio“ (z. B. nach einer manuellen Aktion als root), korrigiert das Update die Rechte jetzt selbst, statt mit „Permission denied“ zu scheitern und eine halb aktualisierte Installation zu hinterlassen

✓ Sicherere Updates in allen Versionen: Vor dem Update sichert Stellio die zu ersetzenden Dateien und die Datenbank; danach prüft es, ob die neue Version startet und antwortet. Schlägt das fehl (unvollständiges Kopieren, ungültiger Code, Startschleife, keine Antwort), werden die vorherige Version und Ihre Daten automatisch wiederhergestellt und eine Meldung erklärt die Ursache. Läuft alles gut, wird die Sicherung gelöscht. Das Linux-/LXC-Skript verfährt genauso und gibt Exit-Code 3 zurück, wenn es zurückrollen musste

✓ Timelapse-Schaltfläche ausgeblendet, wenn das Timelapse-Plugin inaktiv ist: kein unnötiges Fenster „Verbindungsfehler“ mehr auf der Druckerseite (die Option im Druckerformular wird ebenfalls ausgeblendet)

✓ Linux / Raspberry Pi: Vorschaubilder, deren Rendering das Zeitlimit überschreitet, können den Server nicht mehr bei 100 % CPU einfrieren. Alle Dateien laufen nun über das isolierte Rendering (ein Prozess, der wirklich beendet werden kann) statt über einen verwaisten Thread; bei Fehlern wird das Vorschaubild einfach übersprungen. Abschaltbar mit STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Sugerencias y errores: ahora puedes responder desde Stellio a las respuestas del equipo en tus solicitudes. Aparece un campo «Responder» en el detalle de la solicitud; tu mensaje se publica en la issue de GitHub (marcado con la insignia «Tú») sin necesidad de cuenta de GitHub. Requiere el relé de envío actualizado

✓ Actualización LXC / Linux: si hay archivos de la carpeta de Stellio que no pertenecen al usuario «stellio» (por ejemplo tras una manipulación como root), la actualización corrige ahora los permisos por sí misma en lugar de fallar con «Permission denied» y dejar una instalación a medio actualizar

✓ Actualizaciones más seguras en todas las versiones: antes de actualizar, Stellio guarda los archivos que va a reemplazar y la base de datos; después comprueba que la nueva versión arranca y responde. Si falla (copia incompleta, código inválido, arranques en bucle, sin respuesta), se restauran automáticamente la versión anterior y tus datos y un mensaje explica la causa. Si todo va bien, la copia de seguridad se elimina. El script Linux / LXC hace lo mismo y devuelve el código 3 cuando ha tenido que volver atrás

✓ Botón Timelapse oculto cuando el plugin Timelapse está inactivo: se acabó la ventana inútil « Error de conexión » en la página de impresoras (la opción del formulario de impresora también se oculta)

✓ Linux / Raspberry Pi: las miniaturas cuyo renderizado supera el tiempo límite ya no pueden bloquear el servidor al 100 % de CPU. Todos los archivos pasan ahora por el renderizado aislado (un proceso que sí se puede detener) en lugar de un hilo abandonado; si falla, la miniatura se omite. Se puede desactivar con STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Sugestões e bugs: agora pode responder a partir do Stellio às respostas da equipe nos seus pedidos. Surge um campo «Responder» nos detalhes do pedido; a sua mensagem é publicada na issue do GitHub (marcada com o selo «Você») sem precisar de conta no GitHub. Requer o relé de envio atualizado

✓ Atualização LXC / Linux: se arquivos da pasta do Stellio não pertencerem ao usuário «stellio» (por exemplo após uma manipulação como root), a atualização agora corrige as permissões sozinha em vez de falhar com «Permission denied» e deixar uma instalação meio atualizada

✓ Atualizações mais seguras em todas as versões: antes de atualizar, o Stellio guarda os arquivos que vai substituir e a base de dados; depois verifica se a nova versão inicia e responde. Se falhar (cópia incompleta, código inválido, arranques em ciclo, sem resposta), a versão anterior e os seus dados são restaurados automaticamente e uma mensagem explica a causa. Se tudo correr bem, a cópia de segurança é apagada. O script Linux / LXC faz o mesmo e devolve o código 3 quando teve de voltar atrás

✓ Botão Timelapse oculto quando o plugin Timelapse está inativo: acabou a janela inútil « Erro de ligação » na página de impressoras (a opção do formulário de impressora também fica oculta)

✓ Linux / Raspberry Pi: as miniaturas cujo renderizado excede o tempo limite já não podem bloquear o servidor a 100 % de CPU. Todos os ficheiros passam agora pelo renderizado isolado (um processo que pode mesmo ser parado) em vez de uma thread abandonada; se falhar, a miniatura é simplesmente ignorada. Pode ser desativado com STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Suggerimenti e bug: ora puoi rispondere da Stellio alle risposte del team sulle tue richieste. Nel dettaglio della richiesta compare un campo «Rispondi»; il tuo messaggio viene pubblicato sulla issue GitHub (con il badge «Tu») senza bisogno di un account GitHub. Richiede il relay di invio aggiornato

✓ Aggiornamento LXC / Linux: se dei file della cartella di Stellio non appartengono all'utente «stellio» (ad esempio dopo un intervento come root), l'aggiornamento ora corregge da solo i permessi invece di fallire con «Permission denied» lasciando un'installazione aggiornata a metà

✓ Aggiornamenti più sicuri su tutte le versioni: prima di aggiornare, Stellio salva i file che sostituirà e il database; poi verifica che la nuova versione si avvii e risponda. Se fallisce (copia incompleta, codice non valido, avvii in ciclo, nessuna risposta), la versione precedente e i tuoi dati vengono ripristinati automaticamente e un messaggio spiega la causa. Se tutto va bene, il backup viene eliminato. Lo script Linux / LXC fa lo stesso e restituisce il codice 3 quando ha dovuto tornare indietro

✓ Pulsante Timelapse nascosto quando il plugin Timelapse è inattivo: niente più finestra inutile « Errore di connessione » nella pagina stampanti (anche l'opzione del modulo stampante è nascosta)

✓ Linux / Raspberry Pi: le miniature il cui rendering supera il tempo limite non possono più bloccare il server al 100 % di CPU. Ora tutti i file passano dal rendering isolato (un processo che si può davvero terminare) invece di un thread abbandonato; in caso di errore la miniatura viene semplicemente saltata. Disattivabile con STELLIO_THUMB_ISOLATE_ALL=0

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 建议与错误：现在可以直接在 Stellio 中回复团队对你请求的答复。请求详情中会出现“回复”输入框；你的消息会发布到 GitHub issue 上（带有“你”的标记），无需 GitHub 账号。需要更新后的发送中继

✓ LXC / Linux 更新：如果 Stellio 文件夹中的文件不属于“stellio”用户（例如以 root 手动操作之后），更新现在会自动修正权限，而不是因“Permission denied”失败并留下更新到一半的安装

✓ 所有版本的更新更安全：更新前，Stellio 会备份将被替换的文件和数据库，然后检查新版本是否能启动并响应。若失败（复制不完整、代码无效、反复启动失败、无响应），会自动恢复上一个版本和你的数据，并用消息说明原因。一切顺利时，备份会被删除。Linux / LXC 脚本同样如此，并在回滚时返回退出代码 3

✓ Timelapse 插件未启用时隐藏“延时摄影”按钮：打印机页面不再弹出无用的“连接错误”窗口（打印机表单中的相关选项也一并隐藏）

✓ Linux / 树莓派：缩略图渲染超时后不再会让服务器 CPU 占用 100% 而卡死。现在所有文件都通过隔离渲染（可真正终止的独立进程）而不是被放弃的线程；失败时直接跳过该缩略图。可用 STELLIO_THUMB_ISOLATE_ALL=0 关闭

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ 提案とバグ：リクエストに対するチームの返信へ、Stellio から直接返信できるようになりました。リクエストの詳細に「返信」欄が表示され、メッセージは GitHub アカウント不要で issue に投稿されます（「あなた」バッジ付き）。更新された送信リレーが必要です

✓ LXC / Linux の更新：Stellio フォルダ内のファイルが「stellio」ユーザーの所有でない場合（root で手動操作した後など）、「Permission denied」で失敗して中途半端に更新された状態になる代わりに、更新時に権限を自動修正します

✓ すべてのバージョンでより安全なアップデート：更新前に、置き換えるファイルとデータベースをバックアップし、新しいバージョンが起動して応答することを確認します。失敗した場合（コピー不完全、無効なコード、起動の繰り返し失敗、応答なし）は、前のバージョンとデータを自動的に復元し、原因をメッセージで表示します。成功した場合はバックアップを削除します。Linux / LXC スクリプトも同様で、ロールバックした場合は終了コード 3 を返します

✓ Timelapse プラグインが無効のときはタイムラプスのボタンを非表示にしました：プリンターページに不要な「接続エラー」ウィンドウが出なくなります（プリンターフォームの該当オプションも非表示）

✓ Linux / Raspberry Pi：サムネイルの描画が制限時間を超えても、サーバーが CPU 100% で固まらなくなりました。すべてのファイルが、放棄されたスレッドではなく本当に停止できる分離プロセスで描画されます。失敗時はそのサムネイルをスキップします。STELLIO_THUMB_ISOLATE_ALL=0 で無効化できます

</details>

## Stellio v1.3.5
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Tableau de bord : après une mise à jour (ou une première ouverture), tous les widgets s'affichaient un instant puis ceux que vous aviez masqués disparaissaient et la grille se réorganisait. La grille reste maintenant invisible jusqu'à ce que votre configuration (ordre et widgets masqués) soit appliquée, il n'y a plus de clignotement

✓ Version LXC / Linux : pendant la génération des miniatures d'une grosse bibliothèque (8 500 fichiers), le serveur pouvait devenir inaccessible jusqu'au redémarrage du conteneur. Garde-fous ajoutés : le rendu logiciel OSMesa est limité à 1 thread (il en prenait autant que de cœurs), le mode « Éco » ne lance plus qu'un seul rendu (il en gardait 2), la génération se met en pause tant que la charge de la machine dépasse nettement ses cœurs, et la réconciliation du cache ne réécrit plus tout le fichier en JSON indenté. Un journal « [THUMBS] Ressources » (file, charge, RAM libre) est écrit toutes les 20 secondes pendant la génération. Cause exacte non reproduite ici : si le gel persiste, envoyez ces lignes du journal

✓ Extension navigateur : le bouton « Installer l'extension navigateur » affichait « Le dossier de l'extension est introuvable dans cette installation » sur les installations sans dossier d'extension, alors que l'extension est publiée sur les boutiques. Les liens des boutiques Chrome, Edge et Firefox sont maintenant intégrés au programme : le bouton ouvre la fiche de la boutique et affiche l'adresse et le jeton à coller, sans avoir besoin du dossier local

✓ Mes likes : sur les modèles déjà présents dans la bibliothèque, un bouton « Afficher » (à côté de « Ouvrir ») ouvre la bibliothèque directement sur le fichier, avec les dossiers dépliés et un halo bleu clignotant qui s'arrête dès que la souris survole la miniature ou qu'on change de page. Le lien « Page du modèle » est maintenant toujours sur la ligne du dessous. Le chemin du fichier est comparé sans tenir compte des « \ » Windows ni de la casse (avant : « Fichier introuvable dans la bibliothèque » alors qu'il y était)

✓ Historique : la liste « Fichiers téléchargés » n'est plus mise en cache, se rafraîchit à la fin d'un téléchargement si la page est ouverte, et s'affiche maintenant juste sous son titre (la carte « Mises à jour des modèles » est passée en dessous). Le téléchargement depuis « Mes likes » (MakerWorld) est bien enregistré côté serveur : vérifié par un test complet

✓ Inventaire manuel : les bobines identiques (même nom, marque, matière et couleur) sont regroupées en une seule carte, qui montre la bobine la plus entamée avec un badge « +N » ; un clic sur le badge ouvre une fenêtre listant toutes les bobines (poids restant, rangement, bouton Modifier). Le même badge cliquable est maintenant disponible pour les bobines TigerTag. Dans la fenêtre d'un groupe de bobines identiques, chaque bobine a maintenant un bouton Supprimer (la fenêtre reste ouverte tant qu'il en reste plusieurs)

✓ Inventaire filament (manuel et TigerTag) : les bobines sont maintenant regroupées par matière, avec un séparateur « PLA », « PETG », « ABS »… suivi des bobines de cette matière (avec leur nombre). Seules les matières dont vous avez au moins une bobine sont affichées ; les matières courantes (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS, etc.) sont rangées dans cet ordre, les autres ensuite par ordre alphabétique, puis « Autre » pour les bobines sans matière. Chaque matière est repliée par défaut et se déplie d'un clic sur son séparateur (l'état n'est pas mémorisé : en changeant de page, tout est de nouveau replié) et affiche au plus 3 lignes de bobines, le reste se fait défiler

✓ Sections repliables : toutes les sections de l'application (inventaires manuel/TigerTag/Spoolman, dossiers de la bibliothèque, modèles des comptes, jours de l'historique, cartes de comptes et blocs « détails » des réglages) sont repliées à l'ouverture de Stellio et se replient dès qu'on change de page, au lieu de mémoriser leur dernier état. Les widgets du tableau de bord gardent leur mise en page personnelle

✓ Gros fichiers 3MF (issue remontée sur la version serveur Linux) : quand un 3MF contient un gros fichier modèle (plus de 4 Mo), Stellio le décompressait entièrement une fois par objet (50 objets = 50 décompressions), ce qui saturait le processeur à 100 % et la mémoire pendant l'analyse et bloquait les autres pages. Le fichier est maintenant lu et indexé une seule fois, quel que soit le nombre d'objets

✓ Tableau de bord : un clic sur un fichier récent, un favori ou une suggestion de réimpression emmène sur le fichier dans la bibliothèque avec le même halo clignotant que « Mes likes » (il reste jusqu'au survol de la souris ou au changement de page, au lieu de disparaître au bout de quelques secondes)

✓ Suggestions & bugs : nouveau bouton « Ajouter du code » pour joindre un script, un correctif ou un extrait de log à une demande (jusqu'à 3 extraits, 30 000 caractères au total). Une fenêtre permet de le coller et de le visualiser en lecture seule ; il est publié tel quel, sans aucune modification, dans un bloc repliable de l'issue GitHub. Nécessite le relais d'envoi à jour

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Dashboard: after an update (or a first launch), every widget showed for a moment, then the ones you had hidden disappeared and the grid rearranged itself. The grid now stays invisible until your configuration (order and hidden widgets) is applied, so there is no more flicker

✓ LXC / Linux version: while generating thumbnails for a large library (8,500 files), the server could become unreachable until the container was restarted. Safeguards added: OSMesa software rendering is limited to 1 thread (it used as many as there are cores), "Eco" mode now runs a single render (it kept 2), generation pauses while the machine load clearly exceeds its cores, and cache reconciliation no longer rewrites the whole file as indented JSON. A "[THUMBS] Ressources" log line (queue, load, free RAM) is written every 20 seconds during generation. The exact cause could not be reproduced here: if the freeze persists, send those log lines

✓ Browser extension: the "Install the browser extension" button showed "The extension folder cannot be found in this installation" on installs without an extension folder, even though the extension is published on the stores. The Chrome, Edge and Firefox store links are now built into the program: the button opens the store page and shows the address and token to paste, without needing the local folder

✓ My likes: for models already in the library, a "Show" button (next to "Open") opens the library right on the file, with its folders expanded and a blinking blue halo that stops as soon as the mouse hovers the thumbnail or you change page. The "Model page" link is now always on the line below. The file path is now matched regardless of Windows "\" separators and letter case (before: "File not found in library" although it was there)

✓ History: the "Downloaded files" list is no longer cached, refreshes when a download ends if the page is open, and now appears right under its title (the "Model updates" card moved below it). Downloading from "My likes" (MakerWorld) is properly recorded server-side: checked by a full test

✓ Manual inventory: identical spools (same name, brand, material and colour) are grouped into a single card showing the most used spool with a "+N" badge; clicking the badge opens a window listing all the spools (remaining weight, storage, Edit button). The same clickable badge is now available for TigerTag spools. In the window of a group of identical spools, each spool now has a Delete button (the window stays open while several remain)

✓ Filament inventory (manual and TigerTag): spools are now grouped by material, with a "PLA", "PETG", "ABS"… separator followed by the spools of that material (with their count). Only materials you have at least one spool of are shown; common materials (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS, etc.) come in that order, the others follow alphabetically, then "Other" for spools without a material. Each material is collapsed by default and expands with a click on its separator (the state is not remembered: after changing page, everything is collapsed again) and shows at most 3 rows of spools, the rest scrolls

✓ Collapsible sections: all sections of the app (manual/TigerTag/Spoolman inventories, library folders, account models, history days, account cards and settings "details" blocks) are collapsed when Stellio opens and collapse again as soon as you change page, instead of remembering their last state. Dashboard widgets keep their personal layout

✓ Large 3MF files (issue reported on the Linux server version): when a 3MF contains a large model file (over 4 MB), Stellio decompressed it entirely once per object (50 objects = 50 decompressions), which pinned the CPU at 100% and used a lot of memory during analysis, blocking the other pages. The file is now read and indexed only once, however many objects it contains

✓ Dashboard: clicking a recent file, a favorite or a reprint suggestion takes you to the file in the library with the same blinking halo as “My likes” (it stays until you hover it or change page, instead of vanishing after a few seconds)

✓ Suggestions & bugs: new “Add code” button to attach a script, a fix or a log excerpt to a request (up to 3 snippets, 30,000 characters in total). A window lets you paste it and view it read-only; it is published as-is, with no modification at all, in a collapsible block of the GitHub issue. Requires the up-to-date sending relay

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Dashboard: Nach einem Update (oder beim ersten Start) wurden kurz alle Widgets angezeigt, dann verschwanden die ausgeblendeten und das Raster ordnete sich neu. Das Raster bleibt jetzt unsichtbar, bis Ihre Konfiguration (Reihenfolge und ausgeblendete Widgets) angewendet ist, kein Flackern mehr

✓ LXC-/Linux-Version: Bei der Miniaturansichten-Erzeugung einer großen Bibliothek (8.500 Dateien) konnte der Server bis zum Neustart des Containers unerreichbar werden. Neue Schutzmaßnahmen: OSMesa-Software-Rendering ist auf 1 Thread begrenzt (es nutzte so viele wie Kerne), der „Eco“-Modus startet nur noch ein Rendering (vorher 2), die Erzeugung pausiert, solange die Last die Kerne deutlich übersteigt, und der Cache-Abgleich schreibt nicht mehr die ganze Datei als eingerücktes JSON neu. Während der Erzeugung wird alle 20 Sekunden eine Zeile „[THUMBS] Ressources“ (Warteschlange, Last, freier RAM) protokolliert. Die genaue Ursache ließ sich hier nicht reproduzieren: Bleibt das Einfrieren bestehen, senden Sie diese Logzeilen

✓ Browser-Erweiterung: Die Schaltfläche „Browser-Erweiterung installieren“ meldete bei Installationen ohne Erweiterungsordner „Der Ordner der Erweiterung wurde in dieser Installation nicht gefunden“, obwohl die Erweiterung in den Stores veröffentlicht ist. Die Store-Links für Chrome, Edge und Firefox sind jetzt im Programm enthalten: Die Schaltfläche öffnet die Store-Seite und zeigt Adresse und Token zum Einfügen, ohne den lokalen Ordner zu benötigen

✓ Meine Likes: Bei Modellen, die bereits in der Bibliothek sind, öffnet die Schaltfläche „Zeigen“ (neben „Öffnen“) die Bibliothek direkt bei der Datei, mit aufgeklappten Ordnern und einem blinkenden blauen Leuchtrahmen, der endet, sobald die Maus die Miniatur berührt oder die Seite gewechselt wird. Der Link „Modellseite“ steht jetzt immer in der Zeile darunter

✓ Verlauf: Die Liste „Heruntergeladene Dateien“ wird nicht mehr zwischengespeichert, aktualisiert sich am Ende eines Downloads, wenn die Seite geöffnet ist, und steht jetzt direkt unter ihrem Titel (die Karte „Modell-Updates“ liegt darunter). Der Download aus „Meine Likes“ (MakerWorld) wird serverseitig korrekt erfasst: durch einen vollständigen Test geprüft

✓ Manuelles Inventar: Identische Spulen (gleicher Name, gleiche Marke, gleiches Material und gleiche Farbe) werden zu einer Karte zusammengefasst, die die am meisten verbrauchte Spule mit einem „+N“-Badge zeigt; ein Klick auf das Badge öffnet ein Fenster mit allen Spulen (Restgewicht, Lagerort, Schaltfläche Bearbeiten). Dasselbe klickbare Badge gibt es jetzt auch für TigerTag-Spulen. Im Fenster einer Gruppe identischer Spulen hat jede Spule jetzt eine Schaltfläche Löschen (das Fenster bleibt offen, solange mehrere übrig sind)

✓ Filament-Inventar (manuell und TigerTag): Spulen sind jetzt nach Material gruppiert, mit einem Trenner „PLA“, „PETG“, „ABS“ … gefolgt von den Spulen dieses Materials (mit Anzahl). Es werden nur Materialien angezeigt, von denen Sie mindestens eine Spule haben; gängige Materialien (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS usw.) stehen in dieser Reihenfolge, die übrigen alphabetisch, danach „Sonstige“ für Spulen ohne Material. Jedes Material ist standardmäßig eingeklappt und lässt sich per Klick auf den Trenner aufklappen (der Zustand wird nicht gemerkt: nach einem Seitenwechsel ist wieder alles eingeklappt) und zeigt höchstens 3 Zeilen Spulen, der Rest scrollt

✓ Einklappbare Bereiche: Alle Bereiche der App (manuelles/TigerTag-/Spoolman-Inventar, Bibliotheksordner, Konto-Modelle, Verlaufstage, Konto-Karten und „Details“-Blöcke der Einstellungen) sind beim Start eingeklappt und klappen beim Seitenwechsel wieder zu, statt ihren letzten Zustand zu merken. Dashboard-Widgets behalten ihr persönliches Layout

✓ Große 3MF-Dateien (auf der Linux-Server-Version gemeldet): Enthält eine 3MF eine große Modelldatei (über 4 MB), hat Stellio sie pro Objekt komplett entpackt (50 Objekte = 50 Mal), was die CPU auf 100 % und viel Speicher belegte und die anderen Seiten blockierte. Die Datei wird jetzt nur noch einmal gelesen und indexiert, egal wie viele Objekte sie enthält

✓ Dashboard: Ein Klick auf eine zuletzt verwendete Datei, einen Favoriten oder einen Nachdruck-Vorschlag führt zur Datei in der Bibliothek mit demselben blinkenden Halo wie bei „Meine Likes“ (er bleibt bis zum Überfahren mit der Maus oder Seitenwechsel, statt nach wenigen Sekunden zu verschwinden)

✓ Vorschläge & Bugs: neuer Button „Code hinzufügen“, um ein Skript, einen Fix oder einen Log-Auszug an eine Anfrage anzuhängen (bis zu 3 Ausschnitte, insgesamt 30.000 Zeichen). Ein Fenster erlaubt das Einfügen und die schreibgeschützte Ansicht; der Code wird unverändert in einem einklappbaren Block des GitHub-Issues veröffentlicht. Erfordert das aktualisierte Sende-Relay

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Panel: tras una actualización (o un primer arranque), todos los widgets se mostraban un instante y luego desaparecían los que había ocultado y la cuadrícula se reorganizaba. Ahora la cuadrícula permanece invisible hasta que se aplica su configuración (orden y widgets ocultos), sin parpadeo

✓ Versión LXC / Linux: durante la generación de miniaturas de una biblioteca grande (8 500 archivos), el servidor podía quedar inaccesible hasta reiniciar el contenedor. Salvaguardas añadidas: el renderizado por software OSMesa se limita a 1 hilo (usaba tantos como núcleos), el modo « Eco » lanza un solo renderizado (mantenía 2), la generación se pausa mientras la carga supere claramente los núcleos, y la reconciliación de la caché ya no reescribe todo el archivo como JSON con sangría. Se escribe cada 20 segundos una línea « [THUMBS] Ressources » (cola, carga, RAM libre) durante la generación. No se pudo reproducir la causa exacta: si el bloqueo persiste, envíe esas líneas del registro

✓ Extensión del navegador: el botón « Instalar la extensión del navegador » mostraba « No se encuentra la carpeta de la extensión en esta instalación » en instalaciones sin carpeta de extensión, aunque la extensión está publicada en las tiendas. Los enlaces de las tiendas de Chrome, Edge y Firefox ahora vienen integrados: el botón abre la ficha de la tienda y muestra la dirección y el token que hay que pegar, sin necesitar la carpeta local

✓ Mis likes: en los modelos que ya están en la biblioteca, un botón « Mostrar » (junto a « Abrir ») abre la biblioteca directamente en el archivo, con las carpetas desplegadas y un halo azul parpadeante que se detiene en cuanto el ratón pasa sobre la miniatura o se cambia de página. El enlace « Página del modelo » queda siempre en la línea de abajo

✓ Historial: la lista « Archivos descargados » ya no se guarda en caché, se actualiza al terminar una descarga si la página está abierta y ahora aparece justo bajo su título (la tarjeta « Actualizaciones de modelos » pasa debajo). La descarga desde « Mis likes » (MakerWorld) se registra bien en el servidor: comprobado con una prueba completa

✓ Inventario manual: las bobinas idénticas (mismo nombre, marca, material y color) se agrupan en una sola tarjeta que muestra la más gastada con una insignia « +N »; al hacer clic en la insignia se abre una ventana con todas las bobinas (peso restante, ubicación, botón Editar). La misma insignia clicable está ahora disponible para las bobinas TigerTag. En la ventana de un grupo de bobinas idénticas, cada bobina tiene ahora un botón Eliminar (la ventana sigue abierta mientras quedan varias)

✓ Inventario de filamento (manual y TigerTag): las bobinas ahora se agrupan por material, con un separador « PLA », « PETG », « ABS »… seguido de las bobinas de ese material (con su número). Solo se muestran los materiales de los que tiene al menos una bobina; los materiales habituales (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS, etc.) van en ese orden, los demás por orden alfabético y luego « Otro » para las bobinas sin material. Cada material está plegado por defecto y se despliega haciendo clic en su separador (el estado no se recuerda: al cambiar de página todo vuelve a estar plegado) y muestra como máximo 3 filas de bobinas; el resto se desplaza

✓ Secciones plegables: todas las secciones de la aplicación (inventarios manual/TigerTag/Spoolman, carpetas de la biblioteca, modelos de las cuentas, días del historial, tarjetas de cuentas y bloques « detalles » de los ajustes) están plegadas al abrir Stellio y se pliegan de nuevo al cambiar de página, en lugar de recordar su último estado. Los widgets del panel conservan su diseño personal

✓ Archivos 3MF grandes (incidencia notificada en la versión servidor Linux): cuando un 3MF contiene un archivo de modelo grande (más de 4 MB), Stellio lo descomprimía por completo una vez por objeto (50 objetos = 50 descompresiones), lo que saturaba la CPU al 100 % y consumía mucha memoria durante el análisis, bloqueando las demás páginas. Ahora el archivo se lee e indexa una sola vez, sea cual sea el número de objetos

✓ Panel: al hacer clic en un archivo reciente, un favorito o una sugerencia de reimpresión, se va al archivo en la biblioteca con el mismo halo parpadeante que «Mis likes» (permanece hasta pasar el ratón o cambiar de página, en vez de desaparecer a los pocos segundos)

✓ Sugerencias y errores: nuevo botón «Añadir código» para adjuntar un script, una corrección o un extracto de registro a una solicitud (hasta 3 fragmentos, 30 000 caracteres en total). Una ventana permite pegarlo y verlo en solo lectura; se publica tal cual, sin ninguna modificación, en un bloque plegable de la issue de GitHub. Requiere el relé de envío actualizado

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Painel: após uma atualização (ou na primeira abertura), todos os widgets apareciam por um instante e depois os que você ocultou desapareciam e a grade se reorganizava. Agora a grade fica invisível até que sua configuração (ordem e widgets ocultos) seja aplicada, sem piscar

✓ Versão LXC / Linux: durante a geração de miniaturas de uma biblioteca grande (8 500 arquivos), o servidor podia ficar inacessível até reiniciar o contêiner. Proteções adicionadas: a renderização por software OSMesa é limitada a 1 thread (usava tantas quanto núcleos), o modo « Eco » executa uma única renderização (mantinha 2), a geração pausa enquanto a carga superar claramente os núcleos, e a reconciliação do cache não reescreve mais todo o arquivo como JSON indentado. Uma linha « [THUMBS] Ressources » (fila, carga, RAM livre) é gravada a cada 20 segundos durante a geração. A causa exata não pôde ser reproduzida: se o travamento persistir, envie essas linhas do log

✓ Extensão do navegador: o botão « Instalar a extensão do navegador » mostrava « A pasta da extensão não foi encontrada nesta instalação » em instalações sem pasta de extensão, embora a extensão esteja publicada nas lojas. Os links das lojas do Chrome, Edge e Firefox agora são integrados ao programa: o botão abre a página da loja e mostra o endereço e o token a colar, sem precisar da pasta local

✓ Meus likes: nos modelos que já estão na biblioteca, um botão « Mostrar » (ao lado de « Abrir ») abre a biblioteca diretamente no arquivo, com as pastas expandidas e um halo azul piscante que para assim que o mouse passa sobre a miniatura ou a página muda. O link « Página do modelo » fica sempre na linha de baixo

✓ Histórico: a lista « Arquivos baixados » não é mais armazenada em cache, atualiza ao fim de um download se a página estiver aberta e agora aparece logo abaixo do título (o cartão « Atualizações de modelos » foi para baixo). O download a partir de « Meus likes » (MakerWorld) é registrado corretamente no servidor: verificado por um teste completo

✓ Inventário manual: bobinas idênticas (mesmo nome, marca, material e cor) são agrupadas em um único cartão que mostra a mais usada com um selo « +N »; ao clicar no selo abre-se uma janela com todas as bobinas (peso restante, local, botão Editar). O mesmo selo clicável agora existe para as bobinas TigerTag. Na janela de um grupo de bobinas idênticas, cada bobina agora tem um botão Excluir (a janela permanece aberta enquanto restarem várias)

✓ Inventário de filamento (manual e TigerTag): as bobinas agora são agrupadas por material, com um separador « PLA », « PETG », « ABS »… seguido das bobinas desse material (com a contagem). Só aparecem os materiais dos quais você tem pelo menos uma bobina; os materiais comuns (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS etc.) seguem essa ordem, os outros em ordem alfabética e depois « Outro » para bobinas sem material. Cada material fica recolhido por padrão e se expande ao clicar no separador (o estado não é lembrado: ao mudar de página tudo volta a ficar recolhido) e mostra no máximo 3 linhas de bobinas; o resto rola

✓ Seções recolhíveis: todas as seções do aplicativo (inventários manual/TigerTag/Spoolman, pastas da biblioteca, modelos das contas, dias do histórico, cartões de contas e blocos « detalhes » das configurações) ficam recolhidas ao abrir o Stellio e recolhem de novo ao mudar de página, em vez de lembrar o último estado. Os widgets do painel mantêm o layout pessoal

✓ Arquivos 3MF grandes (problema relatado na versão servidor Linux): quando um 3MF contém um arquivo de modelo grande (mais de 4 MB), o Stellio o descompactava inteiro uma vez por objeto (50 objetos = 50 descompactações), saturando a CPU a 100 % e consumindo muita memória durante a análise, bloqueando as outras páginas. Agora o arquivo é lido e indexado uma única vez, qualquer que seja o número de objetos

✓ Painel: ao clicar num arquivo recente, num favorito ou numa sugestão de reimpressão, vai-se ao arquivo na biblioteca com o mesmo halo piscante de «Meus likes» (permanece até passar o rato ou mudar de página, em vez de desaparecer após alguns segundos)

✓ Sugestões e bugs: novo botão «Adicionar código» para anexar um script, uma correção ou um trecho de log a um pedido (até 3 trechos, 30 000 caracteres no total). Uma janela permite colá-lo e vê-lo em modo somente leitura; é publicado tal qual, sem qualquer modificação, num bloco recolhível da issue do GitHub. Requer o relé de envio atualizado

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Dashboard: dopo un aggiornamento (o al primo avvio), tutti i widget comparivano per un istante, poi quelli nascosti sparivano e la griglia si riorganizzava. Ora la griglia resta invisibile finché la configurazione (ordine e widget nascosti) non è applicata, senza sfarfallio

✓ Versione LXC / Linux: durante la generazione delle miniature di una grande libreria (8 500 file), il server poteva diventare irraggiungibile fino al riavvio del container. Protezioni aggiunte: il rendering software OSMesa è limitato a 1 thread (ne usava quanti i core), la modalità « Eco » avvia un solo rendering (ne manteneva 2), la generazione si ferma finché il carico supera nettamente i core, e la riconciliazione della cache non riscrive più l'intero file come JSON indentato. Una riga « [THUMBS] Ressources » (coda, carico, RAM libera) viene scritta ogni 20 secondi durante la generazione. La causa esatta non è stata riprodotta: se il blocco persiste, invii quelle righe del log

✓ Estensione del browser: il pulsante « Installa l'estensione del browser » mostrava « Impossibile trovare la cartella dell'estensione in questa installazione » nelle installazioni senza cartella dell'estensione, anche se l'estensione è pubblicata negli store. I link degli store di Chrome, Edge e Firefox sono ora integrati nel programma: il pulsante apre la scheda dello store e mostra l'indirizzo e il token da incollare, senza bisogno della cartella locale

✓ I miei like: nei modelli già presenti nella libreria, un pulsante « Mostra » (accanto a « Apri ») apre la libreria direttamente sul file, con le cartelle espanse e un alone blu lampeggiante che si ferma appena il mouse passa sulla miniatura o si cambia pagina. Il link « Pagina del modello » resta sempre sulla riga sotto

✓ Cronologia: l'elenco « File scaricati » non viene più messo in cache, si aggiorna al termine di un download se la pagina è aperta e ora appare subito sotto il titolo (la scheda « Aggiornamenti dei modelli » è passata sotto). Il download da « I miei like » (MakerWorld) viene registrato correttamente sul server: verificato con un test completo

✓ Inventario manuale: le bobine identiche (stesso nome, marca, materiale e colore) sono raggruppate in un'unica scheda che mostra la più consumata con un badge « +N »; cliccando sul badge si apre una finestra con tutte le bobine (peso residuo, posizione, pulsante Modifica). Lo stesso badge cliccabile è ora disponibile per le bobine TigerTag. Nella finestra di un gruppo di bobine identiche, ogni bobina ha ora un pulsante Elimina (la finestra resta aperta finché ne restano più d'una)

✓ Inventario filamento (manuale e TigerTag): le bobine sono ora raggruppate per materiale, con un separatore « PLA », « PETG », « ABS »… seguito dalle bobine di quel materiale (con il numero). Sono mostrati solo i materiali di cui si ha almeno una bobina; i materiali comuni (PLA, PETG, PET, ABS, ASA, TPU, PA/Nylon, PC, PP, PVA, HIPS ecc.) seguono questo ordine, gli altri in ordine alfabetico, poi « Altro » per le bobine senza materiale. Ogni materiale è compresso per impostazione predefinita e si espande cliccando sul separatore (lo stato non viene memorizzato: cambiando pagina tutto torna compresso) e mostra al massimo 3 righe di bobine; il resto scorre

✓ Sezioni comprimibili: tutte le sezioni dell'app (inventari manuale/TigerTag/Spoolman, cartelle della libreria, modelli degli account, giorni della cronologia, schede account e blocchi « dettagli » delle impostazioni) sono compresse all'apertura di Stellio e si comprimono di nuovo appena si cambia pagina, invece di ricordare l'ultimo stato. I widget della dashboard mantengono il layout personale

✓ File 3MF grandi (problema segnalato sulla versione server Linux): quando un 3MF contiene un file modello grande (oltre 4 MB), Stellio lo decomprimeva interamente una volta per oggetto (50 oggetti = 50 decompressioni), saturando la CPU al 100 % e usando molta memoria durante l'analisi, bloccando le altre pagine. Ora il file viene letto e indicizzato una sola volta, qualunque sia il numero di oggetti

✓ Dashboard: cliccando su un file recente, un preferito o un suggerimento di ristampa si va al file nella libreria con lo stesso alone lampeggiante di «I miei like» (resta finché non ci passi il mouse o cambi pagina, invece di sparire dopo pochi secondi)

✓ Suggerimenti e bug: nuovo pulsante «Aggiungi codice» per allegare uno script, una correzione o un estratto di log a una richiesta (fino a 3 frammenti, 30 000 caratteri in totale). Una finestra permette di incollarlo e vederlo in sola lettura; viene pubblicato così com'è, senza alcuna modifica, in un blocco comprimibile della issue GitHub. Richiede il relay di invio aggiornato

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 仪表盘：更新后（或首次打开时），所有小部件会短暂全部显示，随后您隐藏的小部件消失、网格重新排列。现在网格在您的配置（顺序和隐藏的小部件）应用之前保持不可见，不再闪烁

✓ LXC / Linux 版本：为大型库（8 500 个文件）生成缩略图时，服务器可能无法访问，直到重启容器。新增保护措施：OSMesa 软件渲染限制为 1 个线程（此前与核心数相同），“节能”模式只运行 1 个渲染（此前保留 2 个），当负载明显超过核心数时暂停生成，缓存对账不再把整个文件重写为带缩进的 JSON。生成期间每 20 秒写入一行“[THUMBS] Ressources”日志（队列、负载、可用内存）。未能在此复现确切原因：如果仍然卡死，请发送这些日志行

✓ 浏览器扩展：在没有扩展文件夹的安装中，“安装浏览器扩展”按钮会提示“在此安装中找不到扩展文件夹”，尽管扩展已在应用商店发布。现在 Chrome、Edge 和 Firefox 的商店链接已内置于程序：按钮会打开商店页面并显示需要粘贴的地址和令牌，无需本地文件夹

✓ 我的点赞：对于已在库中的模型，“显示”按钮（位于“打开”旁）会直接打开库并定位到该文件，展开其文件夹，并显示蓝色闪烁光晕；鼠标悬停在缩略图上或切换页面时光晕即停止。“模型页面”链接现在始终位于下一行

✓ 历史记录：“已下载文件”列表不再被缓存，页面打开时会在下载结束后刷新，并且现在直接显示在标题下方（“模型更新”卡片移到其下方）。从“我的点赞”（MakerWorld）下载已在服务器端正确记录：已通过完整测试验证

✓ 手动库存：相同的耗材盘（名称、品牌、材料、颜色都相同）会合并为一张卡片，显示用得最多的一盘并带有“+N”徽章；点击徽章会打开列出所有耗材盘的窗口（剩余重量、存放位置、编辑按钮）。TigerTag 耗材盘现在也有同样可点击的徽章。在相同耗材盘组的窗口中，每盘现在都有删除按钮（只要还剩多盘，窗口就保持打开）

✓ 耗材库存（手动和 TigerTag）：耗材盘现在按材料分组，以“PLA”“PETG”“ABS”……分隔线开头，其下是该材料的耗材盘（含数量）。只显示您至少有一盘的材料；常见材料（PLA、PETG、PET、ABS、ASA、TPU、PA/尼龙、PC、PP、PVA、HIPS 等）按此顺序排列，其余按字母顺序，没有材料的耗材盘归入“其他”。每种材料默认折叠，点击分隔线展开（不记住状态：切换页面后全部重新折叠），每种材料最多显示 3 行耗材盘，其余可滚动查看

✓ 可折叠区域：应用中的所有区域（手动/TigerTag/Spoolman 库存、库文件夹、账户模型、历史记录日期、账户卡片和设置中的“详情”块）在打开 Stellio 时都是折叠的，切换页面后会再次折叠，不再记住上次的状态。仪表盘小部件保留其个人布局

✓ 大型 3MF 文件（Linux 服务器版反馈的问题）：当 3MF 包含大型模型文件（超过 4 MB）时，Stellio 会为每个对象完整解压一次（50 个对象 = 50 次解压），分析期间 CPU 占用 100% 且占用大量内存，导致其他页面被阻塞。现在无论有多少个对象，文件只读取并建立索引一次

✓ 仪表盘：点击最近文件、收藏或重新打印建议后，会跳转到库中的该文件，并显示与“我的点赞”相同的闪烁光晕（会持续到鼠标悬停或切换页面，而不是几秒后消失）

✓ 建议与错误：新增“添加代码”按钮，可在请求中附加脚本、修复补丁或日志片段（最多 3 个片段，总计 30000 个字符）。可在窗口中粘贴并以只读方式查看；代码将原样发布（不做任何修改）到 GitHub issue 的可折叠区块中。需要更新后的发送中继

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ ダッシュボード：更新後（または初回起動時）、一瞬すべてのウィジェットが表示され、その後非表示にしていたものが消えてグリッドが並び替わっていました。設定（順序と非表示ウィジェット）が適用されるまでグリッドを隠すようにし、ちらつきをなくしました

✓ LXC / Linux 版：大きなライブラリ（8 500 ファイル）のサムネイル生成中に、コンテナを再起動するまでサーバーにアクセスできなくなることがありました。対策：OSMesa ソフトウェアレンダリングを 1 スレッドに制限（従来はコア数と同じ）、「エコ」モードでレンダリングを 1 つだけ実行（従来は 2 つ）、負荷がコア数を大きく超える間は生成を一時停止、キャッシュ照合で全体をインデント付き JSON として書き直さない。生成中は 20 秒ごとに「[THUMBS] Ressources」ログ（キュー、負荷、空きメモリ）を出力します。正確な原因はここでは再現できていません：固まる場合はこのログ行を送ってください

✓ ブラウザー拡張機能：拡張機能フォルダーのないインストールで、拡張機能はストアで公開されているにもかかわらず「このインストールで拡張機能のフォルダーが見つかりません」と表示されていました。Chrome、Edge、Firefox のストアのリンクをプログラムに組み込み、ローカルフォルダーなしでストアのページを開き、貼り付けるアドレスとトークンを表示します

✓ いいね：すでにライブラリにあるモデルでは、「表示」ボタン（「開く」の隣）でライブラリのそのファイルへ直接移動し、フォルダーを展開して青い光の枠を点滅させます。サムネイルにマウスを重ねるかページを切り替えると止まります。「モデルページ」リンクは常に下の行に表示されます

✓ 履歴：「ダウンロード済みファイル」リストはキャッシュされなくなり、ページを開いている場合はダウンロード終了時に更新され、タイトルの直下に表示されます（「モデルの更新」カードはその下に移動）。「いいね」（MakerWorld）からのダウンロードはサーバー側で正しく記録されます：完全なテストで確認済み

✓ 手動在庫：同一のスプール（名前・ブランド・素材・色が同じ）は 1 枚のカードにまとめられ、最も使用されたスプールを「+N」バッジ付きで表示します。バッジをクリックすると、すべてのスプール（残量、保管場所、編集ボタン）を一覧するウィンドウが開きます。同じクリック可能なバッジが TigerTag のスプールにも付きました。同一スプールのグループのウィンドウで、各スプールに削除ボタンが付きました（複数残っている間はウィンドウが開いたままです）

✓ フィラメント在庫（手動と TigerTag）：スプールを素材ごとにまとめ、「PLA」「PETG」「ABS」…の区切りの下にその素材のスプール（個数付き）を表示します。1 つ以上持っている素材だけが表示されます。一般的な素材（PLA、PETG、PET、ABS、ASA、TPU、PA/ナイロン、PC、PP、PVA、HIPS など）はこの順、その他は五十音/アルファベット順、素材なしは「その他」に入ります。各素材は初期状態で折りたたまれ、区切りをクリックすると展開します（状態は記憶されず、ページを切り替えるとすべて折りたたまれます）、各素材は最大 3 行分を表示し、残りはスクロールで表示します

✓ 折りたたみセクション：アプリ内のすべてのセクション（手動/TigerTag/Spoolman の在庫、ライブラリのフォルダー、アカウントのモデル、履歴の日付、アカウントカード、設定の「詳細」ブロック）は、Stellio の起動時に折りたたまれ、ページを切り替えると再び折りたたまれます（以前の状態は記憶されません）。ダッシュボードのウィジェットは個人のレイアウトを保持します

✓ 大きな 3MF ファイル（Linux サーバー版で報告された問題）：3MF に大きなモデルファイル（4 MB 超）が含まれる場合、Stellio はオブジェクトごとに全体を展開していました（50 個なら 50 回）。そのため解析中に CPU が 100 % になりメモリも大量に消費し、他のページが待たされていました。オブジェクト数にかかわらず、ファイルを 1 回だけ読み込んでインデックス化するようにしました

✓ ダッシュボード：最近のファイル、お気に入り、再印刷の提案をクリックすると、「いいね」と同じ点滅ハローでライブラリ内のファイルへ移動します（数秒で消えず、マウスを重ねるかページを切り替えるまで残ります）

✓ 提案とバグ：リクエストにスクリプト、修正パッチ、ログの抜粋を添付できる「コードを追加」ボタンを追加（最大 3 個、合計 30,000 文字）。ウィンドウで貼り付けと読み取り専用の表示ができ、コードは一切変更されずに GitHub issue の折りたたみブロックへそのまま公開されます。更新された送信リレーが必要です

</details>

## Stellio v1.3.4
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Inventaire des bobines : un bouton « Dupliquer » sur chaque bobine manuelle ouvre la fiche pré-remplie (la bobine copiée est neuve : poids restant = poids total) avec un champ « Nombre d'exemplaires » (1 à 20) ; utile pour une même bobine en plusieurs exemplaires. Testé dans un navigateur avec des données simulées : 3 copies créées, l'original inchangé

✓ Inventaire manuel : la fenêtre « Dupliquer la bobine » (et « Ajouter / Modifier ») est réorganisée sur plusieurs colonnes et tient maintenant en entier à l'écran, sans défilement

✓ TigerTag : quand plusieurs bobines identiques (même nom, matière, marque et couleur) sont dans TigerTag Studio, l'inventaire Stellio les regroupe sur une seule carte avec un badge « +1 », « +2 », « +3 »… (nombre de bobines en plus) ; l'infobulle du badge liste le poids restant de chacune. Les listes de choix d'une bobine (affectation à un fichier) gardent chaque bobine séparée. Testé dans un navigateur avec un inventaire simulé, pas avec un vrai compte TigerTag Studio ; si deux bobines avaient le même identifiant dans Studio, elles resteraient indiscernables pour l'affectation

✓ Plugins : dans le catalogue, les boutons des cartes (« Réinstaller », « Docs », « Page du plugin ») dépassaient de la carte et le texte du dernier était coupé, car la rangée ne pouvait pas passer à la ligne depuis l'ajout du bouton « Docs ». La rangée passe maintenant à la ligne si la place manque. Mesuré dans Chromium avec un catalogue simulé : avant, 5 px de dépassement à 1800 px de large ; après, plus aucun dépassement. Je n'ai pas reproduit exactement ta largeur de fenêtre ni ta taille de police

✓ TigerTag : pour des bobines identiques, la carte affiche maintenant la bobine la plus entamée (poids le plus bas). Les contrôles de filament (avant impression, compatibilité d'un fichier, fichiers imprimables, alerte de stock bas) comptent le poids total des bobines identiques ; quand une seule bobine ne suffit pas mais que le total suffit, un avertissement indique qu'il faudra changer de bobine en cours d'impression ou avant de lancer

✓ TigerTag : le nombre de bobines pouvait être plus élevé dans Stellio que dans TigerTag Studio (cas relevé : 3 bobines de plus). Hypothèse, non vérifiée avec un vrai compte : Studio fusionne les bobines à deux puces jumelles (icône en forme de maillon) alors que Stellio les comptait deux fois. Stellio écarte maintenant une bobine si un champ « twin » d'une autre bobine la désigne ; sans ce champ, rien ne change. Pour vérifier, ouvrir /api/filament/tigertag?diagnostic=1 dans le navigateur (connecté à Stellio) affiche les champs bruts de l'inventaire et le nombre de bobines écartées

✓ Bibliothèque : avec le tri par dossier, les sections de dossiers sont maintenant repliées par défaut ; un clic sur l'en-tête (ou la flèche) déplie un dossier, et ce choix est mémorisé. Les dossiers que tu avais repliés ou dépliés avant la 1.3.4 reviennent à l'état replié

✓ En-tête : quand la barre de progression des miniatures était affichée sur un grand écran, la zone de droite (tri, vues, filtres, compteur de fichiers) passait sur deux lignes et décalait tout l'en-tête ; elle reste maintenant sur une seule ligne

✓ Inventaire manuel : les cartes affichaient deux boutons d'étiquette identiques (celui de Stellio et celui du module d'étiquettes) ; il n'en reste qu'un

✓ Spoolman : une adresse de serveur saisie sans « http:// » (par exemple 192.168.1.5:7912) provoquait « Une erreur interne est survenue ». Elle est maintenant complétée automatiquement ; une adresse invalide, ou un serveur qui ne répond pas en JSON, affiche un message clair. Testé avec de faux serveurs, pas avec un vrai Spoolman

✓ Téléchargements : un lien collé sans « https:// » (par exemple www.printables.com/model/123) n'était pas reconnu et finissait en « erreur interne ». Il est complété automatiquement ; un lien invalide ou un site trop lent affiche un message précis. Testé sur la normalisation du lien et sur les messages, pas sur de vrais téléchargements

✓ Interface : un nom de fichier, d'imprimante ou de tâche contenant une apostrophe ou un guillemet (« Bob's benchy.jpg ») rendait inutilisables les boutons concernés (ouvrir une photo d'impression, maintenance d'une imprimante, « Réessayer » du viewer 3D, lien GitHub des retours) et permettait d'injecter du code par un nom de fichier. Ces boutons échappent maintenant correctement le texte. Vérifié par analyse du code et test automatique, pas dans chaque navigateur

✓ Sauvegardes : la copie de sécurité faite avant une restauration, et avant la migration des secrets en AES-256-GCM, ne copiait que le fichier de la base, sans les écritures récentes encore dans le journal WAL de SQLite (mesuré sur une base de test : la copie ne contenait même pas la table). Elle utilise maintenant l'API de sauvegarde de SQLite. La restauration passe aussi par un fichier temporaire et supprime les fichiers .db-wal / .db-shm périmés (précaution : je n'ai pas réussi à provoquer de corruption sans cela)

✓ Robustesse : une vingtaine de routes (création de projet, de source, d'étiquette, connexion, historique d'impression…) répondaient « erreur interne » quand un client envoyait une valeur vide (null) à la place d'un texte ; elles la traitent maintenant comme un champ vide. L'accès à distance n'utilise plus une variable propre au lancement principal pour son port. Le bouton « Docs » des plugins ouvre la page dans la langue réellement affichée par l'application

✓ Notes de version : le fichier release-notes/notes.txt contenait deux jeux de notes (la version en cours puis une ancienne) ; le générateur de release gardait le dernier, donc la release aurait affiché les anciennes notes. Il ne contient plus que la version en cours, et un test vérifie qu'une langue n'y apparaît qu'une seule fois

✓ Audit de la 1.3.4 : 671 routes appelées avec 3 jeux de données invalides, navigation sur les 24 pages de l'interface sans erreur JavaScript, 8 langues cohérentes (4 208 clés), analyse statique du code. Limites : une trentaine de routes renvoient encore une erreur interne si on leur envoie directement un type de donnée incorrect (une liste à la place d'un texte) — l'interface ne le fait jamais ; rien n'a été testé sur un vrai Mac, un vrai Windows ni avec de vraies imprimantes

✓ LXC / Linux : le message « Failed to inhibit: Access denied » du journal (verrou anti-veille refusé dans un conteneur) n'est plus répété : Stellio constate le refus une fois et n'insiste plus. Le watchdog de l'installateur écrit ses messages sans accents (ils s'affichaient « r<C3><A9>pond » sur une console non UTF-8), attend 30 s la réponse de Stellio au lieu de 20 s et, tant que le processus travaille à fond (plus de 20 % d'un cœur), tolère jusqu'à 10 échecs au lieu de 3 avant de redémarrer. Cause d'une boucle de redémarrage vue le 3 décembre : non prouvée (hypothèse : service très occupé par un scan, donc ping trop lent) ; non testé sur un vrai conteneur

✓ TigerTag sur Mac : la détection automatique de la session TigerTag Studio est plus rapide (les dossiers de cache et les fichiers sans jeton sont ignorés) et teste d'abord les jetons les plus récents, jusqu'à 25 au lieu de 8. Quand TigerTag (Google) refuse les jetons, le message donne maintenant la vraie raison renvoyée (par exemple TOKEN_EXPIRED) et explique quoi faire : rouvrir TigerTag Studio, se reconnecter avec Google, puis relancer la détection. Non vérifié sur un vrai Mac : la cause exacte du refus (session expirée ou jeton périmé laissé dans les fichiers) reste à confirmer avec le message affiché

✓ Sécurité (suite à un audit externe, vérifié point par point) : les nouveaux mots de passe font 8 caractères minimum (inscription, comptes invités et réinitialisation ; les comptes existants restent valables) ; les tentatives de connexion échouées sont aussi limitées par adresse IP (20 par 5 minutes) en plus du nom d'utilisateur ; les archives (zip, tar, rar, 7z) sont refusées au-delà de 100 000 fichiers ou 20 Go décompressés ; le cookie de session passe automatiquement en Secure quand l'accès se fait en HTTPS (reverse proxy ou tunnel) ; la variable STELLIO_BIND permet de n'écouter que sur une adresse (par exemple 127.0.0.1) ; le script install-pi.sh installe par défaut la dernière version publiée au lieu de la branche main, accepte STELLIO_REF pour figer une version, et sauvegarde les modifications locales dans un fichier .patch avant de mettre à jour. Non modifiés : HTTPS (à fournir par un reverse proxy ou un tunnel), CSP (nécessaire à l'interface actuelle), versions figées des dépendances

✓ Elegoo Centauri Carbon 2 (issue #26, imprimante « Hors ligne » alors qu'un autre outil la voit) : sur les firmwares récents (02.x), l'imprimante ne répond plus à l'enregistrement MQTT mais envoie bien son état ; Stellio attendait cette réponse et restait « Hors ligne ». Il considère maintenant l'imprimante connectée dès qu'il reçoit son état, accepte la réponse d'enregistrement « ok », fusionne correctement les états partiels, retrouve le numéro de série via la page /system/info de l'imprimante si la découverte réseau échoue, et essaie le port WebSocket 9001 si le port 1883 est fermé. Les causes de refus (code d'accès incorrect, enregistrement refusé) sont écrites dans les logs. Hypothèse déduite de la documentation d'autres projets et du firmware indiqué dans l'issue ; non testé sur une vraie CC2

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Spool inventory: a "Duplicate" button on each manual spool opens the pre-filled form (the copy is a new spool: remaining weight = total weight) with a "Number of copies" field (1 to 20); useful when you own the same spool several times. Tested in a browser with simulated data: 3 copies created, the original unchanged

✓ Manual inventory: the "Duplicate spool" window (and Add / Edit) is rearranged into several columns and now fits entirely on screen, with no scrolling

✓ TigerTag: when several identical spools (same name, material, brand and colour) are in TigerTag Studio, the Stellio inventory groups them on one card with a "+1", "+2", "+3"… badge (number of extra spools); the badge tooltip lists the remaining weight of each. Spool pickers (assigning to a file) keep each spool separate. Tested in a browser with a simulated inventory, not with a real TigerTag Studio account; if two spools had the same identifier in Studio they would remain indistinguishable for assignment

✓ Plugins: in the catalogue, the card buttons ("Reinstall", "Docs", "Plugin page") overflowed the card and the last one was cut off, because the row could no longer wrap since the "Docs" button was added. The row now wraps when space runs out. Measured in Chromium with a simulated catalogue: before, 5 px of overflow at 1800 px wide; after, no overflow. I did not reproduce your exact window width or font size

✓ TigerTag: for identical spools, the card now shows the most used spool (lowest weight). Filament checks (pre-print, file compatibility, printable files, low-stock alert) count the total weight of the identical spools; when one spool is not enough but the total is, a warning says you will have to swap spools during the print or before starting

✓ TigerTag: the number of spools could be higher in Stellio than in TigerTag Studio (reported case: 3 more spools). Hypothesis, not verified with a real account: Studio merges spools that have two twin tags (link-shaped icon) while Stellio counted them twice. Stellio now discards a spool when a "twin" field of another spool points to it; without such a field, nothing changes. To check, open /api/filament/tigertag?diagnostic=1 in the browser (signed in to Stellio): it shows the raw inventory fields and the number of discarded spools

✓ Library: with sort by folder, folder sections are now collapsed by default; clicking the header (or the arrow) expands a folder and the choice is remembered. Folders you had collapsed or expanded before 1.3.4 go back to collapsed

✓ Header: when the thumbnail progress bar was shown on a wide screen, the right-hand area (sort, views, filters, file counter) wrapped onto two lines and shifted the whole header; it now stays on a single line

✓ Manual inventory: cards showed two identical tag buttons (Stellio's and the labels module's); only one is left

✓ Spoolman: a server address typed without "http://" (for example 192.168.1.5:7912) produced "An internal error occurred". It is now completed automatically; an invalid address, or a server that does not answer in JSON, shows a clear message. Tested with fake servers, not with a real Spoolman

✓ Downloads: a link pasted without "https://" (for example www.printables.com/model/123) was not recognised and ended in an "internal error". It is now completed automatically; an invalid link or a site that is too slow shows a precise message. Tested on the link normalisation and the messages, not on real downloads

✓ Interface: a file, printer or task name containing an apostrophe or a quote ("Bob's benchy.jpg") made the related buttons unusable (open a print photo, printer maintenance, "Retry" in the 3D viewer, GitHub link of feedback entries) and allowed code injection through a file name. These buttons now escape the text correctly. Checked by code analysis and an automated test, not in every browser

✓ Backups: the safety copy made before a restore, and before the migration of secrets to AES-256-GCM, only copied the database file, without the recent writes still in SQLite's WAL journal (measured on a test database: the copy did not even contain the table). It now uses SQLite's backup API. The restore also goes through a temporary file and deletes stale .db-wal / .db-shm files (precaution: I could not trigger any corruption without it)

✓ Robustness: about twenty routes (creating a project, a source or a tag, login, print history…) answered "internal error" when a client sent an empty value (null) instead of text; they now treat it as an empty field. Remote access no longer uses a variable specific to the main launch for its port. The plugins "Docs" button opens the page in the language the app actually displays

✓ Release notes: the release-notes/notes.txt file contained two sets of notes (the current version, then an old one); the release generator kept the last one, so the release would have shown the old notes. It now contains only the current version, and a test checks that each language appears only once

✓ 1.3.4 audit: 671 routes called with 3 sets of invalid data, navigation through the 24 pages of the interface with no JavaScript error, 8 consistent languages (4,208 keys), static code analysis. Limits: about thirty routes still return an internal error if an incorrect data type is sent to them directly (a list instead of text) — the interface never does that; nothing was tested on a real Mac, a real Windows PC or with real printers

✓ LXC / Linux: the "Failed to inhibit: Access denied" journal message (sleep lock refused inside a container) is no longer repeated: Stellio notes the refusal once and stops retrying. The installer's watchdog writes its messages without accents (they showed as "r<C3><A9>pond" on a non-UTF-8 console), waits 30 s for Stellio to answer instead of 20 s and, while the process is working hard (over 20% of a core), tolerates up to 10 failures instead of 3 before restarting. Cause of a restart loop seen on 3 December: not proven (hypothesis: service busy with a scan, so the ping was too slow); not tested on a real container

✓ TigerTag on Mac: automatic detection of the TigerTag Studio session is faster (cache folders and files without a token are skipped) and tries the most recent tokens first, up to 25 instead of 8. When TigerTag (Google) rejects the tokens, the message now gives the real reason returned (for example TOKEN_EXPIRED) and says what to do: reopen TigerTag Studio, sign in again with Google, then rerun the detection. Not verified on a real Mac: the exact cause of the rejection (expired session or stale token left in the files) still has to be confirmed from the message shown

✓ Security (following an external audit, checked point by point): new passwords must be at least 8 characters (registration, guest accounts and reset; existing accounts stay valid); failed sign-in attempts are also limited per IP address (20 per 5 minutes) in addition to per username; archives (zip, tar, rar, 7z) are refused beyond 100,000 files or 20 GB uncompressed; the session cookie automatically becomes Secure when access is over HTTPS (reverse proxy or tunnel); the STELLIO_BIND variable lets you listen on a single address (for example 127.0.0.1); the install-pi.sh script now installs the latest published release by default instead of the main branch, accepts STELLIO_REF to pin a version, and saves local changes to a .patch file before updating. Not changed: HTTPS (to be provided by a reverse proxy or tunnel), CSP (needed by the current interface), pinned dependency versions

✓ Elegoo Centauri Carbon 2 (issue #26, printer shown "Offline" while another tool sees it): on recent firmware (02.x) the printer no longer answers the MQTT registration but does send its state; Stellio waited for that answer and stayed "Offline". It now treats the printer as connected as soon as it receives its state, accepts an "ok" registration reply, merges partial states correctly, finds the serial number through the printer's /system/info page when network discovery fails, and tries WebSocket port 9001 if port 1883 is closed. Refusal causes (wrong access code, registration refused) are written to the logs. Hypothesis deduced from other projects' documentation and the firmware stated in the issue; not tested on a real CC2

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Spulen-Inventar: Eine Schaltfläche „Duplizieren“ an jeder manuellen Spule öffnet das vorausgefüllte Formular (die Kopie ist eine neue Spule: Restgewicht = Gesamtgewicht) mit dem Feld „Anzahl der Exemplare“ (1 bis 20); praktisch, wenn man dieselbe Spule mehrfach besitzt. Im Browser mit simulierten Daten getestet: 3 Kopien erstellt, das Original unverändert

✓ Manuelles Inventar: Das Fenster „Spule duplizieren“ (sowie Hinzufügen/Bearbeiten) ist auf mehrere Spalten verteilt und passt jetzt vollständig auf den Bildschirm, ohne Scrollen

✓ TigerTag: Befinden sich mehrere identische Spulen (gleicher Name, gleiches Material, gleiche Marke und Farbe) in TigerTag Studio, fasst das Stellio-Inventar sie auf einer Karte mit einem Badge „+1“, „+2“, „+3“ … zusammen (Anzahl der zusätzlichen Spulen); der Tooltip des Badges listet das Restgewicht jeder Spule auf. Die Spulenauswahl (Zuweisung zu einer Datei) zeigt weiterhin jede Spule einzeln. Im Browser mit einem simulierten Inventar getestet, nicht mit einem echten TigerTag-Studio-Konto; hätten zwei Spulen in Studio dieselbe Kennung, blieben sie bei der Zuweisung nicht unterscheidbar

✓ Plugins: Im Katalog ragten die Schaltflächen der Karten („Neu installieren“, „Docs“, „Plugin-Seite“) über die Karte hinaus und die letzte wurde abgeschnitten, weil die Zeile seit dem Hinzufügen der Schaltfläche „Docs“ nicht mehr umbrechen konnte. Die Zeile bricht jetzt um, wenn der Platz fehlt. In Chromium mit einem simulierten Katalog gemessen: vorher 5 px Überstand bei 1800 px Breite, nachher kein Überstand. Deine genaue Fensterbreite und Schriftgröße habe ich nicht nachgestellt

✓ TigerTag: Bei identischen Spulen zeigt die Karte jetzt die am meisten verbrauchte Spule (geringstes Gewicht). Die Filament-Prüfungen (vor dem Druck, Dateikompatibilität, druckbare Dateien, Warnung bei niedrigem Bestand) zählen das Gesamtgewicht der identischen Spulen; reicht eine Spule allein nicht, das Gesamtgewicht aber schon, weist eine Warnung darauf hin, dass die Spule während des Drucks oder vor dem Start gewechselt werden muss

✓ TigerTag: Die Anzahl der Spulen konnte in Stellio höher sein als in TigerTag Studio (gemeldeter Fall: 3 Spulen mehr). Hypothese, nicht mit einem echten Konto überprüft: Studio fasst Spulen mit zwei Zwillings-Tags (verkettetes Symbol) zusammen, während Stellio sie doppelt zählte. Stellio verwirft jetzt eine Spule, wenn ein „twin“-Feld einer anderen Spule auf sie verweist; ohne ein solches Feld ändert sich nichts. Zur Prüfung /api/filament/tigertag?diagnostic=1 im Browser öffnen (in Stellio angemeldet): Es zeigt die Rohfelder des Inventars und die Anzahl der verworfenen Spulen

✓ Bibliothek: Bei der Sortierung nach Ordner sind die Ordnerabschnitte jetzt standardmäßig eingeklappt; ein Klick auf die Kopfzeile (oder den Pfeil) klappt einen Ordner auf, und die Wahl wird gespeichert. Ordner, die Sie vor 1.3.4 ein- oder ausgeklappt hatten, sind wieder eingeklappt

✓ Kopfzeile: Wenn auf einem großen Bildschirm der Fortschrittsbalken für Vorschaubilder angezeigt wurde, brach der rechte Bereich (Sortierung, Ansichten, Filter, Dateizähler) in zwei Zeilen um und verschob die ganze Kopfzeile; er bleibt jetzt in einer Zeile

✓ Manuelles Inventar: Die Karten zeigten zwei identische Etikett-Schaltflächen (die von Stellio und die des Etiketten-Moduls); es bleibt nur eine

✓ Spoolman: Eine Serveradresse ohne „http://“ (z. B. 192.168.1.5:7912) führte zu „Ein interner Fehler ist aufgetreten“. Sie wird jetzt automatisch ergänzt; eine ungültige Adresse oder ein Server, der nicht mit JSON antwortet, zeigt eine klare Meldung. Mit Test-Servern geprüft, nicht mit einem echten Spoolman

✓ Downloads: Ein ohne „https://“ eingefügter Link (z. B. www.printables.com/model/123) wurde nicht erkannt und endete in einem „internen Fehler“. Er wird jetzt automatisch ergänzt; ein ungültiger Link oder eine zu langsame Seite zeigt eine genaue Meldung. Getestet wurden die Link-Normalisierung und die Meldungen, keine echten Downloads

✓ Oberfläche: Ein Datei-, Drucker- oder Aufgabenname mit Apostroph oder Anführungszeichen („Bob's benchy.jpg“) machte die zugehörigen Schaltflächen unbrauchbar (Druckfoto öffnen, Druckerwartung, „Wiederholen“ im 3D-Viewer, GitHub-Link der Rückmeldungen) und erlaubte das Einschleusen von Code über einen Dateinamen. Diese Schaltflächen maskieren den Text jetzt korrekt. Per Code-Analyse und automatischem Test geprüft, nicht in jedem Browser

✓ Sicherungen: Die Sicherheitskopie vor einer Wiederherstellung und vor der Migration der Geheimnisse zu AES-256-GCM kopierte nur die Datenbankdatei, ohne die jüngsten Schreibvorgänge im WAL-Journal von SQLite (an einer Testdatenbank gemessen: die Kopie enthielt nicht einmal die Tabelle). Sie nutzt jetzt die Backup-API von SQLite. Die Wiederherstellung läuft außerdem über eine temporäre Datei und löscht veraltete .db-wal-/.db-shm-Dateien (Vorsichtsmaßnahme: Ich konnte ohne sie keine Beschädigung auslösen)

✓ Robustheit: Etwa zwanzig Routen (Projekt, Quelle oder Tag anlegen, Anmeldung, Druckverlauf …) antworteten mit „interner Fehler“, wenn ein Client statt Text einen leeren Wert (null) sendete; sie behandeln ihn jetzt als leeres Feld. Der Fernzugriff verwendet für seinen Port keine Variable mehr, die nur im Hauptstart existiert. Die Schaltfläche „Docs“ der Plugins öffnet die Seite in der Sprache, die die App tatsächlich anzeigt

✓ Versionshinweise: Die Datei release-notes/notes.txt enthielt zwei Notizsätze (die aktuelle und eine alte Version); der Release-Generator behielt den letzten, sodass das Release die alten Notizen angezeigt hätte. Sie enthält jetzt nur noch die aktuelle Version, und ein Test prüft, dass jede Sprache nur einmal vorkommt

✓ Audit der Version 1.3.4: 671 Routen mit 3 Sätzen ungültiger Daten aufgerufen, Navigation durch die 24 Seiten der Oberfläche ohne JavaScript-Fehler, 8 konsistente Sprachen (4.208 Schlüssel), statische Code-Analyse. Grenzen: Etwa dreißig Routen liefern weiterhin einen internen Fehler, wenn ihnen direkt ein falscher Datentyp geschickt wird (eine Liste statt Text) — die Oberfläche tut das nie; nichts wurde auf einem echten Mac, einem echten Windows-PC oder mit echten Druckern getestet

✓ LXC / Linux: Die Journal-Meldung „Failed to inhibit: Access denied“ (Ruhezustandssperre im Container verweigert) wird nicht mehr wiederholt: Stellio merkt sich die Ablehnung und versucht es nicht erneut. Der Watchdog des Installers schreibt seine Meldungen ohne Akzente (auf einer Nicht-UTF-8-Konsole erschienen sie als „r<C3><A9>pond“), wartet 30 s statt 20 s auf die Antwort von Stellio und toleriert, solange der Prozess stark ausgelastet ist (über 20 % eines Kerns), bis zu 10 statt 3 Fehlversuche vor dem Neustart. Ursache einer Neustartschleife vom 3. Dezember: nicht bewiesen (Hypothese: Dienst durch einen Scan ausgelastet, daher zu langsames Ping); nicht in einem echten Container getestet

✓ TigerTag auf dem Mac: Die automatische Erkennung der TigerTag-Studio-Sitzung ist schneller (Cache-Ordner und Dateien ohne Token werden übersprungen) und prüft die neuesten Token zuerst, bis zu 25 statt 8. Lehnt TigerTag (Google) die Token ab, nennt die Meldung jetzt den tatsächlich zurückgegebenen Grund (z. B. TOKEN_EXPIRED) und sagt, was zu tun ist: TigerTag Studio neu öffnen, erneut mit Google anmelden und die Erkennung wiederholen. Auf einem echten Mac nicht überprüft: Die genaue Ursache der Ablehnung (abgelaufene Sitzung oder veraltetes Token in den Dateien) muss anhand der angezeigten Meldung noch bestätigt werden

✓ Sicherheit (nach einem externen Audit, Punkt für Punkt geprüft): Neue Passwörter müssen mindestens 8 Zeichen lang sein (Registrierung, Gastkonten und Zurücksetzen; bestehende Konten bleiben gültig); fehlgeschlagene Anmeldeversuche werden zusätzlich zum Benutzernamen auch pro IP-Adresse begrenzt (20 pro 5 Minuten); Archive (zip, tar, rar, 7z) werden ab 100.000 Dateien oder 20 GB entpackter Größe abgelehnt; das Sitzungs-Cookie wird bei HTTPS-Zugriff (Reverse-Proxy oder Tunnel) automatisch Secure; mit der Variable STELLIO_BIND lässt sich auf nur einer Adresse lauschen (z. B. 127.0.0.1); das Skript install-pi.sh installiert standardmäßig die neueste veröffentlichte Version statt des main-Zweigs, akzeptiert STELLIO_REF zum Festlegen einer Version und sichert lokale Änderungen vor dem Update in einer .patch-Datei. Nicht geändert: HTTPS (über Reverse-Proxy oder Tunnel bereitzustellen), CSP (für die aktuelle Oberfläche nötig), feste Abhängigkeitsversionen

✓ Elegoo Centauri Carbon 2 (Issue #26, Drucker „Offline“ angezeigt, obwohl ein anderes Tool ihn sieht): Bei neuer Firmware (02.x) antwortet der Drucker nicht mehr auf die MQTT-Registrierung, sendet aber seinen Status; Stellio wartete auf diese Antwort und blieb „Offline“. Jetzt gilt der Drucker als verbunden, sobald sein Status eintrifft, die Registrierungsantwort „ok“ wird akzeptiert, Teilstatus werden korrekt zusammengeführt, die Seriennummer wird über die Seite /system/info des Druckers gefunden, wenn die Netzwerkerkennung scheitert, und der WebSocket-Port 9001 wird versucht, wenn Port 1883 geschlossen ist. Ablehnungsgründe (falscher Zugangscode, abgelehnte Registrierung) stehen in den Logs. Hypothese aus der Dokumentation anderer Projekte und der in der Issue genannten Firmware abgeleitet; nicht an einer echten CC2 getestet

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Inventario de bobinas: un botón « Duplicar » en cada bobina manual abre la ficha rellenada (la copia es una bobina nueva: peso restante = peso total) con un campo « Número de copias » (de 1 a 20); útil cuando se tiene la misma bobina en varios ejemplares. Probado en un navegador con datos simulados: 3 copias creadas, el original sin cambios

✓ Inventario manual: la ventana « Duplicar bobina » (y Añadir / Editar) se reorganiza en varias columnas y ahora cabe entera en pantalla, sin desplazamiento

✓ TigerTag: cuando hay varias bobinas idénticas (mismo nombre, material, marca y color) en TigerTag Studio, el inventario de Stellio las agrupa en una sola tarjeta con una insignia « +1 », « +2 », « +3 »… (número de bobinas adicionales); la información emergente de la insignia indica el peso restante de cada una. Las listas de selección de bobina (asignación a un archivo) mantienen cada bobina por separado. Probado en un navegador con un inventario simulado, no con una cuenta real de TigerTag Studio; si dos bobinas tuvieran el mismo identificador en Studio, seguirían siendo indistinguibles para la asignación

✓ Plugins: en el catálogo, los botones de las tarjetas (« Reinstalar », « Docs », « Página del plugin ») sobresalían de la tarjeta y el último quedaba cortado, porque la fila ya no podía saltar de línea desde que se añadió el botón « Docs ». Ahora la fila salta de línea cuando falta espacio. Medido en Chromium con un catálogo simulado: antes, 5 px de desbordamiento con 1800 px de ancho; después, ninguno. No reproduje exactamente tu ancho de ventana ni tu tamaño de fuente

✓ TigerTag: con bobinas idénticas, la tarjeta muestra ahora la más gastada (menor peso). Las comprobaciones de filamento (antes de imprimir, compatibilidad del archivo, archivos imprimibles, alerta de stock bajo) cuentan el peso total de las bobinas idénticas; cuando una sola no basta pero el total sí, un aviso indica que habrá que cambiar de bobina durante la impresión o antes de empezar

✓ TigerTag: el número de bobinas podía ser mayor en Stellio que en TigerTag Studio (caso detectado: 3 bobinas más). Hipótesis, no verificada con una cuenta real: Studio fusiona las bobinas con dos etiquetas gemelas (icono en forma de eslabón) mientras que Stellio las contaba dos veces. Ahora Stellio descarta una bobina si un campo « twin » de otra bobina la designa; sin ese campo, nada cambia. Para comprobarlo, abre /api/filament/tigertag?diagnostic=1 en el navegador (con la sesión de Stellio iniciada): muestra los campos en bruto del inventario y el número de bobinas descartadas

✓ Biblioteca: con la ordenación por carpeta, las secciones de carpeta aparecen ahora plegadas por defecto; un clic en la cabecera (o la flecha) despliega una carpeta y la elección se recuerda. Las carpetas que habías plegado o desplegado antes de la 1.3.4 vuelven a estar plegadas

✓ Cabecera: cuando se mostraba la barra de progreso de las miniaturas en una pantalla ancha, la zona derecha (orden, vistas, filtros, contador de archivos) pasaba a dos líneas y desplazaba toda la cabecera; ahora se mantiene en una sola línea

✓ Inventario manual: las tarjetas mostraban dos botones de etiqueta idénticos (el de Stellio y el del módulo de etiquetas); ahora solo queda uno

✓ Spoolman: una dirección de servidor escrita sin « http:// » (por ejemplo 192.168.1.5:7912) provocaba « Ocurrió un error interno ». Ahora se completa automáticamente; una dirección no válida, o un servidor que no responde en JSON, muestra un mensaje claro. Probado con servidores simulados, no con un Spoolman real

✓ Descargas: un enlace pegado sin « https:// » (por ejemplo www.printables.com/model/123) no se reconocía y acababa en « error interno ». Ahora se completa automáticamente; un enlace no válido o un sitio demasiado lento muestra un mensaje preciso. Probado en la normalización del enlace y en los mensajes, no en descargas reales

✓ Interfaz: un nombre de archivo, de impresora o de tarea con un apóstrofo o unas comillas (« Bob's benchy.jpg ») inutilizaba los botones afectados (abrir una foto de impresión, mantenimiento de una impresora, « Reintentar » del visor 3D, enlace de GitHub de los comentarios) y permitía inyectar código mediante un nombre de archivo. Ahora esos botones escapan correctamente el texto. Comprobado mediante análisis del código y una prueba automática, no en todos los navegadores

✓ Copias de seguridad: la copia de seguridad hecha antes de una restauración, y antes de la migración de los secretos a AES-256-GCM, solo copiaba el archivo de la base de datos, sin las escrituras recientes que aún estaban en el diario WAL de SQLite (medido en una base de prueba: la copia ni siquiera contenía la tabla). Ahora usa la API de copia de SQLite. La restauración también pasa por un archivo temporal y elimina los archivos .db-wal / .db-shm obsoletos (precaución: no logré provocar ninguna corrupción sin ello)

✓ Robustez: una veintena de rutas (crear un proyecto, una fuente o una etiqueta, inicio de sesión, historial de impresión…) respondían « error interno » cuando un cliente enviaba un valor vacío (null) en lugar de un texto; ahora lo tratan como un campo vacío. El acceso remoto ya no usa una variable propia del arranque principal para su puerto. El botón « Docs » de los plugins abre la página en el idioma que la aplicación muestra realmente

✓ Notas de versión: el archivo release-notes/notes.txt contenía dos juegos de notas (la versión actual y una antigua); el generador de la release conservaba el último, así que la release habría mostrado las notas antiguas. Ahora solo contiene la versión actual y una prueba verifica que cada idioma aparece una sola vez

✓ Auditoría de la 1.3.4: 671 rutas llamadas con 3 conjuntos de datos no válidos, navegación por las 24 páginas de la interfaz sin errores de JavaScript, 8 idiomas coherentes (4.208 claves), análisis estático del código. Límites: unas treinta rutas siguen devolviendo un error interno si se les envía directamente un tipo de dato incorrecto (una lista en lugar de un texto) — la interfaz nunca lo hace; no se ha probado nada en un Mac real, un Windows real ni con impresoras reales

✓ LXC / Linux: el mensaje « Failed to inhibit: Access denied » del diario (bloqueo de suspensión rechazado en un contenedor) ya no se repite: Stellio anota el rechazo una vez y no insiste. El watchdog del instalador escribe sus mensajes sin tildes (se veían como « r<C3><A9>pond » en una consola que no es UTF-8), espera 30 s la respuesta de Stellio en lugar de 20 s y, mientras el proceso trabaja a fondo (más del 20 % de un núcleo), tolera hasta 10 fallos en lugar de 3 antes de reiniciar. Causa de un bucle de reinicios visto el 3 de diciembre: no demostrada (hipótesis: servicio ocupado con un escaneo, ping demasiado lento); no probado en un contenedor real

✓ TigerTag en Mac: la detección automática de la sesión de TigerTag Studio es más rápida (se omiten las carpetas de caché y los archivos sin token) y prueba primero los tokens más recientes, hasta 25 en lugar de 8. Cuando TigerTag (Google) rechaza los tokens, el mensaje indica ahora el motivo real devuelto (por ejemplo TOKEN_EXPIRED) y qué hacer: reabrir TigerTag Studio, volver a iniciar sesión con Google y repetir la detección. No verificado en un Mac real: la causa exacta del rechazo (sesión caducada o token obsoleto en los archivos) debe confirmarse con el mensaje mostrado

✓ Seguridad (tras una auditoría externa, verificada punto por punto): las contraseñas nuevas deben tener al menos 8 caracteres (registro, cuentas de invitado y restablecimiento; las cuentas existentes siguen siendo válidas); los intentos fallidos de inicio de sesión también se limitan por dirección IP (20 cada 5 minutos) además del nombre de usuario; se rechazan los archivos comprimidos (zip, tar, rar, 7z) de más de 100 000 archivos o 20 GB descomprimidos; la cookie de sesión pasa automáticamente a Secure cuando el acceso es por HTTPS (proxy inverso o túnel); la variable STELLIO_BIND permite escuchar en una sola dirección (por ejemplo 127.0.0.1); el script install-pi.sh instala por defecto la última versión publicada en lugar de la rama main, acepta STELLIO_REF para fijar una versión y guarda los cambios locales en un archivo .patch antes de actualizar. Sin cambios: HTTPS (a proporcionar mediante proxy inverso o túnel), CSP (necesaria para la interfaz actual), versiones fijas de dependencias

✓ Elegoo Centauri Carbon 2 (issue #26, impresora « Sin conexión » aunque otra herramienta la ve): en el firmware reciente (02.x) la impresora ya no responde al registro MQTT pero sí envía su estado; Stellio esperaba esa respuesta y seguía « Sin conexión ». Ahora la considera conectada en cuanto recibe su estado, acepta la respuesta de registro « ok », fusiona bien los estados parciales, encuentra el número de serie mediante la página /system/info de la impresora si falla la detección en red, y prueba el puerto WebSocket 9001 si el puerto 1883 está cerrado. Las causas de rechazo (código de acceso incorrecto, registro rechazado) se escriben en los registros. Hipótesis deducida de la documentación de otros proyectos y del firmware indicado en la issue; no probado en una CC2 real

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Inventário de bobinas: um botão « Duplicar » em cada bobina manual abre a ficha preenchida (a cópia é uma bobina nova: peso restante = peso total) com um campo « Número de cópias » (de 1 a 20); útil quando se tem a mesma bobina em vários exemplares. Testado em um navegador com dados simulados: 3 cópias criadas, o original inalterado

✓ Inventário manual: a janela « Duplicar bobina » (e Adicionar / Editar) foi reorganizada em várias colunas e agora cabe inteira na tela, sem rolagem

✓ TigerTag: quando há várias bobinas idênticas (mesmo nome, material, marca e cor) no TigerTag Studio, o inventário do Stellio as agrupa em um único cartão com um selo « +1 », « +2 », « +3 »… (número de bobinas adicionais); a dica do selo lista o peso restante de cada uma. As listas de escolha de bobina (atribuição a um arquivo) mantêm cada bobina separada. Testado em um navegador com um inventário simulado, não com uma conta real do TigerTag Studio; se duas bobinas tivessem o mesmo identificador no Studio, continuariam indistinguíveis para a atribuição

✓ Plugins: no catálogo, os botões dos cartões (« Reinstalar », « Docs », « Página do plugin ») ultrapassavam o cartão e o último ficava cortado, porque a linha não podia mais quebrar desde que o botão « Docs » foi adicionado. Agora a linha quebra quando falta espaço. Medido no Chromium com um catálogo simulado: antes, 5 px de excesso com 1800 px de largura; depois, nenhum. Não reproduzi exatamente a largura da sua janela nem o tamanho da fonte

✓ TigerTag: com bobinas idênticas, o cartão agora mostra a mais usada (menor peso). As verificações de filamento (antes de imprimir, compatibilidade do arquivo, arquivos imprimíveis, alerta de estoque baixo) contam o peso total das bobinas idênticas; quando uma só não basta mas o total basta, um aviso indica que será preciso trocar de bobina durante a impressão ou antes de começar

✓ TigerTag: o número de bobinas podia ser maior no Stellio do que no TigerTag Studio (caso relatado: 3 bobinas a mais). Hipótese, não verificada com uma conta real: o Studio une as bobinas com duas etiquetas gêmeas (ícone em forma de elo) enquanto o Stellio as contava duas vezes. Agora o Stellio descarta uma bobina se um campo « twin » de outra bobina a designa; sem esse campo, nada muda. Para verificar, abra /api/filament/tigertag?diagnostic=1 no navegador (com a sessão do Stellio iniciada): mostra os campos brutos do inventário e o número de bobinas descartadas

✓ Biblioteca: com a ordenação por pasta, as seções de pasta agora ficam recolhidas por padrão; um clique no cabeçalho (ou na seta) expande uma pasta e a escolha é memorizada. As pastas que você tinha recolhido ou expandido antes da 1.3.4 voltam a ficar recolhidas

✓ Cabeçalho: quando a barra de progresso das miniaturas aparecia em uma tela larga, a área da direita (ordenação, vistas, filtros, contador de arquivos) quebrava em duas linhas e deslocava todo o cabeçalho; agora fica em uma única linha

✓ Inventário manual: os cartões mostravam dois botões de etiqueta idênticos (o do Stellio e o do módulo de etiquetas); agora resta apenas um

✓ Spoolman: um endereço de servidor digitado sem « http:// » (por exemplo 192.168.1.5:7912) provocava « Ocorreu um erro interno ». Agora é completado automaticamente; um endereço inválido, ou um servidor que não responde em JSON, mostra uma mensagem clara. Testado com servidores simulados, não com um Spoolman real

✓ Downloads: um link colado sem « https:// » (por exemplo www.printables.com/model/123) não era reconhecido e acabava em « erro interno ». Agora é completado automaticamente; um link inválido ou um site lento demais mostra uma mensagem precisa. Testado na normalização do link e nas mensagens, não em downloads reais

✓ Interface: um nome de arquivo, de impressora ou de tarefa contendo apóstrofo ou aspas (« Bob's benchy.jpg ») tornava inutilizáveis os botões envolvidos (abrir uma foto de impressão, manutenção de uma impressora, « Tentar novamente » do visualizador 3D, link do GitHub dos comentários) e permitia injetar código por um nome de arquivo. Esses botões agora escapam corretamente o texto. Verificado por análise do código e teste automático, não em todos os navegadores

✓ Backups: a cópia de segurança feita antes de uma restauração, e antes da migração dos segredos para AES-256-GCM, copiava apenas o arquivo do banco, sem as gravações recentes ainda no diário WAL do SQLite (medido em um banco de teste: a cópia nem continha a tabela). Agora usa a API de backup do SQLite. A restauração também passa por um arquivo temporário e apaga os arquivos .db-wal / .db-shm obsoletos (precaução: não consegui provocar nenhuma corrupção sem isso)

✓ Robustez: umas vinte rotas (criar um projeto, uma fonte ou uma etiqueta, login, histórico de impressão…) respondiam « erro interno » quando um cliente enviava um valor vazio (null) no lugar de um texto; agora o tratam como um campo vazio. O acesso remoto não usa mais uma variável própria da inicialização principal para a sua porta. O botão « Docs » dos plugins abre a página no idioma realmente exibido pelo aplicativo

✓ Notas de versão: o arquivo release-notes/notes.txt continha dois conjuntos de notas (a versão atual e uma antiga); o gerador da release mantinha o último, então a release teria exibido as notas antigas. Agora contém apenas a versão atual, e um teste verifica que cada idioma aparece uma única vez

✓ Auditoria da 1.3.4: 671 rotas chamadas com 3 conjuntos de dados inválidos, navegação pelas 24 páginas da interface sem erro de JavaScript, 8 idiomas coerentes (4.208 chaves), análise estática do código. Limites: cerca de trinta rotas ainda devolvem um erro interno se lhes for enviado diretamente um tipo de dado incorreto (uma lista no lugar de um texto) — a interface nunca faz isso; nada foi testado em um Mac real, em um Windows real nem com impressoras reais

✓ LXC / Linux: a mensagem « Failed to inhibit: Access denied » do diário (bloqueio de suspensão recusado em um contêiner) deixa de se repetir: o Stellio registra a recusa uma vez e não insiste. O watchdog do instalador escreve as mensagens sem acentos (apareciam como « r<C3><A9>pond » em um console que não é UTF-8), espera 30 s pela resposta do Stellio em vez de 20 s e, enquanto o processo trabalha a fundo (mais de 20 % de um núcleo), tolera até 10 falhas em vez de 3 antes de reiniciar. Causa de um ciclo de reinícios visto em 3 de dezembro: não comprovada (hipótese: serviço ocupado com uma varredura, ping lento demais); não testado em um contêiner real

✓ TigerTag no Mac: a detecção automática da sessão do TigerTag Studio está mais rápida (pastas de cache e arquivos sem token são ignorados) e testa primeiro os tokens mais recentes, até 25 em vez de 8. Quando o TigerTag (Google) rejeita os tokens, a mensagem agora mostra o motivo real devolvido (por exemplo TOKEN_EXPIRED) e o que fazer: reabrir o TigerTag Studio, entrar novamente com o Google e repetir a detecção. Não verificado em um Mac real: a causa exata da rejeição (sessão expirada ou token antigo deixado nos arquivos) ainda precisa ser confirmada pela mensagem exibida

✓ Segurança (após uma auditoria externa, verificada ponto a ponto): as novas senhas devem ter pelo menos 8 caracteres (registro, contas de convidado e redefinição; as contas existentes continuam válidas); as tentativas de login falhadas também são limitadas por endereço IP (20 a cada 5 minutos), além do nome de usuário; arquivos compactados (zip, tar, rar, 7z) são recusados acima de 100 000 arquivos ou 20 GB descompactados; o cookie de sessão passa automaticamente a Secure quando o acesso é por HTTPS (proxy reverso ou túnel); a variável STELLIO_BIND permite escutar em um único endereço (por exemplo 127.0.0.1); o script install-pi.sh instala por padrão a última versão publicada em vez do ramo main, aceita STELLIO_REF para fixar uma versão e salva as alterações locais em um arquivo .patch antes de atualizar. Não alterados: HTTPS (a fornecer por proxy reverso ou túnel), CSP (necessária à interface atual), versões fixas das dependências

✓ Elegoo Centauri Carbon 2 (issue #26, impressora « Offline » embora outra ferramenta a veja): no firmware recente (02.x) a impressora não responde mais ao registro MQTT, mas envia seu estado; o Stellio esperava essa resposta e ficava « Offline ». Agora considera a impressora conectada assim que recebe o estado, aceita a resposta de registro « ok », une corretamente os estados parciais, encontra o número de série pela página /system/info da impressora quando a descoberta de rede falha e tenta a porta WebSocket 9001 se a porta 1883 estiver fechada. As causas de recusa (código de acesso incorreto, registro recusado) são gravadas nos logs. Hipótese deduzida da documentação de outros projetos e do firmware indicado na issue; não testado em uma CC2 real

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Inventario delle bobine: un pulsante « Duplica » su ogni bobina manuale apre la scheda precompilata (la copia è una bobina nuova: peso residuo = peso totale) con un campo « Numero di copie » (da 1 a 20); utile quando si ha la stessa bobina in più esemplari. Provato in un browser con dati simulati: 3 copie create, l'originale invariato

✓ Inventario manuale: la finestra « Duplica bobina » (e Aggiungi / Modifica) è riorganizzata su più colonne e ora entra interamente nello schermo, senza scorrimento

✓ TigerTag: quando in TigerTag Studio ci sono più bobine identiche (stesso nome, materiale, marca e colore), l'inventario di Stellio le raggruppa in un'unica scheda con un badge « +1 », « +2 », « +3 »… (numero di bobine in più); il suggerimento del badge elenca il peso residuo di ciascuna. Gli elenchi di scelta della bobina (assegnazione a un file) mantengono ogni bobina separata. Provato in un browser con un inventario simulato, non con un vero account TigerTag Studio; se due bobine avessero lo stesso identificatore in Studio, resterebbero indistinguibili per l'assegnazione

✓ Plugin: nel catalogo, i pulsanti delle schede (« Reinstalla », « Docs », « Pagina del plugin ») uscivano dalla scheda e l'ultimo veniva tagliato, perché la riga non poteva più andare a capo da quando è stato aggiunto il pulsante « Docs ». Ora la riga va a capo quando manca lo spazio. Misurato in Chromium con un catalogo simulato: prima, 5 px di sbordo a 1800 px di larghezza; dopo, nessuno. Non ho riprodotto esattamente la larghezza della tua finestra né la dimensione del carattere

✓ TigerTag: con bobine identiche, la scheda mostra ora quella più consumata (peso minore). I controlli del filamento (prima della stampa, compatibilità del file, file stampabili, avviso di scorta bassa) contano il peso totale delle bobine identiche; quando una sola non basta ma il totale sì, un avviso indica che servirà cambiare bobina durante la stampa o prima di avviare

✓ TigerTag: il numero di bobine poteva essere maggiore in Stellio che in TigerTag Studio (caso segnalato: 3 bobine in più). Ipotesi, non verificata con un account reale: Studio unisce le bobine con due tag gemelli (icona a forma di anello) mentre Stellio le contava due volte. Ora Stellio scarta una bobina se un campo « twin » di un'altra bobina la indica; senza quel campo non cambia nulla. Per verificare, apri /api/filament/tigertag?diagnostic=1 nel browser (con la sessione di Stellio aperta): mostra i campi grezzi dell'inventario e il numero di bobine scartate

✓ Libreria: con l'ordinamento per cartella, le sezioni delle cartelle sono ora chiuse per impostazione predefinita; un clic sull'intestazione (o sulla freccia) apre una cartella e la scelta viene ricordata. Le cartelle che avevi chiuso o aperto prima della 1.3.4 tornano chiuse

✓ Intestazione: quando la barra di avanzamento delle miniature era visibile su uno schermo largo, l'area di destra (ordinamento, viste, filtri, contatore dei file) andava su due righe e spostava tutta l'intestazione; ora resta su una sola riga

✓ Inventario manuale: le schede mostravano due pulsanti etichetta identici (quello di Stellio e quello del modulo etichette); ne resta uno solo

✓ Spoolman: un indirizzo di server digitato senza « http:// » (per esempio 192.168.1.5:7912) provocava « Si è verificato un errore interno ». Ora viene completato automaticamente; un indirizzo non valido, o un server che non risponde in JSON, mostra un messaggio chiaro. Provato con server simulati, non con un vero Spoolman

✓ Download: un link incollato senza « https:// » (per esempio www.printables.com/model/123) non veniva riconosciuto e finiva in « errore interno ». Ora viene completato automaticamente; un link non valido o un sito troppo lento mostra un messaggio preciso. Provato sulla normalizzazione del link e sui messaggi, non su download reali

✓ Interfaccia: un nome di file, di stampante o di attività contenente un apostrofo o delle virgolette (« Bob's benchy.jpg ») rendeva inutilizzabili i pulsanti interessati (aprire una foto di stampa, manutenzione di una stampante, « Riprova » del visualizzatore 3D, link GitHub dei feedback) e permetteva di iniettare codice tramite un nome di file. Questi pulsanti ora gestiscono correttamente il testo. Verificato con analisi del codice e test automatico, non in ogni browser

✓ Backup: la copia di sicurezza fatta prima di un ripristino, e prima della migrazione dei segreti ad AES-256-GCM, copiava solo il file del database, senza le scritture recenti ancora nel giornale WAL di SQLite (misurato su un database di prova: la copia non conteneva nemmeno la tabella). Ora usa l'API di backup di SQLite. Il ripristino passa inoltre da un file temporaneo ed elimina i file .db-wal / .db-shm obsoleti (precauzione: non sono riuscito a provocare alcuna corruzione senza di essa)

✓ Robustezza: una ventina di rotte (creazione di un progetto, di una sorgente o di un tag, accesso, cronologia di stampa…) rispondevano « errore interno » quando un client inviava un valore vuoto (null) al posto di un testo; ora lo trattano come un campo vuoto. L'accesso remoto non usa più, per la sua porta, una variabile propria dell'avvio principale. Il pulsante « Docs » dei plugin apre la pagina nella lingua effettivamente mostrata dall'app

✓ Note di versione: il file release-notes/notes.txt conteneva due serie di note (la versione corrente e una vecchia); il generatore della release teneva l'ultima, quindi la release avrebbe mostrato le note vecchie. Ora contiene solo la versione corrente e un test verifica che ogni lingua compaia una sola volta

✓ Audit della 1.3.4: 671 rotte chiamate con 3 serie di dati non validi, navigazione nelle 24 pagine dell'interfaccia senza errori JavaScript, 8 lingue coerenti (4.208 chiavi), analisi statica del codice. Limiti: circa trenta rotte restituiscono ancora un errore interno se si invia loro direttamente un tipo di dato errato (un elenco al posto di un testo) — l'interfaccia non lo fa mai; nulla è stato provato su un vero Mac, un vero Windows né con stampanti reali

✓ LXC / Linux: il messaggio « Failed to inhibit: Access denied » del journal (blocco della sospensione rifiutato in un container) non viene più ripetuto: Stellio registra il rifiuto una volta e non insiste. Il watchdog dell'installatore scrive i messaggi senza accenti (apparivano come « r<C3><A9>pond » su una console non UTF-8), attende 30 s la risposta di Stellio invece di 20 s e, finché il processo lavora a pieno (oltre il 20 % di un core), tollera fino a 10 errori invece di 3 prima di riavviare. Causa di un ciclo di riavvii visto il 3 dicembre: non provata (ipotesi: servizio occupato da una scansione, ping troppo lento); non testato su un container reale

✓ TigerTag su Mac: il rilevamento automatico della sessione di TigerTag Studio è più veloce (cartelle di cache e file senza token vengono ignorati) e prova prima i token più recenti, fino a 25 invece di 8. Quando TigerTag (Google) rifiuta i token, il messaggio indica ora il motivo reale restituito (ad esempio TOKEN_EXPIRED) e cosa fare: riaprire TigerTag Studio, accedere di nuovo con Google e ripetere il rilevamento. Non verificato su un Mac reale: la causa esatta del rifiuto (sessione scaduta o token obsoleto lasciato nei file) resta da confermare con il messaggio mostrato

✓ Sicurezza (a seguito di un audit esterno, verificato punto per punto): le nuove password devono avere almeno 8 caratteri (registrazione, account ospite e reimpostazione; gli account esistenti restano validi); i tentativi di accesso falliti sono limitati anche per indirizzo IP (20 ogni 5 minuti) oltre che per nome utente; gli archivi (zip, tar, rar, 7z) vengono rifiutati oltre 100.000 file o 20 GB decompressi; il cookie di sessione diventa automaticamente Secure quando l'accesso avviene in HTTPS (reverse proxy o tunnel); la variabile STELLIO_BIND permette di ascoltare su un solo indirizzo (ad esempio 127.0.0.1); lo script install-pi.sh installa per impostazione predefinita l'ultima versione pubblicata invece del ramo main, accetta STELLIO_REF per bloccare una versione e salva le modifiche locali in un file .patch prima di aggiornare. Non modificati: HTTPS (da fornire con reverse proxy o tunnel), CSP (necessaria all'interfaccia attuale), versioni bloccate delle dipendenze

✓ Elegoo Centauri Carbon 2 (issue #26, stampante « Offline » anche se un altro strumento la vede): sui firmware recenti (02.x) la stampante non risponde più alla registrazione MQTT ma invia il suo stato; Stellio attendeva quella risposta e restava « Offline ». Ora considera la stampante connessa appena riceve il suo stato, accetta la risposta di registrazione « ok », unisce correttamente gli stati parziali, trova il numero di serie tramite la pagina /system/info della stampante se il rilevamento di rete fallisce e prova la porta WebSocket 9001 se la porta 1883 è chiusa. Le cause di rifiuto (codice di accesso errato, registrazione rifiutata) vengono scritte nei log. Ipotesi dedotta dalla documentazione di altri progetti e dal firmware indicato nell'issue; non testato su una CC2 reale

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 料盘库存：每个手动料盘上新增“复制”按钮，打开已预填的表单（副本是新料盘：剩余重量 = 总重量），并带有“份数”字段（1 到 20）；适合同一种料盘有多个的情况。已在浏览器中用模拟数据测试：创建了 3 个副本，原料盘不变

✓ 手动库存：“复制料盘”窗口（以及添加/编辑）改为多列布局，现在可完整显示在屏幕上，无需滚动

✓ TigerTag：当 TigerTag Studio 中有多个相同的料盘（名称、材料、品牌和颜色都相同）时，Stellio 库存会把它们合并到一张卡片上，并显示“+1”“+2”“+3”……徽章（多出的料盘数量）；徽章的提示会列出每个料盘的剩余重量。选择料盘的列表（分配给文件）仍然分别显示每个料盘。已在浏览器中用模拟库存测试，未使用真实的 TigerTag Studio 账户；如果两个料盘在 Studio 中的标识相同，它们在分配时仍然无法区分

✓ 插件：在目录中，卡片上的按钮（“重新安装”“Docs”“插件页面”）超出了卡片，最后一个被截断，原因是添加“Docs”按钮后这一行无法换行。现在空间不足时会自动换行。已在 Chromium 中用模拟目录测量：修复前在 1800 px 宽度下溢出 5 px，修复后不再溢出。我没有精确复现你的窗口宽度和字体大小

✓ TigerTag：对于相同的料盘，卡片现在显示用得最多的那个（重量最低）。耗材检查（打印前、文件兼容性、可打印文件、低库存提醒）会计入相同料盘的总重量；当单个料盘不够但总量足够时，会提示需要在打印中途或开始前更换料盘

✓ TigerTag：Stellio 中的料盘数量可能比 TigerTag Studio 多（已报告的情况：多了 3 个）。假设（尚未用真实账户验证）：Studio 会合并带有两个孪生标签的料盘（链接形图标），而 Stellio 把它们算了两次。现在，如果另一个料盘的“twin”字段指向某个料盘，Stellio 就会排除它；没有这种字段时不会有任何变化。要验证，请在浏览器中（已登录 Stellio）打开 /api/filament/tigertag?diagnostic=1：它会显示库存的原始字段和被排除的料盘数量

✓ 资源库：按文件夹排序时，文件夹分区现在默认折叠；点击标题（或箭头）即可展开某个文件夹，并会记住该选择。1.3.4 之前你折叠或展开过的文件夹会恢复为折叠状态

✓ 页眉：在宽屏上显示缩略图进度条时，右侧区域（排序、视图、筛选、文件计数）会换成两行并使整个页眉错位；现在保持单行

✓ 手动库存：卡片上出现了两个相同的标签按钮（Stellio 自带的和标签模块的）；现在只保留一个

✓ Spoolman：输入不带“http://”的服务器地址（例如 192.168.1.5:7912）会出现“发生内部错误”。现在会自动补全；地址无效或服务器不以 JSON 响应时会显示清晰的提示。已用模拟服务器测试，未在真实的 Spoolman 上测试

✓ 下载：粘贴不带“https://”的链接（例如 www.printables.com/model/123）无法被识别，最终显示“内部错误”。现在会自动补全；链接无效或网站响应过慢时会显示明确的提示。已测试链接规范化和提示信息，未进行真实下载测试

✓ 界面：文件名、打印机名或任务名含有撇号或引号（“Bob's benchy.jpg”）时，相关按钮（打开打印照片、打印机维护、3D 查看器的“重试”、反馈的 GitHub 链接）会失效，并且可能通过文件名注入代码。这些按钮现在会正确转义文本。已通过代码分析和自动化测试验证，未在每种浏览器中验证

✓ 备份：恢复前（以及将密钥迁移到 AES-256-GCM 前）做的安全副本只复制了数据库文件，没有包含仍在 SQLite WAL 日志中的最新写入（在测试数据库上实测：副本里连表都没有）。现在改用 SQLite 的备份 API。恢复时还会先写入临时文件，并删除过期的 .db-wal / .db-shm 文件（预防措施：没有它我也无法触发损坏）

✓ 稳健性：约二十个路由（创建项目、来源或标签、登录、打印历史等）在客户端发送空值（null）而非文本时会返回“内部错误”；现在会把它当作空字段处理。远程访问不再使用仅存在于主启动流程中的变量作为端口。插件的“Docs”按钮会用应用实际显示的语言打开页面

✓ 版本说明：release-notes/notes.txt 文件里有两套说明（当前版本和一个旧版本）；发布生成器保留最后一套，因此发布页会显示旧说明。现在文件只包含当前版本，并有测试确保每种语言只出现一次

✓ 1.3.4 审计：用 3 组无效数据调用了 671 个路由，浏览界面的 24 个页面没有 JavaScript 错误，8 种语言保持一致（4,208 个键），并做了静态代码分析。局限：如果直接向约三十个路由发送错误的数据类型（用列表代替文本），它们仍会返回内部错误——界面从不这样做；未在真实的 Mac、真实的 Windows 或真实的打印机上测试

✓ LXC / Linux：日志中的“Failed to inhibit: Access denied”（容器内禁止休眠锁被拒绝）不再重复出现：Stellio 只记录一次拒绝，不再重试。安装程序的看门狗改用无重音的消息（在非 UTF-8 控制台上会显示为“r<C3><A9>pond”），等待 Stellio 响应的时间由 20 秒改为 30 秒，并且在进程高负载（占用超过一个核心的 20%）时，重启前容忍最多 10 次失败而不是 3 次。12 月 3 日出现的重启循环原因：未证实（假设：服务忙于扫描，ping 响应过慢）；未在真实容器中测试

✓ Mac 上的 TigerTag：自动检测 TigerTag Studio 会话更快（跳过缓存文件夹和不含令牌的文件），并优先尝试最新的令牌，最多 25 个而不是 8 个。当 TigerTag（Google）拒绝令牌时，提示信息现在会给出返回的真实原因（例如 TOKEN_EXPIRED），并说明该怎么做：重新打开 TigerTag Studio，用 Google 重新登录，然后再次运行检测。尚未在真实 Mac 上验证：拒绝的确切原因（会话过期或文件中残留的旧令牌）仍需根据显示的信息确认

✓ 安全（根据外部审计，已逐项核实）：新密码至少 8 个字符（注册、访客账户和重置；现有账户仍然有效）；除用户名外，登录失败还按 IP 地址限制（每 5 分钟 20 次）；压缩包（zip、tar、rar、7z）解压后超过 100,000 个文件或 20 GB 时会被拒绝；通过 HTTPS（反向代理或隧道）访问时，会话 Cookie 会自动设为 Secure；变量 STELLIO_BIND 可让服务只监听一个地址（例如 127.0.0.1）；install-pi.sh 脚本默认安装最新发布的版本而不是 main 分支，支持用 STELLIO_REF 固定版本，并在更新前将本地修改保存为 .patch 文件。未更改：HTTPS（需由反向代理或隧道提供）、CSP（当前界面需要）、依赖版本锁定

✓ Elegoo Centauri Carbon 2（issue #26：打印机显示“离线”，但其他工具能看到它）：在较新的固件（02.x）上，打印机不再响应 MQTT 注册，但会发送状态；Stellio 一直等待该响应，因此保持“离线”。现在只要收到打印机状态就视为已连接，接受“ok”注册响应，正确合并部分状态，在网络发现失败时通过打印机的 /system/info 页面获取序列号，并在 1883 端口关闭时尝试 WebSocket 9001 端口。拒绝原因（访问码错误、注册被拒）会写入日志。该假设来自其他项目的文档和 issue 中提到的固件；尚未在真实 CC2 上测试

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ スプール在庫：手動スプールごとに「複製」ボタンを追加。入力済みのフォームが開き（コピーは新品のスプール：残量 = 総重量）、「コピー数」欄（1～20）があります。同じスプールを複数持っている場合に便利です。ブラウザーで疑似データを使ってテスト済み：3 個のコピーを作成、元のスプールは変更なし

✓ 手動在庫：「スプールを複製」ウィンドウ（および追加／編集）を複数列に再配置し、スクロールなしで画面に収まるようにしました

✓ TigerTag：TigerTag Studio に同一のスプール（名前・素材・ブランド・色が同じ）が複数ある場合、Stellio の在庫では 1 枚のカードにまとめ、「+1」「+2」「+3」…のバッジ（追加分の数）を表示します。バッジのツールチップに各スプールの残量が一覧表示されます。スプールの選択リスト（ファイルへの割り当て）では各スプールを別々のまま表示します。疑似の在庫でブラウザーテスト済みで、実際の TigerTag Studio アカウントでは未テストです。Studio で 2 つのスプールが同じ識別子を持つ場合、割り当てでは区別できないままです

✓ プラグイン：カタログのカードのボタン（「再インストール」「Docs」「プラグインのページ」）がカードからはみ出し、最後のボタンが切れていました。「Docs」ボタンの追加以降、この行が折り返せなくなっていたためです。現在は幅が足りないと折り返します。疑似カタログを使った Chromium での計測：修正前は幅 1800 px で 5 px はみ出し、修正後ははみ出しなし。お使いのウィンドウ幅とフォントサイズは正確には再現していません

✓ TigerTag：同じスプールが複数ある場合、カードには最も使用済みのスプール（重量が最小）を表示します。フィラメントのチェック（印刷前、ファイルの互換性、印刷可能なファイル、在庫僅少の警告）は同じスプールの合計重量で判定し、1 個では足りなくても合計で足りる場合は、印刷中または開始前にスプール交換が必要という警告を表示します

✓ TigerTag：Stellio のスプール数が TigerTag Studio より多くなることがありました（報告例：3 個多い）。仮説（実際のアカウントでは未確認）：Studio は 2 つのツインタグを持つスプール（リンク形のアイコン）を 1 つにまとめますが、Stellio は 2 回数えていました。現在は、他のスプールの「twin」フィールドが指しているスプールを除外します。このフィールドがない場合は何も変わりません。確認するには、Stellio にログインしたブラウザーで /api/filament/tigertag?diagnostic=1 を開くと、在庫の生のフィールドと除外されたスプール数が表示されます

✓ ライブラリ：フォルダー順の並べ替えで、フォルダーのセクションが既定で折りたたまれるようになりました。見出し（または矢印）をクリックすると展開され、その選択は記憶されます。1.3.4 より前に折りたたみ／展開していたフォルダーは折りたたみ状態に戻ります

✓ ヘッダー：広い画面でサムネイルの進行バーが表示されると、右側の領域（並べ替え、表示切替、フィルター、ファイル数）が 2 行に折り返してヘッダー全体がずれていました。現在は 1 行に収まります

✓ 手動在庫：カードに同じラベルボタンが 2 つ表示されていました（Stellio 本体とラベルモジュールのもの）。1 つだけにしました

✓ Spoolman：「http://」を付けずに入力したサーバーアドレス（例：192.168.1.5:7912）で「内部エラーが発生しました」と表示されていました。現在は自動的に補完され、無効なアドレスや JSON で応答しないサーバーには分かりやすいメッセージが表示されます。疑似サーバーでテストしており、実際の Spoolman では未テストです

✓ ダウンロード：「https://」なしで貼り付けたリンク（例：www.printables.com/model/123）が認識されず、「内部エラー」になっていました。現在は自動的に補完され、無効なリンクや応答が遅すぎるサイトには具体的なメッセージが表示されます。リンクの正規化とメッセージをテストしており、実際のダウンロードは未テストです

✓ インターフェース：ファイル名・プリンター名・タスク名にアポストロフィや引用符（「Bob's benchy.jpg」）が含まれると、関連するボタン（印刷写真を開く、プリンターのメンテナンス、3D ビューアーの「再試行」、フィードバックの GitHub リンク）が使えなくなり、ファイル名からコードを注入できる状態でした。これらのボタンはテキストを正しくエスケープするようになりました。コード解析と自動テストで確認しており、すべてのブラウザーでは未確認です

✓ バックアップ：復元前（および秘密情報の AES-256-GCM への移行前）に作る安全コピーは、SQLite の WAL ジャーナルに残っている最新の書き込みを含まず、データベースファイルだけをコピーしていました（テスト用データベースでの実測：コピーにテーブルすら含まれていませんでした）。現在は SQLite のバックアップ API を使います。復元も一時ファイル経由になり、古い .db-wal / .db-shm ファイルを削除します（予防措置：これがなくても破損を再現できませんでした）

✓ 堅牢性：約 20 のルート（プロジェクト・ソース・タグの作成、ログイン、印刷履歴など）は、クライアントがテキストの代わりに空の値（null）を送ると「内部エラー」を返していました。現在は空のフィールドとして扱います。リモートアクセスはポートにメイン起動時だけの変数を使わなくなりました。プラグインの「Docs」ボタンは、アプリが実際に表示している言語でページを開きます

✓ リリースノート：release-notes/notes.txt に 2 セットのノート（現在のバージョンと古いバージョン）が入っており、リリース生成ツールが最後のセットを使うため、古いノートが表示されるところでした。現在は現在のバージョンのみで、各言語が 1 回だけ現れることをテストで確認します

✓ 1.3.4 の監査：無効なデータ 3 種で 671 のルートを呼び出し、インターフェースの 24 ページを巡回して JavaScript エラーはなく、8 言語は整合（4,208 キー）、コードの静的解析も実施しました。制限：約 30 のルートは、誤ったデータ型（テキストの代わりにリスト）を直接送ると内部エラーを返します（インターフェースは決してそうしません）。実際の Mac や Windows、実際のプリンターでは何もテストしていません

✓ LXC / Linux：ジャーナルの「Failed to inhibit: Access denied」（コンテナ内でスリープ抑止が拒否される）が繰り返されなくなりました。Stellio は拒否を 1 回だけ記録し、再試行しません。インストーラーの watchdog はメッセージをアクセントなしで出力し（UTF-8 でないコンソールでは「r<C3><A9>pond」と表示されていました）、Stellio の応答を 20 秒ではなく 30 秒待ち、プロセスが高負荷（1 コアの 20 % 超）の間は再起動までの失敗許容を 3 回から 10 回に増やします。12 月 3 日に見られた再起動ループの原因は未確認（仮説：スキャンで多忙なため ping が遅かった）。実際のコンテナでは未テストです

✓ Mac の TigerTag：TigerTag Studio セッションの自動検出が高速になりました（キャッシュフォルダーとトークンを含まないファイルを除外）。最新のトークンから順に、8 個ではなく最大 25 個を試します。TigerTag（Google）がトークンを拒否した場合、返された本当の理由（例：TOKEN_EXPIRED）と対処法（TigerTag Studio を開き直し、Google で再ログインして検出をやり直す）をメッセージに表示します。実際の Mac では未確認：拒否の正確な原因（セッションの期限切れ、またはファイルに残った古いトークン）は、表示されるメッセージで確認する必要があります

✓ セキュリティ（外部監査を受けて項目ごとに確認）：新しいパスワードは 8 文字以上（登録、ゲストアカウント、リセット。既存のアカウントはそのまま有効）。ログイン失敗はユーザー名に加えて IP アドレス単位でも制限（5 分間に 20 回）。アーカイブ（zip、tar、rar、7z）は展開後 100,000 ファイルまたは 20 GB を超えると拒否。HTTPS（リバースプロキシやトンネル）経由のアクセスではセッションクッキーが自動的に Secure になります。変数 STELLIO_BIND で 1 つのアドレス（例：127.0.0.1）のみで待ち受けできます。install-pi.sh は既定で main ブランチではなく最新の公開バージョンをインストールし、STELLIO_REF でバージョンを固定でき、更新前にローカルの変更を .patch ファイルに保存します。変更なし：HTTPS（リバースプロキシやトンネルで用意）、CSP（現在の画面に必要）、依存関係のバージョン固定

✓ Elegoo Centauri Carbon 2（issue #26：他のツールでは見えるのに「オフライン」と表示される）：新しいファームウェア（02.x）では、プリンターは MQTT 登録に応答しなくなりましたが、状態は送信します。Stellio はその応答を待ち続けて「オフライン」のままでした。現在は状態を受信した時点で接続済みとみなし、登録応答「ok」を受け付け、部分的な状態を正しく統合し、ネットワーク検出に失敗した場合はプリンターの /system/info ページからシリアル番号を取得し、ポート 1883 が閉じている場合は WebSocket のポート 9001 を試します。拒否の原因（アクセスコード誤り、登録拒否）はログに記録されます。他プロジェクトの資料と issue に記載のファームウェアからの推定で、実際の CC2 では未テストです

</details>

## Stellio v1.3.3
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Plugins : les cartes des plugins installés et des plugins intégrés sont maintenant alignées (même hauteur, boutons en bas) ; la description est toujours affichée. Mesuré en test avec des données simulées : hauts et hauteurs identiques. Limite : l'alignement repose sur les sous-grilles CSS (navigateurs récents) ; sur un navigateur ancien les cartes restent en grille simple

✓ Plugins : un badge sur l'icône Plugins (barre de gauche) indique le nombre de mises à jour de plugins disponibles. Il se rafraîchit au démarrage puis toutes les 30 minutes. Limite : testé avec un catalogue simulé, pas encore contre de vraies mises à jour publiées sur GitHub

✓ Plugins : un bouton « Docs » sur chaque plugin officiel ouvre sa page dans la section Plugins de la documentation (https://stellio-app.com/docs/), dans la langue de l'interface. Limite : les pages ne s'ouvrent qu'une fois le site de documentation régénéré et mis en ligne

✓ Documentation : le site de documentation (tools/build_docs.py) a maintenant 2 parties, « Application » et « Plugins » : une page par plugin (20 intégrés et 5 du catalogue) et une vue d'ensemble, en 8 langues (fr, en, de, es, it, pt, ja, zh) avec captures d'écran, recherche et menu communs. Les textes sont rédigés d'après le code et les README. Limites : les captures viennent d'une instance de test avec des données simulées ; les écrans dépendant de matériel (caméras, imprimantes résine, Obico, courtier MQTT) ne sont pas capturés en réel ; les traductions n'ont pas été relues par des natifs

✓ TigerTag : la détection automatique de la session TigerTag Studio fonctionne maintenant sur Mac (~/Library/Application Support et Containers) et sur Linux (~/.config), au lieu de ne chercher que dans les dossiers Windows. Limite : corrigé d'après le fonctionnement de TigerTag Studio sous Windows et testé avec des dossiers simulés, pas sur un vrai Mac

✓ macOS et Linux : audit des fonctions pensées pour Windows. La détection automatique des profils de slicer lit maintenant les dossiers de configuration du Mac (~/Library/Application Support) et de Linux (~/.config), Ollama est retrouvé et démarré sur Mac (même quand Stellio est lancé depuis le Finder), la langue du Mac est reconnue au premier lancement, et les textes du démarrage automatique ne parlent plus que de Windows. Limite : vérifié avec des dossiers simulés, pas sur un vrai Mac

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

✓ Plugins: the cards of installed and built-in plugins are now aligned (same height, buttons at the bottom) and the description is always shown. Measured in a test with simulated data: identical tops and heights. Limit: alignment relies on CSS subgrid (recent browsers); older browsers keep a plain grid

✓ Plugins: a badge on the Plugins icon (left bar) shows the number of available plugin updates. It refreshes at startup then every 30 minutes. Limit: tested with a simulated catalog, not yet against real updates published on GitHub

✓ Plugins: a "Docs" button on each official plugin opens its page in the Plugins section of the documentation (https://stellio-app.com/docs/), in the interface language. Limit: pages only open once the documentation site is regenerated and uploaded

✓ Documentation: the documentation site (tools/build_docs.py) now has 2 parts, "Application" and "Plugins": one page per plugin (20 built-in and 5 catalog) plus an overview, in 8 languages (fr, en, de, es, it, pt, ja, zh) with screenshots and a shared menu and search. Texts are written from the code and READMEs. Limits: screenshots come from a test instance with simulated data; screens that depend on hardware (cameras, resin printers, Obico, MQTT broker) are not captured live; translations have not been reviewed by native speakers

✓ TigerTag: automatic detection of the TigerTag Studio session now works on Mac (~/Library/Application Support and Containers) and Linux (~/.config), instead of only searching Windows folders. Limit: fixed from how TigerTag Studio works on Windows and tested with simulated folders, not on a real Mac

✓ macOS and Linux: audit of features built with Windows in mind. Automatic slicer profile detection now reads the Mac (~/Library/Application Support) and Linux (~/.config) configuration folders, Ollama is found and started on Mac (even when Stellio is launched from the Finder), the Mac language is recognised at first launch, and the startup texts no longer mention only Windows. Limit: checked with simulated folders, not on a real Mac

</details>

<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Plugins: Die Karten der installierten und integrierten Plugins sind jetzt ausgerichtet (gleiche Höhe, Schaltflächen unten) und die Beschreibung wird immer angezeigt. Im Test mit simulierten Daten gemessen: identische Oberkanten und Höhen. Einschränkung: Die Ausrichtung nutzt CSS-Subgrid (aktuelle Browser); ältere Browser behalten ein einfaches Raster

✓ Plugins: Ein Badge am Plugins-Symbol (linke Leiste) zeigt die Anzahl verfügbarer Plugin-Updates. Es wird beim Start und danach alle 30 Minuten aktualisiert. Einschränkung: mit einem simulierten Katalog getestet, noch nicht mit echten auf GitHub veröffentlichten Updates

✓ Plugins: Eine Schaltfläche „Docs“ bei jedem offiziellen Plugin öffnet dessen Seite im Bereich Plugins der Dokumentation (https://stellio-app.com/docs/) in der Sprache der Oberfläche. Einschränkung: Die Seiten öffnen sich erst, wenn die Dokumentationsseite neu erzeugt und hochgeladen ist

✓ Dokumentation: Die Dokumentationsseite (tools/build_docs.py) hat jetzt 2 Teile, „Anwendung“ und „Plugins“: eine Seite pro Plugin (20 integrierte und 5 aus dem Katalog) plus Übersicht, in 8 Sprachen (fr, en, de, es, it, pt, ja, zh) mit Screenshots sowie gemeinsamem Menü und gemeinsamer Suche. Die Texte stammen aus Code und READMEs. Einschränkungen: Die Screenshots stammen aus einer Testinstanz mit simulierten Daten; hardwareabhängige Ansichten (Kameras, Resin-Drucker, Obico, MQTT-Broker) sind nicht live aufgenommen; die Übersetzungen wurden nicht von Muttersprachlern geprüft

✓ TigerTag: Die automatische Erkennung der TigerTag-Studio-Sitzung funktioniert jetzt auf dem Mac (~/Library/Application Support und Containers) und unter Linux (~/.config), statt nur Windows-Ordner zu durchsuchen. Einschränkung: nach der Funktionsweise von TigerTag Studio unter Windows korrigiert und mit simulierten Ordnern getestet, nicht auf einem echten Mac

✓ macOS und Linux: Überprüfung der auf Windows ausgelegten Funktionen. Die automatische Erkennung von Slicer-Profilen liest jetzt die Konfigurationsordner von Mac (~/Library/Application Support) und Linux (~/.config), Ollama wird auf dem Mac gefunden und gestartet (auch wenn Stellio über den Finder gestartet wird), die Mac-Sprache wird beim ersten Start erkannt, und die Autostart-Texte erwähnen nicht mehr nur Windows. Einschränkung: mit simulierten Ordnern geprüft, nicht auf einem echten Mac

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Plugins: las tarjetas de los plugins instalados e integrados ahora están alineadas (misma altura, botones abajo) y la descripción siempre se muestra. Medido en una prueba con datos simulados: partes superiores y alturas idénticas. Límite: la alineación usa subgrid de CSS (navegadores recientes); los antiguos mantienen una cuadrícula simple

✓ Plugins: una insignia en el icono Plugins (barra izquierda) indica el número de actualizaciones de plugins disponibles. Se actualiza al iniciar y después cada 30 minutos. Límite: probado con un catálogo simulado, aún no con actualizaciones reales publicadas en GitHub

✓ Plugins: un botón «Docs» en cada plugin oficial abre su página en la sección Plugins de la documentación (https://stellio-app.com/docs/), en el idioma de la interfaz. Límite: las páginas solo se abren cuando el sitio de documentación se regenera y se sube

✓ Documentación: el sitio de documentación (tools/build_docs.py) tiene ahora 2 partes, «Aplicación» y «Plugins»: una página por plugin (20 integrados y 5 del catálogo) más un resumen, en 8 idiomas (fr, en, de, es, it, pt, ja, zh) con capturas de pantalla, menú y búsqueda comunes. Los textos se redactaron a partir del código y los README. Límites: las capturas proceden de una instancia de prueba con datos simulados; las pantallas que dependen de hardware (cámaras, impresoras de resina, Obico, broker MQTT) no se capturaron en real; las traducciones no las han revisado hablantes nativos

✓ TigerTag: la detección automática de la sesión de TigerTag Studio funciona ahora en Mac (~/Library/Application Support y Containers) y en Linux (~/.config), en lugar de buscar solo en las carpetas de Windows. Límite: corregido según el funcionamiento de TigerTag Studio en Windows y probado con carpetas simuladas, no en un Mac real

✓ macOS y Linux: revisión de las funciones pensadas para Windows. La detección automática de perfiles de slicer lee ahora las carpetas de configuración de Mac (~/Library/Application Support) y Linux (~/.config), Ollama se encuentra y se inicia en Mac (incluso si Stellio se abre desde el Finder), el idioma del Mac se reconoce en el primer arranque y los textos del inicio automático ya no mencionan solo Windows. Límite: comprobado con carpetas simuladas, no en un Mac real

</details>

<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Plugins: os cartões dos plugins instalados e integrados estão agora alinhados (mesma altura, botões em baixo) e a descrição é sempre mostrada. Medido num teste com dados simulados: topos e alturas idênticos. Limite: o alinhamento usa subgrid de CSS (navegadores recentes); os antigos mantêm uma grelha simples

✓ Plugins: um selo no ícone Plugins (barra esquerda) indica o número de atualizações de plugins disponíveis. Atualiza-se no arranque e depois a cada 30 minutos. Limite: testado com um catálogo simulado, ainda não com atualizações reais publicadas no GitHub

✓ Plugins: um botão «Docs» em cada plugin oficial abre a sua página na secção Plugins da documentação (https://stellio-app.com/docs/), no idioma da interface. Limite: as páginas só abrem depois de o site da documentação ser regenerado e colocado online

✓ Documentação: o site da documentação (tools/build_docs.py) tem agora 2 partes, «Aplicação» e «Plugins»: uma página por plugin (20 integrados e 5 do catálogo) mais uma visão geral, em 8 idiomas (fr, en, de, es, it, pt, ja, zh) com capturas de ecrã, menu e pesquisa comuns. Os textos foram escritos a partir do código e dos README. Limites: as capturas vêm de uma instância de teste com dados simulados; os ecrãs que dependem de hardware (câmaras, impressoras de resina, Obico, broker MQTT) não foram capturados em real; as traduções não foram revistas por falantes nativos

✓ TigerTag: a deteção automática da sessão do TigerTag Studio funciona agora no Mac (~/Library/Application Support e Containers) e no Linux (~/.config), em vez de procurar só nas pastas do Windows. Limite: corrigido com base no funcionamento do TigerTag Studio no Windows e testado com pastas simuladas, não num Mac real

✓ macOS e Linux: revisão das funções pensadas para o Windows. A deteção automática de perfis de slicer lê agora as pastas de configuração do Mac (~/Library/Application Support) e do Linux (~/.config), o Ollama é encontrado e iniciado no Mac (mesmo quando o Stellio é aberto a partir do Finder), o idioma do Mac é reconhecido no primeiro arranque e os textos do arranque automático já não falam só do Windows. Limite: verificado com pastas simuladas, não num Mac real

</details>

<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Plugin: le schede dei plugin installati e integrati sono ora allineate (stessa altezza, pulsanti in basso) e la descrizione è sempre mostrata. Misurato in un test con dati simulati: parti superiori e altezze identiche. Limite: l'allineamento usa il subgrid CSS (browser recenti); i browser datati mantengono una griglia semplice

✓ Plugin: un badge sull'icona Plugins (barra a sinistra) indica il numero di aggiornamenti di plugin disponibili. Si aggiorna all'avvio e poi ogni 30 minuti. Limite: provato con un catalogo simulato, non ancora con veri aggiornamenti pubblicati su GitHub

✓ Plugin: un pulsante «Docs» su ogni plugin ufficiale apre la sua pagina nella sezione Plugin della documentazione (https://stellio-app.com/docs/), nella lingua dell'interfaccia. Limite: le pagine si aprono solo dopo aver rigenerato e caricato il sito della documentazione

✓ Documentazione: il sito della documentazione (tools/build_docs.py) ha ora 2 parti, «Applicazione» e «Plugin»: una pagina per plugin (20 integrati e 5 del catalogo) più una panoramica, in 8 lingue (fr, en, de, es, it, pt, ja, zh) con schermate, menu e ricerca comuni. I testi sono scritti a partire dal codice e dai README. Limiti: le schermate provengono da un'istanza di prova con dati simulati; le schermate che dipendono dall'hardware (telecamere, stampanti a resina, Obico, broker MQTT) non sono catturate dal vivo; le traduzioni non sono state riviste da madrelingua

✓ TigerTag: il rilevamento automatico della sessione di TigerTag Studio ora funziona su Mac (~/Library/Application Support e Containers) e su Linux (~/.config), invece di cercare solo nelle cartelle di Windows. Limite: corretto in base al funzionamento di TigerTag Studio su Windows e testato con cartelle simulate, non su un Mac reale

✓ macOS e Linux: verifica delle funzioni pensate per Windows. Il rilevamento automatico dei profili degli slicer legge ora le cartelle di configurazione di Mac (~/Library/Application Support) e Linux (~/.config), Ollama viene trovato e avviato su Mac (anche quando Stellio è aperto dal Finder), la lingua del Mac è riconosciuta al primo avvio e i testi dell'avvio automatico non parlano più solo di Windows. Limite: verificato con cartelle simulate, non su un Mac reale

</details>

<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 插件：已安装和内置插件的卡片现已对齐（高度一致，按钮置底），并始终显示说明。用模拟数据测试测得：顶部和高度一致。限制：对齐依赖 CSS subgrid（较新的浏览器）；旧浏览器保持普通网格

✓ 插件：左侧栏的“插件”图标上的徽章显示可用的插件更新数量。启动时刷新，之后每 30 分钟刷新一次。限制：仅用模拟目录测试，尚未用 GitHub 上真实发布的更新测试

✓ 插件：每个官方插件上的“Docs”按钮会以界面语言打开文档（https://stellio-app.com/docs/）插件部分中对应的页面。限制：需要重新生成并上传文档网站后页面才能打开

✓ 文档：文档网站（tools/build_docs.py）现在分为“应用”和“插件”两部分：每个插件一页（20 个内置、5 个目录插件）外加概览，提供 8 种语言（fr、en、de、es、it、pt、ja、zh）及截图，菜单和搜索共用。文字依据代码和 README 编写。限制：截图来自使用模拟数据的测试实例；依赖硬件的界面（摄像头、树脂打印机、Obico、MQTT 代理）没有实机截取；翻译未经母语者审校

✓ TigerTag：TigerTag Studio 会话的自动检测现在可在 Mac（~/Library/Application Support 和 Containers）和 Linux（~/.config）上使用，而不再只搜索 Windows 文件夹。限制：依据 TigerTag Studio 在 Windows 上的工作方式修复，并用模拟文件夹测试，未在真实 Mac 上验证

✓ macOS 和 Linux：检查了为 Windows 设计的功能。切片软件配置文件的自动检测现在会读取 Mac（~/Library/Application Support）和 Linux（~/.config）的配置文件夹；在 Mac 上即使从访达启动 Stellio 也能找到并启动 Ollama；首次启动时可识别 Mac 的语言；开机自启动的文字不再只提 Windows。限制：已用模拟文件夹验证，未在真实 Mac 上验证

</details>

<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ プラグイン：インストール済みと内蔵プラグインのカードが揃うようになりました（高さを統一、ボタンは下部）。説明は常に表示されます。模擬データのテストで上端と高さが一致することを確認。制限：配置は CSS subgrid（新しいブラウザ）に依存し、古いブラウザでは通常のグリッドのままです

✓ プラグイン：左バーの「プラグイン」アイコンに、利用可能なプラグイン更新の数がバッジで表示されます。起動時に更新され、その後 30 分ごとに更新されます。制限：模擬カタログでテスト済みで、GitHub に公開された実際の更新ではまだ確認していません

✓ プラグイン：公式プラグインごとの「Docs」ボタンで、ドキュメント（https://stellio-app.com/docs/）のプラグインセクションにある該当ページが、画面の言語で開きます。制限：ドキュメントサイトを再生成してアップロードするまでページは開きません

✓ ドキュメント：ドキュメントサイト（tools/build_docs.py）が「アプリ」と「プラグイン」の 2 部構成になりました。プラグインごとに 1 ページ（内蔵 20、カタログ 5）と概要を、8 言語（fr、en、de、es、it、pt、ja、zh）でスクリーンショット付きで掲載し、メニューと検索は共通です。本文はコードと README に基づいています。制限：スクリーンショットは模擬データを使ったテスト用インスタンスのものです。ハードウェアに依存する画面（カメラ、レジンプリンター、Obico、MQTT ブローカー）は実機では撮影していません。翻訳はネイティブによる確認を受けていません

✓ TigerTag：TigerTag Studio のセッションの自動検出が、Windows のフォルダーだけでなく Mac（~/Library/Application Support と Containers）と Linux（~/.config）でも動作するようになりました。制限：Windows 版 TigerTag Studio の動作に基づく修正で、模擬フォルダーでテストしており、実際の Mac では未検証です

✓ macOS と Linux：Windows 向けに作られた機能を点検しました。スライサープロファイルの自動検出が Mac（~/Library/Application Support）と Linux（~/.config）の設定フォルダーを読み取るようになり、Mac では Finder から起動しても Ollama が見つかって起動し、初回起動時に Mac の言語が認識され、自動起動の文言が Windows だけを指さなくなりました。制限：模擬フォルダーで確認しており、実際の Mac では未検証です

</details>

## Stellio v1.3.2
<details>
<summary><b>🇫🇷 Français</b></summary>

✓ Performances (bibliothèques de plusieurs dizaines de milliers de fichiers) : le scan automatique ne réécrit plus toute la bibliothèque quand rien n'a changé, et les navigateurs ouverts ne retéléchargent plus la liste complète toutes les 5 minutes pour rien. Mesuré sur 50 000 fichiers de test : une réécriture de 16 Mo évitée à chaque scan, et la liste suivante restait 2,4× plus lente tant que le cache n'était pas relu (842 ms contre 352 ms). Limite : mesuré sur un disque de test, pas sur un vrai NAS ni un partage SMB

✓ Démarrage : le serveur est prêt environ 2× plus vite (mesuré : 1,6–1,9 s → 0,85 s, démarrage à chaud avec les fichiers déjà en cache disque ; l'écart est plus grand à froid). La bibliothèque 3D (trimesh) est chargée à la première utilisation au lieu du lancement, le rapport des 36 modules Python est produit en arrière-plan 10 s après le démarrage, et pour une installation à partir des sources la vérification complète des modules est mémorisée (refaite après toute installation de paquet, ou au bout d'une semaine). Limite : pas mesuré sur Windows ni sur la version empaquetée ; la première ouverture d'un modèle 3D ou d'une miniature peut durer 0,5 s de plus

✓ Téléchargements depuis MakerWorld, Printables, Thingiverse et les autres sites : la fenêtre de progression affichait « 0.0/0.0 Mo » pendant que le pourcentage montait ; elle affiche maintenant les Mo téléchargés et le total du fichier en cours (corrigé dans les 5 chemins de téléchargement ; vérifié par test sur la transmission des octets, pas sur un vrai téléchargement depuis ces sites)

✓ Conversion : nouveaux formats de sortie STEP (.step) et STP (.stp). Le maillage est écrit en solide à facettes (chaque triangle devient une face) : il s'ouvre dans les logiciels de CAO pour l'échange, la mesure ou l'impression, mais ne contient ni cylindres, ni congés, ni fonctions modifiables. Vérifié en relisant le fichier avec OpenCASCADE (volume et dimensions identiques) ; non testé dans FreeCAD, Fusion ou SolidWorks. Maximum 200 000 facettes (environ 140 Mo)

✓ Scan : le nombre de plateaux de chaque fichier 3MF est mémorisé tant que le fichier ne change pas (il était relu à chaque scan, une lecture réseau par fichier sur un partage SMB), et un seul accès disque par fichier au lieu de plusieurs. Mesuré sur 6 000 fichiers locaux : 0,05 s contre 0,40 s pour un scan sans changement. Non mesuré sur SMB

✓ Miniatures : la mise à jour du cache pendant la génération en masse est espacée selon son coût réel (de 2 s à 30 s), avec un dernier enregistrement garanti à la fin ; sur une petite bibliothèque rien ne change

✓ « Ajouté le » dans la fiche d'un fichier gardait la date du dernier scan au lieu de la vraie date d'ajout : un fichier déjà connu garde maintenant sa date (les fichiers déjà enregistrés repartent de leur dernier scan, pas de leur vraie date)

✓ Interface : la détection de nouveaux fichiers ne construit plus de chaînes géantes pour comparer les listes (comparaison directe, arrêtée à la première différence)

✓ Sécurité : les secrets enregistrés (mots de passe de comptes, clés API, jetons) sont maintenant chiffrés en AES-256-GCM, qui détecte toute altération (avant : AES-CFB sans authentification). Les anciens secrets restent lisibles et sont convertis au démarrage, après une copie de sécurité de la base (stellio.db.avant-gcm). Les mots de passe des comptes sont hachés avec scrypt ; les anciens hash restent acceptés et sont remplacés à la prochaine connexion. Attention : revenir à une version antérieure rend les secrets convertis illisibles (il faudrait les ressaisir ou restaurer la copie)

✓ Doublons géométriques : la recherche compare maintenant aussi la surface (deux formes de même volume et mêmes dimensions ne sont plus confondues), regroupe les fichiers beaucoup plus vite sur une grande bibliothèque et ne se limite plus aux 250 plus gros fichiers : les fichiers sont analysés par tranches ; s'il en reste, un message indique combien et il suffit de relancer la recherche (les analyses déjà faites sont conservées). Limite : la comparaison repose sur le volume, la surface et les dimensions triées, pas sur la topologie du maillage ; une pièce tournée à un angle quelconque (hors multiples de 90°) peut ne pas être reconnue

✓ Imprimantes Bambu Lab : les modèles récents A2L, H2D Pro, H3C et P3C sont ajoutés à la liste des modèles. Pour A2L, H3C et P3C, dont le protocole caméra n'est pas confirmé, Stellio essaie le flux RTSPS (port 322, ffmpeg requis) puis se replie sur le flux du port 6000 ; H2D Pro utilise le RTSPS comme les autres H2. L'avertissement de connexion explique aussi qu'il faut activer le « Mode développeur » (sous LAN Only Mode) sur les firmwares récents. Creality K3 (Klipper) : si le mode LAN ne répond pas, utiliser le type « Klipper (Moonraker) ». Limites : non testé sur ces imprimantes (aucune disponible) ; l'état détaillé des changeurs d'outil (H3C, P3C, K3) n'est pas lu, seuls la connexion, l'état général et la caméra sont couverts

✓ Bibliothèque : trois modes d'affichage au choix (grille, liste compacte, détails), mémorisés d'une visite à l'autre. Le tri par dossier présente des sections dépliables dans le style de « Mes likes », avec le nom du dossier seul, et leur état replié/déplié est mémorisé. La vue détaillée gagne les colonnes Temps, Imprimé (oui/non), Envoyé au slicer (oui/non), Date d'envoi, Date d'impression, Poids et Filament, avec un chevron sur chaque en-tête pour trier (les cases vides passent en dernier ; en tri par dossier, le tri s'applique à l'intérieur de chaque dossier). Temps, poids et filament viennent du G-code rattaché au fichier (le plus récent qui les contient), les dates de l'historique d'impression ; sans G-code les cases restent vides. L'aperçu au survol (dimensions, poids estimé) est remplacé par ces colonnes. Envoyer au slicer, déclarer envoyé/imprimé, retirer l'envoi, ajouter ou supprimer un G-code met la ligne à jour tout de suite, sans attendre un nouveau scan. Limite : vérifié dans un navigateur de test (Chromium) sur des données de test, pas sur une très grande bibliothèque réelle ni avec un vrai slicer ou le G-code de chaque slicer
✓ Installateur Windows : en installation « pour moi seulement » (sans droits administrateur), la création des raccourcis échouait avec « IPersistFile::Save a échoué ; code 0x80070005. Accès refusé » parce que les raccourcis étaient toujours placés dans les dossiers « tous les utilisateurs ». Ils suivent maintenant le mode choisi (menu Démarrer et Bureau de l'utilisateur en mode simple, communs en mode administrateur), et le dossier d'installation par défaut devient %LOCALAPPDATA%\Stellio-app en mode utilisateur simple (inchangé en mode administrateur). Pendant un scan, la pastille des miniatures n'affiche plus « 0/0 » : seul le nombre en attente est indiqué. Limite : correction non testée sur Windows (l'installateur n'a pas pu être compilé ici) ; si l'erreur persiste en mode administrateur, un antivirus ou l'« accès contrôlé aux dossiers » de Windows Defender peut bloquer l'écriture

</details>
<details>
<summary><b>🇬🇧 English</b></summary>

✓ Performance (libraries with tens of thousands of files): the automatic scan no longer rewrites the whole library when nothing changed, and open browsers no longer re-download the full list every 5 minutes for nothing. Measured on 50,000 test files: a 16 MB rewrite avoided on every scan, and the next list request stayed 2.4× slower until the cache was reloaded (842 ms vs 352 ms). Limit: measured on a test disk, not on a real NAS or SMB share

✓ Startup: the server is ready about 2× faster (measured: 1.6–1.9 s → 0.85 s, warm start with files already in the disk cache; the gap is larger on a cold start). The 3D library (trimesh) is loaded on first use instead of at launch, the report on the 36 Python modules is produced in the background 10 s after startup, and for a source install the full module check is remembered (redone after any package install, or after a week). Limit: not measured on Windows or on the packaged version; the first 3D model or thumbnail opened may take 0.5 s longer

✓ Downloads from MakerWorld, Printables, Thingiverse and the other sites: the progress window showed “0.0/0.0 MB” while the percentage went up; it now shows the MB downloaded and the total size of the current file (fixed in all 5 download paths; verified by test on how the bytes are passed on, not on a real download from those sites)

✓ Conversion: new STEP (.step) and STP (.stp) output formats. The mesh is written as a faceted solid (each triangle becomes a face): it opens in CAD software for exchange, measuring or printing, but contains no cylinders, fillets or editable features. Verified by re-reading the file with OpenCASCADE (same volume and dimensions); not tested in FreeCAD, Fusion or SolidWorks. Maximum 200,000 facets (about 140 MB)

✓ Scan: the plate count of each 3MF file is remembered until the file changes (it used to be re-read on every scan, one network read per file on an SMB share), and each file is hit once on disk instead of several times. Measured on 6,000 local files: 0.05 s vs 0.40 s for a scan with no change. Not measured on SMB

✓ Thumbnails: cache updates during bulk generation are now spaced by their real cost (2 s to 30 s), with a last save guaranteed at the end; nothing changes on a small library

✓ “Added on” in a file's sheet used to show the last scan date instead of the real date added: a known file now keeps its date (files already recorded start again from their last scan, not their real date)

✓ Interface: new-file detection no longer builds giant strings to compare lists (direct comparison, stopping at the first difference)

✓ Security: stored secrets (account passwords, API keys, tokens) are now encrypted with AES-256-GCM, which detects any tampering (before: AES-CFB without authentication). Existing secrets stay readable and are converted at startup, after a safety copy of the database (stellio.db.avant-gcm). Account passwords are hashed with scrypt; old hashes are still accepted and replaced at the next sign-in. Note: going back to an earlier version makes converted secrets unreadable (re-enter them or restore the copy)

✓ Geometric duplicates: the search now also compares surface area (two shapes with the same volume and dimensions are no longer confused), groups files much faster on a large library and is no longer limited to the 250 largest files: files are analysed in batches; if some remain, a message says how many and you just run the search again (analyses already done are kept). Limit: the comparison relies on volume, surface area and sorted dimensions, not on mesh topology; a part rotated by an arbitrary angle (not a multiple of 90°) may not be recognised

✓ Bambu Lab printers: the recent A2L, H2D Pro, H3C and P3C models are added to the model list. For A2L, H3C and P3C, whose camera protocol is unconfirmed, Stellio tries the RTSPS stream (port 322, ffmpeg required) and falls back to the port 6000 stream; H2D Pro uses RTSPS like the other H2 models. The connection warning also explains that “Developer Mode” (under LAN Only Mode) must be enabled on recent firmware. Creality K3 (Klipper): if LAN mode does not respond, use the “Klipper (Moonraker)” type. Limits: not tested on these printers (none available); the detailed state of the tool changers (H3C, P3C, K3) is not read, only the connection, general status and camera are covered

✓ Library: three display modes to choose from (grid, compact list, details), remembered between visits. Sorting by folder shows collapsible sections in the style of “My likes”, with the folder name only, and their collapsed/expanded state is remembered. The details view gains the columns Time, Printed (yes/no), Sent to slicer (yes/no), Sent on, Printed on, Weight and Filament, with a chevron on every header to sort (empty cells go last; when sorting by folder, the sort applies inside each folder). Time, weight and filament come from the G-code attached to the file (the most recent one that holds them), dates from the print history; without a G-code the cells stay empty. The hover preview (dimensions, estimated weight) is replaced by these columns. Sending to the slicer, marking sent/printed, removing the send, or adding/removing a G-code updates the row immediately, without waiting for a rescan. Limit: checked in a test browser (Chromium) on test data, not on a very large real library nor with a real slicer or each slicer's G-code
✓ Windows installer: when installing “for me only” (without administrator rights), creating the shortcuts failed with “IPersistFile::Save failed; code 0x80070005. Access denied” because shortcuts were always placed in the “all users” folders. They now follow the chosen mode (the user's own Start menu and Desktop in single-user mode, shared ones in administrator mode), and the default install folder becomes %LOCALAPPDATA%\Stellio-app in single-user mode (unchanged in administrator mode). During a scan, the thumbnail badge no longer shows “0/0”: only the pending count is shown. Limit: fix not tested on Windows (the installer could not be compiled here); if the error persists in administrator mode, an antivirus or Windows Defender's “Controlled folder access” may be blocking the write

</details>
<details>
<summary><b>🇩🇪 Deutsch</b></summary>

✓ Leistung (Bibliotheken mit zehntausenden Dateien): Der automatische Scan schreibt nicht mehr die ganze Bibliothek neu, wenn sich nichts geändert hat, und geöffnete Browser laden nicht mehr alle 5 Minuten umsonst die komplette Liste herunter. Gemessen mit 50.000 Testdateien: pro Scan wird ein 16-MB-Neuschreiben vermieden, und die nächste Listenabfrage blieb 2,4× langsamer, bis der Cache neu gelesen war (842 ms statt 352 ms). Einschränkung: auf einer Testplatte gemessen, nicht auf einem echten NAS oder SMB-Share

✓ Start: Der Server ist etwa 2× schneller bereit (gemessen: 1,6–1,9 s → 0,85 s, Warmstart mit Dateien bereits im Festplattencache; kalt ist der Unterschied größer). Die 3D-Bibliothek (trimesh) wird bei der ersten Nutzung statt beim Start geladen, der Bericht über die 36 Python-Module entsteht 10 s nach dem Start im Hintergrund, und bei einer Quellcode-Installation wird die vollständige Modulprüfung gemerkt (nach jeder Paketinstallation oder nach einer Woche wiederholt). Einschränkung: nicht unter Windows und nicht mit der gepackten Version gemessen; das erste geöffnete 3D-Modell oder Vorschaubild kann 0,5 s länger dauern

✓ Downloads von MakerWorld, Printables, Thingiverse und anderen Seiten: Das Fortschrittsfenster zeigte „0.0/0.0 MB“, während der Prozentwert stieg; es zeigt jetzt die heruntergeladenen MB und die Gesamtgröße der aktuellen Datei (in allen 5 Download-Pfaden behoben; per Test der Byte-Weitergabe geprüft, nicht mit einem echten Download von diesen Seiten)

✓ Konvertierung: neue Ausgabeformate STEP (.step) und STP (.stp). Das Netz wird als Facettenkörper geschrieben (jedes Dreieck wird zu einer Fläche): Er lässt sich in CAD-Programmen für Austausch, Messung oder Druck öffnen, enthält aber keine Zylinder, Rundungen oder bearbeitbaren Features. Geprüft durch erneutes Einlesen mit OpenCASCADE (gleiches Volumen und gleiche Maße); nicht in FreeCAD, Fusion oder SolidWorks getestet. Höchstens 200.000 Facetten (etwa 140 MB)

✓ Scan: Die Plattenanzahl jeder 3MF-Datei wird gemerkt, bis sich die Datei ändert (sie wurde bei jedem Scan neu gelesen, bei SMB ein Netzwerkzugriff pro Datei), und jede Datei wird nur einmal statt mehrfach auf der Platte angefragt. Gemessen mit 6.000 lokalen Dateien: 0,05 s statt 0,40 s bei einem Scan ohne Änderung. Auf SMB nicht gemessen

✓ Vorschaubilder: Cache-Aktualisierungen bei der Massenerzeugung werden nach ihren tatsächlichen Kosten gestaffelt (2 s bis 30 s), am Ende ist ein letztes Speichern garantiert; bei kleinen Bibliotheken ändert sich nichts

✓ „Hinzugefügt am“ im Dateiblatt zeigte das Datum des letzten Scans statt des echten Hinzufügedatums: Eine bekannte Datei behält nun ihr Datum (bereits gespeicherte Dateien beginnen wieder beim letzten Scan, nicht beim echten Datum)

✓ Oberfläche: Die Erkennung neuer Dateien baut keine riesigen Zeichenketten mehr zum Vergleichen der Listen (direkter Vergleich, Abbruch beim ersten Unterschied)

✓ Sicherheit: Gespeicherte Geheimnisse (Kontopasswörter, API-Schlüssel, Token) werden jetzt mit AES-256-GCM verschlüsselt, das jede Manipulation erkennt (vorher: AES-CFB ohne Authentifizierung). Vorhandene Geheimnisse bleiben lesbar und werden beim Start umgewandelt, nach einer Sicherheitskopie der Datenbank (stellio.db.avant-gcm). Kontopasswörter werden mit scrypt gehasht; alte Hashes werden weiter akzeptiert und bei der nächsten Anmeldung ersetzt. Achtung: Bei einer Rückkehr zu einer älteren Version sind umgewandelte Geheimnisse nicht mehr lesbar (neu eingeben oder die Kopie wiederherstellen)

✓ Geometrische Duplikate: Die Suche vergleicht jetzt auch die Oberfläche (zwei Formen mit gleichem Volumen und gleichen Maßen werden nicht mehr verwechselt), gruppiert Dateien in großen Bibliotheken viel schneller und ist nicht mehr auf die 250 größten Dateien beschränkt: Die Dateien werden in Etappen analysiert; bleiben welche übrig, nennt eine Meldung die Anzahl, und die Suche wird einfach erneut gestartet (bereits erfolgte Analysen bleiben erhalten). Einschränkung: Der Vergleich beruht auf Volumen, Oberfläche und sortierten Maßen, nicht auf der Netztopologie; ein um einen beliebigen Winkel (kein Vielfaches von 90°) gedrehtes Teil wird eventuell nicht erkannt

✓ Bambu-Lab-Drucker: Die neuen Modelle A2L, H2D Pro, H3C und P3C stehen in der Modellliste. Für A2L, H3C und P3C, deren Kameraprotokoll nicht bestätigt ist, versucht Stellio den RTSPS-Stream (Port 322, ffmpeg erforderlich) und fällt auf den Stream über Port 6000 zurück; H2D Pro nutzt RTSPS wie die anderen H2-Modelle. Der Verbindungshinweis erklärt außerdem, dass bei neuer Firmware der „Entwicklermodus“ (unter LAN-Only-Modus) aktiviert sein muss. Creality K3 (Klipper): Reagiert der LAN-Modus nicht, den Typ „Klipper (Moonraker)“ verwenden. Einschränkungen: nicht an diesen Druckern getestet (keiner verfügbar); der Detailstatus der Werkzeugwechsler (H3C, P3C, K3) wird nicht gelesen, abgedeckt sind nur Verbindung, Gesamtstatus und Kamera

✓ Bibliothek: drei Anzeigemodi zur Auswahl (Raster, kompakte Liste, Details), zwischen Besuchen gespeichert. Die Ordnersortierung zeigt einklappbare Abschnitte im Stil von „Meine Likes“, nur mit dem Ordnernamen; ihr Zustand wird gespeichert. Die Detailansicht erhält die Spalten Zeit, Gedruckt (ja/nein), An Slicer gesendet (ja/nein), Gesendet am, Gedruckt am, Gewicht und Filament, mit Pfeil in jeder Kopfzeile zum Sortieren (leere Felder am Ende; bei Ordnersortierung gilt die Sortierung innerhalb jedes Ordners). Zeit, Gewicht und Filament stammen aus dem zugeordneten G-Code (dem neuesten, der sie enthält), die Daten aus dem Druckverlauf; ohne G-Code bleiben die Felder leer. Die Hover-Vorschau (Maße, geschätztes Gewicht) wird durch diese Spalten ersetzt. Senden an den Slicer, Markieren als gesendet/gedruckt, Zurücknehmen des Sendens oder Hinzufügen/Entfernen eines G-Codes aktualisiert die Zeile sofort, ohne neuen Scan. Einschränkung: im Testbrowser (Chromium) mit Testdaten geprüft, nicht mit einer sehr großen echten Bibliothek, einem echten Slicer oder dem G-Code jedes Slicers
✓ Windows-Installer: Bei der Installation „nur für mich“ (ohne Administratorrechte) schlug das Erstellen der Verknüpfungen mit „IPersistFile::Save fehlgeschlagen; Code 0x80070005. Zugriff verweigert“ fehl, weil die Verknüpfungen immer in den Ordnern „Alle Benutzer“ angelegt wurden. Sie folgen jetzt dem gewählten Modus (eigenes Startmenü und eigener Desktop im Einzelbenutzermodus, gemeinsame im Administratormodus); der Standard-Installationsordner ist im Einzelbenutzermodus %LOCALAPPDATA%\Stellio-app (im Administratormodus unverändert). Während eines Scans zeigt die Miniaturanzeige nicht mehr „0/0“, sondern nur die Zahl der wartenden Elemente. Einschränkung: Korrektur nicht unter Windows getestet (der Installer konnte hier nicht kompiliert werden); bleibt der Fehler im Administratormodus bestehen, kann ein Virenscanner oder der „Überwachte Ordnerzugriff“ von Windows Defender das Schreiben blockieren

</details>
<details>
<summary><b>🇪🇸 Español</b></summary>

✓ Rendimiento (bibliotecas con decenas de miles de archivos): el escaneo automático ya no reescribe toda la biblioteca cuando nada ha cambiado, y los navegadores abiertos ya no vuelven a descargar la lista completa cada 5 minutos para nada. Medido con 50 000 archivos de prueba: se evita una reescritura de 16 MB en cada escaneo, y la siguiente petición de la lista seguía siendo 2,4× más lenta hasta releer la caché (842 ms frente a 352 ms). Límite: medido en un disco de prueba, no en un NAS ni un recurso SMB reales

✓ Inicio: el servidor está listo unas 2× más rápido (medido: 1,6–1,9 s → 0,85 s, arranque en caliente con los archivos ya en la caché de disco; la diferencia es mayor en frío). La biblioteca 3D (trimesh) se carga en el primer uso en lugar de al arrancar, el informe de los 36 módulos de Python se genera en segundo plano 10 s después del inicio y, en una instalación desde el código fuente, la verificación completa de módulos se recuerda (se repite tras cualquier instalación de paquetes o al cabo de una semana). Límite: no medido en Windows ni en la versión empaquetada; el primer modelo 3D o miniatura abierto puede tardar 0,5 s más

✓ Descargas desde MakerWorld, Printables, Thingiverse y otros sitios: la ventana de progreso mostraba «0.0/0.0 MB» mientras el porcentaje subía; ahora muestra los MB descargados y el tamaño total del archivo en curso (corregido en las 5 rutas de descarga; verificado con una prueba de la transmisión de bytes, no con una descarga real desde esos sitios)

✓ Conversión: nuevos formatos de salida STEP (.step) y STP (.stp). La malla se escribe como un sólido facetado (cada triángulo se convierte en una cara): se abre en programas de CAD para intercambio, medición o impresión, pero no contiene cilindros, redondeos ni operaciones editables. Verificado releyendo el archivo con OpenCASCADE (mismo volumen y dimensiones); no probado en FreeCAD, Fusion ni SolidWorks. Máximo 200 000 facetas (unos 140 MB)

✓ Escaneo: el número de placas de cada archivo 3MF se recuerda mientras el archivo no cambie (se releía en cada escaneo, una lectura de red por archivo en SMB), y se accede una sola vez a cada archivo en disco en lugar de varias. Medido con 6 000 archivos locales: 0,05 s frente a 0,40 s en un escaneo sin cambios. No medido en SMB

✓ Miniaturas: las actualizaciones de la caché durante la generación masiva se espacian según su coste real (de 2 s a 30 s), con un último guardado garantizado al final; en una biblioteca pequeña no cambia nada

✓ «Añadido el» en la ficha de un archivo mostraba la fecha del último escaneo en lugar de la fecha real: un archivo conocido conserva ahora su fecha (los archivos ya registrados parten de su último escaneo, no de su fecha real)

✓ Interfaz: la detección de archivos nuevos ya no construye cadenas gigantes para comparar las listas (comparación directa, que se detiene en la primera diferencia)

✓ Seguridad: los secretos guardados (contraseñas de cuentas, claves API, tokens) ahora se cifran con AES-256-GCM, que detecta cualquier alteración (antes: AES-CFB sin autenticación). Los secretos existentes siguen siendo legibles y se convierten al iniciar, tras una copia de seguridad de la base (stellio.db.avant-gcm). Las contraseñas de las cuentas se almacenan con scrypt; los hashes antiguos se siguen aceptando y se sustituyen en el siguiente inicio de sesión. Atención: volver a una versión anterior hace ilegibles los secretos convertidos (hay que reintroducirlos o restaurar la copia)

✓ Duplicados geométricos: la búsqueda ahora también compara la superficie (dos formas con el mismo volumen y las mismas dimensiones ya no se confunden), agrupa los archivos mucho más rápido en una biblioteca grande y ya no se limita a los 250 archivos más grandes: los archivos se analizan por tandas; si quedan, un mensaje indica cuántos y basta con repetir la búsqueda (los análisis ya hechos se conservan). Límite: la comparación se basa en el volumen, la superficie y las dimensiones ordenadas, no en la topología de la malla; una pieza girada en un ángulo cualquiera (que no sea múltiplo de 90°) puede no reconocerse

✓ Impresoras Bambu Lab: los modelos recientes A2L, H2D Pro, H3C y P3C se añaden a la lista. Para A2L, H3C y P3C, cuyo protocolo de cámara no está confirmado, Stellio prueba el flujo RTSPS (puerto 322, requiere ffmpeg) y recurre al flujo del puerto 6000; H2D Pro usa RTSPS como los demás H2. El aviso de conexión también explica que hay que activar el «Modo desarrollador» (dentro del modo solo LAN) en firmwares recientes. Creality K3 (Klipper): si el modo LAN no responde, usa el tipo «Klipper (Moonraker)». Límites: no probado en estas impresoras (no hay ninguna disponible); no se lee el estado detallado de los cambiadores de herramienta (H3C, P3C, K3), solo la conexión, el estado general y la cámara

✓ Biblioteca: tres modos de visualización a elegir (cuadrícula, lista compacta, detalles), recordados entre visitas. La ordenación por carpeta muestra secciones plegables al estilo de «Mis me gusta», solo con el nombre de la carpeta, y se recuerda su estado. La vista detallada añade las columnas Tiempo, Impreso (sí/no), Enviado al slicer (sí/no), Fecha de envío, Fecha de impresión, Peso y Filamento, con una flecha en cada encabezado para ordenar (las celdas vacías van al final; al ordenar por carpeta, la ordenación se aplica dentro de cada carpeta). Tiempo, peso y filamento proceden del G-code asociado (el más reciente que los contiene), las fechas del historial de impresión; sin G-code las celdas quedan vacías. La vista previa al pasar el ratón (dimensiones, peso estimado) se sustituye por estas columnas. Enviar al slicer, marcar como enviado/impreso, quitar el envío o añadir/eliminar un G-code actualiza la fila al instante, sin esperar a un nuevo escaneo. Límite: comprobado en un navegador de prueba (Chromium) con datos de prueba, no con una biblioteca real muy grande ni con un slicer real o el G-code de cada slicer
✓ Instalador de Windows: al instalar «solo para mí» (sin permisos de administrador), la creación de accesos directos fallaba con «IPersistFile::Save falló; código 0x80070005. Acceso denegado» porque los accesos directos se colocaban siempre en las carpetas de «todos los usuarios». Ahora siguen el modo elegido (menú Inicio y Escritorio del usuario en modo usuario único, compartidos en modo administrador), y la carpeta de instalación por defecto pasa a ser %LOCALAPPDATA%\Stellio-app en modo usuario único (sin cambios en modo administrador). Durante un escaneo, el indicador de miniaturas ya no muestra «0/0»: solo indica el número en espera. Límite: corrección no probada en Windows (el instalador no pudo compilarse aquí); si el error persiste en modo administrador, un antivirus o el «acceso controlado a carpetas» de Windows Defender puede bloquear la escritura

</details>
<details>
<summary><b>🇵🇹 Português</b></summary>

✓ Desempenho (bibliotecas com dezenas de milhares de ficheiros): a verificação automática já não reescreve toda a biblioteca quando nada mudou, e os navegadores abertos já não voltam a descarregar a lista completa de 5 em 5 minutos sem necessidade. Medido com 50 000 ficheiros de teste: evita-se uma reescrita de 16 MB em cada verificação, e o pedido seguinte da lista continuava 2,4× mais lento até reler a cache (842 ms contra 352 ms). Limite: medido num disco de teste, não num NAS nem numa partilha SMB reais

✓ Arranque: o servidor fica pronto cerca de 2× mais depressa (medido: 1,6–1,9 s → 0,85 s, arranque a quente com os ficheiros já na cache do disco; a diferença é maior a frio). A biblioteca 3D (trimesh) é carregada na primeira utilização em vez de no arranque, o relatório dos 36 módulos Python é produzido em segundo plano 10 s após o arranque e, numa instalação a partir do código-fonte, a verificação completa dos módulos fica memorizada (repetida após qualquer instalação de pacotes ou ao fim de uma semana). Limite: não medido no Windows nem na versão empacotada; o primeiro modelo 3D ou miniatura aberto pode demorar mais 0,5 s

✓ Transferências do MakerWorld, Printables, Thingiverse e outros sites: a janela de progresso mostrava «0.0/0.0 MB» enquanto a percentagem subia; agora mostra os MB transferidos e o tamanho total do ficheiro em curso (corrigido nos 5 caminhos de transferência; verificado por teste da transmissão de bytes, não com uma transferência real desses sites)

✓ Conversão: novos formatos de saída STEP (.step) e STP (.stp). A malha é escrita como um sólido facetado (cada triângulo torna-se uma face): abre em programas de CAD para troca, medição ou impressão, mas não contém cilindros, arredondamentos nem operações editáveis. Verificado relendo o ficheiro com o OpenCASCADE (mesmo volume e dimensões); não testado no FreeCAD, Fusion nem SolidWorks. Máximo de 200 000 facetas (cerca de 140 MB)

✓ Verificação: o número de placas de cada ficheiro 3MF fica memorizado enquanto o ficheiro não mudar (era relido em cada verificação, uma leitura de rede por ficheiro em SMB), e cada ficheiro é acedido uma só vez no disco em vez de várias. Medido com 6 000 ficheiros locais: 0,05 s contra 0,40 s numa verificação sem alterações. Não medido em SMB

✓ Miniaturas: as atualizações da cache durante a geração em massa são espaçadas conforme o seu custo real (de 2 s a 30 s), com uma última gravação garantida no fim; numa biblioteca pequena nada muda

✓ «Adicionado em» na ficha de um ficheiro mostrava a data da última verificação em vez da data real: um ficheiro já conhecido mantém agora a sua data (os ficheiros já registados partem da última verificação, não da data real)

✓ Interface: a deteção de ficheiros novos já não constrói cadeias gigantes para comparar as listas (comparação direta, que pára na primeira diferença)

✓ Segurança: os segredos guardados (palavras-passe de contas, chaves de API, tokens) agora são cifrados com AES-256-GCM, que deteta qualquer alteração (antes: AES-CFB sem autenticação). Os segredos existentes continuam legíveis e são convertidos ao iniciar, depois de uma cópia de segurança da base de dados (stellio.db.avant-gcm). As palavras-passe das contas usam scrypt; os hashes antigos continuam aceites e são substituídos no próximo início de sessão. Atenção: voltar a uma versão anterior torna ilegíveis os segredos convertidos (reintroduza-os ou restaure a cópia)

✓ Duplicados geométricos: a pesquisa agora também compara a superfície (duas formas com o mesmo volume e as mesmas dimensões deixam de ser confundidas), agrupa os ficheiros muito mais depressa numa biblioteca grande e já não se limita aos 250 maiores ficheiros: os ficheiros são analisados por lotes; se sobrarem, uma mensagem indica quantos e basta repetir a pesquisa (as análises já feitas são mantidas). Limite: a comparação baseia-se no volume, na superfície e nas dimensões ordenadas, não na topologia da malha; uma peça rodada num ângulo qualquer (que não seja múltiplo de 90°) pode não ser reconhecida

✓ Impressoras Bambu Lab: os modelos recentes A2L, H2D Pro, H3C e P3C foram adicionados à lista. Para A2L, H3C e P3C, cujo protocolo de câmara não está confirmado, o Stellio tenta o fluxo RTSPS (porta 322, requer ffmpeg) e recorre ao fluxo da porta 6000; o H2D Pro usa RTSPS como os outros H2. O aviso de ligação também explica que é preciso ativar o «Modo de programador» (dentro do modo apenas LAN) nos firmwares recentes. Creality K3 (Klipper): se o modo LAN não responder, use o tipo «Klipper (Moonraker)». Limites: não testado nestas impressoras (nenhuma disponível); o estado detalhado dos trocadores de ferramenta (H3C, P3C, K3) não é lido, apenas a ligação, o estado geral e a câmara

✓ Biblioteca: três modos de visualização à escolha (grelha, lista compacta, detalhes), memorizados entre visitas. A ordenação por pasta mostra secções recolhíveis ao estilo de «Os meus gostos», apenas com o nome da pasta, e o estado de cada uma é memorizado. A vista de detalhes ganha as colunas Tempo, Impresso (sim/não), Enviado para o slicer (sim/não), Data de envio, Data de impressão, Peso e Filamento, com uma seta em cada cabeçalho para ordenar (as células vazias ficam no fim; ao ordenar por pasta, a ordenação aplica-se dentro de cada pasta). Tempo, peso e filamento vêm do G-code associado (o mais recente que os contém), as datas do histórico de impressão; sem G-code as células ficam vazias. A pré-visualização ao passar o rato (dimensões, peso estimado) é substituída por estas colunas. Enviar para o slicer, marcar como enviado/impresso, retirar o envio ou adicionar/remover um G-code atualiza a linha de imediato, sem esperar por nova análise. Limite: verificado num navegador de teste (Chromium) com dados de teste, não com uma biblioteca real muito grande nem com um slicer real ou o G-code de cada slicer
✓ Instalador do Windows: ao instalar «só para mim» (sem direitos de administrador), a criação dos atalhos falhava com «IPersistFile::Save falhou; código 0x80070005. Acesso negado» porque os atalhos eram sempre colocados nas pastas de «todos os utilizadores». Agora seguem o modo escolhido (menu Iniciar e Ambiente de trabalho do utilizador no modo de utilizador único, comuns no modo de administrador), e a pasta de instalação predefinida passa a ser %LOCALAPPDATA%\Stellio-app no modo de utilizador único (inalterada no modo de administrador). Durante uma análise, o indicador de miniaturas já não mostra «0/0»: indica apenas o número em espera. Limite: correção não testada no Windows (o instalador não pôde ser compilado aqui); se o erro persistir em modo de administrador, um antivírus ou o «acesso controlado a pastas» do Windows Defender pode estar a bloquear a escrita

</details>
<details>
<summary><b>🇮🇹 Italiano</b></summary>

✓ Prestazioni (librerie con decine di migliaia di file): la scansione automatica non riscrive più l'intera libreria quando non è cambiato nulla, e i browser aperti non riscaricano più inutilmente l'elenco completo ogni 5 minuti. Misurato su 50.000 file di prova: si evita una riscrittura da 16 MB a ogni scansione, e la richiesta successiva dell'elenco restava 2,4× più lenta finché la cache non veniva riletta (842 ms contro 352 ms). Limite: misurato su un disco di prova, non su un vero NAS o condivisione SMB

✓ Avvio: il server è pronto circa 2× più velocemente (misurato: 1,6–1,9 s → 0,85 s, avvio a caldo con i file già nella cache del disco; la differenza è maggiore a freddo). La libreria 3D (trimesh) viene caricata al primo utilizzo invece che all'avvio, il rapporto sui 36 moduli Python viene prodotto in background 10 s dopo l'avvio e, per un'installazione da sorgenti, la verifica completa dei moduli viene memorizzata (rifatta dopo ogni installazione di pacchetti o dopo una settimana). Limite: non misurato su Windows né sulla versione pacchettizzata; il primo modello 3D o miniatura aperto può richiedere 0,5 s in più

✓ Download da MakerWorld, Printables, Thingiverse e altri siti: la finestra di avanzamento mostrava «0.0/0.0 MB» mentre la percentuale saliva; ora mostra i MB scaricati e la dimensione totale del file in corso (corretto in tutti e 5 i percorsi di download; verificato con un test sulla trasmissione dei byte, non con un download reale da quei siti)

✓ Conversione: nuovi formati di uscita STEP (.step) e STP (.stp). La mesh viene scritta come solido sfaccettato (ogni triangolo diventa una faccia): si apre nei software CAD per scambio, misura o stampa, ma non contiene cilindri, raccordi né funzioni modificabili. Verificato rileggendo il file con OpenCASCADE (stesso volume e dimensioni); non provato in FreeCAD, Fusion o SolidWorks. Massimo 200.000 facce (circa 140 MB)

✓ Scansione: il numero di piatti di ogni file 3MF viene memorizzato finché il file non cambia (veniva riletto a ogni scansione, una lettura di rete per file su SMB), e ogni file viene interrogato una sola volta su disco invece di più volte. Misurato su 6.000 file locali: 0,05 s contro 0,40 s per una scansione senza modifiche. Non misurato su SMB

✓ Miniature: gli aggiornamenti della cache durante la generazione di massa sono distanziati in base al loro costo reale (da 2 s a 30 s), con un ultimo salvataggio garantito alla fine; su una libreria piccola non cambia nulla

✓ «Aggiunto il» nella scheda di un file mostrava la data dell'ultima scansione invece di quella reale: un file già noto mantiene ora la sua data (i file già registrati ripartono dall'ultima scansione, non dalla data reale)

✓ Interfaccia: il rilevamento dei nuovi file non costruisce più stringhe enormi per confrontare gli elenchi (confronto diretto, che si ferma alla prima differenza)

✓ Sicurezza: i segreti salvati (password degli account, chiavi API, token) ora sono cifrati con AES-256-GCM, che rileva qualsiasi manomissione (prima: AES-CFB senza autenticazione). I segreti esistenti restano leggibili e vengono convertiti all'avvio, dopo una copia di sicurezza del database (stellio.db.avant-gcm). Le password degli account usano scrypt; i vecchi hash sono ancora accettati e sostituiti al prossimo accesso. Attenzione: tornare a una versione precedente rende illeggibili i segreti convertiti (vanno reinseriti o va ripristinata la copia)

✓ Duplicati geometrici: la ricerca ora confronta anche la superficie (due forme con lo stesso volume e le stesse dimensioni non vengono più confuse), raggruppa i file molto più velocemente in una libreria grande e non si limita più ai 250 file più grandi: i file vengono analizzati a lotti; se ne restano, un messaggio indica quanti e basta rilanciare la ricerca (le analisi già fatte vengono mantenute). Limite: il confronto si basa su volume, superficie e dimensioni ordinate, non sulla topologia della mesh; un pezzo ruotato di un angolo qualsiasi (non multiplo di 90°) potrebbe non essere riconosciuto

✓ Stampanti Bambu Lab: i modelli recenti A2L, H2D Pro, H3C e P3C sono aggiunti all'elenco. Per A2L, H3C e P3C, il cui protocollo della fotocamera non è confermato, Stellio prova il flusso RTSPS (porta 322, richiede ffmpeg) e ripiega sul flusso della porta 6000; H2D Pro usa RTSPS come gli altri H2. L'avviso di connessione spiega anche che sui firmware recenti va attivata la «Modalità sviluppatore» (nella modalità solo LAN). Creality K3 (Klipper): se la modalità LAN non risponde, usa il tipo «Klipper (Moonraker)». Limiti: non testato su queste stampanti (nessuna disponibile); lo stato dettagliato dei cambia-utensile (H3C, P3C, K3) non viene letto, sono coperti solo connessione, stato generale e fotocamera

✓ Libreria: tre modalità di visualizzazione a scelta (griglia, elenco compatto, dettagli), memorizzate tra le visite. L'ordinamento per cartella mostra sezioni comprimibili nello stile di «I miei Mi piace», con il solo nome della cartella, e il loro stato viene memorizzato. La vista dettagli aggiunge le colonne Tempo, Stampato (sì/no), Inviato allo slicer (sì/no), Data invio, Data stampa, Peso e Filamento, con una freccia su ogni intestazione per ordinare (le celle vuote vanno in fondo; con l'ordinamento per cartella, si ordina all'interno di ogni cartella). Tempo, peso e filamento provengono dal G-code associato (il più recente che li contiene), le date dalla cronologia di stampa; senza G-code le celle restano vuote. L'anteprima al passaggio del mouse (dimensioni, peso stimato) è sostituita da queste colonne. Inviare allo slicer, segnare come inviato/stampato, annullare l'invio o aggiungere/rimuovere un G-code aggiorna subito la riga, senza attendere una nuova scansione. Limite: verificato in un browser di prova (Chromium) con dati di prova, non su una libreria reale molto grande né con uno slicer reale o il G-code di ogni slicer
✓ Installer di Windows: installando «solo per me» (senza diritti di amministratore), la creazione dei collegamenti falliva con «IPersistFile::Save non riuscito; codice 0x80070005. Accesso negato» perché i collegamenti venivano sempre messi nelle cartelle di «tutti gli utenti». Ora seguono la modalità scelta (menu Start e Desktop dell'utente in modalità utente singolo, comuni in modalità amministratore) e la cartella di installazione predefinita diventa %LOCALAPPDATA%\Stellio-app in modalità utente singolo (invariata in modalità amministratore). Durante una scansione, l'indicatore delle miniature non mostra più «0/0»: indica solo il numero in attesa. Limite: correzione non provata su Windows (l'installer non ha potuto essere compilato qui); se l'errore persiste in modalità amministratore, un antivirus o l'«accesso controllato alle cartelle» di Windows Defender può bloccare la scrittura

</details>
<details>
<summary><b>🇨🇳 中文</b></summary>

✓ 性能（拥有数万个文件的库）：没有变化时，自动扫描不再重写整个库，已打开的浏览器也不再每 5 分钟白白重新下载完整列表。以 50,000 个测试文件测得：每次扫描避免一次 16 MB 的重写，且在缓存重新读取之前，下一次列表请求会慢 2.4 倍（842 毫秒对 352 毫秒）。局限：在测试磁盘上测得，未在真实 NAS 或 SMB 共享上测试

✓ 启动：服务器就绪速度约快 2 倍（实测：1.6–1.9 秒 → 0.85 秒，文件已在磁盘缓存中的热启动；冷启动差距更大）。3D 库（trimesh）改为首次使用时加载而不是启动时加载，36 个 Python 模块的报告在启动 10 秒后于后台生成；对于源码安装，完整的模块检查结果会被记住（任何软件包安装后或一周后重新检查）。局限：未在 Windows 和打包版本上测量；首次打开的 3D 模型或缩略图可能多花 0.5 秒

✓ 从 MakerWorld、Printables、Thingiverse 等网站下载时：进度窗口在百分比上升的同时一直显示“0.0/0.0 MB”；现在会显示已下载的 MB 数和当前文件的总大小（已在全部 5 条下载路径中修复；通过字节传递的测试验证，未在这些网站上实际下载验证）

✓ 转换：新增 STEP (.step) 和 STP (.stp) 输出格式。网格以多面体实体的形式写出（每个三角形成为一个面）：可在 CAD 软件中打开，用于交换、测量或打印，但不包含圆柱、圆角或可编辑特征。已用 OpenCASCADE 重新读取文件验证（体积和尺寸一致）；未在 FreeCAD、Fusion 或 SolidWorks 中测试。最多 200,000 个面片（约 140 MB）

✓ 扫描：每个 3MF 文件的盘数在文件未变化时会被记住（以前每次扫描都重新读取，SMB 上每个文件一次网络读取），并且每个文件只访问一次磁盘而不是多次。以 6,000 个本地文件测得：无变化的扫描 0.05 秒，之前为 0.40 秒。未在 SMB 上测量

✓ 缩略图：批量生成期间的缓存更新按其实际耗时间隔执行（2 秒到 30 秒），并保证结束时最后保存一次；小型库没有变化

✓ 文件详情中的“添加时间”以前显示的是上次扫描的日期而不是真实添加日期：已知文件现在保留其日期（已记录的文件从上次扫描时间重新开始，而非真实日期）

✓ 界面：新文件检测不再构造巨大的字符串来比较列表（直接比较，遇到第一个差异即停止）

✓ 安全：已保存的机密（账户密码、API 密钥、令牌）现在使用 AES-256-GCM 加密，可检测任何篡改（以前为无认证的 AES-CFB）。现有机密仍可读取，并在启动时转换，转换前会先备份数据库（stellio.db.avant-gcm）。账户密码改用 scrypt 哈希；旧哈希仍被接受，并在下次登录时替换。注意：回退到旧版本后，已转换的机密将无法读取（需重新输入或恢复备份）

✓ 几何重复：搜索现在还会比较表面积（体积和尺寸相同的两种形状不再被混淆），在大型库中分组快得多，并且不再只限于最大的 250 个文件：文件分批分析；如有剩余，会提示数量，只需再次运行搜索即可（已完成的分析会保留）。限制：比较依据体积、表面积和排序后的尺寸，而不是网格拓扑；旋转任意角度（非 90° 的倍数）的零件可能无法识别

✓ Bambu Lab 打印机：型号列表新增近期机型 A2L、H2D Pro、H3C 和 P3C。对于摄像头协议尚未确认的 A2L、H3C 和 P3C，Stellio 会先尝试 RTSPS 流（端口 322，需要 ffmpeg），失败则改用 6000 端口的流；H2D Pro 与其他 H2 一样使用 RTSPS。连接提示还说明，较新的固件需要启用“开发者模式”（位于仅局域网模式下）。Creality K3（Klipper）：若局域网模式无响应，请使用“Klipper (Moonraker)”类型。限制：未在这些打印机上测试（没有可用设备）；不读取换刀器（H3C、P3C、K3）的详细状态，仅覆盖连接、总体状态和摄像头

✓ 资料库：可选三种显示模式（网格、紧凑列表、详情），并在下次访问时保留。按文件夹排序时以「我的点赞」的样式显示可折叠分区，只显示文件夹名称，折叠/展开状态会被记住。详情视图新增「时间」「已打印（是/否）」「已发送到切片软件（是/否）」「发送日期」「打印日期」「重量」「耗材」列，每个表头都有箭头可排序（空白单元格排在最后；按文件夹排序时在每个文件夹内部排序）。时间、重量和耗材来自文件关联的 G-code（包含这些信息的最新一个），日期来自打印历史；没有 G-code 时单元格留空。悬停预览（尺寸、估算重量）由这些列取代。发送到切片软件、标记为已发送/已打印、撤销发送、添加或删除 G-code 后，该行会立即更新，无需等待重新扫描。限制：仅在测试浏览器（Chromium）中用测试数据验证，未在真实的超大资料库、真实切片软件或各切片软件的 G-code 上测试
✓ Windows 安装程序：以「仅为我安装」（无管理员权限）方式安装时，创建快捷方式会失败并提示「IPersistFile::Save 失败；代码 0x80070005。访问被拒绝」，因为快捷方式总是放在「所有用户」文件夹。现在快捷方式会跟随所选模式（单用户模式使用用户自己的开始菜单和桌面，管理员模式使用公共位置），单用户模式下默认安装文件夹改为 %LOCALAPPDATA%\Stellio-app（管理员模式不变）。扫描期间，缩略图提示不再显示「0/0」，只显示等待数量。限制：该修复未在 Windows 上测试（此处无法编译安装程序）；若在管理员模式下仍出错，可能是杀毒软件或 Windows Defender 的「受控文件夹访问」阻止了写入

</details>
<details>
<summary><b>🇯🇵 日本語</b></summary>

✓ パフォーマンス（数万ファイルのライブラリ）：変更がないときは自動スキャンがライブラリ全体を書き直さなくなり、開いているブラウザも5分ごとに無駄に完全なリストを再ダウンロードしなくなりました。5万件のテストファイルで計測：スキャンごとに16 MBの書き直しを回避。キャッシュを読み直すまで、次のリスト取得は2.4倍遅いままでした（842 msに対し352 ms）。制限：テスト用ディスクでの計測であり、実際のNASやSMB共有では未計測

✓ 起動：サーバーの準備が約2倍速くなりました（計測：1.6〜1.9秒 → 0.85秒。ファイルがディスクキャッシュにある状態でのウォームスタート。コールドスタートでは差がさらに大きくなります）。3Dライブラリ（trimesh）は起動時ではなく初回使用時に読み込まれ、36個のPythonモジュールのレポートは起動10秒後にバックグラウンドで作成されます。ソースからのインストールでは、モジュールの完全チェックが記憶されます（パッケージのインストール後、または1週間後に再実行）。制限：Windowsおよびパッケージ版では未計測。最初に開く3Dモデルやサムネイルは0.5秒ほど長くかかることがあります

✓ MakerWorld、Printables、Thingiverseなどからのダウンロード：パーセンテージは上がるのに進捗ウィンドウが「0.0/0.0 MB」のままだった問題を修正し、ダウンロード済みMBと現在のファイルの合計サイズを表示するようにしました（5つのダウンロード経路すべてを修正。バイト数の受け渡しをテストで確認済みで、これらのサイトからの実ダウンロードでは未確認）

✓ 変換：出力形式にSTEP (.step) とSTP (.stp) を追加しました。メッシュはファセットソリッド（各三角形が1つの面）として書き出されます。CADソフトで開いてデータ交換・計測・印刷に使えますが、円柱やフィレット、編集可能なフィーチャは含まれません。OpenCASCADEでファイルを読み直して検証済み（体積と寸法が一致）。FreeCAD、Fusion、SolidWorksでは未テスト。最大20万面（約140 MB）

✓ スキャン：各3MFファイルのプレート数は、ファイルが変わるまで記憶されます（以前は毎回読み直しており、SMBではファイルごとにネットワーク読み取りが発生）。また、ディスクへのアクセスはファイルごとに複数回ではなく1回になりました。ローカル6,000ファイルで計測：変更なしのスキャンが0.40秒から0.05秒に。SMBでは未計測

✓ サムネイル：一括生成中のキャッシュ更新は実際のコストに応じて間隔を空け（2〜30秒）、最後に確実に保存します。小さなライブラリでは変化なし

✓ ファイル詳細の「追加日」が、実際の追加日ではなく最後のスキャン日を表示していた問題：既知のファイルは日付を保持するようになりました（すでに記録済みのファイルは実際の日付ではなく最後のスキャン日からの開始になります）

✓ インターフェース：新しいファイルの検出で、リスト比較のために巨大な文字列を作らなくなりました（直接比較し、最初の差異で停止）

✓ セキュリティ：保存済みの秘密情報（アカウントのパスワード、API キー、トークン）を AES-256-GCM で暗号化するようになりました。改ざんを検出できます（従来は認証なしの AES-CFB）。既存の情報は引き続き読み取れ、起動時に変換されます（変換前にデータベースを stellio.db.avant-gcm にコピー）。アカウントのパスワードは scrypt でハッシュ化され、古いハッシュは受け付けられ、次回のサインイン時に置き換えられます。注意：以前のバージョンに戻すと、変換済みの情報は読めなくなります（再入力するか、コピーを復元してください）

✓ 幾何学的な重複：検索で表面積も比較するようになり（体積と寸法が同じでも形が違うものを取り違えません）、大きなライブラリでの絞り込みがはるかに速くなり、最大の 250 ファイルに限定されなくなりました。ファイルは分けて分析され、残りがある場合は件数が表示されるので、検索をもう一度実行するだけです（完了済みの分析は保持されます）。制限：比較は体積・表面積・並べ替えた寸法に基づき、メッシュのトポロジーではありません。任意の角度（90° の倍数以外）に回転した部品は認識されないことがあります

✓ Bambu Lab プリンター：最近の機種 A2L、H2D Pro、H3C、P3C を機種リストに追加しました。カメラのプロトコルが未確認の A2L、H3C、P3C では、Stellio は RTSPS ストリーム（ポート 322、ffmpeg が必要）を試し、だめならポート 6000 のストリームに切り替えます。H2D Pro は他の H2 と同じく RTSPS を使用します。接続時の注意書きに、最近のファームウェアでは「開発者モード」（LAN Only モード内）を有効にする必要があることも追記しました。Creality K3（Klipper）：LAN モードが応答しない場合は「Klipper (Moonraker)」タイプを使ってください。制限：これらのプリンターでは未テストです（実機なし）。ツールチェンジャー（H3C、P3C、K3）の詳細状態は読み取らず、接続・全体状態・カメラのみ対応します

✓ ライブラリ：表示モードをグリッド・コンパクトリスト・詳細の3種類から選べ、次回以降も保持されます。フォルダ順の並べ替えは「マイいいね」と同じスタイルの折りたたみ式セクション（フォルダ名のみ表示）になり、開閉状態も記憶されます。詳細表示には、時間、印刷済み（はい/いいえ）、スライサー送信済み（はい/いいえ）、送信日、印刷日、重量、フィラメントの列を追加し、各見出しの矢印で並べ替えできます（空欄は最後。フォルダ順のときは各フォルダ内で並べ替え）。時間・重量・フィラメントは紐づけた G-code（それらを含む最新のもの）から、日付は印刷履歴から取得し、G-code がなければ空欄です。ホバー時のプレビュー（寸法、推定重量）はこれらの列に置き換わりました。スライサーへの送信、送信済み/印刷済みへの設定、送信の取り消し、G-code の追加・削除で、再スキャンを待たずに行がすぐ更新されます。制限：テスト用ブラウザ（Chromium）とテストデータでの確認のみで、実際の超大規模ライブラリ、実際のスライサー、各スライサーの G-code では未テストです
✓ Windows インストーラー：「自分だけ」にインストール（管理者権限なし）すると、ショートカットが常に「全ユーザー」フォルダに作成されるため、「IPersistFile::Save に失敗しました。コード 0x80070005。アクセスが拒否されました」で失敗していました。ショートカットは選択したモードに従うようになり（単一ユーザーではユーザー自身のスタートメニューとデスクトップ、管理者モードでは共通）、単一ユーザーモードの既定のインストール先は %LOCALAPPDATA%\Stellio-app になります（管理者モードは変更なし）。スキャン中、サムネイル表示は「0/0」ではなく待機数のみを表示します。制限：Windows では未テストです（ここではインストーラーをコンパイルできませんでした）。管理者モードでもエラーが続く場合は、ウイルス対策ソフトや Windows Defender の「コントロールされたフォルダー アクセス」が書き込みを妨げている可能性があります

</details>
