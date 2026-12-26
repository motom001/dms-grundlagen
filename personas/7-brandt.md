# 7 · Kleinbetrieb – Tischlerei Brandt (Fokus)

![Büroleiterin und IT-Dienstleister vor der Tischlerei](grafiken/persona-7-brandt.svg)

- **Wer:** 12 Mitarbeitende, Büroleiterin Frau Brandt, ein externer IT-Dienstleister betreut Microsoft 365 und einen kleinen Server.
- **Ziele:** Aufträge, Rechnungen, Lieferanten, Personalakten (streng getrennt), Urlaubsvertretung, Post per E-Mail und Scanner.
- **Administration:** Der IT-Dienstleister installiert und aktualisiert, die Büroleiterin pflegt Benutzer und Mappentypen.
- **Braucht:** Anmeldung über Microsoft 365, Zwei-Faktor, Archivmodus, Rechte je Rolle, Postfächer, Vertretung.
- **Rechte beim Verwalten:** Der Dienstleister und die Büroleiterin bekommen jeweils nur die Bereiche der Werkbank, die sie brauchen ([Wer darf Ablago verwalten?](https://help.ablago.app/admin/aktuell/verwalten/)).
- **Lücke heute:** Aufträge mit Angeboten als eigene Klammer und Personalakten als fertiges Paket fehlen noch.

## Ihr Alltag in Papier

Im Demo-Satz: die **Tischlerei Brandt** mit Aufträgen, Lieferanten, Maschinen und Fuhrpark (alles erfunden). Die Dokumente liegen unter [`demodaten/ausgabe/brandt/`](../demodaten/ausgabe/brandt/), die richtige Antwort zu jedem Dokument steht in [`demodaten/brandt/`](../demodaten/brandt/).

<!-- demodaten:anfang -->
Im Demo-Satz hat diese Persona **73 Dokumente** in 10 Lebensläufen. Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.

- **[T1 · Einbauküche für eine Kundin – von der Anfrage bis zur Reklamation](../demodaten/brandt/t1-einbaukueche/)** · 10 Dokumente  
  Frau Seidel fragt eine Küche nach Maß an. Die Tischlerei misst auf, schickt ein Angebot, bekommt den Auftrag und stellt den Abschlag. Das Material kommt vom Holzhändler auf Kommission. Nach Montage und Abnahme folgt die Schlussrechnung. Im Sommer verziehen sich zwei Fronten – Reklamation und Austausch unter Gewährleistung.
- **[T2 · Holzhändler – Konditionen, Lieferscheine und Rechnungen](../demodaten/brandt/t2-holzhaendler/)** · 22 Dokumente  
  Zu Jahresbeginn kommen Preisliste und Rahmenvereinbarung. Danach etwa monatlich Lieferschein und Rechnung. Im Mai gibt es eine Teillieferung; die Rechnung berechnet nur das Gelieferte. Die Lieferung im April ist für den Kundenauftrag Seidel (T1).
- **[T3 · Formatkreissäge – mit fehlender Prüfung 2025](../demodaten/brandt/t3-formatkreissaege/)** · 6 Dokumente · 1 bewusste Lücke  
  Die Tischlerei kauft Ende 2022 eine neue Formatkreissäge. Die Anleitung verlangt eine jährliche Sicherheitsprüfung; 2023 und 2024 gibt es Protokolle. Gerlach wartet die Maschine. Die Prüfung im November 2025 fehlt – Stichtag des Satzes ist der 01.10.2026.
- **[T4 · Werkzeugbestellung – Bestellung, Teillieferung und Rechnung](../demodaten/brandt/t4-werkzeugbestellung/)** · 4 Dokumente  
  Frau Brandt bestellt Sägeblätter und Beschläge. Ein Artikel kommt später; erst danach kommt die Rechnung über alles.
- **[T5 · Arbeitsschutz – Pflichtvorsorge in der Werkstatt](../demodaten/brandt/t5-arbeitsschutz/)** · 2 Dokumente  
  Die Tischlerei schickt zwei Mitarbeitende zur Pflichtvorsorge wegen Lärm und Holzstaub. Frau Brandt legt die Vorsorgebescheinigungen je Person ab und braucht die nächsten Termine.
- **[T6 · Plattenhandel – Angebot, Auftragsbestätigung, Rechnung, Gutschrift](../demodaten/brandt/t6-plattenhandel/)** · 5 Dokumente  
  Vier Schreiben eines Lieferanten mit fast gleicher Positionstabelle. Nur Überschrift und Kleingedrucktes unterscheiden sie. Eine Platte kommt beschädigt an und wird gutgeschrieben.
- **[T7 · Betriebspapiere: Meisterbrief, Vorsorgen, Firmentransporter](../demodaten/brandt/t7-betrieb-papiere/)** · 7 Dokumente  
  Für die Betriebsprüfung der Berufsgenossenschaft sucht Frau Brandt Meisterbrief und Handwerkskarte zusammen. Dazu Vorsorgen für Lackierer, Azubi und Feuchtarbeit sowie die HU-Berichte des Firmentransporters.
- **[T8 · Fuhrpark – Erdgas-Kombi und Kompakttraktor der Tischlerei: Fahrzeugpapiere, HU mit Gasanlagenprüfung, Zweitschrift](../demodaten/brandt/t8-fuhrpark/)** · 11 Dokumente  
  Die Tischlerei fährt seit 2015 einen Kombi mit Erdgasantrieb (Fahrzeugbrief, CoC, Fahrzeugschein). Die HU im Mai 2026 kommt mehr als zwei Monate zu spät; der Prüfer stellt zwei erhebliche Mängel an der Bremse fest, die noch während der Prüfung behoben werden – Ergebnis ohne erkennbare Mängel. Am selben Tag gibt es die Gasanlagenprüfung als eigenes Blatt. Für den Kompakttraktor auf dem Holzplatz fordert Frau Brandt eine Zweitschrift des HU-Berichts an; unter „km-Stand“ stehen dort Betriebsstunden. Der 12-t-Lkw mit Pritsche und Ladekran wurde 2020 als Fahrgestell (CoC unvollständig) gekauft und mit Aufbau einzeln genehmigt; er muss halbjährlich zur Sicherheitsprüfung.
- **[T9 · Büro: Kostenstellen, Verfahren und eine Auskunft – nur Mappen, keine Dokumente](../demodaten/brandt/t9-buero/)** · 0 Dokumente  
  Frau Brandt ordnet ihr Büro. Rechnungen sollen Kostenstelle und Sachkonto tragen, für die Betriebsprüfung schreibt sie auf, wie Belege hereinkommen und wer sichert. Eine Kundin fragt, welche Daten die Tischlerei über sie hat.
- **[T10 · Die Firma selbst – Gründung, Register, Berufsgenossenschaft und Haftpflicht](../demodaten/brandt/t10-firma/)** · 6 Dokumente  
  Sabine Brandt gründet die Tischlerei 2012 als GmbH. Dazu gehören Gesellschaftsvertrag, Handelsregister und Betriebsnummer. Jedes Frühjahr kommt der Beitragsbescheid der Berufsgenossenschaft, jeden Januar die Rechnung der Betriebshaftpflicht. Beim Kennenlernen fragt Ablago genau nach diesen Papieren.
<!-- demodaten:ende -->

## Wie gut Ablago heute zurechtkommt

<!-- pruefstand:anfang -->
Bei **76 %** der Dokumente dieser Persona (51 von 67) steht der richtige Mappentyp als erster Vorschlag da: Ablago 0.356.0 ohne KI-Pakete, gemessen am 23.12.2026 ([Bericht](../demodaten/berichte/2026-12-23T0649.md)). Werbung und Infopost zählen nicht mit.
<!-- pruefstand:ende -->

Den Wert misst der [Prüfstand](../demodaten/README.md) jede Woche neu. Zum Vergleich: Claude, ein großes KI-Modell, traf im [Blindversuch vom 01.12.2026](../demodaten/blindversuch/auswertung.md) 70 %.

---

[Zurück zu allen Personas](README.md)
