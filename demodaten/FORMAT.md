# Format

```
gemeinsam/organisationen.yaml   alle erfundenen Absender (eine Quelle für Name, Anschrift, Nummern)
gemeinsam/personen.yaml         Personas und ihre Haushalte (Empfänger)
<persona>/<lebenslauf>/
  lebenslauf.yaml               Überblick: Ding, Zeitraum, erwartete Mappen (wie beispiele.yaml), Lücken, Testfragen
  NN-<kurzname>.md              ein Dokument: YAML-Kopf = richtige Antwort, darunter der Text des Dokuments
```

## Kopf eines Dokuments

```yaml
id: m1-07                 # eindeutig im ganzen Satz
datum: 2016-09-15         # Datum auf dem Dokument
form: pdf                 # pdf | scan | foto | email | xrechnung | zugferd
layout: blatt             # optional: ohne Briefkopf und Anschrift (Formular, Ausweis, Urkunde, Seite aus einem Heft)
                          # oder hu-bericht: Prüfbericht zur HU, zwei Seiten; Angaben im Block hu: (fin, kennzeichen, km,
                          # bericht_nr, naechste_text, optional qr und such_id) – Beispiel markus/m8-motorrad;
                          # hu.vorlage: b (QR oben links, Gebühren, optional zweitschrift: true, seiten: 1) oder
                          # oder zb1: Fahrzeugschein im amtlichen Raster, Werte im Block zb1: je Feldkürzel (A, B, 2.1, E …,
                          # D.2b/D.2c/5b = Folgezeilen), zb1_nr; zb1_seite: rueck + zb1_stempel: [...] für die Rückseite
                          # c (Kasten „KBA Abrufdaten“, Mängelliste maengel_liste mit behoben: true, berechnung,
                          # Plakette; art: gap für die Gasanlagenprüfung) – Beispiele markus/m3-auto, brandt/t8-fuhrpark
seltenheit: selten        # selten | haeufig
absender: kessler         # Schlüssel aus gemeinsam/organisationen.yaml
empfaenger: winkler       # Schlüssel aus gemeinsam/personen.yaml
dokumentart: Vertrag      # Angebot, Rechnung, Vertrag, Bescheid, Protokoll …
titel: Wartungsvertrag Gas-Brennwerttherme
erwartung:
  mappe: vertrag_wartung  # Schlüssel einer Mappe aus lebenslauf.yaml – oder `keine` (siehe unten)
  weitere_mappen: [wartung_heizung]  # wo das Dokument zusätzlich hingehört (Verknüpfung)
  felder:                 # Feldwerte, die sich aus diesem Dokument ablesen lassen
    vertragsnummer: WV-1043
  kurzfassung: >-
    Ein bis zwei Sätze, wie Ablago das Dokument zusammenfassen sollte.
verwechselbar_mit: [rechnung_bestellung:rechnung]  # optional: Typen, mit denen das Dokument leicht verwechselt wird
hinweise:                 # optional: Fallen, Fehler im Scan, Bezug zu Testfragen
  - …
```

**Formen und Zusätze** (seit 26.11.2026, Ausgabe unter `ausgabe/` mit passender Endung):

| Form | Datei | Zusätze im Kopf |
|---|---|---|
| `pdf` | `.pdf` mit Textebene | `sprache: en` für englische Schreiben (Datum, Sprache) |
| `scan` | `.pdf` nur Bild | `scan: schlecht` – schief, grob, Streifen (Fehler der Texterkennung erwartet) |
| `foto` | `.jpg` Handyfoto | `foto: teilweise` – Blatt nur teilweise im Bild |
| `email` | `.eml` | erste Textzeile `Betreff: …`; `anhang: { name: Datei.pdf, text: … }` hängt ein PDF an (Absender wie die Mail) |
| `xrechnung` | `.xml` (CII, XRechnung 3.0) | Block `erechnung` (Pflicht) |
| `zugferd` | `.pdf` mit eingebetteter `factur-x.xml` (EN 16931) | Block `erechnung` (Pflicht); der Text ist die Sichtfassung |

```yaml
erechnung:
  nummer: SW-26-03311
  kundennummer: '50771'        # oder kaeufer_referenz (Leitweg-ID)
  leistung_von: '2026-03-01'   # optional, mit leistung_bis
  lieferdatum: '2026-03-15'    # optional
  faellig: '2026-04-01'
  zahlung: { art: ueberweisung, iban: … }   # oder { art: lastschrift }
  zahlungsbedingung: …         # optional, Freitext
  positionen:
  - { text: Fachbuch, menge: 1, preis: 42.99, satz: 7 }   # Nettopreis; einheit optional (Standard C62)
```

Netto, Steuer je Satz und Gesamt rechnet `erzeuge.py` (kaufmännisch gerundet je Satz). Die erwarteten Beträge in `erwartung` müssen dazu passen.

**Kein passender Typ:** Werbung, Newsletter, Kundenzeitschrift, Gewinnspiel und Ähnliches haben `erwartung.mappe: keine` und weder `weitere_mappen` noch `felder`. Richtig ist dann, **nichts** oder höchstens „unsicher“ vorzuschlagen; der Prüfstand wertet das als eigene Kennzahl „richtig nichts vorgeschlagen“. Ein „sicher“ oder „wahrscheinlich“ für irgendeinen Typ zählt als Fehler.

**Rechnungen** (Thomas, 1.12.2026): Eine Rechnung ist immer eine eigene Mappe `rechnung_bestellung:rechnung` mit Verweis auf das, wozu sie gehört – `gehoert_zu` (Vertrag, Wartung, Therapie, Bestellung) oder `betrifft` (Fahrzeug, Anschaffung, Mietobjekt). Sie liegt nie als Dokument in der Vertrags-, Wartungs- oder Fahrzeugmappe. Das gilt für jedes Schreiben mit eigenem Mappentyp: Fahrzeugschein und -brief (`fahrzeuge:zulassungsbescheinigung`), CoC und Abmeldung (`fahrzeuge:fahrzeugpapiere`), Gutachten und ABE (`fahrzeuge:gutachten`), Rückruf, Bescheid – jeweils eigene Mappe mit Verweis.

**Verwechsler:** `verwechselbar_mit` nennt die Mappentypen (`paket:schluessel`), mit denen das Dokument leicht verwechselt wird. Der Prüfstand kann damit „Verwechslung mit dem genannten Typ“ getrennt zählen.

Ob ein Absender beim Hochladen **neu** ist oder **schon vorhanden**, ergibt sich aus der Reihenfolge nach `datum`: Das erste Dokument eines Absenders legt ihn an.

## Text

Der Text unter dem Kopf ist der Inhalt des Dokuments in Markdown. Briefkopf, Anschrift und Fußzeile setzt später der Erzeuger aus `organisationen.yaml`; im Text steht nur, was **zusätzlich** auf dem Dokument steht. Bei `form: scan` stehen typische Fehler der Texterkennung im Abschnitt `hinweise`, nicht im Text.
