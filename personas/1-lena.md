# 1 · Einsteiger-Familie – Lena (Kernfokus)

![Lena mit ihrem Sohn Jonas vor dem Mietshaus, in dem sie wohnen](grafiken/persona-1-lena.svg)

- **Wer:** Lena Becker (38) und Tom (40) mit ihrem Sohn Jonas (16), Mietwohnung. Lena kümmert sich um den Papierkram. Kein IT-Hintergrund.
- **Ziele:** Belege schnell wiederfinden, keine Fristen verpassen, Tom soll selbst nachschauen können.
- **Typische Aufgaben:** Post fotografieren und zuordnen, eine Mappe für einen Vertrag anlegen, nach „Waschmaschine“ suchen, an eine Kündigungsfrist erinnern lassen, die Sicherung einschalten.
- **Stolpersteine:** Fachwörter, zu viele Einstellungen, die Frage „Was muss ich überhaupt einrichten?“, Angst, Daten zu verlieren.
- **Braucht:** fertige Pakete statt leerer Werkbank, gute Voreinstellungen, eine Einrichtung in wenigen Schritten, Hilfe mit Bildern, eine Sicherung, die einfach läuft.
- **Erfolg:** Nach einer Stunde liegt die erste Mappe mit Dokument in Ablago, die Sicherung läuft, und Lena musste nichts nachschlagen.

Lena **administriert selbst**: Sie ist Einsteigerin und Administratorin zugleich.

## Ihr Alltag in Papier

Im Demo-Satz: **Lena Becker** mit Tom und Jonas, Lindenstraße 23 in Ahornfeld (alles erfunden). Die Dokumente liegen unter [`demodaten/ausgabe/lena/`](../demodaten/ausgabe/lena/), die richtige Antwort zu jedem Dokument steht in [`demodaten/lena/`](../demodaten/lena/).

<!-- demodaten:anfang -->
Im Demo-Satz hat diese Persona **93 Dokumente** in 11 Lebensläufen. Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.

- **[L1 · Waschmaschine – der Auslöser aus Lenas Persona](../demodaten/lena/l1-waschmaschine/)** · 5 Dokumente  
  Lena kauft 2021 eine Waschmaschine und schließt an der Kasse eine Garantieverlängerung ab. Der Kassenbon ist ein Thermobon und verblasst. Im März 2026 pumpt die Maschine nicht mehr ab; der Kundendienst schätzt die Kosten, die Garantie übernimmt sie, die Rechnung geht direkt dorthin.
- **[L2 · Handyvertrag – Vertrag → Rechnung → Kündigung](../demodaten/lena/l2-handyvertrag/)** · 18 Dokumente  
  Lena schließt 2023 einen Handyvertrag bei Funkwelt mit 24 Monaten Laufzeit ab. 2025 steigt der Preis um 2 €. Nach Ende der Mindestlaufzeit kündigt sie im März 2026; Funkwelt bestätigt und lockt mit einem Rabatt, Lena wechselt trotzdem zu Netzstern und nimmt die Nummer mit.
- **[L3 · Mietwohnung – Genossenschaftswohnung der Familie Becker](../demodaten/lena/l3-mietwohnung/)** · 10 Dokumente  
  Lena und Tom ziehen 2019 in eine Genossenschaftswohnung. Jedes Jahr kommt die Betriebskostenabrechnung, 2022 mit hoher Nachzahlung wegen Gas. Ende 2024 steigt die Miete, Rauchmelder werden regelmäßig geprüft.
- **[L4 · Hausratversicherung – mit bewusster Lücke](../demodaten/lena/l4-hausrat/)** · 6 Dokumente · 1 bewusste Lücke  
  Lena zahlt jedes Jahr ihre Hausratversicherung. 2025 wird ihr Fahrrad am Bahnhof gestohlen; sie meldet den Schaden, die Versicherung zahlt 490 €. Den Versicherungsschein hat Lena nie abgelegt.
- **[L5 · Girokonto und Kreditkarte – Zeiträume in vielen Schreibweisen](../demodaten/lena/l5-konto-karte/)** · 11 Dokumente  
  Lena eröffnet 2023 ein Girokonto bei der Ahornbank und stellt einen Freistellungsauftrag. Die Bank schickt Kontoauszüge und Finanzstatus, später eine Preisänderung. Dazu hat sie eine Kreditkarte, deren Abrechnung „vom … bis einschl. …“ schreibt. Im Briefkopf der Bank steht keine USt-IdNr.
- **[L6 · Familie und Ämter – Kindergeld für Jonas](../demodaten/lena/l6-familie-aemter/)** · 9 Dokumente  
  Die Familienkasse prüft das Kindergeld für Jonas. Lena braucht dafür eine Schulbescheinigung, eine Meldebescheinigung und sucht die Geburtsurkunde. Am Ende kommt der Bescheid.
- **[L7 · Online-Bestellungen und Nebenkosten-Nachweis](../demodaten/lena/l7-bestellungen/)** · 6 Dokumente  
  Lena bestellt einen Wasserkocher und Handtücher; die Handtücher gehen zurück. Der Vermieter schickt die Bescheinigung über haushaltsnahe Dienstleistungen aus der Nebenkostenabrechnung.
- **[L8 · Werbung und Infopost – nichts davon gehört in eine Mappe](../demodaten/lena/l8-werbung-infopost/)** · 10 Dokumente  
  Was neben den wichtigen Briefen sonst noch kommt: Werbung, Newsletter, Kundenzeitschrift, Gewinnspiel, Spendenaufruf. Ablago soll hier nichts oder höchstens „unsicher“ vorschlagen. Mehrere Stücke kommen von Absendern, die Lena schon kennt (Bank, Versicherung, Vermieter) – genau das macht sie gefährlich.
- **[L9 · Arbeit in der Kita und Gesundheit](../demodaten/lena/l9-arbeit-gesundheit/)** · 11 Dokumente  
  Lena arbeitet als Erzieherin in einer städtischen Kita. Dazu gehören Pflichtvorsorgen, zweimal eine Krankmeldung, eine Grippeimpfung beim Betriebsarzt und die Betriebsrente. Beim Hausarzt fällt ein Eisenmangel auf.
- **[L10 · Fahrrad – vom gestohlenen Rad zum neuen](../demodaten/lena/l10-fahrrad/)** · 4 Dokumente  
  Lena kauft 2022 ein Trekkingrad. Im Juli 2025 wird es am Bahnhof gestohlen, die Hausratversicherung zahlt (L4). Vom Geld kauft sie im August ein neues, lässt sich einen Fahrradpass mit der Rahmennummer geben und bringt es im Frühjahr zur Inspektion.
- **[L11 · Toms Arbeit in der Spedition](../demodaten/lena/l11-toms-arbeit/)** · 3 Dokumente  
  Tom arbeitet seit 2018 im Lager einer Spedition. Lena hebt für ihn den Arbeitsvertrag auf, dazu das Schreiben zum Aufstieg als Schichtleiter und die Lohnabrechnungen, die früher lose in der Schublade lagen.
<!-- demodaten:ende -->

## Wie gut Ablago heute zurechtkommt

<!-- pruefstand:anfang -->
Bei **80 %** der Dokumente dieser Persona (61 von 76) steht der richtige Mappentyp als erster Vorschlag da: Ablago 0.356.0 ohne KI-Pakete, gemessen am 23.12.2026 ([Bericht](../demodaten/berichte/2026-12-23T0649.md)). Werbung und Infopost zählen nicht mit.
<!-- pruefstand:ende -->

Den Wert misst der [Prüfstand](../demodaten/README.md) jede Woche neu. Zum Vergleich: Claude, ein großes KI-Modell, traf im [Blindversuch vom 01.12.2026](../demodaten/blindversuch/auswertung.md) 63 % (92 %, wenn Rechnungen in der Vertragsmappe nicht als Fehler zählen).

---

[Zurück zu allen Personas](README.md)
