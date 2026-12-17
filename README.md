# ◈ Tarn · Offline

**Vollständig lokale Dokumenten-Anonymisierung und -Schwärzung im Browser – als eine einzige Offline-HTML-Datei (`Tarn-Offline.html`), ohne Server, ohne Cloud und ohne Installation.**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-076858.svg)](./LICENSE)
[![Offline: 100% Lokal](https://img.shields.io/badge/Offline-100%25%20im%20Browser-19584d.svg)](#wie-es-funktioniert)

> **Direkt-Download der fertigen Einzeldatei (`~143 MiB`):**  
> 👉 **[`Tarn-Offline.html` aus den GitHub Releases herunterladen](../../releases/latest/download/Tarn-Offline.html)**  
> *(Herunterladen → per Doppelklick in Chrome, Edge, Firefox oder Safari öffnen → sofort offline nutzbar.)*

---

## Was ist Tarn · Offline?

**Tarn · Offline** verpackt ein spezialisiertes deutsches KI-Sprachmodell zur Erkennung personenbezogener Daten (`syntriq/tarn-german-pii-base`), eine moderne Offline-Texterkennung (`PP-OCRv6 Small`), eine Barcode-/QR-Erkennung (`ZXing`), einen 2D-Layout-Parser für Rechnungen und mehrspaltige Dokumente sowie einen deterministischen Prüfziffern- und Regel-Layer in **eine einzige selbstständige `.html`-Datei**.

Eine strikte Content Security Policy (`default-src 'none'`) unterbindet technisch jede Netzwerkverbindung nach außen. Sensible Dokumente verlassen zu keinem Zeitpunkt das eigene Gerät.

---

## Was kann das Tool?

### Unterstützte Dateiformate
- **PDF-Dokumente** (digitale PDFs, reine Scans sowie hybride PDFs mit eingebetteten Briefkopf-/Logo-Grafiken)
- **Bilder** (`PNG`, `JPG/JPEG`, `WebP`, `BMP`, `GIF`, `AVIF`) per lokaler OCR
- **Word-Dokumente (`DOCX`)** inklusive **Kopfzeilen, Fußzeilen**, Fußnoten und Kommentaren
- **Excel-Tabellen (`XLSX`)** über alle Tabellenblätter hinweg
- **Textdateien (`TXT`, `CSV`, `TSV`)** sowie direkte Freitext-Eingabe (UTF-8, UTF-16 & Windows-1252)
- **Stapelverarbeitung** mehrerer Dateien oder ganzer Ordner mit gesammeltem ZIP-Export

### 26 Erkennungskategorien für deutsche PII & Geschäftsdokumente
1. **Personen & Kontakte:** Name (`PERSON`), Anschrift (`ADDRESS`), Telefon/Fax (`PHONE_NUMBER`), E-Mail (`EMAIL_ADDRESS`), Geburtsdatum (`DATE_OF_BIRTH`)
2. **Unternehmen & Buchhaltung:** Firma / Bank / Registergericht (`COMPANY`), Kundennummer (`CUSTOMER_ID`), Beleg- / Rechnungs- / Projekt- / Auftrags- / Handelsregisternummer (`DOC_ID`, inkl. `HRA`/`HRB`), USt-ID (`DE_VAT_ID` für `DE`/`ATU`/`CHE`)
3. **Finanz- & Steuerdaten:** Internationale IBAN mit **ISO-7064-Mod-97-Prüfziffer** (`IBAN_CODE`), BIC/SWIFT (`BIC_CODE`), Finanzamt-Steuernummer (`DE_TAX_NUMBER`), 11-stellige persönliche Steuer-ID (`DE_TAX_ID`), Kreditkarte (`CREDIT_CARD`)
4. **Behörden-, Gesundheits- & Fahrzeugnummern:** Krankenversichertennummer (`DE_HEALTH_INSURANCE`), Sozialversicherungsnummer (`DE_SOCIAL_SECURITY`), Personalausweis (`DE_ID_CARD`), Reisepass (`DE_PASSPORT`), Führerschein (`DE_FUEHRERSCHEIN`), KFZ-Kennzeichen (`DE_KFZ`), Arztnummer (`DE_LANR`), Betriebsstättennummer (`DE_BSNR`), IP-Adresse (`IP_ADDRESS`)
5. **Optionale & eigene Filter:** Datum (`DATE`), Geldbetrag (`MONEY` – erkennt Preise/Summen und verschont Mengenangaben wie `1,00 ST` oder `800,00 M`), eigene Suchbegriffe (`CUSTOM`), sowie **QR-Codes & Barcodes** auf PDFs und Bildern.

### Drei Anonymisierungsverfahren & drei Schnellprofile
- **Verfahren:**
  - **Anonymisieren (`[Name]`, `[USt-ID]`, `[IBAN]`)** – zeigt transparent, welche Datenart entfernt wurde.
  - **Schwärzen (`█████` / schwarze Balken)** – klassische optische Schwärzung.
  - **Pseudonymisieren (fiktive Daten)** – ersetzt identische Originalwerte dateiübergreifend konsistent durch dieselben fiktiven Platzhalter (z. B. `Alex Beispiel 1`, `Musterfirma 1 GmbH`).
- **Schnellprofile (verzögerungsfrei umschaltbar ohne erneute KI-Analyse):**
  - *Standard · Rechnung & PII* (alle Personen-, Firmen-, Steuer-, Bank- und Belegdaten; Datum & Beträge bleiben für rechnerische Prüfungen lesbar)
  - *Komplett · inkl. Datum & Beträge* (maximale Schwärzung aller 26 Kategorien)
  - *Nur Personen & Kontakte* (entfernt natürliche Personen & Kontaktdaten, lässt Unternehmenskennungen sichtbar)

### Kontrolle, Nachbearbeitung & verschlüsselte Sicherung
- **Interaktive Vorschau:** Klick auf ein Feld blendet kurz das Original zum Gegenprüfen ein (`Esc` verbirgt es sofort).
- **Einzel-Treffer an-/abwählen:** Jeder erkannte Treffer lässt sich per `Umschalt+Klick` / `Rechtsklick` direkt im Dokument oder über die ausklappbare Trefferliste einzeln ausnehmen.
- **Manuelles Nachschwärzen:** Freies Ziehen schwarzer Rechtecke auf PDF- und Bildseiten (mit Rückgängig-Funktion).
- **Echte PDF-Schwärzung ohne Textleck:** Exportierte PDFs werden als reine Seitenbilder **ohne kopierbare Textebene** und **ohne ursprüngliche PDF-Metadaten** neu aufgebaut.
- **Optionaler `.tarn`-Wiederherstellungstresor:** Auf Wunsch legt der Export eine lokal mit **PBKDF2-SHA256 (`600.000` Iterationen) + AES-256-GCM** verschlüsselte Sicherung der Originaldateien bei, die sich nur mit dem eigenen Passwort (mind. 12 Zeichen) wiederherstellen lässt.

---

## Wofür und für wen ist Tarn · Offline gedacht?

| Zielgruppe | Typische Anwendungsfälle |
|---|---|
| **KI- & LLM-Nutzer in Unternehmen und Privat** | Rechnungen, Verträge, Angebote, Arztbriefe oder Behördenschreiben lokal anonymisieren, **bevor** man sie zur Analyse in Cloud-KIs (ChatGPT, Claude, Gemini usw.) hochlädt. |
| **Handwerk, Buchhaltung & Einkauf** | Handwerker- und Lieferantenrechnungen für Preisvergleiche, Förderanträge oder externe Prüfungen von Namen, Adressen, Kundennummern, Bankdaten und USt-IDs bereinigen, ohne Mengen und Positionen unlesbar zu machen. |
| **Kanzleien, Datenschutz & Verwaltung** | Schnelle lokale Vorab-Schwärzung für DSGVO-Auskünfte, Akteneinsicht oder interne Schulungsunterlagen auf Rechnern ohne Server-Infrastruktur. |
| **Gesundheitswesen, HR & Support** | Patientenunterlagen (LANR, BSNR, KV-Nr.), Bewerbungsunterlagen oder Support-Screenshots lokal im Browser schwärzen, ohne Software installieren zu müssen (Air-Gapped-tauglich). |

---

## Wie es funktioniert (Technische Architektur)

```text
Datei (PDF / Bild / DOCX / XLSX / TXT)
  │
  ├─► PDF: PDF.js rendert Seiten + liest Textebene
  │     └─► Große eingebettete Grafiken erkannt? ──► Hybrid-Frühfilter prüft per PP-OCRv6 nur ungedeckte Bildbereiche (z. B. Briefkopf-Logo)
  ├─► Scan / Bild / Erzwungenes OCR: Paralleler Web-Worker-Pool (OffscreenCanvas) + Breiten-gebatchtes PP-OCRv6 Small (Europa/Latein)
  ├─► DOCX: ZIP-Parser liest Kopfzeilen (header*.xml) + Haupttext (mammoth) + Fußnoten/Kommentare + Fußzeilen (footer*.xml)
  │
  ▼
2D-Layout- & Spalten-Rekonstruktion (buildStructuredText)
  │  Trennt zweispaltige Briefköpfe/Fußzeilen sauber in Spaltenblöcke und verbindet Tabellenzeilen mit Tabulatoren
  ▼
Paralleler KI-Worker (syntriq/tarn-german-pii-base, RoBERTa INT8, Sliding Window mit Überlappung)
  │  + Deterministischer Regel- & Prüfziffern-Layer (Mod-97-IBAN, USt-ID, BIC, Steuernummer, Firma/Rechtsform, Beleg-/HRA-Nr., Datum, Betrag)
  ▼
Interaktive Prüfung (Einzel-Treffer-Toggle + Manuelles Zeichnen) ──► Sicherer Export (Raster-PDF ohne Textebene / DOCX / XLSX / TXT / AES-256-GCM .tarn)
```

- **Gzip-Streaming & Speichermanagement:** Alle eingebetteten Modelle und WASM-Module sind Gzip-komprimiert in `<script type="application/octet-stream">`-Blöcken hinterlegt, werden beim ersten Zugriff nativ über `DecompressionStream('gzip')` entpackt und sofort aus dem DOM freigegeben.
- **Multi-Core trotz `file:///`:** Da Browser über `file:///` keine `SharedArrayBuffer`-Pthreads zulassen, nutzt Tarn klassische `Blob`-Web-Worker mit `OffscreenCanvas`, um Seiten-OCR und NER-Initialisierung echt parallel über mehrere CPU-Kerne auszuführen.

---

## Limitierungen & wichtige Hinweise

1. **Keine 100-%-Garantie (Sichtprüfung ist Pflicht):** Weder OCR noch KI-Sprachmodelle oder reguläre Ausdrücke erkennen jedes personenbezogene Datum fehlerfrei. Ungewöhnliche Schreibweisen, stark verschachtelte Layouts, Handschrift oder schlechte Scans können übersehen werden. **Jedes Dokument muss vor der Weitergabe in der Vorschau geprüft und ggf. manuell nachgeschwärzt werden.**
2. **Firmennamen ohne Rechtsform-/Branchenindikator:** Das zugrunde liegende NER-Modell besitzt keine generische `ORG`-Klasse. Der ergänzte Firmen-Detektor erkennt Unternehmen zuverlässig anhand deutscher/DACH-Rechtsformen (`GmbH`, `e.K.`, `AG`, `KG`, `UG`, `GbR`, `eG`, `e.V.` usw.) sowie Banken und Amtsgerichte. Reine Fantasie- oder Markennamen ohne Rechtsformzusatz sollten bei Bedarf im Feld *„Zusätzliche Begriffe“* eingetragen werden.
3. **Exportierte PDFs sind Raster-PDFs (nicht durchsuchbar):** Um zuverlässig zu verhindern, dass Originaltext unter Balken markier- oder extrahierbar bleibt, wird jede PDF-Seite als Bild ohne Textebene gespeichert. Dadurch ist der Text im exportierten PDF nicht mehr per `Strg+F` durchsuchbar und kleine Text-PDFs werden größer (typisch ~0,3–0,5 MB pro A4-Seite).
4. **Office-Dateien (`DOCX`, `XLSX`) ohne Originallayout:** Um versteckte Metadaten, Revisionen, eingebettete Objekte und Formeln sicher auszuschließen, werden `DOCX`- und `XLSX`-Exporte rein aus dem bereinigten Text neu aufgebaut (ohne ursprüngliches Layout, Formatierungen, Bilder oder Excel-Formeln).
5. **Dateigröße & Arbeitsspeicher:** Da Sprachmodell, OCR-Modelle und WebAssembly-Laufzeitumgebung komplett in der HTML-Datei stecken, ist `Tarn-Offline.html` ca. `143 MiB` (`150 MB`) groß und benötigt während der Analyse im Browser ca. `450–800 MB` freien RAM. Ein aktueller Desktop-Browser (Chrome, Edge, Firefox, Safari) wird empfohlen.
6. **Farbige Hintergründe im `[Tag]`-/`Fake`-Modus:** Beim Ersetzen auf PDFs/Bildern wird das Originalwort weiß überdeckt und neu beschriftet; auf farbig hinterlegten Flächen fällt ein weißes Feld auf (der Modus *Schwärzen* deckt immer neutral schwarz ab).

---

## Projektstruktur & eigener Build

```text
.
├── src/
│   └── tarn-shell.html        # Vollständiger lesbarer Anwendungs-Quellcode (HTML/CSS/JS + Worker)
├── scripts/
│   └── build_offline.py       # Modell-Optimierung (PP-OCRv6-Pruning + FP16-Rundung) & Gzip-Bundler
├── LICENSE                    # Apache License 2.0
├── NOTICE                     # Pflichtangaben & Modifikationshinweise gem. Apache-2.0 § 4
└── THIRD_PARTY_NOTICES.md     # Vollständige Modell- und Bibliothekslizenzen
```

Um `Tarn-Offline.html` selbst aus dem Quellcode und einem lokalen `assets/`-Ordner (mit den Rohdateien aus `syntriq/tarn-german-pii-base`, `PP-OCRv6 Small` ONNX sowie den JS/WASM-Bibliotheken; benötigt Python 3 + `numpy`) zu bauen:

```bash
python scripts/build_offline.py --assets ./assets --out ./Tarn-Offline.html
```

---

## Lizenz & Modelllizenzen

Dieses Projekt steht unter der freien **[Apache License 2.0](./LICENSE)** (freie private und kommerzielle Nutzung, Änderung und Weitergabe).

Alle eingebetteten Modelle und Bibliotheken stehen ebenfalls unter freien Open-Source-Lizenzen:
- **NER-Modell:** [`syntriq/tarn-german-pii-base`](https://huggingface.co/syntriq/tarn-german-pii-base) von Syntriq GmbH (**Apache-2.0**, trainiert auf synthetischen Daten; Basismodell [`GeistBERT/GeistBERT_base`](https://huggingface.co/GeistBERT/GeistBERT_base), **MIT**), sowie Ideen aus [`Syntriq-GmbH/tarn`](https://github.com/Syntriq-GmbH/tarn) (**Apache-2.0**).
- **OCR-Modelle:** `PP-OCRv6 Small` von PaddlePaddle Authors (**Apache-2.0**; für dieses Projekt auf europäisches/lateinisches Vokabular gekürzt und Mantissen-komprimiert).
- **Laufzeit & Dokument-Bibliotheken:** `@huggingface/transformers` (Apache-2.0), `ONNX Runtime Web` (MIT), `PDF.js` (Apache-2.0), `pdf-lib` (MIT), `mammoth.js` (BSD-2-Clause), `SheetJS CE 0.20.3` (Apache-2.0), `fflate` (MIT), `zxing-wasm` / `zxing-cpp` (MIT / Apache-2.0).

Alle Copyright-Vermerke und Änderungsnachweise gemäß Apache-2.0 § 4 sind sowohl im Repository ([`NOTICE`](./NOTICE), [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)) als auch **direkt innerhalb von `Tarn-Offline.html`** (im HTML-Kopfbereich sowie im Einstellungsdialog) enthalten, sodass die Einzeldatei lizenzkonform eigenständig weitergegeben werden darf.
