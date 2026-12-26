@@@ Home | Home
# 🧊 Stellio, il tuo laboratorio 3D in un solo posto
{{img:dashboard}}

> **Libreria, stampanti, bobine, costi e preventivi: tutto in ordine, a un clic e sempre sul tuo computer.**

🔒 **100 % locale** · 🆓 **Gratuito e open source** (AGPL v3) · 🌍 **8 lingue** · 🖥️ Windows, macOS, Linux, Raspberry Pi, Proxmox · 📱 Android

**[⬇️ Scarica Stellio](https://github.com/stellio-app/stellio/releases)** · **[💬 Entra nel Discord](https://discord.gg/ySxpHvS6bd)**

## ✨ Perché ti piacerà

| Per te… | Cosa cambia Stellio |
|---|---|
| 🗂️ **Una libreria che si ordina da sola** | Miniature 3D automatiche, tag con IA, ricerca in linguaggio naturale, duplicati individuati. |
| 🖨️ **Tutte le stampanti su una schermata** | Bambu Lab, Prusa, Klipper, OctoPrint, Creality… temperatura, camera, avanzamento, foto finale e timelapse. |
| 🚀 **Dalla libreria alla macchina con un clic** | Invio allo slicer con i profili e la bobina giusti (uno slicer per stampante), controlli prima della stampa. |
| 🧵 **Le tue bobine sotto controllo** | Inventario, Spoolman, TigerTag, OpenPrintTag, previsione di esaurimento, promemoria di essiccazione. |
| 💶 **Costi, preventivi e ordini** | Costo reale (materiale, elettricità, usura), preventivi PDF, tracciamento cliente online, fatture. |
| 🤖 **Un'IA che resta a casa** | Ollama in locale: tag, ricerca, stampabilità, sorveglianza dei guasti, S.O.S Print. |
| 🛠️ **Strumenti che salvano un pezzo** | Visualizzatore 3D, riparazione della mesh, conversione, posizionamento automatico, orientamenti suggeriti. |
| 📱 **Con te ovunque** | Smartphone (PWA e app Android), accesso remoto, notifiche push, Home Assistant. |

## 🚀 Inizia in 3 minuti

1. **Installa** Stellio: un installer, un AppImage o un comando su Raspberry Pi e Proxmox ([Installazione](it-Installation)).
2. **Aggiungi una cartella** con i tuoi modelli: Stellio li ordina e crea da solo le miniature 3D.
3. **Aggiungi una stampante** (facoltativo): viene rilevata automaticamente sulla tua rete.

👉 Poi: i [Primi passi](it-Getting-Started) e la [Guida passo passo](it-How-To), che spiega **ogni funzione e come usarla**.

## 🧭 Esplora la wiki

| Voglio… | Pagina |
|---|---|
| Imparare a usare ogni funzione | [Guida passo passo](it-How-To) |
| Installare Stellio | [Installazione](it-Installation) |
| Muovere i primi passi | [Primi passi](it-Getting-Started) |
| Gestire i miei file 3D | [Libreria](it-Library) |
| Collegare le mie stampanti | [Stampanti](it-Printers) |
| Tenere traccia delle mie bobine | [Filamento](it-Filament) |
| Scaricare modelli | [Download](it-Downloads) |
| Usare l'IA e S.O.S Print | [Intelligenza artificiale](it-AI) |
| Calcolare costi, preventivi, fatture | [Costi e gestione](it-Costs-and-Management) |
| Accedere dal telefono | [Accesso remoto e mobile](it-Remote-Access) |
| Installare su Raspberry Pi / Proxmox | [Edizione server](it-Server-Edition) |
| Configurare, fare backup, capire i miei dati | [Impostazioni e dati](it-Settings-and-Data) |
| Risolvere un problema | [Risoluzione dei problemi](it-Troubleshooting) |
| Contribuire al progetto | [Contribuire](it-Contributing) |
| Vedere le novità di ogni versione | [Novità](it-Changelog) |

> 🔒 **Filosofia**: i tuoi dati restano con te. Tutto funziona in locale; per impostazione predefinita, nulla lascia il tuo computer.

## Link utili

- 🌐 Sito: [stellio-app.com](https://stellio-app.com)
- 📦 [Download (Releases)](https://github.com/stellio-app/stellio/releases)
- 🐛 [Segnala un bug](https://github.com/stellio-app/stellio/issues) · 💡 [Proponi un'idea](https://github.com/stellio-app/stellio/discussions) · 💬 [Discord](https://discord.gg/ySxpHvS6bd)
- 📜 Licenza **AGPL v3**

@@@ Installation | Installazione
# Installazione

| Piattaforma | File / metodo | Modalità |
|---|---|---|
| 🪟 Windows | `Stellio-Setup-<version>.exe` | App desktop |
| 🪟 Windows portatile | `Stellio-v<version>-portable-win64.zip` | App desktop, senza installazione |
| 🍎 macOS | `.dmg` (Apple Silicon `arm64` o Intel `x86_64`) | App desktop |
| 🐧 Linux | `Stellio-v<version>-x86_64.AppImage` | App desktop |
| 🍓 Raspberry Pi / Linux | `install-pi.sh` | Server (browser) |
| 🖥️ Proxmox VE | `stellio-lxc.sh` | Container LXC con un solo comando |
| 📲 Android | APK companion | Vedi [Accesso remoto e mobile](it-Remote-Access) |

Tutti i file sono nella pagina [Releases](https://github.com/stellio-app/stellio/releases), ognuno con un checksum `.sha256`.

## Windows

1. Scarica il programma di installazione dalle Releases.
2. Avvia `Stellio-Setup-<version>.exe`.
3. Fatto.

**Versione portatile**: decomprimi dove vuoi (disco, chiavetta USB) e avvia `Stellio.exe`. I tuoi dati restano nella cartella `data` accanto all'eseguibile (conserva il file `portable.flag`).

> ⚠️ Il programma di installazione **non è firmato**: Windows SmartScreen può mostrare un avviso. Controlla il `.sha256` se vuoi; l'aggiornamento integrato lo verifica prima di installare.

> 💡 Se la finestra integrata non riesce ad aprirsi (WebView2 o `Python.Runtime.dll` bloccato, spesso dopo un download), Stellio si apre in una finestra separata di Edge/Chrome e si ferma quando la chiudi. Per riavere la finestra integrata: tasto destro sullo zip → Proprietà → **Sblocca**, poi estrai di nuovo. I dettagli sono in `data\stellio.log`.

## macOS

Apri il `.dmg` e trascina Stellio in Applicazioni. Scegli il file adatto al tuo Mac: `arm64` (M1, M2, M3…) o `x86_64` (Intel). Le build non sono notarizzate: al primo avvio, clic destro → **Apri**.

> Se la schermata resta bianca: la porta 5000 potrebbe essere occupata dal «Ricevitore AirPlay» di macOS. Stellio sceglie allora automaticamente un'altra porta libera. Vedi [Risoluzione dei problemi](it-Troubleshooting).

## Linux (AppImage)

```bash
chmod +x Stellio-v*-x86_64.AppImage
./Stellio-v*-x86_64.AppImage
```
L'AppImage include le sue informazioni di aggiornamento (`.zsync`).

## Raspberry Pi / server Linux

Modalità **server senza interfaccia**: Stellio gira in background e si usa da un browser. Dettagli in [Edizione server](it-Server-Edition).

```bash
curl -O https://raw.githubusercontent.com/stellio-app/stellio/main/install-pi.sh
chmod +x install-pi.sh
./install-pi.sh
```

## Proxmox VE

Nella **Shell dell'host Proxmox**:
```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/stellio-app/stellio/main/stellio-lxc.sh)"
```
Dettagli in [Edizione server](it-Server-Edition).

## Aggiornamenti

- **Desktop**: Stellio rileva le nuove versioni su GitHub e applica una patch `.zip` (stesso meccanismo su Windows, macOS e Linux). Il widget «Aggiornamento» della dashboard apre la finestra di aggiornamento.
- **Server**: lo stesso aggiornamento automatico, oppure `update-stellio` (container LXC) / `./install-pi.sh` (Raspberry Pi).
- Al primo avvio di ogni versione, i moduli mancanti (preventivi PDF, importazione di fogli di calcolo, notifiche…) vengono scaricati automaticamente.

@@@ Getting-Started | Primi passi
# Primi passi
{{img:library}}

La barra a sinistra è una **colonna** di icone; un clic su una categoria apre il suo **pannello** a destra, che si chiude dopo la scelta.

{{img:sidebar-panel}}


## 1. Primo avvio
Stellio mostra un **tour guidato** e una lista «Primi passi». Puoi riavviare il tour in qualsiasi momento dalle Impostazioni.

## 2. Creare il tuo account
Gli account sono **locali**: password + codice di recupero + domanda segreta. Il ripristino della password è al 100 % locale, senza e-mail né internet.

## 3. Aggiungere le tue fonti
Una **fonte** è una cartella o una condivisione che contiene i tuoi modelli:
- cartella locale, file singolo, condivisione **SMB** o **NFS**;
- le cartelle 3D rilevate sul tuo computer ti vengono **suggerite** e si aggiungono con un clic;
- per ogni fonte scegli i tipi di file visualizzati.

Stellio analizza quindi i tuoi file e genera le miniature 3D in background.

## 4. Aggiungere una stampante (facoltativo)
Apri la pagina **Stampanti**: il rilevamento di rete propone le macchine trovate. Vedi [Stampanti](it-Printers).

## 5. Scegliere il tuo slicer
Stellio rileva automaticamente gli slicer installati (OrcaSlicer, Bambu Studio, PrusaSlicer, Cura…). Il pulsante di invio apre il file direttamente nello slicer.

## Dashboard
La home riunisce stampe in corso, scorte basse, stampe recenti e file recenti. I **widget** (una ventina) si riordinano con il trascinamento e si possono nascondere: stampe in corso, scorte basse, ultimi S.O.S Print, suggerimenti, istanze di Stellio, progetti completati, galleria, preventivi…

## Navigazione
La barra a sinistra è una **guida stretta**: Home, Libreria, Stampa, Filamento, Strumenti e Monitoraggio. Fai clic su una categoria per aprire il suo **pannello**; si chiude dopo la tua scelta. I badge di notifica delle pagine di una categoria sono **sommati** sulla sua icona. In basso: Modalità officina, Aiuto, **Aggiornamenti** e Impostazioni. **Progetti** e **Già stampati** si trovano in Stampa.

## Strumenti di tutti i giorni
- **Palette dei comandi** `Ctrl+K`: navigare, eseguire un'azione, trovare un file, un'etichetta, una bobina o un profilo.
- **Centro notifiche** (campanella): fine stampa, errore, manutenzione, scorte basse, essiccazione delle bobine.
- **Widget mobile** con l'avanzamento della stampa in corso, visibile in tutte le pagine.
- **Scorciatoie da tastiera**: vedi [Impostazioni e dati](it-Settings-and-Data).

## Profili d'uso
Al primo avvio Stellio propone un **profilo** per mantenere l'interfaccia semplice. Si cambia in qualsiasi momento in **Impostazioni › Profilo d'uso**; imposta in un colpo la barra laterale e i widget della home.

- **Maker**: l'essenziale (libreria, stampa, materiali); strumenti avanzati e widget da laboratorio nascosti.
- **Laboratorio**: monitoraggio completo (coda di stampa, telecamere, MQTT, magazzino, preventivi).
- **Tutto**: tutte le voci e tutti i widget.

Poi rifinisci a mano in **Impostazioni › Elementi di navigazione** e con il pulsante **Personalizza** della home. I widget della home si possono comprimere (freccia nell'intestazione, compressi di default).

## Casi d'uso

### Maker principiante: ordinare i file
Scegli il profilo **Maker**, aggiungi la cartella dei modelli come sorgente e organizza con tag e collezioni. Invia un file allo slicer dal menu azioni; «Non inviato allo slicer» rimuove l'invio.

### Seguire stampe e bobine
Aggiungi la stampante, registra il risultato (riuscita / fallita) in «Già stampato» e indica la bobina usata: inventario filamenti e statistiche si aggiornano.

### Laboratorio: preventivi e ordini
Profilo **Laboratorio**: coda di stampa, widget telecamere e MQTT, poi la schermata **Gestione** per i preventivi ai clienti (costo di materiale, macchina e tempo).

### Print farm
Aggiungi più stampanti, attiva MQTT/telecamere, usa coda e avvisi; installa Stellio con **Docker** o **Proxmox LXC** perché giri senza sosta.

### Scaricare da MakerWorld / Thingiverse
Collega i tuoi account esterni (Impostazioni), cerca in **Download** e lascia che Stellio archivi il file nella sorgente scelta.

@@@ How-To | Guida passo passo
# Guida passo passo

Ogni funzione di Stellio: **a cosa serve e come usarla**. I dettagli tecnici sono nelle altre pagine; qui si pratica.

> 💡 In tutta l'app: `Ctrl+K` apre la **palette dei comandi** (andare in un punto, avviare un'azione, trovare un file, un tag, una bobina) e `?` mostra le scorciatoie.

## Orientarsi in Stellio

| Menu | A cosa serve |
|---|---|
| **Dashboard** | Stampe in corso, scorte basse, file recenti; widget riordinabili. |
| **Libreria** | Tutti i tuoi modelli 3D, con miniature, tag, filtri e ricerca. |
| **Da stampare presto** | La tua lista d'attesa di stampe, riordinabile. |
| **Progetti** | Più file raggruppati per uno stesso oggetto. |
| **Stampanti** | Monitoraggio in diretta, invio, manutenzione, parti di usura. |
| **Inventario filamento** | Le tue bobine, la previsione di esaurimento, l'essiccazione. |
| **Cronologia** | Ogni stampa inviata, valutata riuscita o fallita. |
| **Galleria** | Le foto delle tue stampe. |
| **Statistiche** | Affidabilità, consumo, formati, report. |
| **Gestione** | Costi, preventivi clienti, ordini, contabilità. |
| **Modalità officina** | Schermo intero per tablet o telefono. |
| **S.O.S Print** | Diagnosi guidata di una stampa fallita. |
| **Scarica** | Prendere modelli da Printables, MakerWorld, Thingiverse… |
| **Riparazione** | Trovare e riparare le mesh danneggiate. |
| **Convertitore** | Passare da un formato 3D a un altro. |
| **Duplicati** | Individuare i file doppi. |
| **Cestino** | Ripristinare ciò che hai eliminato. |
| **Impostazioni** | Aspetto, slicer, IA, backup, accesso remoto. |

## Aggiungere e ritrovare i miei file

1. Fai clic su **Aggiungi una sorgente** (o `Ctrl+K` e «Aggiungi una sorgente») e scegli una **cartella**, un file singolo o una condivisione **SMB / NFS**. Le cartelle 3D trovate sul tuo computer vengono suggerite.
2. Stellio analizza e crea le **miniature 3D** in background; la generazione si mette in pausa mentre usi l'app.
3. Per trovare un modello: scrivi nella barra di **ricerca** o descrivilo in linguaggio naturale («un supporto per cuffie») con la ricerca IA.
4. Trascina e rilascia file 3D dall'esplora risorse per aggiungerli direttamente.

💡 Gli archivi (ZIP, RAR, 7z, TAR) si esplorano senza estrarli.

## Organizzare con tag, preferiti e filtri

1. Apri il menu **⋯** di un file, o selezionane più di uno (`Maiusc+clic` per un intervallo) per agire in blocco.
2. Aggiungi **tag** colorati a mano o lascia che li proponga l'IA; `T` apre il gestore dei tag.
3. Fai clic sulla stella per rendere un modello **preferito** (`F` apre i preferiti).
4. Combina i **filtri** (tipo, dimensione, peso, stato di stampa, «Scorta di filamento») e **salva** il filtro per riutilizzarlo.
5. Per rinominare molti file: **Rinomina in blocco** (cerca/sostituisci, prefisso, suffisso, numerazione), con anteprima prima di confermare.

## Guardare e preparare un modello in 3D

1. Fai clic sulla miniatura di un file: si apre il **visualizzatore 3D** (funziona offline).
2. Ruota e fai zoom; in un 3MF multi-piatto, passa da un piatto all'altro.
3. Avvia l'**analisi di stampabilità** (sporgenze): Stellio suggerisce **orientamenti** consigliati.
4. Usa il **posizionamento automatico** per disporre più pezzi sul piatto della stampante.
5. Invia il risultato allo slicer dal visualizzatore.

## Riparare una mesh danneggiata

1. Apri **Riparazione**: Stellio elenca i file con buchi o spigoli aperti (l'analisi viene fatta anche in background alla creazione delle miniature).
2. Scegli un file e avvia la **riparazione**; confronta **prima / dopo**.
3. Il file viene riparato sul posto; resta una copia di sicurezza `.bak`, per precauzione.

## Convertire i file

1. Apri **Convertitore** e scegli uno o più file (STL, 3MF, OBJ, PLY, AMF, STEP).
2. Seleziona il formato di uscita: STL, 3MF, OBJ, PLY, OFF o GLB.
3. Se serve, spunta **Ripara automaticamente la mesh** ed **Elimina il file originale**.
4. Avvia. Una conversione in blocco può essere annullata in qualsiasi momento: i file già convertiti vengono mantenuti.

## Ingrandire un modello a grandezza naturale (BigPrint)
BigPrint (menu **Strumenti**) ingrandisce un modello alla misura desiderata — 1,8 m o più — e lo taglia in pezzi che stanno sul piatto: pezzi svuotati, perni di giunzione e un numero inciso su ogni pezzo. Il calcolo è svolto dal motore open source [bigprint](https://github.com/PooterTF/bigprint) (AGPL-3.0, di Michael Christopher Stone), integrato in Stellio.

{{img:bigprint}}

1. Scegli il modello: **Scegli dalla libreria**, **Importa un file**, oppure il pulsante **Invia a BigPrint** nel menu **Azioni** di un file (STL, 3MF, OBJ, PLY).
2. Indica la **dimensione finale** (altezza, larghezza, profondità o fattore di scala) e la tua **stampante** (elenco di modelli o dimensioni personalizzate).
3. Regola la **resistenza** (uso, materiale, svuotamento, spessore del guscio) e i **perni**; le opzioni avanzate (asse verticale, margine, levigatura…) sono ripiegate.
4. Clicca **Anteprima**: Stellio mostra i pezzi in vista esplosa, il peso del filamento, il costo stimato e la tabella dei pezzi. Un calcolo può essere annullato in qualsiasi momento.

{{img:bigprint-result}}

Scegli dove salvare (sorgente della libreria, sottocartella, creazione di cartelle possibile, condivisioni di rete incluse), poi **Salva i file**: pezzi STL, progetto 3MF, perni, rapporto e anteprima vengono copiati nella cartella `<modello>_bigprint`.

Se modifichi un'impostazione dopo l'anteprima, rilanciala prima di salvare.

## Fare ordine: duplicati e cestino

1. Apri **Duplicati**: i file identici e quelli con **geometria simile** (lo stesso modello rinominato o riesportato) vengono raggruppati.
2. Tieni quello che vuoi ed elimina gli altri.
3. Eliminato per errore? `Ctrl+Z` lo annulla per 5 minuti; il **Cestino** conserva gli elementi più a lungo e permette di ripristinarli o eliminarli definitivamente.

## Raggruppare i file in progetti

1. Apri **Progetti** e crea un progetto; aggiungi i file di uno stesso oggetto (corpo, coperchio, supporti…).
2. Un 3MF **multi-piatto** aggiunto a un progetto viene diviso in un 3MF per piatto (disponibile anche: **Dividi i piatti**, nel menu ⋯).
3. Segui l'avanzamento («In corso» / «Completati») e fai clic su **Costo del progetto** per valutare l'intero insieme.

## Scaricare modelli

1. Apri **Scarica** (o `Ctrl+N`) e incolla il link di un modello (Printables, MakerWorld, Thingiverse, Nexprint, Creality Cloud, Snapmaker Space).
2. Collega una volta l'account richiesto (vedi [Download](it-Downloads)).
3. Scegli la **sorgente** di destinazione: il file arriva con la sua **origine** (link, autore, licenza).
4. Stellio controlla ogni giorno se esiste una **nuova versione** del modello; **I miei like** e **Le mie creazioni** ritrovano i tuoi modelli negli account collegati.

## Collegare una stampante

1. Apri **Stampanti → Aggiungi**: il **rilevamento di rete** propone le macchine trovate; altrimenti inserisci tipo, indirizzo e chiave di accesso.
2. Indica il **volume di stampa** (X, Y, Z): Stellio ti avvisa prima dell'invio se un pezzo è troppo grande.
3. Se vuoi, scegli lo **slicer di questa stampante** (1.0.8): è quello che si aprirà per questa macchina.
4. Attiva le opzioni utili: **timelapse**, **foto di fine stampa**, **sorveglianza IA**, **presa smart** (consumo reale).

## Inviare un file allo slicer

1. Dalla libreria o dal visualizzatore, fai clic su **Invia allo slicer**.
2. Nella finestra: guarda la **stima** (peso, tempo), scegli la **stampante**, la **bobina** e il **profilo di impostazioni**, oppure lascia «Automatico».
3. Leggi i **controlli prima della stampa**: bobina da essiccare, filamento abrasivo, volume superato, materiale insufficiente.
4. Fai clic su **Invia**: il file si apre nello slicer della stampante (o in quello delle Impostazioni), con i profili collegati alla macchina. La bobina viene scalata se l'hai richiesto.

💡 Per collegare dei profili a una stampante, importali da Impostazioni → Slicer.

## Preparare il seguito: «Da stampare presto»

1. Nel menu **⋯** di un file, scegli **Aggiungi a da stampare presto**.
2. Apri **Da stampare presto**: trascina per **riordinare**.
3. Invia un elemento direttamente allo slicer o toglilo dalla lista.

## Seguire una stampa

1. Sulla scheda della stampante: temperatura, avanzamento, **camera in diretta** e nome del file in corso.
2. Un **widget flottante** mostra l'avanzamento in tutte le pagine.
3. La **campanella** ti avvisa (fine, errore, manutenzione, scorte basse); attiva le **notifiche push** (ntfy, Gotify, Pushover, Telegram, Discord, Slack, webhook) per essere avvisato anche a finestra chiusa.
4. Al 100 %, Stellio scatta la **foto finale**: classificala come *Riuscita* o *Fallita* con un clic. Il **timelapse** viene montato automaticamente.

## Valutare, ristampare, ritrovare le foto

1. Apri la **Cronologia**: filtra per piattaforma, risultato o date.
2. Valuta ogni stampa **riuscita** o **fallita**: alimenta i consigli e le statistiche.
3. **Vedi il file** o **Ristampa** come l'ultima volta (stesse impostazioni).
4. Ritrova le tue foto nella **Galleria**; **I miei G-code** conserva i G-code collegati a un file con il pulsante **Apri nello slicer**.

## Tenere traccia delle mie bobine

1. Apri l'**Inventario filamento**: aggiungi le bobine a mano (o importa Excel/CSV), collega **Spoolman**, **TigerTag** o **OpenPrintTag**, oppure cerca una bobina nell'**Open Filament Database**.
2. All'invio allo slicer, scegli la bobina: Stellio **scala** il consumo e verifica che ne resti abbastanza.
3. In **Pesatura e previsione**, pesa una bobina: Stellio stima la sua **data di esaurimento** e ti avvisa quando si avvicina.
4. Registra l'**essiccazione** di una bobina per seguirne lo stato; usa **Riacquista** per aprire il negozio del produttore.

## Calcolare un costo e fare un preventivo

1. Apri il calcolatore da un file (**Costo**) o da un progetto (**Costo del progetto**).
2. Controlla materiale, elettricità, **usura macchina**, **costi fissi**, **margine** e **quantità**: vengono mostrati prezzo unitario e totale.
3. Fai clic su **Genera il preventivo (PDF)**: indica cliente e descrizione. Il PDF viene conservato e si trova nel widget **Preventivi**.
4. Imposta il margine predefinito in **Impostazioni → Prezzi di stampa**.

## Gestire ordini, clienti e fatture

1. Attiva *Attiva le funzioni di costo, preventivo e fatturazione* nelle Impostazioni: compare la schermata **Gestione**.
2. Invia un preventivo al cliente con il suo **link di tracciamento**: può accettarlo o rifiutarlo online; l'accettazione crea l'attività di stampa. **Stellio non elabora alcun pagamento.**
3. Segui la **coda degli ordini**, i pagamenti, le fatture di acconto e le note di credito; la **ripartizione intelligente** propone la stampante adatta senza mai avviare una stampa.
4. Ogni mese, esporta la **contabilità** (ZIP con CSV e PDF).

## Pianificare la produzione (pianificazione e capacità)
La pagina **Pianificazione** (menu **Stampa**) calcola, per ogni stampante, la data di fine stimata di ogni ordine, confronta la capacità disponibile con il carico richiesto e ti avvisa di un sovraccarico o di un ritardo prima che accada.

{{img:planning}}

1. In **Ordini**, indica per ogni ordine la **durata per pezzo** (in ore): un ordine nato da un preventivo la riprende dal calcolo dei costi. Un ordine senza durata non viene pianificato e resta segnalato in alto nella pagina (puoi compilarla direttamente lì).
2. Scegli la **stampante** di ogni ordine (altrimenti Stellio lo colloca, come suggerimento, sulla macchina che si libera prima) e la **data di consegna**.
3. Apri **Pianificazione**: le barre mostrano la sequenza degli ordini su ogni stampante (rosso = ritardo previsto, arancione = meno di un giorno di margine), con il **tasso di carico** di ogni macchina. La stampa in corso è considerata tramite il tempo residuo letto dalla stampante.
4. Imposta l'**orizzonte** (7, 14 o 30 giorni). Le schede in alto riassumono capacità, carico, ritardi previsti e **rispetto dei termini** su 90 giorni.

**Capacità delle stampanti**: indica le ore di stampa possibili al giorno e i giorni lavorativi (predefinito 16 h, tutti i giorni), macchina per macchina; deseleziona una stampante per escluderla dalla pianificazione.

Stellio invia una notifica quando un ordine sta per superare la data di consegna o una stampante è sovraccarica (una volta per ordine e per giorno).

Il calcolo è volutamente semplice: durate inserite, ordini in sequenza per data di consegna, senza considerare cambi di materiale o guasti.

## Trovare la migliore combinazione (tracciabilità)
La pagina **Tracciabilità** (menu **Stampa**) collega ogni stampa alla **versione esatta del modello** e al **profilo slicer** usati e mostra, per ogni modello, la combinazione che funziona meglio.

{{img:trace}}

1. Stampa come al solito da Stellio: la stampa viene collegata automaticamente al modello. Se il file è cambiato dall'ultima versione, Stellio salva una versione «Prima della stampa», quindi l'associazione è sempre esatta.
2. Dopo la stampa, **valuta il risultato** (successo, fallimento, parziale) nello storico: sono queste valutazioni ad alimentare i tassi.
3. Apri **Tracciabilità**: una riga per modello con le sue versioni e la **migliore combinazione** (versione + profilo, successi sulle stampe valutate). Un clic apre **Versioni del modello**.
4. In **Versioni del modello**, ogni versione mostra successi, fallimenti e tasso, e la tabella incrocia **versione × profilo**.

{{img:trace_versions}}

La classifica non si lascia ingannare dai campioni piccoli: 8 successi su 9 passano davanti a 1 su 1. La migliore combinazione viene proposta solo da 2 stampe valutate e da una versione nota.

Il monitoraggio parte con la v1.1.6: le stampe precedenti non vengono ricostruite.

## Fare manutenzione alle mie stampanti

1. Sulla scheda di una stampante, apri **Manutenzione** e scegli la **marca**: vengono proposte attività consigliate.
2. Aggiungile al tuo monitoraggio: diventano «da fare» in base alle ore di stampa e ai giorni trascorsi.
3. Registra le tue **parti di usura** (ugelli, piatti, cinghie) con soglia di allerta e le tue **calibrazioni** per filamento.

## Diagnosticare un guasto: S.O.S Print e IA

1. Apri **S.O.S Print** e descrivi il problema (foto possibile).
2. Rispondi alle domande, una alla volta, **senza limite**: Stellio restringe le ipotesi (e ne aggiunge di nuove se serve) finché trova la causa, poi fornisce una **diagnosi finale**. Se la soluzione non funziona, rispondi «ancora non risolto» e l'indagine continua.
3. Per l'IA locale, installa [Ollama](https://ollama.com/) e configuralo in **Impostazioni → Intelligenza artificiale**. La **sorveglianza dei guasti** ti avvisa senza mai fermare la stampa.

## Usare Stellio su telefono e da remoto

1. In **Impostazioni → Accesso mobile**, scansiona il **codice QR**: la libreria si apre sul telefono (installabile come un'app).
2. Per l'app **Android**, scansiona il codice QR dedicato.
3. Fuori casa: attiva l'**accesso remoto** (Cloudflare Tunnel o indirizzo personalizzato) oppure crea un **link di condivisione** temporaneo.
4. Condividi in sola lettura con un **account ospite**.

## Salvare e ripristinare

1. Apri **Impostazioni → Backup e dati** ed **esporta** i tuoi dati (.zip).
2. Programma **backup automatici**.
3. Per ripristinare, **importa** il file .zip. Un aggiornamento di Stellio non tocca mai i tuoi dati.

## Scorciatoie da conoscere

| Scorciatoia | Azione |
|---|---|
| `Ctrl+K` | Palette dei comandi |
| `Ctrl+N` | Nuovo download |
| `Ctrl+Z` | Annulla l'ultima eliminazione |
| `F` · `T` | Preferiti · gestore dei tag |
| `?` | Aiuto sulle scorciatoie |

Elenco completo: [Impostazioni e dati](it-Settings-and-Data).

@@@ Library | Libreria
# Libreria
{{img:library}}


## Fonti e miniature
- Più fonti: cartelle locali, file, condivisioni SMB/NFS.
- **Miniature 3D automatiche** (PyRender, o un renderer CPU di riserva) con anteprima ingrandita al passaggio del mouse.
- La generazione **si mette in pausa appena usi l'app** e riprende dopo.
- Impostazione **Prestazioni delle miniature**: Automatico / Eco / Normale / Veloce.
- Formati: STL, 3MF (anche multipiatto e PrusaSlicer), OBJ, STEP/STP, PLY, AMF (convertiti in STL per gli slicer che non li leggono) e archivi (ZIP, RAR, 7z, TAR) esplorabili direttamente.

## Organizzare
- **Etichette** colorate, con etichettatura automatica tramite IA; etichetta più file con un clic.
- **Preferiti**, filtri avanzati (tipo, dimensione, peso, stato di stampa), **filtri salvati**. Accesso: tasto **F**, widget della dashboard o stella di ogni file (togliendo una stella il file scompare subito dalla vista Preferiti).
- Filtri di stato: «Inviato allo slicer», «Già stampato», «Già riuscito», «Già fallito».
- **Filtro «Scorte di filamento»**: tiene solo i file stampabili con le bobine che possiedi.
- Ordinamento, ricerca e filtri vengono **memorizzati** alla riapertura dell'app.
- Coda **«Da stampare presto»**, riordinabile e inviabile allo slicer.
- **Rinomina di massa** (trova/sostituisci, prefisso, suffisso, numerazione) con anteprima.
- **Annulla eliminazioni** (`Ctrl+Z`) grazie a un cestino temporaneo di 5 minuti; vale anche per etichette, progetti e fonti.
- **Alone verde / rosso** attorno alla miniatura: verde per un file già stampato con successo, rosso per una stampa fallita (viste galleria e dettagli).
- **Già stampato** (menu ⋯ di un file): registra a mano una stampa fatta altrove — scegli stampante, impostazioni (profilo dello slicer) e bobina, poi **Riuscita** o **Fallita**. Il file entra nei filtri «Già riuscito» / «Già fallito» e la sua scheda (clic destro) mostra stampante, impostazioni e bobina. Con **Fallita**, un campo facoltativo **Motivo del fallimento** viene salvato con la stampa (1.1.9).
- **Pagina «Già stampati»** (pannello Stampa): tutti i file stampati o contrassegnati come «già stampato», con le stesse miniature e aloni della libreria, una ricerca e un filtro Riusciti / Falliti. Passando il mouse su una miniatura compare una **croce rossa** (su telefono: un tocco la mostra, un secondo tocco apre il file); dopo una conferma rimuove il file dall'elenco e torna «mai stampato». Il pulsante **Rimuovi** nella scheda del file fa lo stesso. Nella home è disponibile un widget con lo stesso nome.
- Selezione rapida: `Maiusc+clic` per un intervallo, frecce + `Invio`.
- **Rilevamento dei duplicati** (esatti e di geometria simile).
- **Origine del modello**: link di origine, autore, licenza, note, data di download.
- **Trascinamento** dei file 3D da Esplora risorse, anche tramite browser.

{{img:library-halo}}

{{img:already-printed}}

In un 3MF **multi-piatto**, la finestra «Già stampato» offre una zona per piatto, ciascuna con la propria bobina; un file **multicolore** accetta più colori per piatto (**Aggiungi un colore**). I pallini di colore riprendono quelli delle bobine e la scheda del file mostra i dettagli.

{{img:already-printed-plates}}

I file **inviati allo slicer** hanno un **alone ambra** (verde se la stampa è riuscita, rosso se è fallita) fin dall'invio, e il filtro **Inviati allo slicer** della libreria li ritrova con un clic.

- **Collezioni**: raggruppa i modelli per tema (menu del file → *Aggiungi a una collezione*). Ogni collezione diventa un chip di filtro nella libreria; imposta una **quantità** per file e **aggiungi l'intera collezione alla coda di stampa** con un clic.
- **Versioni dei modelli**: menu del file → *Versioni*. Salva una copia prima di modificare un modello, **confrontala** con il file attuale (dimensione, triangoli, dimensioni, volume), scaricala o **ripristinala** (lo stato attuale viene prima salvato).

## Ricerca
- Ricerca classica e **ricerca semantica con IA** («cerco un supporto per…»), con le ricerche recenti memorizzate.
- **Raccolte intelligenti**.

## Progetti / assiemi
Raggruppa più file per un singolo oggetto.
- 3MF **multipiatto**: aggiungendolo a un progetto viene diviso in un 3MF per piatto (6 piatti = 6 file), archiviati in una cartella nascosta.
- Azione **«Dividi i piatti»** nel menu ⋯ di un file.
- Scheda del progetto: clic sulla miniatura = visualizzatore 3D; il filtro «Tutti / In corso / Completati» viene memorizzato; **Costo del progetto** con un pulsante.

{{img:projects}}

## Libreria SVG
- I file SVG (`.svg`) presenti nelle fonti (cartelle, condivisioni di rete, file aggiunti uno a uno con trascinamento) sono elencati in una **libreria SVG separata**, mai mescolati ai modelli 3D.
- La voce **Libreria SVG** (gruppo Libreria del menu) compare solo se il plugin **SVG to 3D** è installato e attivo **e** c'è almeno un SVG.
- Griglia di anteprime con ricerca e filtri per cartella, etichetta e preferiti. Ogni scheda offre **Apri in SVG to 3D**, preferito, etichette, rinomina ed elimina (nel cestino di Stellio).
- Etichette e preferiti sono gli stessi dei modelli 3D.
- Nel plugin SVG to 3D, **Scegli dalla libreria SVG** carica direttamente un file.

## Visualizzatore 3D e strumenti
- **Visualizzatore 3D** (Three.js, funziona offline), navigazione tra i piatti.
- **Disposizione automatica** sul piatto (rectpack, o sagoma reale con shapely).
- **BigPrint** (menu **Strumenti**): ingrandisce un modello alla misura desiderata e lo taglia in pezzi numerati con perni, anteprima 3D esplosa e stima di filamento e costo (motore open source bigprint).
- **Unisci in 3MF**: seleziona più modelli (STL, 3MF, OBJ…) e Stellio crea un unico file 3MF — un piatto se entra tutto, altrimenti un file con più piatti (struttura compatibile con Bambu Studio / OrcaSlicer; PrusaSlicer mostra tutti i pezzi insieme). Scegli nome e cartella (condivisioni di rete incluse, con creazione cartella) e poi Stellio chiede se eliminare o conservare i file originali.
- **Colore della bobina verso lo slicer**: all'invio, colore e materiale della bobina scelta vengono applicati al profilo filamento caricato in OrcaSlicer, Bambu Studio o PrusaSlicer (serve un profilo filamento importato e collegato alla stampante; nell'invio multiplo solo se tutte le bobine sono uguali).
- **Barra di selezione**: tutti i pulsanti hanno la stessa dimensione e stanno su una sola riga (solo icone su schermi piccoli, nome nel suggerimento).
- **Riparazione della mesh** (trimesh + pymeshfix) con confronto prima/dopo.
- **Convertitore** STL ↔ 3MF ↔ OBJ.
- **Analisi di stampabilità** (sporgenze) e **orientamenti suggeriti**.
- **Controllo di integrità** (file danneggiati o mancanti).
- **Statistiche** dettagliate (formati, piattaforme, affidabilità dei profili).

{{img:viewer}}

## Cronologia e foto
- **Cronologia** paginata per settimana, con valutazione riuscito/fallito (che alimenta l'IA), pulsanti **Vedi file** e **Ristampa**, filtri per piattaforma, risultato e date.
- **Galleria di foto** di stampa. La foto di fine stampa si imposta poi come *Riuscito* o *Fallito* con un clic.
- **I miei G-code**: G-code collegati a un file, download e pulsante **Apri nello slicer**.
- **Backup** della libreria: vedi [Impostazioni e dati](it-Settings-and-Data).

## Modelli voluminosi
Un STL occupa in memoria circa 12 volte la sua dimensione quando viene caricato. Oltre una soglia (256 MB, fino a 1 GB se il computer ha molta memoria libera), Stellio non lo carica più per intero: analisi in streaming (STL binario e di testo), miniatura e visualizzatore su una **versione semplificata** (circa 300.000 triangoli), e le operazioni di scrittura (riparazione, conversione…) vengono rifiutate con un messaggio chiaro.
Per lavorarci comunque: clic destro › **Crea una versione leggera**. Stellio scrive una copia semplificata accanto all'originale (`nome (leggero).stl`), che non viene mai modificato. La copia serve per guardare, misurare, riparare o indicizzare, non per stampare a piena risoluzione. L'azione viene proposta anche quando una riparazione è rifiutata per dimensione; vale solo per i file STL locali. Un'esportazione dello slicer (OrcaSlicer…) in STL o 3MF è spesso molto più leggera.
Nell'Officina avanzata, ogni campo «Percorso del modello» offre **Scegli dalla libreria**: origine, ricerca, filtro per formato (STL, 3MF…), miniature e paginazione.

@@@ Printers | Stampanti
# Stampanti
{{img:printers}}

Nella home, il widget **Telecamere** mostra fino a **4 telecamere** (una per stampante in corso): un clic su una miniatura apre una finestra con **solo la telecamera** (il widget «Stampe in corso» mantiene il monitoraggio completo). Il pulsante **Vedi tutto** apre l'elenco di tutte le telecamere per scegliere quella da mostrare.


## Marchi supportati

| Marchio | Modelli | Connessione |
|---|---|---|
| **Bambu Lab** | X1/X1C/X1E, X2D, P1P/P1S, P2S, A1/A1 mini, H2D/H2S/H2C | MQTT (LAN + cloud): monitoraggio, AMS, camera, rilevamento SSDP |
| **Prusa** | MK4, MK3.9, MK3.5, MINI+, XL, CORE One | PrusaLink (HTTP) |
| **Creality** | Serie K1/K2, Ender-3 V3, Hi | WebSocket: monitoraggio, CFS, rilevamento UDP |
| **Elegoo** | Centauri Carbon 1 e 2, serie resina Saturn/Mars | SDCP (WebSocket) |
| **Resina Chitubox** | Phrozen, Uniformation GKtwo e altre schede Chitubox | SDCP v3: monitoraggio (stesso protocollo di Elegoo) |
| **Stampante USB** | Marlin, Prusa, Creality, schede Klipper… collegate al PC di Stellio | Rilevamento delle porte seriali (la porta non viene mai aperta): collegata / assente, senza stato né temperature |
| **Anycubic Photon** | Modelli Wi-Fi meno recenti: Mono X, Mono X 6K, Mono SQ (non le M5s / M7) | Comandi di testo TCP 6000: solo stato e file corrente |
| **Formlabs** | Form 3 / 3L / 4 | API web ufficiale (client_id:client_secret): stato, avanzamento, strati; l'invio si fa con PreForm |
| **FlashForge** | Adventurer 5M/5M Pro, AD5X | API proprietaria |
| **Klipper / Moonraker** | Qualsiasi macchina Klipper (Voron, Snapmaker U1…) | HTTP: monitoraggio, invio, camera, ore esatte |
| **OctoPrint** | Qualsiasi stampante controllata da OctoPrint | HTTP |
| **Duet / RepRapFirmware** | Duet 2/3, standalone o con SBC (DSF) | HTTP: monitoraggio, invio file, temperature |
| **Repetier-Server** | Qualsiasi stampante gestita da Repetier-Server | HTTP: monitoraggio, invio file, temperature (Marlin via USB seriale non supportato) |

> **Stampanti a resina: solo monitoraggio.** Stellio non avvia né interrompe mai una stampa a resina. Segnala su GitHub ciò che non funziona (Creality Halot: non ancora supportata).

Gli altri modelli che parlano lo stesso protocollo di solito funzionano. Dicci su GitHub se il tuo funziona.

## Aggiungere una stampante
- **Rilevamento automatico** della rete locale (SSDP, broadcast UDP, sonde mirate): le stampanti trovate si aggiungono con un clic.
- Altrimenti, inserimento manuale (tipo, modello, indirizzo, chiave di accesso).
- Indica il **volume di stampa** (X, Y, Z): Stellio avvisa prima dell'invio se il pezzo è troppo grande.

## Monitoraggio
- Temperatura, avanzamento, camera in diretta; miniatura e nome del file in corso sulla scheda.
- Contatore automatico delle ore di stampa.
- **Widget mobile** di avanzamento; si posiziona a sinistra della freccia «torna su» quando questa compare.

## Inviare allo slicer / alla stampante
- Finestra di invio con **anteprima rapida** (peso, tempo stimato), **scelta della bobina** e calibrazioni richiamate.
- **Controllo prima della stampa**: bobina da essiccare, filamento abrasivo (si consiglia l'ugello in acciaio temprato), calibrazione assente, volume di stampa, materiale sufficiente.
- **Ristampa come l'ultima volta** dalla cronologia.
- **Modalità collaborativa leggera**: avvisa se un altro dispositivo sta guardando il file o prima di un doppio invio.
- **Apri nello slicer** da «I miei G-code».
- **Slicer per stampante**: ogni stampante può avere il proprio slicer predefinito (OrcaSlicer, QIDIStudio, Bambu Studio…). L'invio lo usa con i profili (impostazioni, filamento) associati a quella stampante e l'elenco dei profili si adatta.
- **Software per resina**: Stellio rileva CHITUBOX, CHITUBOX Pro, Anycubic Photon Workshop, PreForm (Formlabs), Voxeldance Tango e Lychee Slicer. Una stampante a resina senza slicer scelto apre automaticamente il primo software per resina rilevato; puoi anche sceglierne uno a mano (Impostazioni → Slicer o scheda della stampante). Vengono controllati i percorsi di installazione comuni: se il tuo software non è riconosciuto, selezionalo a mano.

{{img:printer-slicer}}

**Produrre con assistenza (1.1.8).** Nel menu di un file, **Produrre con assistenza** propone la stampante più adatta (libera, materiale giusto, coda corta) e il profilo dello slicer consigliato da Intelligence, poi controlla il file (modello grezzo da elaborare, formato incompatibile con la stampante), la stampante (offline, occupata) e i materiali di consumo (bobina o resina sufficiente). **Nulla viene inviato senza la tua convalida**: il server rifiuta l'invio finché non hai cliccato *Convalida questa scelta*. Stellio invia poi il file alla stampante **senza avviare la stampa da remoto** (la avvii sulla macchina). Rileva la fine della stampa e la registra nello storico; se la macchina non la segnala, indica tu il risultato. I consigli **seguiti** e il loro esito correggono la classifica di Intelligence: un profilo seguito almeno 3 volte che riesce meno del 40 % viene retrocesso, dall'80 % viene favorito (scheda *Produzione assistita* della pagina Statistiche).

## Durante la stampa
- **Presa smart** (Shelly, Tasmota, Home Assistant): Stellio legge i watt e registra il consumo reale (kWh) e il costo.
- **Consumo reale di filamento**, registrato dopo la stampa.
- **Foto di fine stampa** scattata quando la stampa raggiunge il **100 %** (il pezzo è ancora sul piatto), una sola foto da valutare *Riuscito/Fallito*.
- **Sorveglianza dei guasti con IA** (Ollama con visione, 100 % locale): avviso in caso di spaghetti o pezzo staccato, **mai un arresto automatico**.
- **Timelapse** automatico (camera → video MP4, richiede ffmpeg).
- **Link di condivisione dello stato**, in sola lettura.

## Rilevamento dei guasti via telecamera (Obico)
In *Impostazioni → Obico*, inserisci l'indirizzo del tuo server Obico (self-hosted o obico.io) e un token API. Stellio controlla regolarmente gli allarmi e ti invia una **notifica push** appena Obico rileva un guasto. L'azione (pausa, annulla) resta quella di Obico: Stellio non interrompe mai una stampa da solo. Un pulsante *Prova la connessione* verifica indirizzo e token.

## Manutenzione
- **Manutenzione resina**: il pulsante **Manutenzione** sulle schede delle stampanti a resina propone attività adatte (film FEP/nFEP, filtraggio resina, piatto, schermo LCD, filtro ai carboni, asse Z, IPA di lavaggio, usura UV/LCD).
- **Manutenzione predittiva** con attività specifiche per ogni marchio.
- **Parti di usura** (ugelli, piatti, cinghie…) con avvisi di scorta, collegate alle attività di manutenzione.
- **Calibrazioni** (flusso, pressure advance, temperature) per filamento e stampante.

@@@ Filament | Filamento
# Filamento

## Resina
La categoria della barra laterale ora si chiama **Materiali** e raggruppa due pagine: **Filamento** (inventario delle bobine) e **Resina**. L'inventario della resina è **manuale**: aggiungi i tuoi flaconi (nome, marca, tipo, colore, volume, rimasto, prezzo, posizione, note) e usa il pulsante «Usa» per sottrarre un volume in ml. Dalla 1.1.8 c'è **Consumo automatico** (in fondo alla pagina Resina): scegli il **flacone attivo** di ogni stampante a resina; al termine di una stampa, Stellio sottrae la resina usata da quel flacone. Il volume è letto dal file `.sl1` (campo `usedMaterial`); altrimenti viene **stimato** dal modello con lo stesso nome nella tua libreria (volume della mesh chiusa + 15 % di margine per supporti e perdite) e segnalato come stima; se non c'è nulla di affidabile, **non viene sottratto nulla** e una notifica lo dice. Una stampa fallita sottrae solo la parte già stampata (se l'avanzamento è noto). Ogni sottrazione compare nello storico e può essere **annullata**; il residuo non scende mai sotto zero.

Come per il filamento, il promemoria **«Da ordinare»** funziona anche per la resina: una resina (marca + nome + colore, tutti i flaconi insieme) entra nell'elenco quando il totale rimasto scende sotto la soglia impostata nella pagina (200 ml predefiniti, 0 = disattivato) o quando spunti «Da ordinare» su un flacone. Compare anche nel widget «Da ordinare» della dashboard; **Ordina** apre link di ricerca verso i tuoi negozi (la disponibilità della resina non viene verificata automaticamente) e **Già ordinato** rinvia il promemoria di 14 giorni.

## Fonti di inventario
| Fonte | Dettagli |
|---|---|
| **Spoolman** | Rilevamento automatico in rete. Stellio **non vi scrive più** il consumo (evita il doppio conteggio). |
| **Manuale** | Bobine inserite a mano, importazione Excel/CSV. |
| **TigerTag** | Identificazione NFC/RFID. Accesso con e-mail e password (viene conservato solo un token cifrato) o riuso di una sessione TigerTag Studio. **Sola lettura.** |
| **OpenPrintTag** | Standard aperto di etichette NFC: importazione/esportazione di file `.bin`, lettura/scrittura dall'app Android, peso consumato sempre aggiornato. |
| **Bambu AMS / Creality CFS** | Lettura degli slot. |

**Open Filament Database**: cerca una bobina per marchio, materiale e colore e creala con un clic (peso, diametro e densità precompilati).

Nella finestra di invio allo slicer, l'elenco delle bobine è ordinato e ha un **campo di ricerca**.

## Ogni giorno
- **Consumo automatico** all'invio allo slicer, con controllo di compatibilità (c'è abbastanza materiale?).
- **Avvisi di scorta bassa** all'avvio, soglia regolabile, casella «Da ordinare» e link di acquisto.
- **Ricomprare una bobina**: prima il negozio del produttore (Arianeplast, Bambu Lab, Polymaker, eSUN, Sunlu…), poi i negozi generici; la disponibilità viene verificata automaticamente quando il sito lo consente.
- **Essiccazione**: registro, stato (asciutta / da essiccare) secondo il materiale, temperatura e durata suggerite, promemoria.
- **Scheda bobina**: stampe, grammi, costo e differenza non tracciata.

## Pesatura e previsione
Il blocco **Pesatura e previsione del filamento** stima la **data di esaurimento** di ogni bobina in base al consumo giornaliero.
- Il peso residuo proviene da una pesatura manuale o da TigerTag.
- I pesi TigerTag alimentano **solo la previsione**: compaiono qui solo per una bobina **in esaurimento** (14 giorni o meno). Il resto è nell'inventario.
- Un modulo di pesatura manuale è sempre disponibile.

{{img:filament}}

I **negozi dell'Open Filament Database** (86) sono aggiunti ai **Link utili**, filtrati in base al tuo paese, e usati anche dalla ricerca **Riacquista una bobina**: Stellio propone i negozi che spediscono da te.

## Previsione dei consumi
La libreria può mostrare un **avviso di rifornimento** quando le scorte non bastano per i tuoi preferiti.

@@@ Downloads | Download
# Download

Scarica modelli direttamente nelle tue fonti da diverse piattaforme:

| Piattaforma | Accesso |
|---|---|
| **Printables** | API GraphQL |
| **MakerWorld** | Accesso Bambu Lab in 2 passaggi |
| **Thingiverse** | Chiave API |
| **Nexprint** (Elegoo) | E-mail e password dell'account, memorizzate cifrate |
| **Creality Cloud** | Dalle Impostazioni (credenziali cifrate; accesso con Google non supportato) |
| **Snapmaker Space** | Come sopra |

- **Ctrl+N** apre un nuovo download.
- Il file arriva nella fonte che scegli e l'**origine del modello** (link, autore, licenza) viene registrata.
- **Nuova versione**: ogni giorno Stellio controlla se i modelli scaricati (Printables, MakerWorld, Thingiverse) sono stati aggiornati.
- **I miei like / Le mie creazioni**: gli account collegati vengono testati a ogni avvio del desktop (ogni 24 h sul server).
- **Link utili**: negozi, produttori, siti di modelli e risorse, in sezioni comprimibili.

## Estensione del browser «Invia a Stellio»

Un'estensione del browser invia la pagina che stai guardando (Printables, MakerWorld, Thingiverse…) direttamente a Stellio, senza copiare il link.

- Download: [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/). Safari non è supportato.
- Un clic sull'icona: l'indirizzo della scheda attiva arriva nella **posta in arrivo** del tuo Stellio; la finestra **Scarica** mostra i link ricevuti e fai clic su **Usa**. L'estensione non scarica nulla da sola.
- Configurazione: in Stellio crea un token di accesso con permesso di **scrittura** (Impostazioni › Token di accesso), poi inserisci nelle impostazioni dell'estensione l'indirizzo di Stellio e il token. Il token resta nel browser e viene inviato solo a quell'indirizzo.
- Scorciatoia: finestra **Scarica** › **Installa l'estensione del browser** prepara tutto.

@@@ AI | Intelligenza artificiale
# Intelligenza artificiale

> ⚠️ L'IA non è affidabile al 100 %: può sbagliare (tag, descrizioni, diagnosi di S.O.S Print…). Considera le sue risposte come indizi da verificare, non come certezze.

## IA locale (Ollama)
Per impostazione predefinita l'IA funziona **al 100 % in locale** con [Ollama](https://ollama.com/). Può essere disattivata.

Funzioni:
- **Etichettatura automatica** e **descrizione** dei modelli;
- **Ricerca semantica** in linguaggio naturale;
- **Analisi di stampabilità** e **orientamenti suggeriti**;
- **Raccomandazione del profilo slicer** (geometria + storico dei successi);
- **Stima del tempo di stampa** prima dello slicing;
- **Sorveglianza dei guasti** (modello di visione).

L'indirizzo del server Ollama si imposta nelle Impostazioni (`ollama_url`): puoi puntare a una macchina remota più potente (utile su un Raspberry Pi).

## IA online (edizione server, facoltativa)
Al posto di Ollama usa **Claude** (Anthropic), **ChatGPT** (OpenAI) o **Gemini** (Google) con la **tua chiave API** (Impostazioni → Intelligenza artificiale).
- La chiave è cifrata sul server e non viene mai rimandata al browser.
- Le richieste (nomi di file, etichette, descrizioni, foto di S.O.S Print) vanno al fornitore scelto e sono fatturate sulla tua chiave.
- Ollama resta la scelta predefinita.

## S.O.S Print
Diagnosi **adattiva** di un guasto di stampa:
1. Descrivi il problema (foto possibile a ogni passaggio) e, se vuoi, le impostazioni usate (temperature, velocità, retrazione…). Le **velocità** vengono lette dal profilo dello slicer scelto (o inserite da te); se mancano, l'IA le chiede. Nelle stampe **multicolore** l'IA controlla la **torre di spurgo** (si stacca, crolla, cade sul pezzo, colori mescolati) e pone le domande utili; la larghezza della torre viene letta dal profilo. Dal primo passo e dopo ogni risposta, l'IA mostra le sue **ipotesi ordinate per probabilità** (%), ciascuna con il motivo o un controllo rapido.
2. Stellio pone **una domanda alla volta**, senza limite, e restringe in diretta una lista di ipotesi (ne aggiunge di nuove se le prime vengono escluse).
3. Fornisce una **diagnosi finale**.

Dalla **domanda 3**, il pulsante **Concludere e proporre una soluzione** indica le cause più probabili e chiede «Questa diagnosi ha risolto il problema?» (**Sì, risolto** / **No, continua l'indagine**). Il pulsante **Interrompi l'indagine** permette di abbandonare in qualsiasi momento.

Le conversazioni vengono salvate: riaprile o segnale come risolte.

> ℹ️ I risultati «Riuscito / Fallito» che valuti nella cronologia migliorano le raccomandazioni.

@@@ Costs-and-Management | Costi e gestione

> ⚠️ L'IA non è affidabile al 100 %: può sbagliare. Le sue ipotesi sono indizi da verificare, non certezze; controlla prima di cambiare le impostazioni o la macchina.

# Costi e gestione
{{img:management}}


## Calcolo del costo di stampa
Materiale, elettricità, usura della macchina (all'ora), spese fisse, margine in % e quantità: prezzo unitario e totale al centesimo.
- Il **margine predefinito** si imposta una volta in *Impostazioni → Prezzi di stampa*; la cronologia mostra il **prezzo di vendita** accanto al costo, mentre le statistiche mantengono il costo reale.
- **Costo del progetto**: lo stesso calcolo per tutti i file di un progetto.
- **Presa smart**: la potenza misurata sostituisce la stima dell'elettricità.
- **Impronta di CO₂** delle tue stampe (materiale + elettricità).

## Preventivi PDF
Generati dal calcolatore: cliente, descrizione, note; intestazione configurabile (nome/azienda, logo, indirizzo, telefono, e-mail, sito, partita IVA) e avvisi legali a piè di pagina. Ogni preventivo viene conservato (copia PDF) e consultabile nel widget **Preventivi**.

## Schermata «Gestione»
Visibile quando è spuntata l'opzione *Attiva le funzioni di costi, preventivi e fatturazione*:
- **Preventivi clienti**: un **link di tracciamento** permette al cliente di vedere, accettare o rifiutare il preventivo online; l'accettazione crea l'attività di stampa e mostra i tuoi dati per l'acconto. **Stellio non gestisce alcun pagamento.** I link sono sempre esterni; se l'accesso remoto è disattivato, la schermata propone di attivarlo con un clic.
- **Contabilità**: esportazione mensile ZIP (CSV dei documenti, PDF delle fatture, totali per mese).
- **Scorta di pezzi finiti**: soglia di avviso e rifornimento (attività creata a mano o automaticamente).

## Laboratorio
- **Coda degli ordini** con margine reale, rubrica clienti, pagamenti, fatture di acconto e note di credito, e-mail SMTP, esportazione CSV.
- **Pagina pubblica di tracciamento** per ordine, senza account: mai prezzi, margini o note interne.
- **Assegnazione intelligente**: Stellio propone la stampante più adatta per ogni attività (libera, materiale caricato, coda) **senza mai avviare una stampa**.
- **Riepilogo giornaliero o settimanale** tramite notifica e push (attività, ritardi, energia, bobine, fatture, scorte).
- **Condivisione dei profili slicer** con un'istanza associata.

## Rapporti
- **Affidabilità**: tasso di successo e costo dei guasti per profilo, materiale, stampante o bobina.
- **Rapporto mensile** confrontato con il mese precedente, esportabile in PDF.
- **Rapporto di stampa** condivisibile (immagine PNG) dalla cronologia.
- **Energia** reale per presa smart.
- **Ore fuori punta / di punta**: in *Impostazioni → Elettricità*, inserisci due prezzi al kWh e le tue fasce fuori punta (es. `22:00-06:00`, weekend facoltativo). Il **costo reale** delle stampe misurate ne tiene conto, un riepilogo a 30 giorni mostra il **risparmio possibile**, un simulatore confronta «adesso» con «prossima fascia fuori punta», e un promemoria avvisa quando iniziano le ore fuori punta con attività in attesa. Stellio non avvia mai una stampa da solo.
- **Perché le mie stampe falliscono**: in *Statistiche*, tasso di fallimento per motivo, materiale, stampante, profilo slicer, giorno della settimana e momento della giornata, file che falliscono di più e indizi con numeri (es. «PETG: 45% di fallimenti contro 12% in media»). Valuta le tue stampe nella cronologia per alimentarla.



{{img:stats}}
@@@ Remote-Access | Accesso remoto e mobile
# Accesso remoto e mobile

## Telefono e tablet
- **Codice QR** per l'accesso mobile alla libreria (**PWA installabile**).
- **App Android companion**: un codice QR dedicato (Impostazioni → accesso mobile) scarica l'APK. Gestisce indirizzo interno ed esterno con passaggio automatico, associazione tramite QR, foto direttamente da una stampa e lettura/scrittura di etichette NFC OpenPrintTag.
- **Aggiornamento dell'app Android**: all'apertura, una finestra segnala la nuova versione pubblicata su GitHub e propone di scaricarla e installarla con un tocco (checksum verificato).
- **Aggiornamenti sopra l'app esistente**: dalla 1.1.0 l'APK è firmato con una chiave permanente. Se Android mostra «il pacchetto è in conflitto con un pacchetto esistente», disinstalla una volta la vecchia versione e installa la nuova; i successivi aggiornamenti si installano normalmente.
- **Modalità officina** a schermo intero per tablet/telefono. La scheda stampante (1.1.9) mostra la camera a sinistra e le informazioni a destra su PC / server, senza scorrere; su telefono l'avanzamento precede le temperature. In modalità officina, toccare una stampante in stampa apre la sua scheda.

{{img:android-update}}

**Menu sugli schermi piccoli**: la barra in basso scompare; un pulsante in alto a sinistra apre la stessa barra laterale del computer (categorie + pannello a destra). I badge (stampa in corso, notifiche, avvisi) si riducono per non dare fastidio. Il logo di Stellio appare nelle pagine di configurazione e «Server irraggiungibile».

{{img:mobile-drawer}}

## Accesso remoto
- **Cloudflare Tunnel** (gratuito, indirizzo casuale o fisso), oppure un **indirizzo personalizzato** (nome di dominio, DynDNS, VPN, Tailscale…) per evitare Cloudflare, con ritorno a Cloudflare con un clic.
- **Link di condivisione** temporanei (24 h, uso singolo).

## Account
- **Account locali** con codice di recupero e domanda segreta.
- **Conferma della sessione**: aprendo l'app con una sessione salvata, Stellio chiede di confermare l'account.
- **Account ospite in sola lettura**: condividi libreria, stampanti e scorte senza rischi.
- Su PC, l'accesso via browser all'app Windows è bloccato (token interno): usa la finestra dell'applicazione.

## Più istanze di Stellio
- Le altre installazioni della rete locale vengono **rilevate** e si aggiungono con un clic (inserisci la loro chiave locale).
- **Inviare un file** a un'altra istanza, nella cartella che scegli.
- Widget di stato delle istanze sulla dashboard.

## Notifiche
- Notifiche native di **Windows**, notifiche del **browser** (Pi, telefono).
- **Push**: ntfy, Gotify, Pushover, Telegram, Discord, Slack o webhook, anche a finestra chiusa (fine stampa con nome del file e durata, guasto, manutenzione, scorte, stampante offline).

## Domotica
- **MQTT / Home Assistant**: pubblicazione dello stato e rilevamento automatico; dispositivo MQTT «Stellio» e sensori.

@@@ Desktop-Edition | Edizione desktop
# Edizione desktop

L'**edizione desktop** è l'applicazione per computer: una finestra di Stellio sul tuo PC (Windows, macOS). Mantiene il comportamento originale; mancano solo alcune funzioni pensate per un server sempre acceso.

## Che edizione ho?
| Sistema | Edizione predefinita |
|---|---|
| Windows, macOS | Desktop |
| Linux, Raspberry Pi, VM, LXC, Docker | Server |

Per forzare la scelta (test, un PC Linux usato come desktop):
```bash
STELLIO_SERVER_EDITION=0   # desktop
STELLIO_SERVER_EDITION=1   # server (anche STELLIO_HEADLESS=1 porta qui)
```

## Cosa è specifico del desktop
- **Finestra integrata** (pywebview). Su Windows, aprire Stellio in un browser dello stesso PC è bloccato (token interno): usa la finestra. Telefono, APK e tunnel restano consentiti.
- **Notifiche Windows** native.
- **Slicer del PC** rilevati automaticamente (OrcaSlicer, Bambu Studio, PrusaSlicer, Cura…).
- **Sorgenti**: cartella locale, file, SMB e NFS.
- **Dati** in `%APPDATA%\Stellio` su Windows; nella versione portatile, nella cartella `data` accanto a `Stellio.exe`.
- **Aggiornamenti** da GitHub tramite patch `.zip`, verificata prima dell'installazione.

## Funzioni riservate all'edizione server
Queste funzioni rispondono «riservato all'edizione server» nell'app desktop:

| Funzione | Scopo |
|---|---|
| IA online | Claude, ChatGPT o Gemini con la tua chiave |
| Profili slicer importati | Importazione di profili esportati dai tuoi slicer |
| Notifiche push | ntfy, Telegram, Discord, webhook… |
| MQTT / Home Assistant | Pubblicazione dello stato e rilevamento automatico |
| Riepilogo periodico | Giornaliero o settimanale |
| Sincronizzazione tra due istanze | Strumenti › Sincronizzazione |
| Webhook in uscita | Messaggi firmati (HMAC-SHA256) verso i tuoi servizi |
| API pubblica e accesso mobile | Token con ambito limitato, rotte /api/v1 |

La voce **Sincronizzazione** del menu Strumenti è nascosta su desktop perché mostrerebbe solo questo messaggio.

## Officina avanzata su desktop
Tutto il resto funziona come su un server. Gli strumenti dell'Officina avanzata si trovano nella barra laterale, ciascuno nella sua categoria: **Libreria** (Organizzazione, Diff 3D, Simili, Licenze, Scheda pezzo), **Stampa** (Compatibilità, Verifica di stampa, Archivi G-code), **Materiali** (Fabbisogno di materiale), **Strumenti** (Piatto, Assistente di fabbricazione) e **Amministrazione** (Attività, Database, Registro di controllo, Team, Sessioni). Sono riservati all'account proprietario; ogni voce ha il suo interruttore in *Impostazioni › Elementi di navigazione*. In **Simili**, il pulsante **File ignorati** (1.1.9) mostra i file che l'indice non ha potuto elaborare, con miniature, causa (troppo grande oltre 60 MB, mesh vuota, illeggibile, mancante) e una soluzione per ciascuno (riesportare o semplificare il modello, controllare la sorgente); **Riprova** li indicizza di nuovo.

## Passare all'edizione server
Per uno Stellio sempre acceso e raggiungibile da un browser, vedi [Edizione server](it-Server-Edition) e [Installazione](it-Installation).

@@@ Server-Edition | Edizione server
# Edizione server

L'**edizione server** si attiva su Linux (Raspberry Pi, VM, LXC, Docker) o con `STELLIO_HEADLESS=1`. Windows e macOS mantengono l'app desktop. Stellio gira in background e si usa da un browser: `http://<ip>:5000`.

## Raspberry Pi / Linux
Requisiti: consigliato Raspberry Pi 4 o 5, Raspberry Pi OS a **64 bit**.

`install-pi.sh` installa le dipendenze di sistema (`ffmpeg`, `unrar`, librerie di rendering 3D), un ambiente Python dedicato e un **servizio systemd** `stellio` che parte all'avvio e riparte in caso di crash.

```bash
sudo systemctl status stellio
sudo systemctl restart stellio
sudo journalctl -u stellio -f
```
Poca RAM? Aumenta lo swap se l'installazione delle dipendenze Python fallisce e rilancia lo script.

## Docker
L'immagine (`Dockerfile` e `docker-compose.yml` nella radice del repository) esegue Stellio in modalità server su qualsiasi macchina Docker (PC, NAS, VPS, Raspberry Pi a 64 bit).

- I **dati** (database, miniature, impostazioni) sono nel volume `stellio-data` (`/data`): è quello da salvare.
- I tuoi **file 3D**: monta una cartella su `/library` (predefinita `./library`) e aggiungila come sorgente in Stellio. Una cartella di rete già montata sull'host (SMB/NFS) si monta allo stesso modo.
- Il container ha un **controllo di stato** (`/api/ping`): `docker ps` mostra `healthy` quando Stellio risponde.
- La porta si cambia con `STELLIO_PORT`. Il container gira senza privilegi di root.

```bash
git clone https://github.com/stellio-app/stellio.git && cd stellio
docker compose up -d          # http://localhost:5000
docker compose logs -f        # logs
docker compose up -d --build  # update after a git pull
```

## Proxmox VE (container LXC)
Lo script `stellio-lxc.sh` propone impostazioni **predefinite** o **avanzate** (CTID, core, RAM, disco, bridge, VLAN, DHCP o IP fisso, storage, cartella dell'host da montare), poi:
- crea un container **Debian 12 non privilegiato** (2 core, 2 GB di RAM, 32 GB di disco, avvio automatico);
- vi installa Stellio con `install-pi.sh`;
- mostra l'indirizzo `http://<ip-del-container>:5000` e la password di root.

```bash
pct exec <CTID> -- update-stellio              # aggiornare
pct exec <CTID> -- journalctl -u stellio -f    # log
```
- **Modalità non interattiva**: variabili `var_mode=default var_cpu=4 var_ram=4096 var_disk=16 var_ip=192.168.1.50/24 var_gw=192.168.1.1` (elenco all'inizio dello script).
- **Storage**: `var_choose_storage=1`, `var_storage`, `var_template_storage`.
- **Lingua** dello script: `var_lang=it` (fr, en, de, es, pt, it, zh, ja).
- **Fonti**: in questo container vengono proposte solo le condivisioni **SMB/NFS**. Con `var_mount=/host:/mnt/models` è consentita anche la «Cartella locale». Impostazione: `/etc/systemd/system/stellio.service.d/sources.conf` (`STELLIO_ALLOWED_SOURCE_TYPES`).

## Salvaguardie (1.0.7)
`install-pi.sh` configura:
- una **sorveglianza ogni minuto** (`stellio-watchdog`): riavvia Stellio se non risponde più (3 controlli falliti, 3 minuti di tolleranza dopo un avvio), lo avvia se è fermo, riavvia la rete se l'indirizzo IP va perso e pulisce log e cache di apt se il disco ha meno di 300 MB liberi;
- un servizio che **non rinuncia mai** a riavviarsi;
- limiti **CPU 75 %**, **RAM 75 % (rallentamento) / 85 % (limite rigido)**, priorità bassa, e Stellio viene sacrificato per primo quando manca la memoria;
- log limitati a **100 MB**.

Interventi della sorveglianza: `journalctl -t stellio-watchdog`. I container esistenti ricevono tutto questo con `update-stellio`.

## Particolarità dell'edizione server
- 👥 **Account**: l'account proprietario (il primo creato) aggiunge account da **Impostazioni › Account**, anche se le registrazioni si chiudono appena esiste un account. Ogni account ha la propria libreria, stampanti e impostazioni; il codice di recupero viene mostrato una sola volta. Creare un account attiva automaticamente il plugin **Amministrazione**.
- ☁️ **IA online** facoltativa (vedi [Intelligenza artificiale](it-AI)).
- 📥 **Profili slicer**: Stellio non vede gli slicer sul tuo PC e non si collega ai cloud degli slicer (Orca Cloud, Bambu Cloud…). Esporta i tuoi profili (OrcaSlicer: File → Esporta → Esporta pacchetto preset) e importali in *Impostazioni → I miei profili slicer*, oppure usa una **cartella di profili sorvegliata** (Syncthing, condivisione di rete, scp…).
- 🐯 **TigerTag**: accesso ufficiale con e-mail e password; account Google? Imposta prima una password con «Password dimenticata» nell'app TigerTag. Alternativa: copiare la cartella dati di TigerTag Studio sul server.
- Dopo un aggiornamento, il browser si ricarica automaticamente.

## Funzioni riservate al server (1.1.7)
Queste funzioni non esistono nell'app desktop, dove le loro rotte rispondono «riservato all'edizione server»:

| Funzione | Scopo |
|---|---|
| IA online | Claude, ChatGPT o Gemini con la tua chiave, al posto di Ollama (vedi [Intelligenza artificiale](it-AI)) |
| Profili slicer | Importazione di profili esportati dai tuoi slicer |
| Notifiche push | ntfy, Gotify, Pushover, Telegram, Discord, Slack o webhook, anche a finestra chiusa |
| MQTT / Home Assistant | Pubblicazione dello stato e rilevamento automatico |
| Riepilogo periodico | Giornaliero o settimanale, come notifica e push |
| Sincronizzazione (Officina avanzata) | Sincronizza una cartella con quella di un'istanza associata: prima il piano, poi l'applicazione confermata, nessuna eliminazione viene propagata, in caso di conflitto restano entrambe le versioni. Entrambe le istanze devono essere in edizione server |

Il resto degli strumenti (piatto, verifica di stampa, archivi G-code…) funziona in modo identico nelle due edizioni.

## Variabili d'ambiente
| Variabile | Funzione |
|---|---|
| `STELLIO_HEADLESS` | Forza la modalità server |
| `STELLIO_PORT` | Porta (predefinita 5000) |
| `STELLIO_SERVER_URL` | Indirizzo pubblico del server |
| `STELLIO_DATA_DIR` | Cartella dei dati |
| `STELLIO_ALLOW_REGISTRATION` | Consente nuove registrazioni nell'edizione server dopo la creazione di un account (chiuse per impostazione predefinita) |
| `STELLIO_CSP_REPORT_ONLY` | Registra ciò che una CSP rigorosa senza `unsafe-inline` bloccherebbe; la politica applicata non cambia |
| `STELLIO_ALLOWED_SOURCE_TYPES` | Tipi di fonte consentiti (`folder,smb,nfs`) |
| `STELLIO_START_MINIMIZED` | Avvia ridotto a icona |
| `STELLIO_NO_AUTO_INSTALL` | Disattiva l'installazione automatica dei moduli |

@@@ Settings-and-Data | Impostazioni e dati
# Impostazioni e dati

## Aspetto
- **Tema**: Scuro / Chiaro / Sistema. Per impostazione predefinita **chiaro**; scuro solo se il sistema (o tu) lo richiede.
- **Temi di marca**: Stellio, Bambu, Prusa, Voron, Creality; 33 palette, colore di accento personalizzato, immagine di sfondo regolabile. Per impostazione predefinita viene proposta un'immagine Stellio (pulsante **Immagine predefinita**).
- **Accessibilità**: alto contrasto, animazioni ridotte, focus da tastiera visibile, dimensione del testo, modalità daltonici.
- **8 lingue**: fr, en, de, es, it, pt, ja, zh.
- Navigazione riordinabile con il trascinamento; **annulla l'ultima impostazione modificata**.

{{img:settings}}

## Scorciatoie da tastiera
| Scorciatoia | Azione |
|---|---|
| `Ctrl+K` | Palette dei comandi |
| `Ctrl+F` | Ricerca |
| `Ctrl+N` | Nuovo download |
| `Ctrl+,` | Impostazioni |
| `Ctrl+Z` | Annulla l'ultima eliminazione |
| `Alt+1-8` | Navigazione rapida |
| `Maiusc+clic` | Seleziona un intervallo |
| `↑ ↓ ← →` + `Invio` | Navigare e aprire |
| `F` | Preferiti |
| `T` | Gestore etichette |
| `?` | Aiuto sulle scorciatoie |
| `Esc` | Chiudi / cancella la ricerca |

## Dove sono i miei dati?
| Sistema | Cartella |
|---|---|
| Windows | `%APPDATA%\Stellio` |
| macOS / Linux | `~/.stellio` |
| Windows portatile | `data` accanto a `Stellio.exe` |
| Personalizzato | variabile `STELLIO_DATA_DIR` |

Contenuto: database `stellio.db` (SQLite), impostazioni `app_settings.json`, registro `stellio.log`, moduli scaricati `extra_libs`. Il codice resta separato dai dati e un aggiornamento non lo tocca mai.

## Backup
- **Esportazione / importazione completa** (.zip) dei tuoi dati.
- **Backup automatici** programmabili.
- **Cestino** di 5 minuti, registro delle operazioni con annullamento.
- Gli aggiornamenti non fanno mai perdere dati.

## Log e diagnostica
- Il livello di log predefinito è **avviso**; il file `stellio.log` viene ricreato a ogni avvio.
- **Modalità debug**: attivala nelle Impostazioni; si applica al prossimo avvio.
- **Esporta la diagnostica** (Impostazioni → Diagnostica): segreti mascherati, stampanti integrate elencate (tipo, modello, stato — senza nome, indirizzo né chiave).
- Blocco **Salute di Stellio**: stato generale dell'app.

## Suggerimenti e bug
Dall'applicazione: **Suggerimenti e bug** nella barra laterale. Il messaggio diventa una issue GitHub (anonima, tramite una GitHub App), con un badge «Nuova risposta».

@@@ Troubleshooting | Risoluzione dei problemi
# Risoluzione dei problemi

Prima di tutto: esporta la **diagnostica** (Impostazioni → Diagnostica) e conservala per una segnalazione.

## La schermata resta bianca all'avvio (macOS)
La porta **5000** è spesso occupata dal *Ricevitore AirPlay* (un 403 in Safari). Stellio sceglie ora **automaticamente** una porta libera (5001–5030). Altrimenti: Impostazioni di Sistema → Generali → AirDrop e Handoff → disattiva *Ricevitore AirPlay*. Log: `~/.stellio/stellio.log` (vuoto al livello normale: attiva la modalità debug).

## Il container LXC diventa irraggiungibile
Dalla shell di Proxmox:
1. `pct status <CTID>`, poi `pct start <CTID>` se è fermo.
2. `pvesm status`: **storage pieno**? È la causa più frequente quando lo storage è condiviso.
3. `pct exec <CTID> -- free -m` e `dmesg -T | grep -i "oom\|killed process"`: memoria esaurita.
4. `pct exec <CTID> -- ip -4 a`: l'IP DHCP è cambiato? Riservalo sul router.
5. `pct exec <CTID> -- systemctl status stellio` e `journalctl -u stellio -n 100`.

Dalla 1.0.7, la sorveglianza automatica gestisce i casi comuni; vedi `journalctl -t stellio-watchdog`.

## Le miniature sono lente o non compaiono
- Scegli *Impostazioni → Prestazioni delle miniature*: **Eco** su una macchina piccola.
- I file molto pesanti mantengono una miniatura sostitutiva dopo un timeout.
- La generazione si mette in pausa mentre usi l'app: è normale.

## La mia stampante non viene rilevata
- Verifica che sia sulla stessa rete (VLAN, Wi-Fi ospiti).
- Aggiungila a mano con il suo indirizzo IP e la sua chiave.
- Bambu Lab: attiva la modalità LAN; Klipper: l'API Moonraker deve essere raggiungibile.

## Manca la foto di fine stampa
Attiva la casella *Foto di fine stampa* sulla stampante (come la sorveglianza IA e la presa smart) e verifica che la camera risponda.

## «Modulo mancante»
Al primo avvio di ogni versione, Stellio scarica i moduli mancanti. Controlla la connessione a internet; non impostare `STELLIO_NO_AUTO_INSTALL` se non necessario.

## Windows SmartScreen / macOS blocca l'app
I programmi di installazione non sono firmati. Controlla il `.sha256`, poi *Ulteriori informazioni → Esegui comunque* (Windows) o clic destro → *Apri* (macOS).

## Ottenere aiuto
[GitHub Issues](https://github.com/stellio-app/stellio/issues), [Discord](https://discord.gg/ySxpHvS6bd) o **Suggerimenti e bug** nell'app. Indica: versione di Stellio, sistema, passaggi per riprodurre, log esportato.

@@@ Plugins | Plugin
# Plugin

Un plugin è un piccolo programma Python che reagisce a un evento di Stellio (stampa terminata, stampa fallita, ordine in ritardo, stampante in sovraccarico): inviare una notifica, scrivere in un foglio di calcolo, accendere una luce… I plugin sono pubblicati dai loro autori su **GitHub**; Stellio mostra un **catalogo pubblico** (logo + descrizione) nel menu **Plugin › Catalogo**, dove si installano con un clic.

Ogni plugin ha un badge: **Ufficiale** se è ospitato nel repository `stellio-app/stellio-plugins`, **Community** se è ospitato altrove (o installato da un .zip). Stellio decide il badge in base all'indirizzo reale dell'archivio: leggete sempre permessi e codice di un plugin della community.

**Sicurezza dei plugin (1.1.8).** Prima di ogni installazione, Stellio **controlla il codice** (analisi statica: rete non dichiarata, avvio di processi, codice dinamico, binari…); un riscontro bloccante rifiuta l'installazione, salvo accettazione esplicita del rischio. Catalogo e plugin possono essere **firmati (Ed25519)**: appena è configurata una chiave attendibile, vengono rifiutati una firma non valida, un plugin ufficiale non firmato e un aggiornamento non firmato di un plugin firmato (senza chiave configurata protegge solo la somma SHA-256, e la pagina Plugin lo indica). Su **Linux** il kernel limita inoltre ogni plugin: file in sola lettura (scrittura solo nella sua cartella `data/`) e nessuna rete senza il permesso `network`; **su Windows e macOS queste restrizioni non vengono applicate**: i permessi restano dichiarativi. Una firma prova l'origine, non l'innocuità, e un controllo può non vedere codice nascosto: leggi sempre il codice.

**Plugin integrati.** Alcune funzioni di Stellio sono fornite come plugin integrati (BigPrint, resina, stampanti USB, timelapse, strumenti per i file, studio del piatto, notifiche push, webhook, riepilogo periodico, MQTT / Home Assistant, Obico, condivisione e sincronizzazione, Spoolman, provider IA e assistente IA, Stellio Pro). Fanno parte dell'app, ma si caricano solo quando sono attivi (sezione «Plugin integrati» della pagina Plugin; la modifica si applica al riavvio). **Aggiornamento da una versione precedente: non c'è nulla da fare.** Al primo avvio della 1.1.7, i plugin che usavi (ad esempio MQTT attivo, una stampante USB, webhook, un timelapse) vengono attivati automaticamente e mantengono esattamente le loro impostazioni; gli strumenti senza impostazioni (BigPrint, strumenti per i file, studio del piatto) restano come erano. Una nuova installazione non ne attiva nessuno. Disattivare un plugin non elimina mai le sue impostazioni. Altri plugin integrati: Condivisione e sincronizzazione, Spoolman, un plugin per provider IA + l'assistente IA (attiva tutte le funzioni IA) e **Stellio Pro** (clienti, preventivi, fatture, ordini, contabilità, tariffa energetica, pianificazione, fabbisogno materiale, magazzino ricambi): aggiungono le loro pagine e i pulsanti solo se attivati.

## Usare un plugin
1. Aprite **Plugin › Catalogo** (solo account proprietario).
2. Sfogliate il catalogo e fate clic su **Installa**: Stellio scarica l'archivio e verifica la somma SHA-256.
3. Leggete i **permessi** richiesti e accettateli. Il plugin viene installato **disattivato**.
4. Compilate la configurazione se serve, attivatelo e fate clic su **Prova** per avviarlo con un evento di test. Il registro delle esecuzioni mostra l'output e gli errori.

Potete anche installare un archivio `.zip` locale (plugin in sviluppo) o cambiare la sorgente del catalogo con l'URL di un altro catalogo.

## Plugin del catalogo

- **SVG to 3D** (`svg-print`): trasforma un disegno SVG in un STL o 3MF stampabile — estrusione, piastra con rilievo (piastra rettangolare, rotonda o sagomata, foro di sospensione facoltativo) o stencil. Il pezzo mantiene la dimensione dell'SVG; si sceglie solo lo spessore e poi la cartella di destinazione tra le fonti. Il testo va prima convertito in tracciati; colori, sfumature e immagini incorporate vengono ignorati. Con Stellio 1.3.7 o successivo i file si scelgono nella libreria SVG.

## Creare un plugin
### 1. Struttura
Un plugin è una cartella piatta con un file `plugin.json` e uno script Python:
```
mon-plugin/
├── plugin.json     Manifesto (obbligatorio)
├── main.py         Punto di ingresso (nome libero, indicato in "entry")
└── ...             Altri file: massimo 100, 8 MB decompresso
```

### 2. Il manifesto plugin.json
```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "api": 1,
  "description": "Écrit une ligne à chaque impression terminée.",
  "author": "Votre nom",
  "entry": "main.py",
  "events": ["print.finished", "print.failed"],
  "permissions": ["events"]
}
```
| Campo | Funzione |
|---|---|
| `id` | Identificatore univoco: minuscole, cifre, `-` o `_`, da 2 a 40 caratteri |
| `name`, `description`, `author` | Testo mostrato in Stellio |
| `version` | Numerica, per esempio `1.2.0`; serve a rilevare gli aggiornamenti |
| `api` | Versione dell'API dei plugin: `1` |
| `entry` | Script Python nella radice (predefinito `main.py`) |
| `events` | Eventi ascoltati |
| `permissions` | Permessi richiesti |
| `ui` | Pagina mostrata in Stellio: `title`, `icon` (Font Awesome) e `entry` (un file `.html`) |

### 3. Eventi e permessi
| Evento | Scatta quando |
|---|---|
| `print.finished` | Una stampa termina |
| `print.failed` | Una stampa fallisce |
| `order.late` | Un ordine supera la scadenza |
| `printer.overload` | Una stampante è in sovraccarico |

| Permesso | Effetto |
|---|---|
| `events` | Ricevere gli eventi (obbligatorio se `events` è dichiarato) |
| `api:read` | Leggere i dati tramite l'API pubblica di Stellio |
| `api:write` | Modificare i dati tramite l'API pubblica |
| `network` | Informazione: il plugin accede a Internet |
| `ui` | Mostrare una pagina del plugin nel menu Plugin |

### 4. Lo script
Stellio esegue `python -I main.py <evento>` in un processo separato e invia sullo standard input un JSON `{"event": "...", "data": {...}}`. La modalità `-I` (isolata) non aggiunge la cartella del plugin al percorso di Python: per importare un file del vostro plugin, aggiungete voi stessi quel percorso. Lo standard output viene salvato nel registro.
```python
import json, os, sys

payload = json.loads(sys.stdin.read() or "{}")
event, data = payload.get("event", ""), payload.get("data", {})
config = json.loads(os.environ.get("STELLIO_PLUGIN_CONFIG") or "{}")

print(f"{event}: {data.get('file_name') or data.get('printer') or '-'}")
```
Per agire su Stellio (permessi `api:*`), lo script riceve `STELLIO_API_URL` e `STELLIO_API_TOKEN` (le chiavi `api_url` e `token` della configurazione del plugin). L'SDK Python `stellio_sdk.py` (cartella `sdk/python` del repository) offre `plugin_event()`, `plugin_config()` e un client pronto all'uso: copiatelo nel vostro plugin e aggiungete `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))` prima dell'importazione. Un esempio completo si trova in `sdk/examples/hello-plugin`.

Limiti: 10 secondi per esecuzione, 512 MB di memoria, ambiente minimo (solo variabili `STELLIO_*` più `PATH`). Python 3 deve essere installato sul computer che esegue Stellio. La configurazione è un elenco di coppie chiave/valore (testo, numero, booleano) di al massimo 4.000 caratteri.

### 5. Provare
Comprimete il **contenuto** della cartella come `mon-plugin.zip` (massimo 2 MB), installatelo da **Plugin › Catalogo** (archivio locale), accettate i permessi, attivatelo e usate **Prova**. Correggete i problemi leggendo il registro.

## Plugin con una pagina

Un plugin può anche mostrare **la propria pagina** in Stellio. Compare allora nel menu **Plugin** della barra laterale, sotto «Catalogo», nell'elenco «Installati»: un clic apre la pagina. Il manifesto seguente è un esempio minimo.

```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "api": 1,
  "description": "Shows your archived G-code files layer by layer.",
  "author": "Stellio",
  "permissions": ["ui", "api:read"],
  "ui": {
    "title": "Mon plugin",
    "icon": "fa-layer-group",
    "entry": "viewer.html"
  }
}
```

- La pagina è **un unico file HTML autonomo** (CSS e JavaScript all'interno, immagini in `data:`), massimo 1 MB. Senza eventi, il plugin non ha bisogno di uno script Python.
- Viene mostrata in un riquadro **isolato**: nessun accesso alla rete, ai cookie o al resto di Stellio.
- Legge i dati di Stellio con `window.stellio.api(percorso)`: sola lettura (GET), il permesso `api:read` è obbligatorio, il risultato è JSON, oppure testo con `'text'` come secondo argomento. Impostazioni, account, sicurezza e plugin non sono accessibili.
- Il tema è fornito dalle variabili CSS `--st-bg`, `--st-panel`, `--st-card`, `--st-text`, `--st-muted`, `--st-border`, `--st-accent`, `--st-success`, `--st-warning` e `--st-danger`, la lingua da `window.stellio.lang`.

```js
document.addEventListener('stellio-ready', async () => {
  const list = await window.stellio.api('/api/gcodes?limit=50');
  const id = list.gcodes[0].id;
  const text = await window.stellio.api('/api/projects/gcodes/' + id + '/download', 'text');
});
```

Per provarlo: comprimete il contenuto della cartella `mon-plugin`, installate l'archivio da **Plugin › Catalogo**, accettate i permessi, attivatelo e apritelo dal menu **Plugin**. Serve almeno un G-code archiviato (scheda di un file o progetto). Un plugin disattivato resta in grigio nell'elenco.

## Pubblicare su GitHub
1. Create un repository pubblico per il vostro plugin con il codice, un `README` e una licenza.
2. Per ogni versione, create una **release** GitHub e allegate l'archivio `mon-plugin-1.0.0.zip`.
3. Calcolate la somma SHA-256 dell'archivio, necessaria al catalogo:
```bash
sha256sum mon-plugin-1.0.0.zip
```
4. Aumentate sempre `version` in `plugin.json` prima di una nuova release.

## Comparire nel catalogo Stellio
Il catalogo ufficiale è un file `catalog.json` del repository `stellio-app/stellio-plugins`. Il vostro plugin si aggiunge con una **Pull Request**.

1. Fate il fork del repository `stellio-app/stellio-plugins`.
2. Aggiungete la voce del vostro plugin in `catalog.json`:
```json
{
  "id": "mon-plugin",
  "name": "Mon plugin",
  "version": "1.0.0",
  "description": {"fr": "Écrit une ligne à chaque impression terminée.", "en": "Writes a line when a print finishes."},
  "author": "Votre nom",
  "url": "https://github.com/vous/mon-plugin/releases/download/v1.0.0/mon-plugin-1.0.0.zip",
  "sha256": "64 caractères hexadécimaux",
  "permissions": ["events"],
  "logo": "https://raw.githubusercontent.com/vous/mon-plugin/main/logo.png",
  "homepage": "https://github.com/vous/mon-plugin"
}
```
3. Aprite la Pull Request: un controllo automatico verifica i link, la somma SHA-256 e il logo, poi il team di Stellio rivede il plugin.

| Campo | Regola |
|---|---|
| `description` | Breve (circa 140 caratteri); testo semplice o un testo per lingua (`fr`, `en`, `de`, `es`, `pt`, `it`, `zh`, `ja`) |
| `url` | Link `https` diretto all'archivio; lo `sha256` deve coincidere esattamente |
| `logo` | `https`, PNG, JPEG o WebP, massimo 200 KB, idealmente 128 × 128 (l'SVG è rifiutato) |
| `homepage` | Link `https` alla pagina del plugin (facoltativo) |
| `permissions` | Devono corrispondere a quelli del manifesto |

**Aggiornare**: pubblicate una nuova release, poi aprite una Pull Request che modifichi `version`, `url` e `sha256`. Se la nuova versione richiede permessi aggiuntivi, il plugin viene disattivato presso l'utente finché non li accetta; la sua configurazione è conservata.

## Sicurezza
- Un plugin **non è isolato** in una sandbox: viene eseguito con i diritti di Stellio sul computer. Installate solo plugin di cui vi fidate dell'autore.
- I plugin sono installati disattivati e i loro permessi devono essere accettati.
- I download avvengono solo tramite `https` da indirizzi pubblici, con verifica SHA-256.
- Il catalogo viene rivisto prima della pubblicazione, ma ciò non sostituisce la vostra attenzione: leggete il codice e i permessi.

Per approfondire: [Contribuire](it-Contributing), il file `docs/plugins.md` del repository e l'esempio `sdk/examples/hello-plugin`.

## Amministrazione e istanze supervisionate
Il plugin **Amministrazione** (attivo di default) riunisce in una pagina (Amministrazione › Amministrazione) gli **account ospite e i loro ruoli**, i team, le sessioni, il registro di controllo e le **istanze**.
- **Istanza autonoma** (predefinita): controllo totale, nulla cambia.
- **Istanza principale**: la sottoscheda Istanze elenca le istanze Stellio abbinate e permette di supervisionarle.
- **Istanza supervisionata**: dopo l'**accettazione** del proprietario, account, ruoli e permessi si gestiscono solo dalla principale; il contenuto locale (libreria, stampanti) resta privato salvo diversa scelta del proprietario all'accettazione; il proprietario può **lasciare la supervisione** in qualsiasi momento.
Un'istanza supervisionata non può supervisionarne altre e un'istanza principale non può essere supervisionata. Le altre impostazioni restano modificabili localmente.

## Pubblicare il proprio plugin, passo per passo
1. **Creare**: `python tools/plugin_new.py new mio-plugin` (aggiungi `--kind page` per un plugin con pagina). La cartella contiene `plugin.json`, `main.py` (o una pagina `.html`), un README, licenza MIT e un workflow GitHub.
2. **Scrivere**: un plugin di eventi riceve l'evento in JSON sullo standard input, può scrivere solo in `STELLIO_PLUGIN_DATA` e legge le impostazioni da `STELLIO_PLUGIN_CONFIG`. Esempio completo: `sdk/examples/accounting-export` (una riga CSV per stampa, da importare in un software di contabilità).
3. **Provare**: `python tools/plugin_new.py pack mio-plugin` controlla il manifesto, crea lo `.zip` (max 2 MB e 100 file) e mostra lo SHA-256; installa l'archivio da Plugin › Catalogo.
4. **Pubblicare**: invia il repository su GitHub, cambia `version`, crea il tag `v<version>`; il workflow allega l'archivio alla release e mostra la voce di catalogo da copiare.
5. **Proporre al catalogo**: apri una Pull Request sul repository del catalogo con la voce (c'è un modello). Un controllo automatico verifica link, SHA-256 e logo, poi il team rivede il codice.

## Federazione tra istanze
- La federazione è **disattivata di default**. Pubblica un feed **in sola lettura e firmato** (Ed25519) dei modelli che scegli: nome, tipo, dimensione, data e, facoltativamente, miniatura. **Mai il file né il suo percorso.**
- Apri Plugin › Federazione tra istanze: attiva la condivisione, dai un nome all'istanza e spunta i file. Il tuo feed è su `/api/federation/feed` (raggiungibile da Internet solo se esponi Stellio).
- Per **seguire** un'altra istanza, inserisci il suo indirizzo: la chiave di firma è memorizzata al primo contatto; se cambia, il feed viene rifiutato finché non rimuovi e riaggiungi il seguito.
- **Rimozione**: togliere un file dalla condivisione lo fa sparire al prossimo aggiornamento; chi segue non conserva nulla (cache in memoria di 5 minuti).
- **Sicurezza**: indirizzi locali/privati rifiutati (`STELLIO_FEDERATION_ALLOW_PRIVATE=1` per una rete domestica), nessun reindirizzamento, max 1 MB e 8 s. Le miniature remote passano dal tuo server: l'altra istanza non vede il tuo browser.
- Nessuna compatibilità ActivityPub per ora.

@@@ Contributing | Contribuire
## Server MCP, note Markdown e regole E/O

Il server MCP ufficiale (`tools/stellio_mcp.py`, senza dipendenze) permette a un assistente compatibile con MCP (Claude Desktop, Claude Code…) di consultare libreria, stampanti, attività, materiali, cronologia e progetti tramite l'API pubblica. Crea un token nelle Impostazioni e dichiara il comando `python tools/stellio_mcp.py` con le variabili `STELLIO_URL` (es. `http://192.168.1.20:5000`) e `STELLIO_TOKEN`. È in sola lettura; `STELLIO_MCP_WRITE=1` abilita la creazione di attività e l'aggiornamento di attività e materiali. Consiglio: crea un token di sola lettura limitato alle risorse necessarie (Impostazioni › API); la scrittura richiede `STELLIO_MCP_WRITE=1` e un token con il permesso « write ».

La **scheda del pezzo** offre una nota Markdown per modello (titoli, grassetto, corsivo, codice, elenchi, citazioni, link http/https; il resto viene sottoposto a escape). Nell'**organizzazione automatica** una regola accetta un NON e una condizione aggiuntiva combinata con E oppure O (fino a 4 tramite l'API). `GET /api/files` accetta `limit`, `offset` e `q` per paginare; senza parametri la risposta non cambia. Dalla 1.2.8 le condizioni aggiuntive si possono concatenare (fino a 4), ciascuna collegata alla precedente da E oppure O; E ha la precedenza su O (A E B O C = (A E B) O C). Dalla 1.2.9, l'elenco dei file non rilegge l'indice finché non cambia; le proposte di plugin sono controllate automaticamente (`tools/validate_plugin_proposal.py`); la firma di eseguibili e plugin è descritta in `docs/SIGNING.md`. Dalla 1.3.0, oltre 30 000 file la griglia della Libreria è paginata (ordinamento e ricerca dal server); i filtri che richiedono l'intera libreria avviano un unico caricamento completo; vedi `docs/LARGE-LIBRARIES.md`. **1.3.1**: pulsante «Tutto» come gli altri, stella dei preferiti da sola, Filtri nell'intestazione, Tracciabilità / Cronologia / Già stampati / Archivi G-code in Monitoraggio, scorte pezzi scelte da un elenco con campi dinamici. Anche nella 1.3.1: etichette QR (bobine, pezzi), estensione «Invia a Stellio» + strumenti MCP, importazione ordini WooCommerce / Shopify, slicer senza interfaccia (API, non validato con un vero OrcaSlicer) — vedi docs/INTEGRATIONS-1.3.1.md.

# Contribuire

I contributi sono benvenuti. 🎉

1. Fai un **fork** del repository.
2. Crea il tuo branch: `git checkout -b feature/MiaFunzione`.
3. Fai commit: `git commit -m "Aggiunge MiaFunzione"`.
4. Fai push: `git push origin feature/MiaFunzione`.
5. Apri una **Pull Request**.

Regole: rispettare lo stile esistente, commentare in francese o inglese, testare su Windows se possibile, aggiornare la documentazione. Ogni nuova stringa dell'interfaccia va aggiunta in **tutti gli 8 file di lingua**.

## Tecnologie
| Componente | Tecnologia |
|---|---|
| Backend | Python 3.8+, Flask, Waitress |
| Frontend | HTML5, CSS3, JavaScript puro (senza build) |
| Database | SQLite (modalità WAL) |
| Desktop | pywebview (Windows, macOS) / browser (server) |
| 3D | PyRender, rasterizzatore CPU numpy, Three.js |
| Mesh | trimesh, pymeshfix, shapely, rectpack |
| IA | Ollama (locale) |
| Rete | paho-mqtt, smbclient, requests |
| Cifratura | cryptography (AES) |

## Struttura del repository
```
stellio/
├── main.py            Nucleo Flask: database, auth, libreria, stampanti, IA, avvio
├── modules/           Funzioni separate da main.py (print_session, timelapse, quote_portal…)
├── interface/         index.html, script.js, style.css, management.js (JavaScript puro)
├── packaging/         launcher.py, installer Windows (.iss), permessi macOS
├── languages/         Traduzioni (8 lingue) e changelog.json
├── tests/  tools/     Test pytest, strumenti di manutenzione
├── release-notes/     notes.txt
├── install-pi.sh      Installazione Raspberry Pi / Linux
└── stellio-lxc.sh     Installazione Proxmox LXC
```
Un modulo dichiara i servizi di `main.py` che usa (`_REQUIRED`), le sue rotte (`_ROUTES`) e una funzione `init`. Controllo prima della pubblicazione: `python -m pytest tests -q`.

## Sicurezza e privacy
- Stellio è **local-first**: per impostazione predefinita nulla viene raccolto o inviato. Unica eccezione, se la attivi: l'IA online dell'edizione server.
- I file di codice e configurazione non sono raggiungibili dal browser; l'API è protetta da sessione e CSRF; gli ospiti sono in sola lettura; i segreti sono cifrati.
- Ogni versione è pubblicata con un checksum `.sha256` verificato dall'aggiornamento integrato.
- **Rete locale** (1.4.7): su Windows e macOS una nuova installazione resta in ascolto solo sul computer; *Impostazioni › Avvio › Accesso dalla rete locale* apre Stellio al telefono o a un altro dispositivo (si applica al riavvio). Su un server, `STELLIO_BIND=127.0.0.1` dietro un reverse proxy.
- Una chiave di firma dei plugin compromessa si revoca con `STELLIO_PLUGIN_REVOKED_KEYS` o `plugins/revoked_keys.json` (vedi `docs/SECURITY.md`).

## Licenza
**GNU AGPL v3**: puoi copiare, modificare e distribuire Stellio; se lo modifichi o lo offri come servizio di rete, devi pubblicare il codice sorgente con la stessa licenza.

## Partnership e ringraziamenti
Stellio è partner ufficiale di integrazione di **TigerTag** ([tigersystem.io](https://tigersystem.io)). Grazie a Ollama, Flask, Three.js, trimesh, Spoolman e alla community dei maker. ☕ Sostieni: [Ko-fi](https://ko-fi.com/E6J828RYVD).
