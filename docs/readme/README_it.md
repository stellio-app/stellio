<p align="center">
  <img src="https://stellio-app.com/assets/logo-nom-stellio.png" alt="Logo Stellio" width="360">
</p>

<h3 align="center">Il gestore di file 3D definitivo per maker e proprietari di stampanti 3D</h3>

<p align="center">
  <a href="https://github.com/stellio-app/stellio/releases"><img src="https://img.shields.io/github/v/release/stellio-app/stellio?color=blue" alt="Versione"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python"></a>
  <a href="https://flask.palletsprojects.com/"><img src="https://img.shields.io/badge/flask-3.0+-green.svg" alt="Flask"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL%20v3-blue.svg" alt="License: AGPL v3"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Raspberry%20Pi%20%2F%20Linux-lightgrey.svg" alt="Platform"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/docs/"><b>📖 Documentazione</b></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/download.html?os=windows"><img src="buttons/download-windows.it.svg" width="260" alt="Scarica per Windows"></a>
  <a href="https://stellio-app.com/download.html?os=mac"><img src="buttons/download-macos.it.svg" width="260" alt="Scarica per macOS"></a>
  <a href="https://stellio-app.com/download.html?os=linux"><img src="buttons/download-linux.it.svg" width="260" alt="Scarica per Linux"></a>
</p>
<p align="center"><sub>Windows: installer o versione portatile · macOS: Apple Silicon e Intel (.dmg) · Linux: AppImage · <a href="https://github.com/stellio-app/stellio/releases/latest">tutti i file dell'ultima versione</a></sub></p>

<p align="center">
  <img src="../demo.gif" alt="Stellio demo" width="860">
</p>

<table align="center">
  <tr>
    <td align="center"><a href="../screenshots/02-library.png"><img src="../screenshots/02-library.png" width="200"><br>Libreria</a></td>
    <td align="center"><a href="../screenshots/03-viewer.png"><img src="../screenshots/03-viewer.png" width="200"><br>Visualizzatore 3D</a></td>
    <td align="center"><a href="../screenshots/04-filters.png"><img src="../screenshots/04-filters.png" width="200"><br>Filtri</a></td>
    <td align="center"><a href="../screenshots/05-repair.png"><img src="../screenshots/05-repair.png" width="200"><br>Riparazione</a></td>
    <td align="center"><a href="../screenshots/06-converter.png"><img src="../screenshots/06-converter.png" width="200"><br>Convertitore</a></td>
  </tr>
</table>


<p align="center">
  <a href="../../README.md">🇬🇧 English</a> |
  <a href="README_fr.md">🇫🇷 Français</a> |
  <a href="README_de.md">🇩🇪 Deutsch</a> |
  <a href="README_es.md">🇪🇸 Español</a> |
  🇮🇹 <strong>Italiano</strong> |
  <a href="README_pt.md">🇵🇹 Português</a> |
  <a href="README_ja.md">🇯🇵 日本語</a> |
  <a href="README_zh.md">🇨🇳 中文</a>
</p>

<p align="center">
  <a href="#-installazione">🚀 Installazione</a> •
  <a href="#-funzionalità">✨ Funzionalità</a> •
  <a href="#-documentazione">📖 Documentazione</a> •
  <a href="#-contribuire">🤝 Contribuire</a> •
  <a href="#-licenza">📜 Licenza</a>
</p>

---

## 🎯 Panoramica

**Stellio** è un'applicazione desktop moderna che centralizza tutta la tua libreria 3D (STL, 3MF, OBJ, STEP, PLY, AMF), automatizza le attività ripetitive e si integra perfettamente nel tuo flusso di lavoro di stampa 3D.

Che tu sia un maker alle prime armi o un utente esperto con più macchine, Stellio ti fa risparmiare tempo prezioso grazie all'**IA locale** (Ollama), a una **gestione intelligente delle stampanti** e a un'**interfaccia pensata per la produttività**.

> 💡 **Filosofia**: I tuoi dati restano con te. Tutto funziona in locale. Su Raspberry Pi / Linux puoi collegare facoltativamente un'IA online con la tua chiave API (vedi sotto); per impostazione predefinita nulla lascia il tuo computer.

---

## ✨ Funzionalità

### 🏠 Dashboard e produttività
- 📊 **Dashboard all'avvio**: stampe in corso, scorte di filamento basse, ultime stampe e file recenti a colpo d'occhio
- 🧱 **Completamente personalizzabile**: riordino e nascondimento dei widget con drag & drop (20 disponibili: stampe in corso, scorte basse, ultimo S.O.S Print, suggerimenti, istanze Stellio…)
- 🖼️ **Altri widget**: «Progetti completati», «Galleria» (le foto della galleria scorrono, pausa al passaggio del mouse, clic per ingrandire) e «Preventivi» (gli ultimi 5 preventivi creati); tutti i widget hanno la stessa dimensione e il contenuto scorre al loro interno
- ✅ **Checklist «Primi passi»** per i nuovi utenti
- 💡 **Widget «Suggerimenti»**: individua i file che ristampi spesso ma che non rivedi da tempo e i profili slicer con un alto tasso di fallimento
- ⌨️ **Palette comandi (`Ctrl+K`)**: naviga, avvia un'azione o trova all'istante un file, un tag, una bobina o un profilo slicer
- 🔔 **Centro notifiche (campanella)**: fine stampa, fallimenti, manutenzione in arrivo, scorte di filamento basse e promemoria di essiccazione in un unico posto
- 📺 **Widget mobile** che mostra l'avanzamento della stampa in corso, visibile in tutte le pagine
- 🧭 **Tour guidato interattivo** per scoprire le funzionalità principali, riavviabile dalle Impostazioni
- ♿ **Accessibilità**: modalità ad alto contrasto, riduzione delle animazioni, indicatori di focus da tastiera visibili ovunque
- 🪟 **Icona nell'area di notifica (Windows)**: un'icona di Stellio accanto all'orologio mostra che l'app è ancora in esecuzione (clic = apri, clic destro = Apri / Esci)

### 📚 Gestione della libreria
- 🗂️ **Sorgenti multiple**: cartelle locali, singoli file, condivisioni SMB/NFS — le cartelle 3D rilevate sul computer vengono proposte e aggiungibili con un clic
- 🖼️ **Miniature 3D automatiche** tramite PyRender (rendering di alta qualità) o un rasterizzatore CPU numpy (soluzione di riserva), con effetto di caricamento e **anteprima ingrandita al passaggio del mouse**
- 🌀 **Sempre fluida**: la generazione delle miniature va in pausa appena usi l'app e riprende quando smetti
- ⚙️ **Impostazione «Prestazioni miniature»** (Automatico / Economico / Normale / Veloce) con indicatore di avanzamento tradotto; gli STL molto dettagliati e i 3MF enormi o multicolore ottengono miniature 3D pulite, e i 3MF di PrusaSlicer vengono renderizzati in 3D come gli STL
- 🏷️ **Tag personalizzati** con colori + tagging automatico via IA, e **tagging con un clic di più file selezionati**
- 🔍 **Ricerca semantica assistita dall'IA** ("cerco un supporto per...") con **ricerche recenti memorizzate**
- ⭐ **Preferiti** e filtri avanzati (tipo, dimensione, peso, stato di stampa), con un **avviso di rifornimento** quando le scorte di filamento non bastano per i tuoi preferiti
- 🧵 **Filtro «Scorte di filamento»**: mantiene solo i file stampabili con le bobine che hai davvero (Spoolman, inventario manuale, [TigerTag](https://tigersystem.io)), per materiale
- 💾 **Filtri salvati**: salva qualsiasi combinazione di filtri e riutilizzala con un clic
- 🔀 **Ordinamento e ricerca ricordati**: l'ordinamento scelto (A → Z, cartella, dimensione, data, tag…) viene ripristinato alla riapertura, e la ricerca, i filtri attivi e i risultati della ricerca IA restano visibili quando la libreria si aggiorna automaticamente; svuotare il campo di ricerca interrompe subito la ricerca IA in corso
- 🖨️ **Filtri di stato di stampa**: «Inviato allo slicer», «Già stampato (riuscito o fallito)», «Già riuscito» e «Già fallito»
- 📋 **Coda «Da stampare presto»**, separata dai preferiti, riordinabile con drag & drop e inviabile direttamente allo slicer
- 🖱️ **Selezione rapida**: selezione a intervallo (`Maiusc+clic`) e navigazione da tastiera (frecce + `Invio`)
- ✏️ **Rinomina in blocco** (cerca/sostituisci, prefisso, suffisso, numerazione) con anteprima prima di applicare
- ↩️ **Annulla le eliminazioni** (`Ctrl+Z`) grazie a un cestino temporaneo di 5 minuti — anche l'eliminazione di un tag, di un progetto o di una sorgente è annullabile, senza conferma bloccante
- 🔗 **Origine del modello**: link di origine, autore, licenza e note nella scheda del file, con la data di download se applicabile
- 🧩 **Progetti/Assemblaggi**: raggruppa più file in un unico oggetto, con supporto multi-piatto 3MF (navigazione tra i piatti nel visualizzatore)
- 🧱 **3MF con più piatti nei progetti**: aggiungendo a un progetto un 3MF con più piatti, viene diviso automaticamente in un file 3MF per piatto (6 piatti = 6 file da stampare), conservati in una cartella nascosta per non appesantire la libreria, con miniature immediate e invio allo slicer dal progetto; l'azione **«Dividi i piatti»** (menu ⋯ di un file) crea un file STL o 3MF separato per ogni piatto
- 🔎 **Schede dei progetti**: un clic su una miniatura apre il file nel visualizzatore 3D; il filtro «Tutti / In corso / Completati» viene ricordato tra una sessione e l'altra; valutare una stampa come «riuscita» aggiunge il pezzo stampato ai progetti che contengono il file e lo toglie da «Da stampare presto»
- 💰 **Costo del progetto**: un pulsante sulla scheda del progetto calcola il costo di tutti i suoi file con le stesse impostazioni del costo di un singolo pezzo (stima precisa dello slicer, bobina, elettricità, usura, costi fissi, margine, quantità) ed esporta il preventivo in PDF
- 🔁 **Rilevamento duplicati** (esatti e simili per geometria)
- 🗜️ **Supporto agli archivi**: sfoglia ed estrai i modelli direttamente dagli archivi
- 🖱️ **Drag & drop di file 3D** da esplora risorse — funziona nell'app desktop e anche tramite browser (Raspberry Pi, mobile, accesso remoto)
- 📊 **Statistiche dettagliate** (formati, piattaforme, affidabilità dei profili)

### 🤖 Intelligenza artificiale (Ollama locale)
> ⚠️ L'IA non è affidabile al 100 %: può sbagliare (tag, descrizioni, diagnosi di S.O.S Print…). Considera le sue risposte come indizi da verificare, non come certezze.

- 🏷️ **Tagging automatico** intelligente dei file
- 📝 **Descrizione automatica** dei modelli
- 🔎 **Ricerca semantica** in linguaggio naturale
- 📐 **Analisi di stampabilità** (rilevamento degli sbalzi) e **orientamenti suggeriti** (meno sbalzi, contatto con il piatto mostrato)
- 🎯 **Raccomandazione del profilo slicer** basata su geometria + storico dei successi
- ⏱️ **Stima del tempo di stampa** prima dello slicing
- 🩺 **S.O.S Print**: diagnosi adattiva dei fallimenti di stampa, passo dopo passo — Stellio pone una domanda alla volta, restringe una lista di ipotesi in base alle tue risposte (nessun limite di domande: si aggiungono nuove ipotesi e l'indagine continua dopo un «ancora non risolto») e infine fornisce una diagnosi finale; l'analisi delle foto è disponibile in qualsiasi momento e le conversazioni vengono salvate (riapertura, segno «risolto») ⚠️ L'IA non è affidabile al 100 % e può sbagliare: le sue ipotesi sono indizi da verificare. Dalla **domanda 3**, il pulsante **Concludere e proporre una soluzione** indica le cause più probabili e chiede «Questa diagnosi ha risolto il problema?» (**Sì, risolto** / **No, continua l'indagine**). Il pulsante **Interrompi l'indagine** permette di abbandonare in qualsiasi momento.

### 🖨️ Gestione delle stampanti
- 🔌 Supporto per **OctoPrint**, **Klipper/Moonraker**, **Bambu Lab** (MQTT), **Creality** (WebSocket), **FlashForge**, **Elegoo** (SDCP) e **PrusaLink**
- 📡 **Rilevamento automatico in rete**: Stellio scansiona la tua rete locale (SSDP per Bambu Lab, broadcast UDP per Elegoo/Centauri/FlashForge, probing mirato per Klipper/OctoPrint/PrusaLink/Creality) e ti permette di aggiungere le stampanti rilevate con un clic
- 📡 Monitoraggio in tempo reale (temperature, avanzamento, telecamera)
- 🖼️ **Stampa in corso sulla scheda**: miniatura e nome del file in stampa quando è presente nella libreria (miniatura del G-code per le stampe Klipper/Moonraker avviate fuori da Stellio); le dimensioni del piano (X, Y, Z) si indicano per stampante e generano un avviso prima dell'invio se il pezzo è troppo grande
- 🔧 **Manutenzione predittiva** con tracciamento delle attività e raccomandazioni specifiche per marca (Bambu, Prusa, Creality, ecc.)
- 🔩 **Parti soggette a usura e materiali di consumo**: scorte di ugelli, piatti, cinghie… con avvisi, collegate alle attività di manutenzione (ogni intervento scala un pezzo)
- ⏱️ Contatore automatico delle ore di stampa
- 📤 Invio diretto allo slicer, con un selettore di bobina per assegnare il filamento giusto direttamente dalla finestra di invio, oppure upload alla stampante
- 👀 **Anteprima rapida** (peso, tempo di stampa stimato) direttamente nella finestra di invio allo slicer, prima di confermare
- 🛡️ **Controllo pre-stampa potenziato**: avvisa se la bobina assegnata deve essere essiccata, se il filamento è abrasivo (consigliato ugello in acciaio temprato) o se non esiste una calibrazione per questa stampante
- 🔁 **Ristampa come l'ultima volta**: dalla cronologia, un clic riapre la finestra di invio con la stessa stampante, lo stesso profilo e la stessa bobina
- 🎛️ **Calibrazioni**: salva flow, pressure advance, temperature… per filamento e per stampante, richiamate nella finestra di invio allo slicer
- 👥 **Modalità collaborativa leggera**: vedi se un altro dispositivo connesso sta già consultando un file, e un avviso evita di inviare due volte lo stesso file allo slicer per errore
- 🛡️ **Plugin Amministrazione e istanze supervisionate**: una pagina per account ospite e ruoli, team, sessioni, registro di controllo e istanze abbinate. Un'istanza principale può supervisionarne un'altra **dopo l'accettazione del proprietario**: account, ruoli e permessi sono poi gestiti dalla principale, il contenuto locale resta privato di default e il proprietario può lasciare la supervisione in qualsiasi momento. Un'istanza non connessa mantiene il controllo totale.

### 🧵 Materiali: filamento e resina
- **Inventario resina**: la categoria della barra laterale diventa **Materiali** (Filamento + Resina). Aggiungi i flaconi a mano (marca, tipo, colore, volume, rimasto, prezzo, posizione), sottrai quanto usi in ml e ricevi lo stesso promemoria **«Da ordinare»** del filamento (soglia bassa, casella manuale, link di ricerca dei negozi, «già ordinato»), anche nel widget della dashboard. Dalla 1.1.8 scegli il **flacone attivo** di ogni stampante a resina e la resina usata viene **sottratta automaticamente** al termine di una stampa (volume dal file `.sl1`, altrimenti stimato dal modello e segnalato come tale; senza un volume affidabile non si sottrae nulla; ogni sottrazione è annullabile)
- 🏭 **Produzione assistita (1.1.8)**: dal menu di un file, Stellio propone stampante e profilo dello slicer, controlla file, stampante e materiali di consumo, poi **attende la tua convalida** prima di inviare il file (non avvia le stampe da remoto). La fine della stampa viene registrata e i consigli seguiti, con il loro esito, correggono la classifica di Intelligence.
- 🆕 **Anche nella 1.1.9**: in **Parti simili**, un pulsante **File ignorati** elenca i file che l'indice non ha potuto leggere (miniature, causa — troppo grande oltre 60 MB, mesh vuota, illeggibile, mancante — e soluzione per ciascuno) con **Riprova**; la **scheda stampante** entra nello schermo senza scorrere su PC / server e mostra l'avanzamento prima delle temperature sul telefono; in **modalità officina**, toccare una stampante in stampa apre la sua scheda (e il layout non viene più tagliato in verticale sull'APK); un **motivo del fallimento** facoltativo quando si segna una stampa come fallita; le finestre aperte dalle Impostazioni (es. *Aggiungi una sorgente*) passano davanti; i testi delle notifiche seguono la lingua dell'app; scompare l'avviso *Nessuna restrizione del kernel* nella pagina Plugin.
- 🆕 **Anche nella 1.2.0**: l'indirizzo di Spoolman mantiene il percorso (es. FilaMan con il plugin *Spoolman API*: `http://host:porta/spoolman`); con l'inventario manuale disattivato, la sezione di pesatura non propone più la pesata manuale; le sezioni di *I miei like* / *Le mie creazioni* si chiudono al ritorno sulla pagina; il widget *File recenti* ordina i file SMB ed estratti per data di aggiunta e *Download recenti* si aggiorna da solo. I plugin firmati del catalogo possono includere codice Python (rifiutato senza firma attendibile); primo esempio **Separa per colore** (3MF multicolore → un piatto per colore).
- 🔗 Integrazione **Spoolman** (server di gestione bobine), con rilevamento automatico sulla tua rete
- 🟠 Supporto **AMS Bambu Lab** (lettura degli slot)
- 🟢 Supporto **CFS Creality**
- 🐯 Integrazione [**TigerTag**](https://tigersystem.io) (identificazione NFC/RFID delle bobine): accedi per vedere le tue bobine TigerTag nell'inventario, oppure lascia che Stellio recuperi automaticamente una sessione TigerTag Studio esistente — sola lettura, non modifica mai il tuo inventario TigerTag
- ⚪ Bobine manuali
- 📉 Tracciamento automatico del consumo all'invio allo slicer, con verifica di compatibilità prima della stampa (materiale sufficiente?)
- 🔔 **Avvisi di scorte basse** all'avvio, con un link rapido per riacquistare
- 🛒 **Riacquistare una bobina**: Stellio propone prima il negozio del produttore della marca (Arianeplast, Bambu Lab, Polymaker, eSUN, Sunlu…) e poi i negozi generalisti, con la disponibilità verificata automaticamente quando il sito lo consente
- 💨 **Essiccazione delle bobine**: registro di essiccazione, stato (asciutta / da essiccare) in base al materiale, temperatura e durata suggerite e promemoria nelle notifiche
- 📈 **Riepilogo per bobina**: stampe, grammi, costo e differenza non tracciata nella scheda di ogni bobina

### 📥 Download dalle piattaforme
- 🟠 **Printables** (API GraphQL)
- 🟢 **MakerWorld** (login Bambu Lab in 2 passaggi)
- 🔵 **Thingiverse** (tramite chiave API)
- 🟣 **Nexprint** (libreria di modelli di Elegoo; accesso con email e password dell'account, memorizzate in forma cifrata)
- 🔷 **Creality Cloud** e **Snapmaker Space** (accesso dalle Impostazioni, credenziali salvate in forma cifrata; l'accesso con Google non è supportato)
- 📁 Download diretto nelle sorgenti configurate
- 🆕 **Rilevamento di nuove versioni**: Stellio controlla ogni giorno se i modelli scaricati (Printables, MakerWorld, Thingiverse) sono stati aggiornati
- 🛒 **Link utili**: negozi, produttori, siti di modelli 3D e risorse raggruppati in sezioni comprimibili
- 🧲 **Estensione del browser «Invia a Stellio»** : Un'estensione del browser invia la pagina che stai guardando (Printables, MakerWorld, Thingiverse…) direttamente a Stellio, senza copiare il link. Download: [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/). Safari non è supportato.

### 🧩 Strumenti avanzati
- 🧩 **Plugin integrati (1.1.7)**: BigPrint, stampanti a resina, stampanti USB, timelapse, strumenti per file (conversione / unione 3MF), studio del piatto, notifiche push, webhook, riepilogo settimanale, MQTT e Obico sono ora plugin forniti con Stellio e caricati solo se attivati (scheda Plugin). L'aggiornamento dalla 1.1.6 è invisibile: ciò che usavi viene attivato automaticamente, con le impostazioni intatte; una nuova installazione parte leggera. Integrati anche: **Condivisione e sincronizzazione**, **Spoolman**, un plugin per ogni provider IA più l'**assistente IA**, e **Stellio Pro** (clienti, preventivi, fatture, ordini, contabilità, tariffa energetica, pianificazione, fabbisogno materiale, magazzino ricambi) — ognuno aggiunge le sue pagine e i suoi pulsanti solo se attivato. Dalla 1.1.8, i plugin esterni vengono **controllati prima dell'installazione**, catalogo e plugin possono essere **firmati con Ed25519** e su **Linux** il kernel limita file e rete (su Windows e macOS i permessi restano dichiarativi).
- 🗂️ **Officina avanzata (1.1.7)**: strumenti nella barra laterale per categoria (account proprietario) — **Libreria** (organizzazione automatica con regole, diff 3D visivo incluso STEP, pezzi simili per forma con miniature, licenze con notifiche di scadenza, scheda pezzo), **Stampa** (compatibilità modello ↔ stampante, verifica prima della stampa con orientamento consigliato, archivio del G-code di ogni stampa), **Materiali** (fabbisogno di materiale rispetto alla scorta), **Strumenti** (piatto multimodello con nesting della geometria reale, assistente di fabbricazione) e **Amministrazione** (attività, database, registro di controllo, team, sessioni). Ogni voce si disattiva in Impostazioni › Elementi di navigazione.
- 🔑 **API pubblica e webhook**: token con ambito limitato, rotte `/api/v1` con documentazione OpenAPI, SDK Python e JavaScript; webhook in uscita firmati (HMAC-SHA256) con nuovi tentativi e registro.
- 🤖 **Server MCP (1.2.5)**: `tools/stellio_mcp.py` permette a un assistente MCP (Claude Desktop, Claude Code…) di consultare file, stampanti, attività, materiali, cronologia e progetti tramite l'API pubblica. Sola lettura per impostazione predefinita, senza dipendenze. Configurazione: crea un token nelle Impostazioni e dichiara `python tools/stellio_mcp.py` con `STELLIO_URL` e `STELLIO_TOKEN` (`STELLIO_MCP_WRITE=1` consente la scrittura).
- 📝 **Note Markdown per modello (1.2.5)**: istruzioni di montaggio, impostazioni consigliate e link nella scheda del pezzo, con anteprima (testo sempre sottoposto a escape). Le **regole di organizzazione** supportano ora NON, E e O. `/api/files` accetta `limit`, `offset` e `q` opzionali per librerie molto grandi.
- ⚡ **Prestazioni (1.2.5)**: interfaccia compressa (script principale ≈1,5 MB → 350 KB), elenco file più rapido (≈35 % di tempo server in meno con 20 000 file), controllo delle modifiche più leggero, SQLite ottimizzato, aggiornamenti in pausa con la scheda nascosta. **1.2.6**: prima visualizzazione a pagine nelle librerie grandi; le note seguono i file rinominati o spostati. **1.2.9**: elenco dei file ≈ 25–55 % più veloce nelle librerie grandi (misurato fino a 100 000 file; memoria invariata), controllo automatico delle proposte di plugin, firma facoltativa di eseguibili e plugin (vedi `docs/SIGNING.md`). **1.3.0**: oltre 30 000 file la griglia della Libreria è paginata (prima pagina, poi altre scorrendo; ordinamento e ricerca eseguiti dal server): misurato in un browser reale con 100 000 file, 0,2 MB trasferiti invece di 66 MB (vedi `docs/LARGE-LIBRARIES.md`). **1.3.1**: pulsante «Tutto» come gli altri, stella dei preferiti da sola, Filtri nell'intestazione, Tracciabilità / Cronologia / Già stampati / Archivi G-code in Monitoraggio, scorte pezzi scelte da un elenco con campi dinamici. Anche nella 1.3.1: etichette QR (bobine, pezzi), estensione «Invia a Stellio» + strumenti MCP, importazione ordini WooCommerce / Shopify, slicer senza interfaccia (API, non validato con un vero OrcaSlicer) — vedi docs/INTEGRATIONS-1.3.1.md.
- 🧩 **Proponi un plugin (1.2.5)**: pagina *Plugin* dell'app e del sito, con campi obbligatori; la proposta viene preparata sul repository ufficiale dei plugin e nulla viene inviato finché non confermi su GitHub.
- 👥 **Team e sicurezza**: ruoli (amministratore, responsabile, operatore, utente semplice, ospite), permessi per cartella, progetto e stampante, spazi di lavoro condivisi, sessioni attive revocabili, registro degli accessi, registro di controllo paginato con esportazione CSV.
- 🧠 **Stellio Intelligence** (Statistiche): profilo di slicer consigliato per materiale / stampante e cause probabili di errore, appresi dalle tue stampe valutate (statistiche, non un modello di IA). La pianificazione della produzione guadagna anche la redditività per stampante e il tempo di lavoro umano.
- 🪶 **STL giganti**: analisi in streaming, miniatura e visualizzatore semplificati, soglia di caricamento adattata alla memoria libera e **Crea una versione leggera** (copia semplificata accanto all'originale, mai modificato). Le miniature dei file grandi sono disegnate in un processo separato: un arresto anomalo non fa più cadere l'app.
- 🎨 **Nesting automatico** sul piatto (rectpack o sagoma reale tramite shapely)
- 🧩 **Unisci in 3MF**: seleziona più modelli (STL, 3MF, OBJ…) e Stellio crea un unico file 3MF — un piatto se entra tutto, altrimenti un file con più piatti (struttura compatibile con Bambu Studio / OrcaSlicer; PrusaSlicer mostra tutti i pezzi insieme). Scegli nome e cartella (condivisioni di rete incluse, con creazione cartella) e poi Stellio chiede se eliminare o conservare i file originali.
- 🖌️ **Colore della bobina verso lo slicer**: all'invio, colore e materiale della bobina scelta vengono applicati al profilo filamento caricato in OrcaSlicer, Bambu Studio o PrusaSlicer (serve un profilo filamento importato e collegato alla stampante; nell'invio multiplo solo se tutte le bobine sono uguali).
- 🔧 **Riparazione mesh** (trimesh + pymeshfix) con **confronto prima/dopo** (tenuta stagna, triangoli, vertici, dimensione)
- 🔄 **Convertitore di formato** (STL ↔ 3MF ↔ OBJ)
- 🖋️ **Libreria SVG (1.3.7)**: con il plugin **SVG to 3D** installato e attivo, i file `.svg` delle fonti (cartelle, condivisioni di rete, file singoli) compaiono in una **libreria SVG separata** — mai mescolati ai modelli 3D — visibile solo se esiste almeno un SVG. Griglia di anteprime, ricerca, filtri per cartella / etichetta / preferiti, etichette, rinomina, elimina (nel cestino) e **Apri in SVG to 3D**.
- 🧩 **Plugin SVG to 3D** (catalogo, `svg-print`): trasforma un disegno SVG in un STL o 3MF stampabile (estrusione, piastra con rilievo, stencil). Il pezzo mantiene la dimensione dell'SVG, si sceglie solo spessore e cartella di destinazione, e l'SVG si sceglie direttamente dalla libreria SVG.
- 📏 **BigPrint (Strumenti)**: ingrandisci un modello a grandezza naturale (es. 1,8 m); viene tagliato in pezzi che stanno sul piatto, svuotato, dotato di perni e numerato, con anteprima 3D esplosa e stima di filamento/costo; salva i pezzi STL, un progetto 3MF e un rapporto in una cartella locale o di rete. Basato sul motore open source [bigprint](https://github.com/PooterTF/bigprint) (AGPL-3.0).
- 📅 **Pianificazione della produzione** (menu **Stampa**): data di fine stimata per stampante, capacità disponibile rispetto al carico richiesto, avvisi di sovraccarico e ritardo prevedibile, rispetto dei termini.
- 🧬 **Tracciabilità di stampa** (menu **Stampa**): ogni stampa collegata alla versione esatta del modello e al profilo slicer, migliore combinazione per modello.
- 🛡️ **Verifica dell'integrità** (file corrotti/mancanti)
- 💰 **Calcolo del costo di stampa**: materiale, elettricità, usura della macchina (all'ora), costi fissi, margine in % e quantità — prezzo unitario e totale calcolati al centesimo
- 🏷️ **Margine e prezzo di vendita**: imposta il margine predefinito (%) una volta in Impostazioni → Tariffe di stampa; la cronologia mostra il prezzo di vendita (costo + margine) accanto al costo, mentre le statistiche restano basate sul costo reale
- 🧾 **Preventivi PDF**: generati dal calcolo dei costi, con cliente, descrizione e note personalizzabili; intestazione del preventivo configurabile (nome/azienda, logo, indirizzo, telefono, e-mail, sito web, partita IVA) e note legali a piè di pagina
- 🗃️ **Cronologia dei preventivi**: ogni preventivo generato viene conservato (copia del PDF) e si può consultare, riscaricare ed eliminare dal widget «Preventivi» della dashboard
- 🌱 **Stima ambientale**: impronta di CO₂ delle tue stampe (materiale + elettricità)
- 📸 **Galleria fotografica delle stampe** (riuscite/fallite)
- 🕒 **Cronologia** con valutazione successo/fallimento (alimenta l'IA), pulsanti **«Vedi file»** e **«Ristampa»** su ogni riga (con rilevamento dei file spostati/eliminati) e filtri per piattaforma, risultato (riuscita/fallita/parziale/non valutata) e intervallo di date

### 📈 Report e affidabilità
- 🧮 **Affidabilità di stampa**: tasso di successo e costo dei fallimenti classificati per profilo slicer, materiale, stampante o bobina
- 🗓️ **Report mensile**: stampe, tasso di successo, filamento, costo, fallimenti e CO₂ del mese, confrontati con il mese precedente, esportabile in PDF

### 🔔 Notifiche
- 🪟 **Notifiche native di Windows**
- 🌐 **Notifiche del browser**, attivabili per l'accesso da Raspberry Pi o da mobile
- 📖 **Documentazione** : [stellio-app.com/docs](https://stellio-app.com/docs/)
- 📣 **Notifiche push** (ntfy, Telegram, Discord o webhook): fine e fallimento della stampa rilevati anche a finestra chiusa, oltre agli avvisi di manutenzione e di scorte

### 🌐 Accesso mobile e remoto
- 📱 **QR code** per accedere alla libreria da mobile (PWA installabile)
- 📲 **App companion Android**: un QR code dedicato consente di scaricare e installare l'APK dell'app companion Stellio direttamente dalle impostazioni di accesso mobile, con la possibilità di scattare foto direttamente da una stampa
- 🌍 **Accesso remoto** tramite Cloudflare Tunnel (gratuito, URL casuale o fisso), oppure **indirizzo personalizzato** (nome di dominio, DynDNS, VPN, Tailscale…) per fare a meno di Cloudflare, con ritorno a Cloudflare in un clic
- 🔗 **Link di condivisione** temporanei (24 ore, uso singolo)

### 👥 Account e multi-istanza
- 🔐 **Account locali** con codice di recupero e domanda segreta: reimpostazione della password al 100 % in locale, senza e-mail né internet
- 🙋 **Conferma della sessione**: quando l'app si apre con una sessione salvata, Stellio chiede di confermare l'account (Sì / No); su telefono, tornare nell'app non richiede di nuovo le credenziali finché la sessione è valida
- 👤 **Account ospite in sola lettura**: condividi libreria, stampanti e scorte senza alcun rischio
- 🔄 **Istanze Stellio**: rilevamento automatico delle altre installazioni sulla rete locale e aggiunta con un clic (devi solo inserire la loro chiave locale)
- 📨 **Invio di un file a un'altra istanza**: scelta della cartella di destinazione sull'istanza di destinazione, il file ricevuto compare subito nella sua libreria
- ✅ **Widget di stato delle istanze** nella dashboard (spunta verde o croce rossa per ogni istanza salvata)

### 🎨 Personalizzazione
- 🌓 Temi: Scuro / Chiaro / Sistema
- 🎨 Temi del brand: Stellio, Bambu, Prusa, Voron, Creality
- 🎯 Colore d'accento personalizzato
- 🌍 **8 lingue**: FR, EN, DE, ES, IT, PT, JA, ZH
- 🧲 Riordino della navigazione tramite drag & drop
- ↩️ **Annulla impostazioni**: ripristina l'ultima modifica di configurazione effettuata

### 💾 Backup e aggiornamenti
- 📦 Esportazione/importazione di backup completo (.zip)
- 🔄 Aggiornamenti automatici da GitHub (patch `.zip` — stesso meccanismo su Windows e Raspberry Pi/Linux)
- 🧰 **Controllo dei moduli**: al primo avvio di ogni versione, i moduli mancanti (preventivi PDF, importazione di fogli di calcolo, notifiche…) vengono scaricati automaticamente
- 🔁 Riavvio affidabile dopo un aggiornamento o dopo l'attivazione della modalità debug, su Windows e Raspberry Pi/Linux
- 📋 Esportazione dei log diagnostici (segreti oscurati)
- 💬 **Suggerimenti e segnalazioni di bug dall'app**: invia un suggerimento o un bug senza uscire da Stellio — viene creata per te una issue su GitHub (in modo anonimo, tramite una GitHub App dedicata), con un link alla issue e un badge «Nuova risposta» quando ricevi una risposta

---

## 🖼️ Screenshot

| | |
|---|---|
| ![Dashboard personalizzabile](../../images/dashboard.png) *Dashboard personalizzabile* | ![Libreria con tag e preferiti](../../images/library-tags.png) *Libreria con tag e preferiti* |
| ![Dettagli del file: peso, tempo e costo di stampa](../../images/file-details.png) *Dettagli del file: peso, tempo e costo di stampa* | ![Palette dei comandi (Ctrl+K)](../../images/command-palette.png) *Palette dei comandi (Ctrl+K)* |
| ![Progetti / assemblaggi](../../images/projects.png) *Progetti / assemblaggi* | ![Inventario filamento](../../images/filament-inventory.png) *Inventario filamento* |
| ![Statistiche della libreria](../../images/statistics.png) *Statistiche della libreria* | ![Tariffe di stampa: elettricità, usura, margine](../../images/print-pricing.png) *Tariffe di stampa: elettricità, usura, margine* |
| ![Libreria con miniature](../../images/library.png) *Libreria con miniature* | ![Monitoraggio stampanti](../../images/monitoring.png) *Monitoraggio stampanti* |
| ![Raccomandazione profilo via IA](../../images/slicer.png) *Raccomandazione profilo via IA* | ![Nesting automatico](../../images/nesting.png) *Nesting automatico* |
| ![Rilevamento dei duplicati](../../images/duplicates.png) *Rilevamento dei duplicati* | ![Filtri avanzati](../../images/filters.png) *Filtri avanzati* |
| ![BigPrint: ingrandire a grandezza naturale e tagliare in pezzi](../wiki/images/it/bigprint.png) *BigPrint: ingrandire a grandezza naturale e tagliare in pezzi* | ![BigPrint: anteprima esplosa, filamento ed elenco dei pezzi](../wiki/images/it/bigprint-result.png) *BigPrint: anteprima esplosa, filamento ed elenco dei pezzi* |
| ![Pianificazione della produzione: date di fine per stampante, capacità e avvisi](../wiki/images/it/planning.png) *Pianificazione della produzione: date di fine per stampante, capacità e avvisi* | |
| ![Tracciabilità: migliore combinazione di versione e profilo per modello](../wiki/images/it/trace.png) *Tracciabilità: migliore combinazione di versione e profilo per modello* | ![Versioni del modello: tasso di successo per versione e profilo](../wiki/images/it/trace_versions.png) *Versioni del modello: tasso di successo per versione e profilo* |

---

## 🚀 Installazione

### 🪟 Windows (consigliato)

1. Scarica l'ultimo installer dalle [Releases](https://github.com/stellio-app/stellio/releases)
2. Esegui `Stellio-Setup-<version>.exe`
3. Fatto! 🎉

> 💼 **Versione portatile (senza installazione)**: scarica `Stellio-v<versione>-portable-win64.zip` dalle Releases, decomprimilo dove vuoi (disco, chiavetta USB) e avvia `Stellio.exe`. I tuoi dati restano nella cartella `data` accanto all'eseguibile (conserva il file `portable.flag`).

### 🍎 macOS

1. Scarica da [Releases](https://github.com/stellio-app/stellio/releases) il `.dmg` adatto al tuo Mac: `Stellio-v<version>-macOS-arm64.dmg` (Apple Silicon: M1, M2, M3…) oppure `Stellio-v<version>-macOS-x86_64.dmg` (Intel).
2. Apri il `.dmg` e trascina **Stellio** in **Applicazioni**.
3. Primo avvio: clic destro (o Control+clic) su **Stellio → Apri**, poi conferma. 🎉

> ⚠️ Le versioni per macOS **non sono ancora notarizzate**, quindi Gatekeeper mostra un avviso al primo avvio (clic destro → Apri lo aggira). Ogni file è accompagnato da una somma di controllo `.sha256` da verificare.
>
> 💡 **Finestra bianca?** La porta 5000 è spesso occupata dal «Ricevitore AirPlay» di macOS: Stellio sceglie allora automaticamente un'altra porta libera (5001–5030). I tuoi dati sono in `~/.stellio`.

### 🐧 Raspberry Pi / Linux

Funziona in **modalità server headless** (senza interfaccia grafica): Stellio gira in background e viene gestito da browser, sia sul Pi stesso sia da qualsiasi dispositivo sulla rete locale.

**Requisiti**: consigliato Raspberry Pi 4 o 5, Raspberry Pi OS a **64 bit**.

```bash
curl -O https://raw.githubusercontent.com/stellio-app/stellio/main/install-pi.sh
chmod +x install-pi.sh
./install-pi.sh
```

Lo script installa automaticamente:
- le dipendenze di sistema (`ffmpeg`, `unrar`, librerie di rendering 3D)
- un ambiente virtuale Python dedicato
- un **servizio systemd** (`stellio.service`) che avvia Stellio al boot e lo riavvia automaticamente in caso di crash

Una volta installato, Stellio è raggiungibile su `http://<ip-del-pi>:5000`.

```bash
sudo systemctl status stellio     # Stato del servizio
sudo systemctl restart stellio    # Riavvio
sudo journalctl -u stellio -f     # Segui i log in diretta
```

> 💡 **Stessi aggiornamenti di Windows**: la patch `.zip` pubblicata a ogni release è identica su entrambe le piattaforme (puro codice sorgente, nulla di compilato). Stellio la rileva e la applica automaticamente, poi riavvia il servizio — nessuna reinstallazione manuale necessaria.
>
> 🎥 Stesse funzionalità della versione Windows, ad eccezione della finestra desktop nativa (sostituita dall'accesso via browser) e dell'IA Ollama locale, che richiede un modello ragionevolmente potente per funzionare bene su un Pi — punta `ollama_url` a un server Ollama remoto nelle Impostazioni se necessario.

### 🖥️ Proxmox VE (container LXC con un solo comando)

Su un server **Proxmox VE**, uno script crea e configura l'intero container al posto tuo. Apri la **Shell dell'host Proxmox** (Datacenter → il tuo nodo → Shell) e incolla:

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/stellio-app/stellio/main/stellio-lxc.sh)"
```

Lo script offre impostazioni predefinite o avanzate (CTID, core, RAM, disco, bridge, VLAN, IP DHCP o statico, storage, cartella dell'host da montare) e poi:
- crea un container **Debian 12 non privilegiato** (di default 2 core, 2 GB di RAM, 32 GB di disco, avvio automatico);
- vi installa Stellio con `install-pi.sh` (dipendenze, ambiente Python, **servizio systemd**);
- mostra l'indirizzo di accesso `http://<ip-del-container>:5000` e la password root generata.

> 🔒 **Origini**: in questo container, l'aggiunta di **cartelle e file locali è nascosta** in Stellio; vengono proposte solo le origini di rete **SMB** e **NFS**. Se monti una cartella dell'host con `var_mount=/percorso/host:/mnt/modelli`, è consentita anche «Cartella locale». L'impostazione si trova in `/etc/systemd/system/stellio.service.d/sources.conf` (variabile `STELLIO_ALLOWED_SOURCE_TYPES`).

```bash
pct exec <CTID> -- update-stellio                 # Aggiornare Stellio (dall'host Proxmox)
pct exec <CTID> -- journalctl -u stellio -f       # Seguire i log
```

Modalità senza menu: tutte le opzioni si impostano con variabili d'ambiente, ad es. `var_mode=default var_cpu=4 var_ram=4096 var_disk=16 var_ip=192.168.1.50/24 var_gw=192.168.1.1` (elenco completo all'inizio dello script).

💾 **Scelta dello storage**: selezionate «Impostazioni predefinite + scelta dello storage» nel primo menu (o `var_choose_storage=1`) per scegliere dove si trovano il disco del container (`var_storage`, es. `local-zfs`) e i modelli (`var_template_storage`, es. `local`). Lo script verifica che lo storage esista e abbia spazio libero sufficiente.

🌍 **Lingua**: i testi dello script seguono la lingua di Proxmox (fr, en, de, es, pt, it, zh, ja); forzatela con `var_lang=it` (inglese predefinito).

### 🐳 Docker / Docker Compose

Il repository include un `Dockerfile` e un `docker-compose.yml`: Stellio funziona in **modalità server** su qualsiasi macchina Docker (PC, NAS, VPS, Raspberry Pi a 64 bit), senza installare Python.

```bash
git clone https://github.com/stellio-app/stellio.git && cd stellio
docker compose up -d            # aprire http://localhost:5000
docker compose logs -f          # log
docker compose up -d --build    # aggiornare dopo un git pull
```

- **Dati** (database, miniature, impostazioni): volume `stellio-data` (`/data`) — è ciò di cui fare il backup.
- **I tuoi file 3D**: la cartella `./library` è montata su `/library`; aggiungi `/library` come sorgente in Stellio. Una condivisione di rete già montata sull'host (SMB/NFS) si monta allo stesso modo, ad es. `- /mnt/nas/modelli:/nas`.
- **Controllo di stato** su `/api/ping`: `docker ps` mostra `healthy` quando Stellio risponde.
- Porta: cambiala con `STELLIO_PORT` (e la riga `ports:`). Il container non gira come root.

### 🧰 Specifico dell'edizione server (Raspberry Pi / Linux)

> La versione per Windows non è interessata: queste funzioni compaiono solo su Raspberry Pi, VM, LXC, Docker e Linux.

- 🧱 **Solo edizione server nella 1.1.7**: notifiche push esterne, riepilogo periodico, MQTT / Home Assistant, webhook in uscita, API pubblica, sincronizzazione tra istanze e accesso mobile sono nascosti e disattivati su Windows.
- ☁️ **IA online (facoltativa)**: al posto di Ollama, usa Claude (Anthropic), ChatGPT (OpenAI) o Gemini (Google) con la tua chiave API (Impostazioni → Intelligenza artificiale). La chiave è cifrata sul server e non viene mai rinviata al browser; Ollama resta la scelta predefinita, 100 % locale. Le richieste (nomi dei file, tag, descrizioni, foto di S.O.S Print) vanno al fornitore scelto e sono fatturate sulla tua chiave.
- 📥 **Profili dello slicer**: Stellio non vede gli slicer del tuo PC e non si collega ai cloud degli slicer (Orca Cloud, Bambu Cloud…). Esporta i profili dallo slicer (OrcaSlicer: File → Esporta → Esporta pacchetto di preset) e importali da Impostazioni → I miei profili slicer; per Orca Cloud puoi anche incollare il «Copy raw JSON» di un profilo. È possibile anche una **cartella di profili monitorata** che Stellio rilegge automaticamente (Syncthing, condivisione di rete, scp…).
- 🐯 [**TigerTag**](https://tigersystem.io): accesso ufficiale con e-mail e password in Impostazioni → Inventario filamento → TigerTag (la password non viene conservata, solo un token di sessione cifrato). Account creato con Google? Imposta prima una password con «Password dimenticata» nell'app TigerTag. In alternativa: copia sul server la cartella dei dati di TigerTag Studio (Windows: cartella «TigerTag…» in `%APPDATA%`, almeno `Local Storage` e `IndexedDB`) e indica il percorso.

### Slicer supportati

Stellio rileva automaticamente:
- ✅ OrcaSlicer
- ✅ Snapmaker Orca
- ✅ Bambu Studio
- ✅ PrusaSlicer / SuperSlicer
- ✅ Ultimaker Cura
- ✅ Creality Print
- ✅ Elegoo Slicer
- ✅ Qidi Studio
- ✅ Anycubic Slicer Next
- ✅ Anycubic Slicer
- ✅ Simplify3D
- ✅ ideaMaker
- ✅ FlashPrint
- ✅ Lychee Slicer
- ✅ CHITUBOX / CHITUBOX Pro / Anycubic Photon Workshop / PreForm / Voxeldance Tango 
- ✅ CraftWare
- ✅ MatterControl
- ✅ MakerBot Print
- ✅ Voxelizer
- ✅ Slic3r
- ✅ KISSlicer

### Stampanti supportate

| Marca | Modelli | Connessione e funzioni |
|---|---|---|
| **Bambu Lab** | X1 / X1C / X1E · X2D · P1P / P1S · P2S · A1 / A1 mini · H2D / H2S / H2C | MQTT (LAN + cloud): monitoraggio in tempo reale, AMS, fotocamera, rilevamento SSDP |
| **Prusa** | MK4 · MK3.9 · MK3.5 · MINI+ · XL · CORE One | PrusaLink (HTTP): monitoraggio, invio, fotocamera |
| **Creality** | Serie K1 / K2 · Ender-3 V3 · Hi | WebSocket: monitoraggio, CFS, rilevamento UDP |
| **Elegoo** | Centauri Carbon 1 e 2 · resina Saturn / Mars | SDCP su WebSocket: monitoraggio, rilevamento UDP |
| **FlashForge** | Adventurer 5M / 5M Pro · AD5X | API proprietaria: monitoraggio, rilevamento UDP |
| **Klipper / Moonraker** | Qualsiasi macchina con Klipper (Voron, Snapmaker U1…) | HTTP: monitoraggio, invio, fotocamera, ore di stampa esatte |
| **OctoPrint** | Qualsiasi stampante gestita da OctoPrint | HTTP: monitoraggio, invio, fotocamera |
| **Duet / RepRapFirmware** | Qualsiasi scheda Duet 2/3 | HTTP: monitoraggio, invio |
| **Repetier-Server** | Qualsiasi stampante gestita da Repetier-Server | HTTP: monitoraggio, invio |
| **Resina** | Formlabs (API web) · Anycubic Photon Wi-Fi · Chitubox / Phrozen / Uniformation (SDCP) | Solo monitoraggio · manutenzione (FEP, vasca, LCD…) |
| **Stampante USB** | Marlin, Prusa, Creality, schede Klipper… collegate al PC di Stellio | Rilevamento delle porte seriali (la porta non viene mai aperta): collegata / assente, senza stato né temperature |

> I modelli elencati sono quelli proposti dal modulo «Aggiungi stampante» di Stellio. Altri modelli che usano lo stesso protocollo di solito funzionano, ma non sono stati tutti testati — [faccelo sapere su GitHub](https://github.com/stellio-app/stellio/issues) se la tua funziona o no.

---

## 🛠️ Tecnologia

| Componente | Tecnologia |
|---|---|
| Backend | Python 3.8+, Flask, Waitress |
| Frontend | HTML5, CSS3, JavaScript vanilla |
| Database | SQLite (modalità WAL) |
| Desktop | pywebview (Windows, macOS) / modalità browser headless (Raspberry Pi, Linux) |
| Rendering 3D | PyRender, rasterizzatore CPU numpy, Three.js |
| Mesh e nesting | trimesh, pymeshfix, shapely, rectpack |
| IA | Ollama (locale) |
| Rete | paho-mqtt, smbclient, requests |
| Crittografia | cryptography (AES, IV casuale per ogni chiamata) |
| Archivi | zipfile, rarfile, py7zr, tarfile |

---

## 📖 Documentazione

### Scorciatoie da tastiera

| Scorciatoia | Azione |
|---|---|
| `Ctrl+K` | Palette comandi |
| `Ctrl+F` | Ricerca |
| `Ctrl+N` | Nuovo download |
| `Ctrl+,` | Impostazioni |
| `Ctrl+Z` | Annulla l'ultima eliminazione (cestino da 5 min) |
| `Alt+1-8` | Navigazione rapida |
| `Maiusc+Clic` | Seleziona un intervallo di file |
| `↑ ↓ ← →` + `Enter` | Naviga e apri i file nella libreria |
| `F` | Attiva/disattiva preferiti |
| `T` | Gestore dei tag |
| `?` | Guida scorciatoie |
| `Esc` | Chiudi modale / svuota ricerca |

### Struttura del progetto

```
stellio/
├── main.py             # Backend Flask + Desktop
├── interface/              # index.html, script.js, style.css (UI)
├── packaging/              # launcher.py, installer (.iss), macOS entitlements
├── release-notes/          # notes.txt (release text, replaced at each release)
├── tests/  tools/          # pytest tests, maintenance tools (incl. stellio_manager.bat)
├── check_deps.py       # Verifica dipendenze auto-riparante
├── modules/            # Moduli del nucleo separati da main.py (print_session, share_link, plugin_host, print_events…)
├── bundled_plugins/    # Plugin integrati (BigPrint, MQTT, webhook, timelapse…), caricati solo se attivati
├── worker.py           # Scheletro di worker 3MF non utilizzato (provvisorio)
├── assets/             # Loghi, icone
├── languages/          # File di traduzione (JSON)
├── apk/                # Pacchetto dell'app companion Android
├── docs/               # Documentazione, informativa sulla privacy, README tradotti
├── requirements.txt    # Dipendenze Python
├── install-pi.sh       # Script di installazione per Raspberry Pi / Linux (servizio systemd)
├── Dockerfile, docker-compose.yml # Immagine Docker e file Compose (modalità server)
└── stellio-lxc.sh      # Script di installazione LXC per Proxmox VE
```

Hai un'idea? [Apri una issue](https://github.com/stellio-app/stellio/issues)!

---

## 🤝 Contribuire


I contributi sono benvenuti! 🎉

1. **Forka** il progetto
2. Crea il tuo branch (`git checkout -b feature/MiaFunzionalita`)
3. Esegui il commit delle modifiche (`git commit -m 'Aggiunta MiaFunzionalita'`)
4. Esegui il push del branch (`git push origin feature/MiaFunzionalita`)
5. Apri una **Pull Request**

### Linee guida
- Segui lo stile di codice esistente
- Aggiungi commenti in francese o inglese
- Se possibile, testa le modifiche su Windows
- Aggiorna la documentazione se necessario

### Segnalare un bug

Il modo più semplice è farlo direttamente dall'app: apri **Suggerimenti e bug** nella barra laterale e descrivi il problema — viene inviato come issue su GitHub al posto tuo. Puoi anche aprire tu stesso una issue su GitHub.

Usa il template di segnalazione bug e includi:
- Versione di Stellio
- Sistema operativo
- Passaggi per riprodurre il problema
- Log degli errori (esportabili da Impostazioni → Diagnostica)

---

## 📜 Licenza

Questo progetto è distribuito con licenza **GNU Affero General Public License v3.0** — vedi il file [LICENSE](../../LICENSE) per i dettagli.

> 💡 **In breve**: sei libero di copiare, modificare e distribuire questo software. Se modifichi Stellio o lo usi per offrire un servizio in rete, devi pubblicare il codice sorgente completo con la stessa licenza AGPLv3.

---

## 🔒 Privacy

Stellio è local-first: i tuoi dati restano sul tuo dispositivo, per impostazione predefinita nulla viene raccolto o inviato a server esterni. Consulta la nostra [Informativa sulla privacy](../privacy/PRIVACY.md) per tutti i dettagli. Unica eccezione, solo se la attivi tu stesso: l'IA online (Claude, ChatGPT, Gemini) dell'edizione server invia le tue richieste IA al fornitore scelto.

---

## 🛡️ Sicurezza

Stellio richiede l'accesso su tutta la sua API, protegge ogni scrittura con un token CSRF, limita i tentativi ripetuti di accesso e di recupero e installa solo plugin firmati con una chiave Ed25519 attendibile (dopo un controllo automatico del codice).

- **Esposizione di rete**: su Windows e macOS, una nuova installazione resta in ascolto solo sul computer stesso; attivare *Impostazioni › Avvio › Accesso dalla rete locale* per aprirla a un telefono o a un altro dispositivo (le installazioni esistenti lo mantengono attivo). L'edizione server (Linux, Raspberry Pi, Docker) è in ascolto su tutte le interfacce; impostare `STELLIO_BIND=127.0.0.1` dietro un reverse proxy.
- **Policy rigorosa del browser** (facoltativa): `STELLIO_CSP_STRICT=1` limita immagini, connessioni e contenuti multimediali all'app (il browser non raggiunge più direttamente dispositivi `http://` esterni, come le stampanti della rete locale).
- **Chiave di firma dei plugin**: una chiave compromessa può essere revocata con `STELLIO_PLUGIN_REVOKED_KEYS` o `plugins/revoked_keys.json`.

Dettagli, limiti noti e segnalazione di vulnerabilità: [docs/SECURITY.md](../SECURITY.md).

---

## 🔏 Policy di firma del codice

Il programma di installazione Windows e l'AppImage Linux pubblicati nelle [Releases](https://github.com/stellio-app/stellio/releases) **non sono ancora firmati digitalmente**, quindi Windows SmartScreen può mostrare un avviso. Le build macOS non sono notarizzate. Ogni file di una release è accompagnato da un checksum SHA-256 (`.sha256`) che puoi verificare, e l'aggiornatore integrato lo controlla prima dell'installazione. Vedi [CODE_SIGNING_POLICY.md](../../CODE_SIGNING_POLICY.md) per lo stato attuale, come verificare un download e i nostri piani di firma.

---

## 🤝 Partnership

<p align="center">
  <a href="https://tigersystem.io"><img src="../../images/tigertag-logo.png" alt="TigerTag" width="240"></a>
</p>

Stellio è partner di integrazione di [**TigerTag**](https://tigersystem.io), il sistema di identificazione NFC/RFID dei filamenti: le tue bobine compaiono direttamente nell'inventario filamento di Stellio.

- 🌐 [Sito ufficiale](https://tigersystem.io) — [tigertag.io](https://tigertag.io)
- 🖥️ [Studio Manager (app desktop)](https://github.com/TigerTag-Project/TigerTag-Studio-Manager)
- 📘 [Guida RFID e documentazione](https://github.com/TigerTag-Project/TigerTag-RFID-Guide)
- 📱 [App iOS](https://apps.apple.com/fr/app/tigertag-rfid-connect/id6745437963)

---

## 🙏 Ringraziamenti

- [Ollama](https://ollama.com/) per l'IA locale
- [Flask](https://flask.palletsprojects.com/) per il backend
- [Three.js](https://threejs.org/) per il rendering 3D sul web
- [trimesh](https://github.com/mikedh/trimesh) per l'elaborazione delle mesh
- [Spoolman](https://github.com/Donkie/Spoolman) per la gestione delle bobine di filamento
- [TigerTag](https://tigersystem.io) per l'identificazione NFC/RFID dei filamenti
- [Open Filament Database](https://openfilamentdatabase.org) (Open Filament Collective) per il catalogo delle bobine (licenza MIT)
- [bigprint](https://github.com/PooterTF/bigprint) di Michael Christopher Stone (PooterTF) per lo strumento BigPrint (taglio di modelli a grandezza naturale, AGPL-3.0)
- [OpenPrintTag](https://specs.openprinttag.org/) per lo standard di etichette NFC delle bobine (Prusa Research, licenza MIT)
- Alla community dei maker per feedback e suggerimenti
- A tutti i contributori ❤️

---

## 📞 Contatti e supporto

- 🐛 **Segnala un bug**: [GitHub Issues](https://github.com/stellio-app/stellio/issues) o direttamente dall'app (**Suggerimenti e bug**)
- 💡 **Richiedi una funzionalità**: [GitHub Discussions](https://github.com/stellio-app/stellio/discussions)
- 📧 **Email**: contact@stellio-app.com
- 🌐 **Sito web**: [stellio-app.com](https://stellio-app.com)
- 🧩 **Plugin**: [stellio-app/stellio-plugins](https://github.com/stellio-app/stellio-plugins) (catalogo ufficiale, aggiungi il tuo plugin con una Pull Request)
- 💬 **Discord**: [Unisciti alla community Discord](https://discord.gg/ySxpHvS6bd)

---

## ⭐ Sostieni il progetto

Se Stellio ti è utile, puoi:
- Mettere una **stella** ⭐ su GitHub
- Condividere il progetto con la tua community
- [Contribuire al codice](#-contribuire) o alle traduzioni
- Segnalare bug per aiutare a migliorare l'app
- Sostenere lo sviluppo con una piccola mancia su Ko-fi ☕

<p align="center">
  <a href="https://ko-fi.com/E6J828RYVD">
    <img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Sostieni Stellio su Ko-fi">
  </a>
</p>

---

<p align="center"><strong>Fatto con ❤️ per la community dei maker</strong></p>

<p align="center">
  <a href="https://github.com/stellio-app/stellio">⭐ Metti una stella a questo repo</a> •
  <a href="https://github.com/stellio-app/stellio/issues">🐛 Segnala un bug</a> •
  <a href="https://github.com/stellio-app/stellio/discussions">💡 Proponi una funzionalità</a> •
  <a href="https://discord.gg/ySxpHvS6bd">💬 Unisciti al Discord</a>
</p>
