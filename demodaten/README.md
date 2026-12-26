# Demo-Satz „Lebensläufe“

Zusammenhängende, **erfundene** Beispiel-Dokumente für Ablago – je Persona und je „Ding des Lebens“ (Heizung, Handyvertrag, Pflegegrad …) vom Anfang über den Alltag bis zum Ende.

Wozu:
1. **Demo-Ablage** zum Ausprobieren, für Handbuch-Bilder und App-Entwürfe – später als Paket mit Beispiel-Mappen und deren Dokumenten (dms #878, dms-registry #137).
2. **Prüfsatz mit richtiger Antwort** für Suche, Texterkennung, „Aus Dokument ausfüllen“ und KI-Pakete (alt gegen neu vergleichen).
3. **Lebenslauf zeigen**, einschließlich bewusster Lücken („Zur Heizung fehlt der Kaufbeleg“).

Format der Dateien: [FORMAT.md](FORMAT.md). Zum Ansehen je Persona, wie Ablago sie anbietet: [Demo-Daten zum Ausprobieren](ausprobieren.md), erzeugt von `python3 demodaten/ausprobieren.py` (nach jeder Änderung am Satz ausführen, mit `--bilder` samt Vorschaubildern).

PDFs erzeugen: `python3 erzeuge.py` (alle) oder `python3 erzeuge.py markus/m1-heizung`. Ergebnis unter `ausgabe/`, ebenfalls eingecheckt. Scans und Fotos sind Bilder ohne Textebene, alle anderen PDFs tragen Titel, Absender und das Datum des Dokuments in den Metadaten.

## Stand

| Persona | Lebenslauf | Dokumente | Stand |
|---|---|---:|---|
| Markus | M1 · Heizung | 23 | Entwurf zum Durchsehen · mit Lücke |
| Markus | M2 · Gasvertrag | 13 | Entwurf zum Durchsehen |
| Markus | M3 · Auto | 25 | Entwurf zum Durchsehen · +3 HU Anhänger am 25.11.2026 · +HU Anhänger 2026 (zweite HU-Vorlage, zwei QR-Codes, „(4) km-Stand: –“, „Dies ist keine Rechnung“) und Fahrzeugschein mit „Nächste HU 06.23“ am 27.11.2026 · +3 am 27.11.: Teilegutachten Felgen mit passender Änderungsabnahme, Quittung Feinstaubplakette (registry #279) · Fahrzeugscheine von Auto und Anhänger im amtlichen Raster (layout zb1) · ABE mit passender Typgenehmigung, Rückruf mit Anschreiben, Erinnerung und Werkstattbestätigung |
| Markus | M4 · Papiere, Arbeit und Gesundheit | 30 | neu 25.11.2026 |
| Markus | M5 · Girokonto (60 Kontoauszüge) | 64 | neu 25.11.2026 · Ungleichgewicht für dms #1672 |
| Markus | M6 · Versicherungen und Versorger | 10 | neu 26.11.2026 · Verwechsler, vier Absender |
| Markus | M7 · Fallen für Felder | 10 | neu 26.11.2026 · viele Daten und Beträge, Nummern ohne Kennwort, Mietwagen auf Englisch |
| Markus | M8 · Motorrad | 5 | neu 27.11.2026 · zwei HU-Berichte als zweiseitige Scans (Überschrift in der Seitenmitte, „km-St.“, „fällig April 2028“, „geringe Mängel“ nur im Kleingedruckten), der zweite mit QR-Code zum digitalen Untersuchungsbericht (dms #1713, #1714, registry #277, #278) · ABE für ein Windschild · Fahrzeugschein als Scan |
| Markus | M9 · Seltene Briefe | 7 | neu 22.12.2026 · Zwischenzeugnis, Verwarnung, Nachtrag, Heil- und Kostenplan, Preisanpassung; zwei Briefe mit `mappe: keine` (registry #391) |
| Lena | L1 · Waschmaschine | 5 | Entwurf zum Durchsehen |
| Lena | L2 · Handyvertrag | 18 | Entwurf zum Durchsehen |
| Lena | L3 · Mietwohnung | 10 | Entwurf zum Durchsehen |
| Lena | L4 · Hausratversicherung | 6 | Entwurf zum Durchsehen · mit Lücke |
| Lena | L5 · Girokonto und Kreditkarte | 11 | neu 25.11.2026 · Fehlerfälle Zeitraum und Bankbrief · +2 am 26.11. |
| Lena | L6 · Familie und Ämter | 9 | neu 25.11.2026 · +1 am 27.11.: Einverständniserklärung Reise mit Kind (registry #282) |
| Lena | L7 · Online-Bestellungen | 4 | neu 25.11.2026 |
| Lena | L8 · Werbung und Infopost | 10 | neu 26.11.2026 · `mappe: keine` |
| Lena | L9 · Arbeit in der Kita und Gesundheit | 10 | neu 26.11.2026 |
| Lena | L10 · Fahrrad | 4 | neu 26.12.2026 · für das Kennenlernen |
| Lena | L11 · Toms Arbeit | 3 | neu 26.12.2026 · für das Kennenlernen |
| Jonas | J1 · Schule | 5 | Entwurf zum Durchsehen |
| Jonas | J2 · Ferienjob | 3 | Entwurf zum Durchsehen · +1 am 25.11.2026 |
| Jonas | J3 · Gesundheit und Führerschein | 13 | neu 26.11.2026 |
| Petra | P1 · Pflegegrad | 7 | Entwurf zum Durchsehen · seit 25.11.2026 Antrag, Bescheid, Widerspruch aus „Ämter & Papiere“ |
| Petra | P2 · Vollmacht | 3 | Entwurf zum Durchsehen · mit Lücke · +1 am 27.11.: Eintragungsbestätigung Vorsorgeregister mit Karte (registry #282, #283) |
| Petra | P7 · Nachlass des Vaters | 6 | neu 27.11.2026 · Hinterlegungsschein gemeinschaftliches Testament, Kontovollmacht über den Tod hinaus, Schreiben der Bank zum Todesfall, Testamentseröffnung mit Eröffnungsniederschrift, Erbschein, Sterbevierteljahr (registry #282–#284) |
| Petra | P3 · Arztbriefe | 9 | Entwurf zum Durchsehen · +3 Medikationspläne |
| Petra | P4 · Rente und Alltag | 7 | Entwurf zum Durchsehen · +1 Sterbeurkunde |
| Petra | P5 · Gesundheit | 7 | neu 25.11.2026 |
| Petra | P6 · Reha, Schwerbehinderung, Schilddrüse | 18 | neu 26.11.2026 |
| Herr Özdemir | Ö1 · Mieterwechsel Wohnung 2 im Haus Ulmenstraße 10 | 6 | Entwurf zum Durchsehen |
| Herr Özdemir | Ö2 · Nebenkosten Haus A | 17 | Entwurf zum Durchsehen |
| Herr Özdemir | Ö3 · Zähler | 7 | Entwurf zum Durchsehen · +1 |
| Herr Özdemir | Ö4 · Haus B | 5 | Entwurf zum Durchsehen · mit Lücke |
| Herr Özdemir | Ö5 · Grundsteuer | 8 | neu 25.11.2026 |
| Herr Özdemir | Ö6 · Haus B, Zähler, Transporter | 15 | neu 26.11.2026 |
| Herr Özdemir | Ö7 · Oldtimer | 3 | neu 27.11.2026 · alter Fahrzeugbrief (1979, mehrere Halter), Oldtimer-Gutachten § 23 StVZO und neue Zulassung mit H-Kennzeichen (registry #279) |
| Katrin | K1 · Kunde Agentur | 14 | Entwurf zum Durchsehen · mit Lücke |
| Katrin | K2 · Eingangsrechnungen | 16 | Entwurf zum Durchsehen |
| Katrin | K3 · Steuer | 4 | Entwurf zum Durchsehen · +1 am 25.11.2026 |
| Katrin | K5 · Papiere, Konten, Vorsorge | 21 | neu 26.11.2026 |
| Katrin | K6 · Ausland, englische Schreiben, E-Rechnungen | 8 | neu 26.11.2026 · ZUGFeRD mit zwei Steuersätzen, eigene XRechnung |
| Katrin | K4 · Berufshaftpflicht | 3 | Entwurf zum Durchsehen |
| Katrin | K7 · Auto | 5 | neu 27.11.2026 · CoC neuer Bauart, zwei Fahrzeugscheine (vor und nach Umzug, neues Kennzeichen), Fahrzeugbrief mit freier zweiter Halterspalte, Abmeldebescheinigung (registry #279) |
| Tischlerei Brandt | T1 · Einbauküche für eine Kundin | 10 | Entwurf zum Durchsehen |
| Tischlerei Brandt | T2 · Holzhändler | 22 | Entwurf zum Durchsehen |
| Tischlerei Brandt | T3 · Formatkreissäge | 6 | Entwurf zum Durchsehen · mit Lücke |
| Tischlerei Brandt | T4 · Werkzeugbestellung | 4 | neu 25.11.2026 |
| Tischlerei Brandt | T5 · Arbeitsschutz | 2 | neu 25.11.2026 |
| Tischlerei Brandt | T6 · Plattenhandel | 4 | neu 26.11.2026 · Angebot ↔ Auftragsbestätigung ↔ Rechnung ↔ Gutschrift |
| Tischlerei Brandt | T7 · Betriebspapiere | 7 | neu 26.11.2026 |
| Tischlerei Brandt | T8 · Fuhrpark | 11 | neu 27.11.2026 · Erdgas-Kombi und Kompakttraktor: Fahrzeugbrief mit aufgelegtem altem Fahrzeugschein, CoC mit handschriftlichem Kennzeichen, Fahrzeugschein-Rückseite mit HU-Stempeln (der jüngste gilt), HU-Bericht mit DUB-Kasten und behobenen EM-Mängeln („Ohne erkennbare Mängel“, Vorsteuer-Hinweis), Gasanlagenprüfung als eigenes Blatt, Zweitschrift mit Betriebsstunden statt km, Gutachten nach § 21 StVZO (dms #1713–#1716, registry #277, #278) · Lkw: CoC unvollständiges Fahrzeug, Fahrzeuggenehmigungsbogen § 13 EG-FGV, Prüfprotokoll Sicherheitsprüfung |
| Tischlerei Brandt | T9 · Büro | 0 | neu 22.12.2026 · nur Mappen: Kostenstellen, Verfahren, Auskunftsersuchen (Paketbilder, registry #328) |
| Tischlerei Brandt | T10 · Die Firma selbst | 6 | neu 26.12.2026 · für das Kennenlernen |
| Standardbriefe (Prüfsatz, keine Persona) | S1 · Standardbriefe | 38 | neu 22.12.2026 · elf Briefe, die bei allen gleich aussehen (Rente, Steuer, Kindergeld, Pflege, Rundfunkbeitrag …) in je drei Fassungen, dazu fünf Briefe, die nur darüber schreiben (dms #2331) |

**Mappentypen** stammen aus den aktuellen Paketen in dms-registry (Basis, Ämter & Papiere, Fahrzeuge, Finanzen, Gesundheit, Haus, Haushalt, Nachlass, Rechnung & Bestellung, Vermietung, Verträge). Seit 25.11.2026 prüft `pruefen.py` jeden Mappentyp und jedes Feld gegen dms-registry, wenn es daneben liegt (oder `ABLAGO_REGISTRY=<pfad>`); `python3 pruefen.py --abdeckung` zeigt je Mappentyp mit Dokumenten, wie viele Dokumente dort landen. Seit dem Ausbau am 25.11.2026 hat **jeder Mappentyp mit Dokumenten mindestens 10 Dokumente** (511 insgesamt, Stand 26.11.2026; seit dem zweiten Ausbau mindestens 10 je Typ). Formen: 333 PDF, 98 Scans (davon 12 schlecht), 46 Handyfotos (.jpg), 26 E-Mails (.eml, 9 mit PDF-Anhang), 5 XRechnung (.xml), 3 ZUGFeRD; 6 englische Schreiben. Ohne Dokumente bleiben nur Stammdaten (Organisation, Person, Ablageort, Niederlassung, Vertragsart, Immobilie, Wohnung). Schreiben, die eine Persona selbst verschickt (Kündigung, Schadenmeldung, Ausgangsrechnung, Einspruch), haben die Persona als Absender und die Firma als Empfänger.

**Fehlerfälle aus Tests** werden als eigene Dokumente nachgebaut und in `hinweise` mit der Issue-Nummer markiert, z. B. die Kreditkartenabrechnung „vom … bis einschl. …“ (l5-06, dms #1669), der Finanzstatus mit Zeitraum über einen Zeilenumbruch (l5-04), der Bankbrief ohne USt-IdNr. (l5-05) und der Versicherungsschein neben vielen Kontoauszügen (m3-03, dms #1672/#1673).

Seit 26.11.2026 prüft `pruefen.py` außerdem Auswahlwerte, berechnete Felder, erlaubte Verweisziele und die Prüfziffer jeder IBAN (in `werte` und im Text). `mappe: keine` und `verwechselbar_mit` sind in `FORMAT.md` beschrieben.

`layout: blatt` im Kopf erzeugt eine Seite ohne Briefkopf (Formulare, Urkunden, Seiten aus dem Impfpass).

## Was drinsteckt

- **Richtige Antwort zu jedem Dokument:** Mappentyp, Absender (neu oder schon vorhanden), Felder, Kurzfassung und Lebenslauf. Dazu je Lebenslauf **Testfragen in Alltagssprache**, die bewusst nicht wörtlich im Dokument stehen („Wann muss das Auto wieder zum TÜV?“ – im Dokument steht „Hauptuntersuchung“).
- **Ähnliche Paare** (`aehnlich` in `lebenslauf.yaml`): Dokumente, die das System als verwandt erkennen soll – Wartungsrechnungen verschiedener Jahre, Kündigung und Kündigungsbestätigung, zwei Prüfprotokolle.
- **Fallen** (`fallen`): Dokumente, die sich ähneln, aber nicht verwechselt werden dürfen. Beispiele:
  - die Stromrechnung vom gleichen Versorger wie das Gas (M2),
  - das Rückgewinnungsangebot nach Lenas Kündigung, das kein neuer Vertrag ist (L2),
  - Angebot und Rechnung mit unterschiedlichem Betrag (Ö4),
  - die Teillieferung, bei der die Rechnung nur das Gelieferte berechnet (T2),
  - die Wartung der Kreissäge, die nicht die vorgeschriebene Prüfung ist (T3).
- **Zusammenhänge über Lebensläufe hinweg:** Der Einbehalt aus der Kautionsabrechnung von Herrn Neumann wird in seiner Betriebskostenabrechnung verrechnet (Ö1/Ö2), die Lieferung des Holzhändlers für Frau Seidel gehört auch zu ihrem Küchenauftrag (T1/T2), die Wasserabrechnung passt zu den fotografierten Zählerständen (Ö2/Ö3).
- **Bewusste Lücken** (`luecken`): Kaufbeleg der Heizung (M1), Versicherungsschein der Hausrat (L4), Patientenverfügung (P2), Rauchmelder-Nachweis einer Wohnung (Ö4), Bestellung zu einer Ausgangsrechnung (K1), Prüfprotokoll der Kreissäge 2025 (T3). Bei manchen Testfragen ist die richtige Antwort deshalb „steht nirgends – Lückenhinweis“.
- **Schwierige Formen:** verblasster Kassenbon als Foto, Scans mit Handschrift und Fehlern der Texterkennung, E-Mails, E-Rechnungen, Begriffe, die anders heißen als im Alltag („Dauernutzungsvertrag“, „Abhilfebescheid“, „Entwendung“).

## Beim Weiterschreiben: Stellen zum Scheitern einbauen

Der Satz soll nicht zeigen, dass alles klappt, sondern **wo Ablago an seine Grenzen kommt** – und wie sich das mit jeder Version ändert. Deshalb bei jedem neuen Thema gezielt Stellen einbauen, an denen das System scheitern **kann, darf oder sogar muss**, und sie festhalten:

1. **Falle oder Lücke eintragen** – in `fallen`, `luecken` oder als Testfrage mit `warum`, damit klar ist, was die richtige Antwort ist.
2. **Im Dokument begründen** – unter `hinweise` steht, worüber man stolpern soll (anderes Wort, gleicher Absender, Betrag weicht ab, Scan unleserlich).
3. **Auch Fragen ohne Treffer** – wenn die Antwort in keinem Dokument steht, bleibt `treffer` leer und `warum` erklärt es. Ein gutes System sagt dann „weiß ich nicht“ statt zu raten.
4. **Ergebnisse vergleichbar halten** – Ids und richtige Antworten nicht nachträglich ändern, sondern ergänzen, damit sich alte und neue Läufe vergleichen lassen.

## Als Release für Ablago (#11)

Ablago lädt die Demo-Daten unter **Werkbank → Ablage aufbauen → Demo-Daten** (dms #1918), ohne Git und ohne Befehle. Dafür baut der Workflow „Demo-Daten“ bei jeder Änderung am Satz auf `main` ein Release `demodaten-JJJJ-MM-TT` mit diesen Anhängen:

- **je Persona eine ZIP** (`lena.zip`) und **je Lebenslauf eine kleine ZIP** (`lena-l2-handyvertrag.zip`). Jede ZIP steht für sich: `LIESMICH.md`, `gemeinsam/`, die Lösungen unter `<persona>/<lebenslauf>/` und die Dokumente unter `ausgabe/<persona>/<lebenslauf>/` – derselbe Aufbau wie hier, der Prüfstand kann eine ausgepackte ZIP direkt lesen. Gleicher Inhalt gibt dieselbe Prüfsumme.
- **`demodaten.json`**, das Verzeichnis, das Ablago liest (`format: 1`): je Eintrag `id`, `art` (`persona` oder `lebenslauf`), `persona`, `titel`, `beschreibung` in Alltagssprache (bei Lebensläufen dazu `untertitel` und `zeitraum`), `datei`, `groesse`, `sha256`, `dokumente`, `formen` (Zahl je Form), `pakete` (die Pakete aus dms-registry, deren Mappentypen der Eintrag braucht) und `herkunft` (Link auf den Ordner bei diesem Commit). Personas nennen ihre `lebenslaeufe`. Oben stehen `tag`, `commit`, `quelle`, `lizenz` und `namensnennung`.

Das neueste Release dieses Repositorys ist immer das der Demo-Daten. Ablago liest darum `https://github.com/motom001/dms-grundlagen/releases/latest/download/demodaten.json` und lädt die ZIPs aus `releases/download/<tag>/<datei>`.

Vor dem Bau läuft `pruefen.py` (mit dms-registry daneben), danach prüft `release.py --selbstpruefung` jede ZIP ausgepackt für sich. Von Hand: `python3 demodaten/werkzeuge/release.py --ziel dist --selbstpruefung` (braucht `pip install -r demodaten/werkzeuge/requirements.txt`). Fehler in `extern/` (Antworten fremder KI-Assistenten, so wie sie kamen) meldet `pruefen.py` nur als Hinweis; `extern/` kommt nicht ins Release.

## Prüfstand (dms #1679)

Der Workflow `.github/workflows/pruefstand.yml` (im Wurzelverzeichnis des Repos) misst wöchentlich (montags) und von Hand, wie gut Ablago diesen Satz einordnet und ausfüllt: Er startet das gewählte Image (Vorgabe `ghcr.io/motom001/dms-komplett:latest`), lässt das Werkzeug `server/werkzeuge/pruefstand/` aus motom001/dms laufen und legt den Bericht unter `berichte/` (Markdown und JSON) und als Artefakt ab. Läufe: messen und lernen, je ohne und mit „KI lokal – Ähnlichkeit“, dazu „Ungleichgewicht“ mit 0, 50 und 200 aufgefüllten Kontoauszügen (dms #1672). Verglichen wird mit dem letzten Bericht, nur über gleiche Dokument-Ids; schlechtere Zahlen erscheinen als Warnung. Was beim Anlegen der Mappen nicht klappte (etwa die absichtlich ungültigen IBANs), steht im Bericht unter „Hinweise beim Aufbau“.

## Regeln

- **Alles erfunden.** Personen, Firmen, Orte, Konten und Nummern sind ausgedacht. Ähnlichkeiten mit echten Personen oder Unternehmen sind nicht beabsichtigt – bitte per Issue melden, wir ändern den Namen.
- Nur Beispiel-Domains (`example.org`, `example.net`, `example.com`, Endung `.example`).
- Telefonnummern mit der Vorwahl `01234` (gibt es nicht), IBAN mit erfundener Bankleitzahl (`12345678` oder `9…`, keine echte Bank), Steuer-, USt- und Versichertennummern nur als offensichtliche Platzhalter (`999…`).
- Gleicher Absender und Empfänger innerhalb eines Lebenslaufs, fortlaufende Nummern, stimmige Daten und Beträge.
- Häufiges wie im Leben, Tests zielen auf das **Seltene**.
- Stichtag des Satzes: **01.10.2026**.

## Dokumente von anderen KIs

Damit Ablago nicht nur unsere eine Vorlage kennt, lassen wir zusätzlich andere KIs (Gemini, ChatGPT, Mistral …) Dokumente erzeugen – mit eigenem Aussehen, aber nach unseren Regeln.

1. **Prompt bauen:** `python3 werkzeuge/prompt_bauen.py --anzahl 15 > prompt.md` (Optionen: `--typen paket:typ,…`, `--persona becker,oezdemir`, `--schwerpunkt "…"`). Der Prompt enthält die aktuellen Mappentypen und Felder aus dms-registry, die Personas, die Regeln (nur erfundene Firmen, `.example`, gültige IBAN-Prüfziffer) und das Antwortformat.
2. **Bei der anderen KI einfügen.** Sie antwortet nur mit Text im Chat (Block `=== ANTWORT ===`, dann je Dokument `=== DOKUMENT <name> ===`, höchstens drei pro Antwort). Bei `=== WEITER ===` „weiter“ schreiben, bis `=== ENDE ===` kommt. Alle Antworten nacheinander in **eine Textdatei** kopieren, z. B. `antwort.txt`.
3. **Einlesen:** `python3 werkzeuge/einlesen.py antwort.txt --quelle gemini-2026-11 --kuerzel g1 --nur-pruefen` zeigt Fehler und Warnungen (echte Marken, Adressen ohne `.example`, ungültige IBAN, fehlende Mappen). Ohne `--nur-pruefen` schreibt es `extern/<quelle>/` und `ausgabe/extern/<quelle>/` (HTML und Text werden zu PDF, Scan oder Foto; eine ZIP mit `antwort.json` und `dokumente/` geht weiterhin) und ruft `pruefen.py` auf.
4. Dokumente mit `quelle:` im Kopf erzeugt `erzeuge.py` nicht neu. Schlüssel und Ids tragen die Vorsilbe `x<kuerzel>_` bzw. `<kuerzel>-`, damit nichts mit dem eigenen Satz kollidiert. Der Prüfstand kann `extern/` so getrennt auswerten.

**Eingelesen:**

| Quelle | Dokumente | Nacharbeit |
|---|---|---|
| `extern/gpt6-2026-11` (OpenAI GPT-6, 26.11.2026) | 10 | 7 IBANs ersetzt (ungültig, Muster-IBAN, echte BLZ), 2 fehlende Mappen ergänzt, falscher Absender, erfundene Frist entfernt, 2 Rechenfehler im Dokument belassen und vermerkt – siehe `werkzeuge/korrekturen/gpt6-2026-11.py` |
| `extern/copilot-2026-11` (Microsoft Copilot, GPT-5.6, 26.11.2026) | 10 | IBANs alle in Ordnung; beim Kopieren verlorene Tags (XRechnung-Kopf, Küchenangebot) wiederhergestellt, Stromabrechnung nur als Text erhalten, Scan-Beschreibung aus dem Brief entfernt – siehe `werkzeuge/korrekturen/copilot-2026-11.py` |
| `extern/gemini-2026-11` (Google Gemini, 26.11.2026) | 10 | Erwartungen für 04–10 von uns ergänzt (Gemini lieferte nur 01–03), eine gemeinsame IBAN für alle Firmen getrennt, Stadtwerke umbenannt (Name im eigenen Satz vergeben), Mahnung auf Rechnungswerte, XRechnung repariert, echte Bankmarke ersetzt – siehe `werkzeuge/korrekturen/gemini-2026-11.py` |

Die Rohantworten der KIs liegen nicht im Repo (sie können IBANs mit Bankleitzahlen echter Banken enthalten).

Das HTML der KIs liegt unter `extern/<quelle>/html/`. Vor dem Drucken passt `einlesen.py` es auf eine A4-Seite ein: Fußzeilen, die Text überdecken, rücken nach unten, knapp zu lange Seiten werden verkleinert (bis 74 %), grauer Vorschau-Hintergrund wird weiß.

**Tipp zum Kopieren:** Zeigt der Chat HTML oder XML schon dargestellt an, gehen beim Markieren und Kopieren die Tags verloren. Dann den Kopieren-Knopf am Codeblock nehmen oder die KI bitten, jedes Dokument in einen Codeblock zu setzen.

## Lizenz

Dokumente, Lösungen und Berichte stehen unter [CC BY 4.0](../LICENSES/CC-BY-4.0.txt) (Namensnennung), die Programme (`erzeuge.py`, `pruefen.py`, `werkzeuge/`, Workflows) unter der [Apache License 2.0](../LICENSES/Apache-2.0.txt) wie Ablago selbst. Details in [LICENSE](../LICENSE).
