<p align="center">
  <img src="https://stellio-app.com/assets/logo-nom-stellio.png" alt="Stellio Logo" width="360">
</p>

<h3 align="center">Der ultimative 3D-Dateimanager für Maker und Besitzer von 3D-Druckern</h3>

<p align="center">
  <a href="https://github.com/stellio-app/stellio/releases"><img src="https://img.shields.io/github/v/release/stellio-app/stellio?color=blue" alt="Version"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python"></a>
  <a href="https://flask.palletsprojects.com/"><img src="https://img.shields.io/badge/flask-3.0+-green.svg" alt="Flask"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL%20v3-blue.svg" alt="License: AGPL v3"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Raspberry%20Pi%20%2F%20Linux-lightgrey.svg" alt="Platform"></a>
  <a href="https://github.com/stellio-app/stellio/blob/main"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/docs/"><b>📖 Dokumentation</b></a>
</p>

<p align="center">
  <a href="https://stellio-app.com/download.html?os=windows"><img src="buttons/download-windows.de.svg" width="260" alt="Herunterladen für Windows"></a>
  <a href="https://stellio-app.com/download.html?os=mac"><img src="buttons/download-macos.de.svg" width="260" alt="Herunterladen für macOS"></a>
  <a href="https://stellio-app.com/download.html?os=linux"><img src="buttons/download-linux.de.svg" width="260" alt="Herunterladen für Linux"></a>
</p>
<p align="center"><sub>Windows: Installer oder portable Version · macOS: Apple Silicon und Intel (.dmg) · Linux: AppImage · <a href="https://github.com/stellio-app/stellio/releases/latest">alle Dateien der neuesten Version</a></sub></p>

<p align="center">
  <img src="../demo.gif" alt="Stellio demo" width="860">
</p>

<table align="center">
  <tr>
    <td align="center"><a href="../screenshots/02-library.png"><img src="../screenshots/02-library.png" width="200"><br>Bibliothek</a></td>
    <td align="center"><a href="../screenshots/03-viewer.png"><img src="../screenshots/03-viewer.png" width="200"><br>3D-Ansicht</a></td>
    <td align="center"><a href="../screenshots/04-filters.png"><img src="../screenshots/04-filters.png" width="200"><br>Filter</a></td>
    <td align="center"><a href="../screenshots/05-repair.png"><img src="../screenshots/05-repair.png" width="200"><br>Reparatur</a></td>
    <td align="center"><a href="../screenshots/06-converter.png"><img src="../screenshots/06-converter.png" width="200"><br>Konverter</a></td>
  </tr>
</table>


<p align="center">
  <a href="../../README.md">🇬🇧 English</a> |
  <a href="README.fr.md">🇫🇷 Français</a> |
  🇩🇪 <strong>Deutsch</strong> |
  <a href="README_es.md">🇪🇸 Español</a> |
  <a href="README_it.md">🇮🇹 Italiano</a> |
  <a href="README_pt.md">🇵🇹 Português</a> |
  <a href="README_ja.md">🇯🇵 日本語</a> |
  <a href="README_zh.md">🇨🇳 中文</a>
</p>

<p align="center">
  <a href="#-installation">🚀 Installation</a> •
  <a href="#-funktionen">✨ Funktionen</a> •
  <a href="#-dokumentation">📖 Dokumentation</a> •
  <a href="#-mitwirken">🤝 Mitwirken</a> •
  <a href="#-lizenz">📜 Lizenz</a>
</p>

---

## 🎯 Überblick

**Stellio** ist eine moderne Desktop-Anwendung, die Ihre gesamte 3D-Bibliothek (STL, 3MF, OBJ, STEP, PLY, AMF) zentralisiert, wiederkehrende Aufgaben automatisiert und sich nahtlos in Ihren 3D-Druck-Workflow integriert.

Ob Einsteiger-Maker oder erfahrener Betreiber mehrerer Drucker — Stellio spart Ihnen dank **lokaler KI** (Ollama), **intelligenter Druckerverwaltung** und einer **auf Produktivität ausgelegten Oberfläche** wertvolle Zeit.

> 💡 **Philosophie**: Ihre Daten bleiben bei Ihnen. Alles läuft lokal. Auf Raspberry Pi / Linux können Sie optional eine Online-KI mit Ihrem eigenen API-Schlüssel einbinden (siehe unten); standardmäßig verlässt nichts Ihren Rechner.

---

## ✨ Funktionen

### 🏠 Dashboard & Produktivität
- 📊 **Dashboard beim Start**: laufende Drucke, niedriger Filamentbestand, letzte Drucke und zuletzt verwendete Dateien auf einen Blick
- 🧱 **Vollständig anpassbar**: Widgets per Drag & Drop anordnen und ausblenden (20 verfügbar: laufende Drucke, niedriger Bestand, letzter S.O.S Print, Vorschläge, Stellio-Instanzen …)
- 🖼️ **Weitere Widgets**: „Abgeschlossene Projekte“, „Galerie“ (die Fotos der Galerie laufen durch, Pause beim Überfahren, Klick zum Vergrößern) und „Angebote“ (die 5 zuletzt erstellten Angebote); alle Widgets haben dieselbe Größe, der Inhalt scrollt im Widget
- ✅ **Checkliste „Erste Schritte“** für neue Nutzer
- 💡 **Widget „Vorschläge“**: erkennt Dateien, die Sie oft erneut drucken, aber länger nicht angesehen haben, sowie Slicer-Profile mit hoher Fehlerquote
- ⌨️ **Befehlspalette (`Strg+K`)**: navigieren, Aktionen ausführen oder sofort Dateien, Tags, Spulen und Slicer-Profile finden
- 🔔 **Benachrichtigungszentrale (Glocke)**: Druckende, Fehler, anstehende Wartung, niedriger Filamentbestand und Trocknungserinnerungen an einem Ort
- 📺 **Schwebendes Widget** mit dem Fortschritt des laufenden Drucks, auf jeder Seite sichtbar
- 🧭 **Interaktive geführte Tour** zum Kennenlernen der wichtigsten Funktionen, in den Einstellungen erneut startbar
- ♿ **Barrierefreiheit**: Hochkontrastmodus, reduzierte Animationen, überall sichtbare Tastaturfokus-Markierungen
- 🪟 **Symbol im Infobereich (Windows)**: Ein Stellio-Symbol neben der Uhr zeigt, dass die App noch läuft (Klick = öffnen, Rechtsklick = Öffnen / Beenden)

### 📚 Bibliotheksverwaltung
- 🗂️ **Mehrere Quellen**: lokale Ordner, einzelne Dateien, SMB/NFS-Freigaben — auf dem Computer erkannte 3D-Ordner werden vorgeschlagen und lassen sich mit einem Klick hinzufügen
- 🖼️ **Automatische 3D-Vorschaubilder** via PyRender (hochwertiges Rendering) oder einen numpy-CPU-Rasterizer (Fallback), mit Lade-Effekt und **vergrößerter Vorschau beim Darüberfahren**
- 🌀 **Immer flüssig**: Die Erzeugung der Vorschaubilder pausiert, sobald Sie die App benutzen, und läuft weiter, wenn Sie nichts mehr tun
- ⚙️ **Einstellung „Vorschaubild-Leistung“** (Automatisch / Sparsam / Normal / Schnell) mit übersetzter Fortschrittsanzeige; sehr detaillierte STL-Dateien und riesige oder mehrfarbige 3MF-Dateien erhalten saubere 3D-Vorschaubilder, und PrusaSlicer-3MF-Dateien werden wie STL in 3D gerendert
- 🏷️ **Individuelle Tags** mit Farben + automatisches Tagging per KI, sowie **Tagging mehrerer ausgewählter Dateien mit einem Klick**
- 🔍 **KI-gestützte semantische Suche** ("ich suche eine Stütze für...") mit **gemerkten letzten Suchen**
- ⭐ **Favoriten** und erweiterte Filter (Typ, Größe, Gewicht, Druckstatus), mit einer **Nachkauf-Warnung**, wenn der Filamentbestand für Ihre Favoriten nicht ausreicht
- 🧵 **Filter „Filamentbestand“**: zeigt nur Dateien, die mit den tatsächlich vorhandenen Spulen druckbar sind (Spoolman, manuelles Inventar, [TigerTag](https://tigersystem.io)), nach Material
- 💾 **Gespeicherte Filter**: Filterkombinationen speichern und mit einem Klick wiederverwenden
- 🔀 **Gemerkte Sortierung und Suche**: Die gewählte Sortierung (A → Z, Ordner, Größe, Datum, Tag …) wird beim erneuten Öffnen wiederhergestellt; Suche, aktive Filter und Ergebnisse der KI-Suche bleiben bei der automatischen Aktualisierung der Bibliothek erhalten; ein leeres Suchfeld beendet die laufende KI-Suche sofort
- 🖨️ **Druckstatus-Filter**: „An den Slicer gesendet“, „Bereits gedruckt (erfolgreich oder fehlgeschlagen)“, „Bereits erfolgreich“ und „Bereits fehlgeschlagen“
- 📋 **Warteschlange „Bald drucken“**, getrennt von den Favoriten, per Drag & Drop sortierbar und direkt an den Slicer sendbar
- 🖱️ **Schnelle Auswahl**: Bereichsauswahl (`Umschalt+Klick`) und Tastaturnavigation (Pfeiltasten + `Enter`)
- ✏️ **Massenumbenennung** (Suchen/Ersetzen, Präfix, Suffix, Nummerierung) mit Vorschau vor dem Anwenden
- ↩️ **Löschungen rückgängig machen** (`Strg+Z`) dank 5-minütigem temporärem Papierkorb — auch das Löschen von Tags, Projekten oder Quellen ist rückgängig machbar, ohne blockierende Bestätigung
- 🔗 **Modellherkunft**: Quelllink, Autor, Lizenz und Notizen im Dateiblatt, ggf. mit Download-Datum
- 🧩 **Projekte/Baugruppen**: mehrere Dateien zu einem Objekt gruppieren, mit Multi-Plate-3MF-Unterstützung (Plattennavigation im Viewer)
- 🧱 **Mehrplatten-3MF in Projekten**: Wird eine 3MF-Datei mit mehreren Platten zu einem Projekt hinzugefügt, wird sie automatisch in eine 3MF-Datei pro Platte aufgeteilt (6 Platten = 6 zu druckende Dateien) und in einem versteckten Ordner abgelegt, damit die Bibliothek übersichtlich bleibt – mit sofortigen Vorschaubildern und Versand an den Slicer direkt aus dem Projekt; die Aktion **„Platten aufteilen“** (⋯-Menü einer Datei) erstellt pro Platte eine eigene STL- oder 3MF-Datei
- 🔎 **Projektkarten**: Ein Klick auf ein Vorschaubild öffnet die Datei im 3D-Viewer; der Filter „Alle / In Arbeit / Abgeschlossen“ wird sitzungsübergreifend gespeichert; wird ein Druck als „erfolgreich“ bewertet, wird das gedruckte Teil in den betreffenden Projekten ergänzt und aus „Bald drucken“ entfernt
- 💰 **Projektkosten**: Eine Schaltfläche auf der Projektkarte berechnet die Kosten aller Dateien mit denselben Einstellungen wie die Kosten eines einzelnen Teils (genaue Slicer-Schätzung, Spule, Strom, Verschleiß, Fixkosten, Marge, Mengen) und exportiert das Angebot als PDF
- 🔁 **Duplikaterkennung** (exakt und geometrisch ähnlich)
- 🗜️ **Archivunterstützung**: Modelle direkt aus Archiven durchsuchen und extrahieren
- 🖱️ **Drag & Drop von 3D-Dateien** aus dem Datei-Explorer — funktioniert in der Desktop-App und auch über einen Browser (Raspberry Pi, Mobilgerät, Fernzugriff)
- 📊 **Detaillierte Statistiken** (Formate, Plattformen, Profilzuverlässigkeit)

### 🤖 Künstliche Intelligenz (lokales Ollama)
> ⚠️ Die KI ist nicht zu 100 % zuverlässig und kann sich irren (Tags, Beschreibungen, S.O.S-Print-Diagnosen …). Betrachten Sie ihre Antworten als Hinweise zum Überprüfen, nicht als Gewissheiten.

- 🏷️ Intelligentes **automatisches Tagging** von Dateien
- 📝 **Automatische Beschreibung** von Modellen
- 🔎 **Semantische Suche** in natürlicher Sprache
- 📐 **Druckbarkeitsanalyse** (Überhang-Erkennung) und **empfohlene Ausrichtungen** (weniger Überhang, Bettkontakt wird angezeigt)
- 🎯 **Slicer-Profil-Empfehlung** basierend auf Geometrie + Erfolgshistorie
- ⏱️ **Druckzeitschätzung** vor dem Slicen
- 🩺 **S.O.S Print**: adaptive, schrittweise Diagnose von Druckfehlern — Stellio stellt jeweils eine Frage, grenzt anhand Ihrer Antworten eine Liste von Hypothesen ein (ohne Fragenlimit: neue Hypothesen kommen hinzu, nach „immer noch nicht gelöst“ geht es weiter) und liefert dann eine abschließende Diagnose; Fotoanalyse ist jederzeit möglich, Gespräche werden gespeichert (wieder öffnen, als gelöst markieren) ⚠️ Die KI ist nicht zu 100 % zuverlässig und kann sich irren: Ihre Hypothesen sind zu überprüfende Hinweise. Ab **Frage 3** liefert **Abschließen und Lösung vorschlagen** die wahrscheinlichsten Ursachen und fragt dann „Hat diese Diagnose das Problem gelöst?“ (**Ja, gelöst** / **Nein, Untersuchung fortsetzen**). Mit **Untersuchung beenden** brechen Sie jederzeit ab.

### 🖨️ Druckerverwaltung
- 🔌 Unterstützung für **OctoPrint**, **Klipper/Moonraker**, **Bambu Lab** (MQTT), **Creality** (WebSocket), **FlashForge**, **Elegoo** (SDCP) und **PrusaLink**
- 📡 **Automatische Netzwerkerkennung**: Stellio scannt Ihr lokales Netzwerk (SSDP für Bambu Lab, UDP-Broadcast für Elegoo/Centauri/FlashForge, gezielte Abfrage für Klipper/OctoPrint/PrusaLink/Creality) und lässt Sie gefundene Drucker mit einem Klick hinzufügen
- 📡 Echtzeit-Überwachung (Temperaturen, Fortschritt, Kamera)
- 🖼️ **Laufender Druck auf der Karte**: Vorschaubild und Name der gedruckten Datei, sofern sie in der Bibliothek liegt (G-Code-Vorschaubild bei außerhalb von Stellio gestarteten Klipper/Moonraker-Drucken); die Druckbettgröße (X, Y, Z) wird pro Drucker angegeben und löst vor dem Senden eine Warnung aus, wenn das Teil zu groß ist
- 🔧 **Vorausschauende Wartung** mit markenspezifischer Aufgabenverfolgung und Empfehlungen (Bambu, Prusa, Creality usw.)
- 🔩 **Verschleißteile & Verbrauchsmaterial**: Bestand an Düsen, Druckplatten, Riemen … mit Warnungen, verknüpft mit Wartungsaufgaben (jede Wartung bucht ein Teil ab)
- ⏱️ Automatischer Druckstundenzähler
- 📤 Direktes Senden an den Slicer, mit einer Spulenauswahl, um das richtige Filament direkt im Sendedialog zuzuweisen, oder Upload zum Drucker
- 👀 **Schnellvorschau** (Gewicht, geschätzte Druckzeit) direkt im Sendedialog, vor der Bestätigung
- 🛡️ **Erweiterte Prüfung vor dem Druck**: warnt, wenn die zugewiesene Spule getrocknet werden sollte, wenn das Filament abrasiv ist (gehärtete Stahldüse empfohlen) oder wenn für diesen Drucker keine Kalibrierung existiert
- 🔁 **Drucken wie beim letzten Mal**: aus dem Verlauf öffnet ein Klick den Sendedialog erneut mit demselben Drucker, Profil und derselben Spule
- 🎛️ **Kalibrierungen**: Flow, Pressure Advance, Temperaturen … pro Filament und Drucker speichern, im Sendedialog wieder abrufbar
- 👥 **Leichter Kollaborationsmodus**: sehen Sie, ob ein anderes verbundenes Gerät bereits eine Datei ansieht, und eine Warnung verhindert, dass dieselbe Datei versehentlich zweimal an den Slicer gesendet wird
- 🛡️ **Plugin Administration und überwachte Instanzen**: eine Seite für Gastkonten und Rollen, Teams, Sitzungen, Audit-Protokoll und gekoppelte Instanzen. Eine Hauptinstanz kann eine andere **nach Annahme durch deren Besitzer** überwachen: Konten, Rollen und Berechtigungen werden dann von der Hauptinstanz verwaltet, lokale Inhalte bleiben standardmäßig privat und der Besitzer kann die Überwachung jederzeit verlassen. Eine nicht verbundene Instanz behält die volle Kontrolle.

### 🧵 Materialien: Filament & Harz
- **Harz-Inventar**: Die Seitenleisten-Kategorie heißt jetzt **Materialien** (Filament + Harz). Erfassen Sie Ihre Harzflaschen von Hand (Marke, Art, Farbe, Volumen, Rest, Preis, Lagerort), ziehen Sie den Verbrauch in ml ab und nutzen Sie dieselbe **„Nachzubestellen“**-Erinnerung wie beim Filament (Schwellenwert, manuelles Häkchen, Shop-Suchlinks, „bereits bestellt“) – auch im Dashboard-Widget. Seit 1.1.8 wählen Sie die **aktive Flasche** jedes Harzdruckers und das verbrauchte Harz wird am Druckende **automatisch abgezogen** (Menge aus der `.sl1`-Datei, sonst aus dem Modell geschätzt und so gekennzeichnet; ohne verlässliche Menge wird nichts abgezogen; jeder Abzug ist rückgängig machbar)
- 🏭 **Assistierte Produktion (1.1.8)**: Aus dem Menü einer Datei schlägt Stellio Drucker und Slicer-Profil vor, prüft Datei, Drucker und Verbrauchsmaterial und **wartet auf Ihre Bestätigung**, bevor es die Datei sendet (es startet keine Drucke aus der Ferne). Das Druckende wird vermerkt, und befolgte Empfehlungen samt Ergebnis korrigieren das Intelligence-Ranking.
- 🆕 **Außerdem in 1.1.9**: Bei **Ähnliche Teile** listet die Schaltfläche **Übersprungene Dateien** die Dateien, die der Index nicht lesen konnte (Vorschaubilder, Ursache — zu groß über 60 MB, leeres Netz, unlesbar, fehlt — und Lösung je Datei) mit **Erneut versuchen**; die **Druckerkarte** passt am PC / Server ohne Scrollen auf den Bildschirm und zeigt am Handy den Fortschritt vor den Temperaturen; im **Werkstattmodus** öffnet ein Tipp auf einen druckenden Drucker seine Karte (und das Layout wird im Hochformat der APK nicht mehr abgeschnitten); optionale **Fehlerursache**, wenn ein Druck als fehlgeschlagen markiert wird; aus den Einstellungen geöffnete Fenster (z. B. *Quelle hinzufügen*) erscheinen im Vordergrund; Benachrichtigungstexte folgen der App-Sprache; der Hinweis *Keine Kernel-Einschränkung* auf der Plugin-Seite entfällt.
- 🆕 **Außerdem in 1.2.0**: Die Spoolman-Adresse behält ihren Pfad (z. B. FilaMan mit dem Plugin *Spoolman API*: `http://host:port/spoolman`); bei deaktiviertem manuellen Inventar bietet der Wiegebereich kein manuelles Wiegen mehr an; die Abschnitte von *Meine Likes* / *Meine Kreationen* klappen bei der Rückkehr zur Seite wieder ein; das Dashboard-Widget *Zuletzt hinzugefügte Dateien* ordnet SMB- und entpackte Dateien nach Hinzufügedatum, *Letzte Downloads* aktualisiert sich selbst. Signierte Katalog-Plugins dürfen Python-Code enthalten (ohne vertrauenswürdige Signatur abgelehnt); erstes Beispiel **Nach Farbe trennen** (mehrfarbige 3MF → eine Platte pro Farbe).
- 🔗 **Spoolman**-Integration (Server zur Spulenverwaltung), mit automatischer Erkennung in Ihrem Netzwerk
- 🟠 **Bambu Lab AMS**-Unterstützung (Slot-Auslesung)
- 🟢 **Creality CFS**-Unterstützung
- 🐯 [**TigerTag**](https://tigersystem.io)-Integration (NFC/RFID-Spulenerkennung): melden Sie sich an, um Ihre TigerTag-Spulen im Inventar zu sehen, oder lassen Sie Stellio eine bestehende TigerTag-Studio-Sitzung automatisch übernehmen — schreibgeschützt, ändert Ihr TigerTag-Inventar nie
- ⚪ Manuelle Spulen
- 📉 Automatische Verbrauchsverfolgung beim Senden an den Slicer, mit Kompatibilitätsprüfung vor dem Druck (genug Material?)
- 🔔 **Warnung bei niedrigem Bestand** beim Start, mit Direktlink zum Nachkauf
- 🛒 **Spule nachkaufen**: Stellio bietet zuerst den Shop des Herstellers der Marke an (Arianeplast, Bambu Lab, Polymaker, eSUN, Sunlu …), danach allgemeine Shops – der Lagerbestand wird automatisch geprüft, sofern die Website das zulässt
- 💨 **Spulentrocknung**: Trocknungsprotokoll, Status (trocken / muss getrocknet werden) je nach Material, empfohlene Temperatur und Dauer sowie Erinnerungen in den Benachrichtigungen
- 📈 **Spulenübersicht**: Drucke, Gramm, Kosten und nicht erfasste Differenz im Datenblatt jeder Spule

### 📥 Download von Plattformen
- 🟠 **Printables** (GraphQL-API)
- 🟢 **MakerWorld** (zweistufiger Bambu-Lab-Login)
- 🔵 **Thingiverse** (via API-Schlüssel)
- 🟣 **Nexprint** (Modellbibliothek von Elegoo; Anmeldung mit E-Mail-Adresse und Passwort des Kontos, verschlüsselt gespeichert)
- 🔷 **Creality Cloud** und **Snapmaker Space** (Anmeldung in den Einstellungen, Zugangsdaten verschlüsselt gespeichert; die Google-Anmeldung wird nicht unterstützt)
- 📁 Direkter Download in Ihre konfigurierten Quellen
- 🆕 **Erkennung neuer Versionen**: Stellio prüft täglich, ob heruntergeladene Modelle (Printables, MakerWorld, Thingiverse) aktualisiert wurden
- 🛒 **Nützliche Links**: Shops, Hersteller, 3D-Modell-Seiten und Ressourcen in einklappbaren Abschnitten
- 🧲 **Browser-Erweiterung „An Stellio senden“** : Eine Browser-Erweiterung sendet die aktuell angezeigte Seite (Printables, MakerWorld, Thingiverse…) direkt an Stellio, ohne den Link zu kopieren. Download: [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/). Safari wird nicht unterstützt.

### 🧩 Erweiterte Werkzeuge
- 🧩 **Integrierte Plugins (1.1.7)**: BigPrint, Resin-Drucker, USB-Drucker, Timelapse, Dateiwerkzeuge (Konvertierung / 3MF-Zusammenführung), Plate Studio, Push-Benachrichtigungen, Webhooks, Wochenübersicht, MQTT und Obico sind jetzt mit Stellio ausgelieferte Plugins, die nur bei Aktivierung geladen werden (Reiter Plugins). Das Update von 1.1.6 ist unsichtbar: Genutztes wird automatisch mit unveränderten Einstellungen aktiviert; eine Neuinstallation startet schlank. Ebenfalls integriert: **Teilen & Sync**, **Spoolman**, ein Plugin je KI-Anbieter plus der **KI-Assistent** und **Stellio Pro** (Kunden, Angebote, Rechnungen, Aufträge, Buchhaltung, Stromtarif, Produktionsplanung, Materialbedarf, Teilelager) — jedes fügt seine Seiten und Schaltflächen nur hinzu, wenn es aktiviert ist. Ab 1.1.8 werden externe Plugins **vor der Installation geprüft**, Katalog und Plugins können **Ed25519-signiert** sein, und unter **Linux** beschränkt der Kernel Dateien und Netzwerk (unter Windows und macOS bleiben die Berechtigungen deklarativ).
- 🗂️ **Erweiterte Werkstatt (1.1.7)**: Werkzeuge in der Seitenleiste nach Kategorie (Besitzerkonto) — **Bibliothek** (automatische Organisation per Regeln, visueller 3D-Diff inkl. STEP, ähnliche Teile nach Form mit Vorschaubildern, Lizenzen mit Ablaufbenachrichtigungen, Teileblatt), **Druck** (Kompatibilität Modell ↔ Drucker, Prüfung vor dem Druck mit empfohlener Ausrichtung, G-Code-Archiv pro Druck), **Materialien** (Materialbedarf gegen Bestand), **Werkzeuge** (Mehrmodell-Platte mit Verschachtelung der echten Geometrie, Fertigungsassistent) und **Administration** (Aufgaben, Datenbank, Audit-Protokoll, Teams, Sitzungen). Jeder Eintrag lässt sich unter Einstellungen › Navigationselemente ausschalten.
- 🔑 **Öffentliche API & Webhooks**: Tokens mit begrenztem Umfang, `/api/v1`-Routen mit OpenAPI-Dokumentation, Python- und JavaScript-SDKs; signierte ausgehende Webhooks (HMAC-SHA256) mit Wiederholungen und Protokoll.
- 🤖 **MCP-Server (1.2.5)**: `tools/stellio_mcp.py` lässt einen MCP-Assistenten (Claude Desktop, Claude Code …) Ihre Dateien, Drucker, Aufgaben, Materialien, den Verlauf und Projekte über die öffentliche API abfragen. Standardmäßig nur lesend, ohne Abhängigkeiten. Einrichtung: Token in den Einstellungen erstellen, dann `python tools/stellio_mcp.py` mit `STELLIO_URL` und `STELLIO_TOKEN` eintragen (`STELLIO_MCP_WRITE=1` erlaubt Schreiben).
- 📝 **Markdown-Notizen pro Modell (1.2.5)**: Montageanleitung, empfohlene Einstellungen und Links im Teileblatt, mit Vorschau (Text stets maskiert). **Organisationsregeln** unterstützen jetzt NICHT, UND und ODER. `/api/files` akzeptiert optional `limit`, `offset` und `q` für sehr große Bibliotheken.
- ⚡ **Leistung (1.2.5)**: komprimierte Oberfläche (Hauptskript ≈1,5 MB → 350 KB), schnellere Dateiliste (≈35 % weniger Serverzeit bei 20.000 Dateien), leichtere Änderungsprüfung, abgestimmtes SQLite, Aktualisierungen pausieren bei verstecktem Tab. **1.2.6**: Erstanzeige seitenweise bei großen Bibliotheken; Notizen folgen umbenannten oder verschobenen Dateien. **1.2.9**: Dateiliste bei großen Bibliotheken ≈ 25–55 % schneller (gemessen bis 100.000 Dateien; Speicher unverändert), automatische Prüfung von Plugin-Vorschlägen, optionale Signatur von Programmen und Plugins (siehe `docs/SIGNING.md`). **1.3.0**: ab 30.000 Dateien wird das Raster der Bibliothek seitenweise geladen (erste Seite, dann mehr beim Scrollen; Sortierung und Suche durch den Server): gemessen in einem echten Browser mit 100.000 Dateien, 0,2 MB statt 66 MB übertragen (siehe `docs/LARGE-LIBRARIES.md`). **1.3.1**: „Alles“-Button wie die anderen, Favoriten-Stern allein, Filter in der Kopfzeile, Rückverfolgbarkeit / Verlauf / Bereits gedruckt / G-Code-Archive unter Verfolgung, Teilebestand per Liste mit dynamischen Feldern. Außerdem in 1.3.1: QR-Etiketten (Spulen, Teile), Browser-Erweiterung „An Stellio senden“ + MCP-Werkzeuge, Import von WooCommerce-/Shopify-Bestellungen, Slicer ohne Oberfläche (API, nicht mit echtem OrcaSlicer validiert) — siehe docs/INTEGRATIONS-1.3.1.md.
- 🧩 **Plugin vorschlagen (1.2.5)**: Seite *Plugins* der App und der Website mit Pflichtfeldern; der Vorschlag wird im offiziellen Plugin-Repository vorbereitet, gesendet wird erst nach Ihrer Bestätigung auf GitHub.
- 👥 **Teams & Sicherheit**: Rollen (Administrator, Manager, Bediener, einfacher Benutzer, Gast), Berechtigungen pro Ordner, Projekt und Drucker, gemeinsame Arbeitsbereiche, widerrufbare aktive Sitzungen, Anmeldeprotokoll, seitenweises Audit-Protokoll mit CSV-Export.
- 🧠 **Stellio Intelligence** (Statistik): empfohlenes Slicer-Profil je Material / Drucker und wahrscheinliche Fehlerursachen, gelernt aus Ihren bewerteten Drucken (Statistik, kein KI-Modell). Die Produktionsplanung erhält außerdem die Rentabilität pro Drucker und die menschliche Arbeitszeit.
- 🪶 **Riesige STL-Dateien**: Analyse im Datenstrom, vereinfachtes Vorschaubild und Viewer, an den freien Speicher angepasste Ladeschwelle und **Leichte Version erstellen** (vereinfachte Kopie neben dem Original, das nie verändert wird). Vorschaubilder großer Dateien werden in einem separaten Prozess gezeichnet, ein Absturz reißt die App nicht mehr mit.
- 🎨 **Automatisches Nesting** auf dem Druckbett (rectpack oder reale Silhouette via shapely)
- 🧩 **Zu 3MF zusammenführen**: Mehrere Modelle (STL, 3MF, OBJ …) auswählen, und Stellio erstellt daraus eine einzige 3MF-Datei — eine Platte, wenn alles passt, sonst eine Datei mit mehreren Platten (kompatibel mit Bambu Studio / OrcaSlicer; PrusaSlicer zeigt alle Teile zusammen). Dateiname und Ordner sind frei wählbar (auch Netzwerkfreigaben, Ordner anlegen möglich); danach fragt Stellio, ob die Originaldateien gelöscht oder behalten werden sollen.
- 🖌️ **Spulenfarbe an den Slicer**: Beim Senden werden Farbe und Material der gewählten Spule auf das in OrcaSlicer, Bambu Studio oder PrusaSlicer geladene Filamentprofil angewendet (ein importiertes, dem Drucker zugeordnetes Filamentprofil ist nötig; beim Sammelversand nur, wenn alle Spulen gleich sind).
- 🔧 **Mesh-Reparatur** (trimesh + pymeshfix) mit **Vorher/Nachher-Vergleich** (Wasserdichtheit, Dreiecke, Eckpunkte, Größe)
- 🔄 **Formatkonverter** (STL ↔ 3MF ↔ OBJ)
- 🖋️ **SVG-Bibliothek (1.3.7)**: Mit installiertem und aktiviertem Plugin **SVG to 3D** erscheinen die `.svg`-Dateien Ihrer Quellen (Ordner, Netzwerkfreigaben, einzelne Dateien) in einer **eigenen SVG-Bibliothek** — nie mit Ihren 3D-Modellen vermischt — nur sichtbar, wenn mindestens eine SVG existiert. Vorschau-Raster, Suche, Filter nach Ordner / Tag / Favoriten, Tags, Umbenennen, Löschen (in den Papierkorb) und **In SVG to 3D öffnen**.
- 🧩 **Plugin SVG to 3D** (Katalog, `svg-print`): verwandelt eine SVG-Zeichnung in eine druckbare STL- oder 3MF-Datei (Extrusion, Platte mit Relief, Schablone). Das Teil behält die SVG-Größe, Sie wählen nur Dicke und Zielordner und können die SVG direkt aus der SVG-Bibliothek wählen.
- 📏 **BigPrint (Werkzeuge)**: Modell auf Originalgröße skalieren (z. B. 1,8 m); es wird in bettgroße Teile zerlegt, ausgehöhlt, mit Stiften versehen und nummeriert – mit explodierter 3D-Vorschau und Filament-/Kostenschätzung; speichert STL-Teile, ein 3MF-Projekt und einen Bericht in einem lokalen oder Netzwerkordner. Basiert auf der Open-Source-Engine [bigprint](https://github.com/PooterTF/bigprint) (AGPL-3.0).
- 📅 **Produktionsplanung** (Menü **Druck**): voraussichtliches Ende je Drucker, verfügbare Kapazität gegenüber geforderter Last, Warnungen bei Überlastung und absehbarer Verspätung, Termintreue.
- 🧬 **Druck-Rückverfolgbarkeit** (Menü **Druck**): jeder Druck mit genauer Modellversion und Slicer-Profil verknüpft, beste Kombination je Modell.
- 🛡️ **Integritätsprüfung** (beschädigte/fehlende Dateien)
- 💰 **Druckkostenberechnung**: Material, Strom, Maschinenverschleiß (pro Stunde), Fixkosten, Marge in % und Stückzahl — Stückpreis und Gesamtpreis auf den Cent genau
- 🏷️ **Aufschlag & Verkaufspreis**: Standardaufschlag (%) einmal unter Einstellungen → Druckpreise festlegen; der Verlauf zeigt den Verkaufspreis (Kosten + Aufschlag) neben den Kosten, die Statistiken nutzen weiterhin die tatsächlichen Kosten
- 🧾 **PDF-Angebote**: aus der Kostenberechnung erzeugt, mit anpassbarem Kunden, Bezeichnung und Notizen; konfigurierbarer Angebotskopf (Name/Firma, Logo, Adresse, Telefon, E-Mail, Website, Steuernummer) und rechtliche Hinweise in der Fußzeile
- 🗃️ **Angebotsverlauf**: Jedes erzeugte Angebot wird aufbewahrt (PDF-Kopie) und kann über das Widget „Angebote“ im Dashboard durchsucht, erneut heruntergeladen und gelöscht werden
- 🌱 **Umweltschätzung**: CO₂-Fußabdruck Ihrer Drucke (Material + Strom)
- 📸 **Foto-Galerie der Drucke** (erfolgreich/fehlgeschlagen)
- 🕒 **Verlauf** mit Erfolgs-/Fehlerbewertung (fließt in die KI ein), Schaltflächen **„Datei anzeigen“** und **„Erneut drucken“** in jeder Zeile (mit Erkennung verschobener/gelöschter Dateien) sowie Filtern nach Plattform, Ergebnis (erfolgreich/fehlgeschlagen/teilweise/nicht bewertet) und Zeitraum

### 📈 Berichte & Zuverlässigkeit
- 🧮 **Druckzuverlässigkeit**: Erfolgsquote und Fehlerkosten, geordnet nach Slicer-Profil, Material, Drucker oder Spule
- 🗓️ **Monatsbericht**: Drucke, Erfolgsquote, Filament, Kosten, Fehler und CO₂ des Monats im Vergleich zum Vormonat, als PDF exportierbar

### 🔔 Benachrichtigungen
- 🪟 **Native Windows-Benachrichtigungen**
- 🌐 **Browser-Benachrichtigungen**, aktivierbar für den Zugriff über Raspberry Pi oder Mobilgerät
- 📖 **Dokumentation** : [stellio-app.com/docs](https://stellio-app.com/docs/)
- 📣 **Push-Benachrichtigungen** (ntfy, Telegram, Discord oder Webhook): Druckende und Fehler werden auch bei geschlossenem Fenster erkannt, dazu Wartungs- und Bestandswarnungen

### 🌐 Fern- und mobiler Zugriff
- 📱 **QR-Code** für den mobilen Zugriff auf Ihre Bibliothek (installierbare PWA)
- 📲 **Android-Begleit-App**: ein eigener QR-Code ermöglicht den Download und die Installation der Stellio-Begleit-APK direkt aus den Einstellungen für den mobilen Zugriff, mit der Möglichkeit, Fotos direkt von einem Druck aus aufzunehmen
- 🌍 **Fernzugriff** via Cloudflare Tunnel (kostenlos, zufällige oder feste URL) oder **eigene Adresse** (Domainname, DynDNS, VPN, Tailscale …), um Cloudflare zu umgehen, mit Rückkehr zu Cloudflare per Klick
- 🔗 Temporäre **Freigabelinks** (24 Std., einmalige Nutzung)

### 👥 Konten & Multi-Instanz
- 🔐 **Lokale Konten** mit Wiederherstellungscode und Geheimfrage: 100 % lokales Zurücksetzen des Passworts, ohne E-Mail oder Internet
- 🙋 **Sitzungsbestätigung**: Öffnet sich die App mit einer gespeicherten Sitzung, bittet Stellio um Bestätigung des Kontos (Ja / Nein); auf dem Handy werden die Zugangsdaten beim Zurückkehren in die App nicht erneut abgefragt, solange die Sitzung gültig ist
- 👤 **Gastkonten mit Lesezugriff**: teilen Sie Bibliothek, Drucker und Bestand ohne jedes Risiko
- 🔄 **Stellio-Instanzen**: andere Installationen im lokalen Netzwerk werden automatisch erkannt und mit einem Klick hinzugefügt (Sie müssen nur deren lokalen Schlüssel eingeben)
- 📨 **Datei an eine andere Instanz senden**: Zielordner auf der Zielinstanz wählbar, die empfangene Datei erscheint sofort in deren Bibliothek
- ✅ **Instanzstatus-Widget** im Dashboard (grünes Häkchen oder rotes Kreuz für jede gespeicherte Instanz)

### 🎨 Anpassung
- 🌓 Themes: Dunkel / Hell / System
- 🎨 Marken-Themes: Stellio, Bambu, Prusa, Voron, Creality
- 🎯 Individuelle Akzentfarbe
- 🌍 **8 Sprachen**: FR, EN, DE, ES, IT, PT, JA, ZH
- 🧲 Navigation per Drag & Drop neu anordnen
- ↩️ **Einstellungen rückgängig machen**: die zuletzt vorgenommene Konfigurationsänderung zurücknehmen

### 💾 Backup & Updates
- 📦 Vollständiger Backup-Export/-Import (.zip)
- 🔄 Automatische Updates von GitHub (`.zip`-Patch — gleicher Mechanismus unter Windows und Raspberry Pi/Linux)
- 🧰 **Modulprüfung**: Beim ersten Start jeder Version werden fehlende Module (PDF-Angebote, Tabellenimport, Benachrichtigungen …) automatisch heruntergeladen
- 🔁 Zuverlässiger Neustart nach einem Update oder nach dem Aktivieren des Debug-Modus, unter Windows und Raspberry Pi/Linux
- 📋 Export des Diagnoseprotokolls (Geheimnisse maskiert)
- 💬 **Vorschläge und Fehlermeldungen direkt aus der App**: Sende einen Vorschlag oder einen Fehler, ohne Stellio zu verlassen — es wird ein GitHub-Issue für dich erstellt (anonym, über eine dedizierte GitHub-App), mit Link zum Issue und einem Badge „Neue Antwort“, sobald du eine Antwort erhältst

---

## 🖼️ Screenshots

| | |
|---|---|
| ![Anpassbares Dashboard](../../images/dashboard.png) *Anpassbares Dashboard* | ![Bibliothek mit Tags und Favoriten](../../images/library-tags.png) *Bibliothek mit Tags und Favoriten* |
| ![Dateidetails: Gewicht, Druckzeit und Kosten](../../images/file-details.png) *Dateidetails: Gewicht, Druckzeit und Kosten* | ![Befehlspalette (Strg+K)](../../images/command-palette.png) *Befehlspalette (Strg+K)* |
| ![Projekte / Baugruppen](../../images/projects.png) *Projekte / Baugruppen* | ![Filament-Inventar](../../images/filament-inventory.png) *Filament-Inventar* |
| ![Bibliotheksstatistiken](../../images/statistics.png) *Bibliotheksstatistiken* | ![Druckpreise: Strom, Verschleiß, Aufschlag](../../images/print-pricing.png) *Druckpreise: Strom, Verschleiß, Aufschlag* |
| ![Bibliothek mit Vorschaubildern](../../images/library.png) *Bibliothek mit Vorschaubildern* | ![Drucker-Überwachung](../../images/monitoring.png) *Drucker-Überwachung* |
| ![KI-Profilempfehlung](../../images/slicer.png) *KI-Profilempfehlung* | ![Automatisches Nesting](../../images/nesting.png) *Automatisches Nesting* |
| ![Doppelte erkennen](../../images/duplicates.png) *Doppelte erkennen* | ![Erweiterte Filter](../../images/filters.png) *Erweiterte Filter* |
| ![BigPrint: in Originalgröße vergrößern und in Teile zerlegen](../wiki/images/de/bigprint.png) *BigPrint: in Originalgröße vergrößern und in Teile zerlegen* | ![BigPrint: Explosionsansicht, Filament und Teileliste](../wiki/images/de/bigprint-result.png) *BigPrint: Explosionsansicht, Filament und Teileliste* |
| ![Produktionsplanung: Enddaten je Drucker, Kapazität und Warnungen](../wiki/images/de/planning.png) *Produktionsplanung: Enddaten je Drucker, Kapazität und Warnungen* | |
| ![Rückverfolgbarkeit: beste Kombination aus Version und Profil je Modell](../wiki/images/de/trace.png) *Rückverfolgbarkeit: beste Kombination aus Version und Profil je Modell* | ![Modellversionen: Erfolgsquote je Version und Profil](../wiki/images/de/trace_versions.png) *Modellversionen: Erfolgsquote je Version und Profil* |

---

## 🚀 Installation

### 🪟 Windows (empfohlen)

1. Laden Sie den neuesten Installer von [Releases](https://github.com/stellio-app/stellio/releases) herunter
2. Führen Sie `Stellio-Setup-<version>.exe` aus
3. Fertig! 🎉

> 💼 **Portable Version (ohne Installation)**: Laden Sie `Stellio-v<Version>-portable-win64.zip` aus den Releases herunter, entpacken Sie sie beliebig (Festplatte, USB-Stick) und starten Sie `Stellio.exe`. Ihre Daten bleiben im Ordner `data` neben der Programmdatei (die Datei `portable.flag` beibehalten).

### 🍎 macOS

1. Laden Sie von den [Releases](https://github.com/stellio-app/stellio/releases) die zu Ihrem Mac passende `.dmg` herunter: `Stellio-v<version>-macOS-arm64.dmg` (Apple Silicon: M1, M2, M3 …) oder `Stellio-v<version>-macOS-x86_64.dmg` (Intel).
2. Öffnen Sie die `.dmg` und ziehen Sie **Stellio** in **Programme**.
3. Erster Start: Rechtsklick (oder Ctrl+Klick) auf **Stellio → Öffnen**, dann bestätigen. 🎉

> ⚠️ Die macOS-Builds sind **noch nicht notarisiert**; Gatekeeper zeigt beim ersten Start eine Warnung (Rechtsklick → Öffnen umgeht sie). Zu jeder Datei gibt es eine `.sha256`-Prüfsumme zum Nachprüfen.
>
> 💡 **Leeres Fenster?** Port 5000 ist oft vom macOS-„AirPlay-Empfänger“ belegt: Stellio wählt dann automatisch einen anderen freien Port (5001–5030). Ihre Daten liegen in `~/.stellio`.

### 🐧 Raspberry Pi / Linux

Läuft im **Headless-Server-Modus** (ohne grafische Oberfläche): Stellio läuft im Hintergrund und wird über einen Browser bedient, entweder auf dem Pi selbst oder von jedem Gerät im lokalen Netzwerk.

**Voraussetzungen**: Raspberry Pi 4 oder 5 empfohlen, **64-Bit** Raspberry Pi OS.

```bash
curl -O https://raw.githubusercontent.com/stellio-app/stellio/main/install-pi.sh
chmod +x install-pi.sh
./install-pi.sh
```

Das Skript installiert automatisch:
- Systemabhängigkeiten (`ffmpeg`, `unrar`, 3D-Rendering-Bibliotheken)
- eine dedizierte Python-Virtual-Environment
- einen **systemd-Dienst** (`stellio.service`), der Stellio beim Booten startet und bei einem Absturz automatisch neu startet

Nach der Installation ist Stellio unter `http://<pi-ip>:5000` erreichbar.

```bash
sudo systemctl status stellio     # Dienststatus
sudo systemctl restart stellio    # Neustart
sudo journalctl -u stellio -f     # Logs live verfolgen
```

> 💡 **Gleiche Updates wie unter Windows**: Der mit jedem Release veröffentlichte `.zip`-Patch ist auf beiden Plattformen identisch (reiner Quellcode, nichts Kompiliertes). Stellio erkennt und wendet ihn automatisch an und startet den Dienst danach neu — keine manuelle Neuinstallation nötig.
>
> 🎥 Gleiche Funktionen wie die Windows-Version, außer dem nativen Desktop-Fenster (ersetzt durch Browserzugriff) und der lokalen Ollama-KI, die ein einigermaßen leistungsfähiges Modell benötigt, um auf einem Pi gut zu laufen — weisen Sie `ollama_url` bei Bedarf in den Einstellungen auf einen entfernten Ollama-Server.

### 🖥️ Proxmox VE (LXC-Container mit einem Befehl)

Auf einem **Proxmox-VE**-Server erstellt und konfiguriert ein Skript den gesamten Container für Sie. Öffnen Sie die **Shell des Proxmox-Hosts** (Datacenter → Ihr Node → Shell) und fügen Sie ein:

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/stellio-app/stellio/main/stellio-lxc.sh)"
```

Das Skript bietet Standard- oder erweiterte Einstellungen (CTID, Kerne, RAM, Festplatte, Bridge, VLAN, DHCP oder feste IP, Speicher, einzubindender Host-Ordner) und anschließend:
- erstellt einen **unprivilegierten Debian-12**-Container (standardmäßig 2 Kerne, 2 GB RAM, 32 GB Festplatte, Start beim Booten);
- installiert darin Stellio mit `install-pi.sh` (Abhängigkeiten, Python-Umgebung, **systemd-Dienst**);
- zeigt die Zugriffsadresse `http://<Container-IP>:5000` und das erzeugte Root-Passwort an.

> 🔒 **Quellen**: In diesem Container ist das Hinzufügen **lokaler Ordner und Dateien in Stellio ausgeblendet**; angeboten werden nur die Netzwerkquellen **SMB** und **NFS**. Wenn Sie einen Host-Ordner mit `var_mount=/host/pfad:/mnt/modelle` einbinden, ist zusätzlich „Lokaler Ordner“ erlaubt. Die Einstellung steht in `/etc/systemd/system/stellio.service.d/sources.conf` (Variable `STELLIO_ALLOWED_SOURCE_TYPES`).

```bash
pct exec <CTID> -- update-stellio                 # Stellio aktualisieren (vom Proxmox-Host aus)
pct exec <CTID> -- journalctl -u stellio -f       # Protokolle verfolgen
```

Nicht-interaktiver Modus: Alle Optionen lassen sich über Umgebungsvariablen setzen, z. B. `var_mode=default var_cpu=4 var_ram=4096 var_disk=16 var_ip=192.168.1.50/24 var_gw=192.168.1.1` (vollständige Liste am Anfang des Skripts).

💾 **Speicherauswahl**: Wählen Sie im ersten Menü „Standardeinstellungen + Speicherauswahl“ (oder `var_choose_storage=1`), um festzulegen, wo die Container-Disk (`var_storage`, z. B. `local-zfs`) und die Vorlagen (`var_template_storage`, z. B. `local`) liegen. Das Skript prüft, ob der Speicher existiert und genug Platz frei ist.

🌍 **Sprache**: Die Texte des Skripts folgen der Proxmox-Sprache (fr, en, de, es, pt, it, zh, ja); mit `var_lang=de` erzwingen (Standard Englisch).

### 🐳 Docker / Docker Compose

Das Repository enthält ein `Dockerfile` und eine `docker-compose.yml`: Stellio läuft im **Servermodus** auf jedem Docker-Rechner (PC, NAS, VPS, 64-Bit-Raspberry-Pi), ohne Python zu installieren.

```bash
git clone https://github.com/stellio-app/stellio.git && cd stellio
docker compose up -d            # öffnen http://localhost:5000
docker compose logs -f          # Logs
docker compose up -d --build    # nach einem git pull aktualisieren
```

- **Daten** (Datenbank, Vorschaubilder, Einstellungen): Volume `stellio-data` (`/data`) — das sollten Sie sichern.
- **Ihre 3D-Dateien**: Der Ordner `./library` wird nach `/library` eingebunden; fügen Sie `/library` in Stellio als Quelle hinzu. Eine auf dem Host bereits eingebundene Netzwerkfreigabe (SMB/NFS) binden Sie genauso ein, z. B. `- /mnt/nas/modelle:/nas`.
- **Health-Check** auf `/api/ping`: `docker ps` zeigt `healthy`, sobald Stellio antwortet.
- Port: mit `STELLIO_PORT` (und der Zeile `ports:`) ändern. Der Container läuft nicht als root.

### 🧰 Besonderheiten der Server-Edition (Raspberry Pi / Linux)

> Die Windows-Version ist nicht betroffen: Diese Funktionen erscheinen nur auf Raspberry Pi, VM, LXC, Docker und Linux.

- 🧱 **In 1.1.7 nur Server-Edition**: externe Push-Benachrichtigungen, periodische Zusammenfassung, MQTT / Home Assistant, ausgehende Webhooks, öffentliche API, Synchronisierung zwischen Instanzen und mobiler Zugriff sind unter Windows ausgeblendet und deaktiviert.
- ☁️ **Online-KI (optional)**: Statt Ollama können Sie Claude (Anthropic), ChatGPT (OpenAI) oder Gemini (Google) mit Ihrem eigenen API-Schlüssel nutzen (Einstellungen → Künstliche Intelligenz). Der Schlüssel wird auf dem Server verschlüsselt und nie an den Browser zurückgesendet; Ollama bleibt die Standardwahl, 100 % lokal. Die Anfragen (Dateinamen, Tags, Beschreibungen, S.O.S-Print-Fotos) gehen an den gewählten Anbieter und werden über Ihren Schlüssel abgerechnet.
- 📥 **Slicer-Profile**: Stellio sieht die Slicer auf Ihrem PC nicht und verbindet sich nicht mit den Slicer-Clouds (Orca Cloud, Bambu Cloud …). Exportieren Sie Ihre Profile im Slicer (OrcaSlicer: Datei → Exportieren → Preset-Bundle exportieren) und importieren Sie sie unter Einstellungen → Meine Slicer-Profile; für Orca Cloud können Sie auch das „Copy raw JSON“ eines Profils einfügen. Ein **überwachter Profilordner**, den Stellio automatisch neu einliest, ist ebenfalls möglich (Syncthing, Netzwerkfreigabe, scp …).
- 🐯 [**TigerTag**](https://tigersystem.io): offizielle Anmeldung mit E-Mail und Passwort unter Einstellungen → Filamentinventar → TigerTag (Ihr Passwort wird nicht gespeichert, nur ein verschlüsseltes Sitzungstoken). Konto mit Google erstellt? Legen Sie zuerst über „Passwort vergessen“ in der TigerTag-App ein Passwort fest. Ausweichmethode: den Datenordner von TigerTag Studio auf den Server kopieren (Windows: Ordner „TigerTag …“ in `%APPDATA%`, mindestens `Local Storage` und `IndexedDB`) und seinen Pfad angeben.

### Unterstützte Slicer

Stellio erkennt automatisch:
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

### Unterstützte Drucker

| Marke | Modelle | Verbindung & Funktionen |
|---|---|---|
| **Bambu Lab** | X1 / X1C / X1E · X2D · P1P / P1S · P2S · A1 / A1 mini · H2D / H2S / H2C | MQTT (LAN + Cloud): Echtzeit-Überwachung, AMS, Kamera, SSDP-Erkennung |
| **Prusa** | MK4 · MK3.9 · MK3.5 · MINI+ · XL · CORE One | PrusaLink (HTTP): Überwachung, Upload, Kamera |
| **Creality** | K1- / K2-Serie · Ender-3 V3 · Hi | WebSocket: Überwachung, CFS, UDP-Erkennung |
| **Elegoo** | Centauri Carbon 1 und 2 · Resin-Serien Saturn / Mars | SDCP über WebSocket: Überwachung, UDP-Erkennung |
| **FlashForge** | Adventurer 5M / 5M Pro · AD5X | Proprietäre API: Überwachung, UDP-Erkennung |
| **Klipper / Moonraker** | Jede Maschine mit Klipper (Voron, Snapmaker U1…) | HTTP: Überwachung, Upload, Kamera, exakte Druckstunden |
| **OctoPrint** | Jeder über OctoPrint gesteuerte Drucker | HTTP: Überwachung, Upload, Kamera |
| **Duet / RepRapFirmware** | Jedes Duet-2/3-Board | HTTP: Überwachung, Upload |
| **Repetier-Server** | Jeder von Repetier-Server verwaltete Drucker | HTTP: Überwachung, Upload |
| **Harz** | Formlabs (Web-API) · Anycubic Photon WLAN · Chitubox / Phrozen / Uniformation (SDCP) | Nur Überwachung · Wartung (FEP, Tank, LCD …) |
| **USB-Drucker** | Marlin, Prusa, Creality, Klipper-Boards… am Stellio-PC angeschlossen | Erkennung serieller Ports (der Port wird nie geöffnet): angesteckt / fehlt, ohne Status oder Temperaturen |

> Die aufgeführten Modelle sind diejenigen, die im Formular „Drucker hinzufügen“ von Stellio angeboten werden. Andere Modelle mit demselben Protokoll funktionieren meist ebenfalls, wurden aber nicht alle getestet — [sagen Sie uns auf GitHub](https://github.com/stellio-app/stellio/issues) Bescheid, ob Ihr Drucker funktioniert.

---

## 🛠️ Technologie

| Komponente | Technologie |
|---|---|
| Backend | Python 3.8+, Flask, Waitress |
| Frontend | HTML5, CSS3, reines JavaScript |
| Datenbank | SQLite (WAL-Modus) |
| Desktop | pywebview (Windows, macOS) / Headless-Browser-Modus (Raspberry Pi, Linux) |
| 3D-Rendering | PyRender, numpy-CPU-Rasterizer, Three.js |
| Mesh & Nesting | trimesh, pymeshfix, shapely, rectpack |
| KI | Ollama (lokal) |
| Netzwerk | paho-mqtt, smbclient, requests |
| Verschlüsselung | cryptography (AES, zufälliger IV pro Aufruf) |
| Archive | zipfile, rarfile, py7zr, tarfile |

---

## 📖 Dokumentation

### Tastenkürzel

| Kürzel | Aktion |
|---|---|
| `Strg+K` | Befehlspalette |
| `Strg+F` | Suche |
| `Strg+N` | Neuer Download |
| `Strg+,` | Einstellungen |
| `Strg+Z` | Letzte Löschung rückgängig machen (5-Minuten-Papierkorb) |
| `Alt+1-8` | Schnellnavigation |
| `Umschalt+Klick` | Dateibereich auswählen |
| `↑ ↓ ← →` + `Enter` | In der Bibliothek navigieren und Dateien öffnen |
| `F` | Favoriten umschalten |
| `T` | Tag-Manager |
| `?` | Hilfe zu Tastenkürzeln |
| `Esc` | Modal schließen / Suche leeren |

### Projektstruktur

```
stellio/
├── main.py             # Flask- + Desktop-Backend
├── interface/              # index.html, script.js, style.css (UI)
├── packaging/              # launcher.py, installer (.iss), macOS entitlements
├── release-notes/          # notes.txt (release text, replaced at each release)
├── tests/  tools/          # pytest tests, maintenance tools (incl. stellio_manager.bat)
├── check_deps.py       # Selbstheilende Abhängigkeitsprüfung
├── modules/            # Kernmodule, aus main.py ausgelagert (print_session, share_link, plugin_host, print_events…)
├── bundled_plugins/    # Integrierte Plugins (BigPrint, MQTT, Webhooks, Timelapse…), nur bei Aktivierung geladen
├── worker.py           # Ungenutztes 3MF-Worker-Gerüst (Platzhalter)
├── assets/             # Logos, Icons
├── languages/          # Übersetzungsdateien (JSON)
├── apk/                # Paket der Android-Begleit-App
├── docs/               # Dokumentation, Datenschutzrichtlinie, übersetzte READMEs
├── requirements.txt    # Python-Abhängigkeiten
├── install-pi.sh       # Installationsskript für Raspberry Pi / Linux (systemd-Dienst)
├── Dockerfile, docker-compose.yml # Docker-Image und Compose-Datei (Servermodus)
└── stellio-lxc.sh      # LXC-Installationsskript für Proxmox VE
```

Eine Idee? [Erstellen Sie ein Issue](https://github.com/stellio-app/stellio/issues)!

---

## 🤝 Mitwirken


Beiträge sind willkommen! 🎉

1. **Forken** Sie das Projekt
2. Erstellen Sie Ihren Branch (`git checkout -b feature/TollesFeature`)
3. Committen Sie Ihre Änderungen (`git commit -m 'TollesFeature hinzugefügt'`)
4. Pushen Sie den Branch (`git push origin feature/TollesFeature`)
5. Öffnen Sie einen **Pull Request**

### Richtlinien
- Halten Sie sich an den bestehenden Code-Stil
- Fügen Sie Kommentare auf Französisch oder Englisch hinzu
- Testen Sie Ihre Änderungen nach Möglichkeit unter Windows
- Aktualisieren Sie bei Bedarf die Dokumentation

### Einen Fehler melden

Am einfachsten direkt aus der App: Öffne **Vorschläge & Fehler** in der Seitenleiste und beschreibe das Problem — es wird für dich als GitHub-Issue gesendet. Du kannst auch selbst ein Issue auf GitHub erstellen.

Nutzen Sie die Bug-Report-Vorlage und geben Sie an:
- Stellio-Version
- Betriebssystem
- Schritte zur Reproduktion
- Fehlerprotokolle (exportierbar über Einstellungen → Diagnose)

---

## 📜 Lizenz

Dieses Projekt steht unter der **GNU Affero General Public License v3.0** — siehe die Datei [LICENSE](../../LICENSE) für Details.

> 💡 **Kurz gesagt**: Sie dürfen diese Software frei kopieren, verändern und weitergeben. Wenn Sie Stellio verändern oder damit einen netzwerkbasierten Dienst anbieten, müssen Sie den vollständigen Quellcode unter derselben AGPLv3-Lizenz veröffentlichen.

---

## 🔒 Datenschutz

Stellio ist local-first: Ihre Daten bleiben auf Ihrem Gerät, standardmäßig wird nichts an externe Server gesendet oder gesammelt. Details finden Sie in unserer [Datenschutzrichtlinie](../privacy/PRIVACY.md). Einzige Ausnahme, nur wenn Sie sie selbst aktivieren: Die Online-KI (Claude, ChatGPT, Gemini) der Server-Edition sendet Ihre KI-Anfragen an den gewählten Anbieter.

---

## 🛡️ Sicherheit

Stellio verlangt eine Anmeldung für die gesamte API, schützt jeden Schreibzugriff mit einem CSRF-Token, begrenzt wiederholte Anmelde- und Wiederherstellungsversuche und installiert nur Plugins, die mit einem vertrauenswürdigen Ed25519-Schlüssel signiert sind (nach automatischer Code-Prüfung).

- **Netzwerkzugriff**: Unter Windows und macOS lauscht eine neue Installation nur auf dem Computer selbst; mit *Einstellungen › Start › Zugriff aus dem lokalen Netzwerk* lässt sie sich für ein Telefon oder ein anderes Gerät öffnen (bestehende Installationen behalten die Freigabe). Die Server-Edition (Linux, Raspberry Pi, Docker) lauscht auf allen Schnittstellen; hinter einem Reverse-Proxy `STELLIO_BIND=127.0.0.1` setzen.
- **Strenge Browser-Richtlinie** (optional): `STELLIO_CSP_STRICT=1` beschränkt Bilder, Verbindungen und Medien auf die App (externe `http://`-Geräte wie Drucker im lokalen Netzwerk erreicht der Browser dann nicht mehr direkt).
- **Plugin-Signaturschlüssel**: Ein kompromittierter Schlüssel kann mit `STELLIO_PLUGIN_REVOKED_KEYS` oder `plugins/revoked_keys.json` widerrufen werden.

Details, bekannte Grenzen und Meldung von Schwachstellen: [docs/SECURITY.md](../SECURITY.md).

---

## 🔏 Code-Signing-Richtlinie

Der unter [Releases](https://github.com/stellio-app/stellio/releases) veröffentlichte Windows-Installer und das Linux-AppImage sind **noch nicht code-signiert**, daher kann Windows SmartScreen eine Warnung anzeigen. Die macOS-Builds sind nicht notarisiert. Jede Release-Datei wird mit einer SHA-256-Prüfsumme (`.sha256`) veröffentlicht, die Sie überprüfen können; der integrierte Updater prüft sie vor der Installation. Den aktuellen Stand, die Überprüfung eines Downloads und unsere Signaturpläne finden Sie in [CODE_SIGNING_POLICY.md](../../CODE_SIGNING_POLICY.md).

---

## 🤝 Partnerschaft

<p align="center">
  <a href="https://tigersystem.io"><img src="../../images/tigertag-logo.png" alt="TigerTag" width="240"></a>
</p>

Stellio ist Integrationspartner von [**TigerTag**](https://tigersystem.io), dem NFC/RFID-System zur Filamenterkennung: Ihre Spulen erscheinen direkt im Filament-Inventar von Stellio.

- 🌐 [Offizielle Website](https://tigersystem.io) — [tigertag.io](https://tigertag.io)
- 🖥️ [Studio Manager (Desktop-App)](https://github.com/TigerTag-Project/TigerTag-Studio-Manager)
- 📘 [RFID-Leitfaden & Dokumentation](https://github.com/TigerTag-Project/TigerTag-RFID-Guide)
- 📱 [iOS-App](https://apps.apple.com/fr/app/tigertag-rfid-connect/id6745437963)

---

## 🙏 Danksagungen

- [Ollama](https://ollama.com/) für lokale KI
- [Flask](https://flask.palletsprojects.com/) für das Backend
- [Three.js](https://threejs.org/) für 3D-Rendering im Web
- [trimesh](https://github.com/mikedh/trimesh) für die Mesh-Verarbeitung
- [Spoolman](https://github.com/Donkie/Spoolman) für die Verwaltung von Filamentspulen
- [TigerTag](https://tigersystem.io) für die NFC/RFID-Filamenterkennung
- [Open Filament Database](https://openfilamentdatabase.org) (Open Filament Collective) für den Filamentkatalog (MIT-Lizenz)
- [bigprint](https://github.com/PooterTF/bigprint) von Michael Christopher Stone (PooterTF) für das BigPrint-Werkzeug (Modellzerlegung in Originalgröße, AGPL-3.0)
- [OpenPrintTag](https://specs.openprinttag.org/) für den NFC-Standard für Filamentspulen (Prusa Research, MIT-Lizenz)
- Der Maker-Community für Feedback und Vorschläge
- Allen Mitwirkenden ❤️

---

## 📞 Kontakt & Support

- 🐛 **Fehler melden**: [GitHub Issues](https://github.com/stellio-app/stellio/issues) oder direkt in der App (**Vorschläge & Fehler**)
- 💡 **Funktionswunsch**: [GitHub Discussions](https://github.com/stellio-app/stellio/discussions)
- 📧 **E-Mail**: contact@stellio-app.com
- 🌐 **Website**: [stellio-app.com](https://stellio-app.com)
- 🧩 **Plugins**: [stellio-app/stellio-plugins](https://github.com/stellio-app/stellio-plugins) (offizieller Katalog, eigenes Plugin per Pull Request hinzufügen)
- 💬 **Discord**: [Der Discord-Community beitreten](https://discord.gg/ySxpHvS6bd)

---

## ⭐ Projekt unterstützen

Wenn Ihnen Stellio nützlich ist, können Sie:
- ihm einen **Stern** ⭐ auf GitHub geben
- das Projekt in Ihrem Umfeld teilen
- [Code beitragen](#-mitwirken) oder Übersetzungen liefern
- Fehler melden, um die App zu verbessern
- Die Entwicklung mit einer kleinen Spende auf Ko-fi unterstützen ☕

<p align="center">
  <a href="https://ko-fi.com/E6J828RYVD">
    <img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Stellio auf Ko-fi unterstützen">
  </a>
</p>

---

<p align="center"><strong>Mit ❤️ für die Maker-Community gemacht</strong></p>

<p align="center">
  <a href="https://github.com/stellio-app/stellio">⭐ Repo mit Stern versehen</a> •
  <a href="https://github.com/stellio-app/stellio/issues">🐛 Fehler melden</a> •
  <a href="https://github.com/stellio-app/stellio/discussions">💡 Funktion vorschlagen</a> •
  <a href="https://discord.gg/ySxpHvS6bd">💬 Discord beitreten</a>
</p>
