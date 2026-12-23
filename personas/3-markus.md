# 3 · Haushalts-Admin – Markus (Kernfokus)

![Markus am Schreibtisch mit NAS](grafiken/persona-3-markus.svg)

- **Wer:** Markus (45), IT-affin, betreibt ein NAS mit Docker. Eigenheim, Familie, ein paar Fahrzeuge.
- **Ziele:** eigene Mappentypen bauen (Haus → Heizung → Wartungsvertrag → Rechnung), Rechte für die Familie, Zugriff von unterwegs, Postfach und Scanner anbinden, Sicherung nach 3-2-1.
- **Typische Aufgaben:** Mappentypen und Ansichten entwerfen, Berechtigungen testen, Pakete installieren, Updates einspielen, Protokoll lesen.
- **Stolpersteine:** versteckte Einstellungen, fehlende Technik-Doku, Updates, die etwas ändern, ohne es zu sagen.
- **Braucht:** Werkbank-Stufe Haushalt, Administratorhandbuch, API und Konsole, Release-Notizen, Vollexport.

Markus richtet Ablago **für Lena und Jonas** ein. Was er baut, müssen die beiden verstehen.

## Ihr Alltag in Papier

Im Demo-Satz: **Markus Winkler** mit Anja, Ahornweg 7 in Ahornfeld (alles erfunden). Die Dokumente liegen unter [`demodaten/ausgabe/markus/`](../demodaten/ausgabe/markus/), die richtige Antwort zu jedem Dokument steht in [`demodaten/markus/`](../demodaten/markus/).

<!-- demodaten:anfang -->
Im Demo-Satz hat diese Persona **192 Dokumente** in 9 Lebensläufen. Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.

- **[M1 · Heizung – das Leitbeispiel des Satzes](../demodaten/markus/m1-heizung/)** · 23 Dokumente · 1 bewusste Lücke  
  2014 lässt Markus die alte Heizung durch eine Gas-Brennwerttherme ersetzen. Der Hersteller gibt 5 Jahre Garantie, wenn jährlich gewartet wird und der Kaufbeleg vorliegt. Ab 2016 wartet derselbe Fachbetrieb die Therme über einen Vertrag, jedes Jahr im Oktober. 2021 fällt eine laute Pumpe auf, im Februar 2022 wird sie getauscht. 2024 steigt die Pauschale. Der Schornsteinfeger prüft alle zwei Jahre. 2026 lässt sich Markus beraten und holt ein Angebot für eine Wärmepumpe ein – entschieden ist noch nichts.
- **[M2 · Gasvertrag – Vertrag → Rechnung → Kündigung](../demodaten/markus/m2-gasvertrag/)** · 13 Dokumente  
  Markus bezieht Gas von den Stadtwerken Ahornfeld, die auch seinen Strom liefern. Drei Jahresabrechnungen mit Abschlagsplan. Im Oktober 2024 kündigen die Stadtwerke eine Preiserhöhung an; Markus nutzt sein Sonderkündigungsrecht und wechselt zu Nordgas. Die Stadtwerke beliefern bis 31.12.2024 und schicken eine Schlussrechnung. Der Stromvertrag bleibt.
- **[M3 · Auto – Kauf, Zulassung, Versicherung, Werkstatt, HU](../demodaten/markus/m3-auto/)** · 25 Dokumente  
  Markus kauft im März 2022 einen gebrauchten Kombi beim Autohaus Feldmann, lässt ihn zu und versichert ihn bei Hanse Mobil. Feldmann übernimmt Inspektionen, Bremsen und Räderwechsel. Die HU 2023 ist ohne Mängel, 2025 gibt es einen geringen Mangel, der eine Woche später behoben wird. Der Versicherungsbeitrag sinkt erst und steigt 2025 wegen der Typklasse.
- **[M4 · Papiere, Arbeit und Gesundheit](../demodaten/markus/m4-papiere-arbeit-gesundheit/)** · 32 Dokumente  
  Der „Ordner Persönliches“ von Markus: Ausweise, Urkunden, Steuer-ID, der Job als Systembetreuer bei Technova mit Bildschirm-Vorsorge und Lohnsteuerbescheinigungen, eine Rückenblockade mit Krankmeldung und Physiotherapie, Impfungen vor einer Reise, Riester-Vertrag und Renteninformation.
- **[M5 · Girokonto – fünf Jahre Kontoauszüge (Ungleichgewicht für dms #1672)](../demodaten/markus/m5-girokonto/)** · 64 Dokumente  
  Markus lädt alle Kontoauszüge seit 2021 hoch – 60 Stück. Danach sind Kontoauszüge der mit Abstand häufigste Typ der Ablage. Genau dann darf ein Versicherungsschein (m3-03) oder ein Bankbrief (l5-05) nicht „sicher Kontoauszug“ werden. Die Schreibweise des Zeitraums wechselt 2023 und 2024 wie bei echten Banken.
- **[M6 · Versicherungen und Versorger – Versicherungsschein oder Beitragsrechnung?](../demodaten/markus/m6-versicherungen-versorger/)** · 12 Dokumente  
  Vier Absender, je zwei bis drei Dokumentarten, die sich zum Verwechseln ähnlich sehen: Versicherungsschein, Nachtrag und Beitragsrechnung; Vertragsbestätigung, Abschlagsänderung und Jahresabrechnung; Rechnung, Zahlungserinnerung und Mahnung.
- **[M7 · Fallen für Felder – viele Daten, viele Beträge, Nummern ohne Kennwort](../demodaten/markus/m7-fallen-felder/)** · 11 Dokumente  
  Zehn Schreiben verschiedener Absender, bei denen „Aus Dokument ausfüllen“ leicht das falsche Datum, den falschen Betrag oder die falsche Nummer nimmt. In `hinweise` steht jeweils, welche Werte richtig sind und welche nicht.
- **[M8 · Motorrad – Kauf und zwei Hauptuntersuchungen, die zweite mit QR-Code zum digitalen Bericht (DUB)](../demodaten/markus/m8-motorrad/)** · 5 Dokumente  
  Markus kauft im März 2023 ein gebrauchtes Motorrad bei Zweirad Tannert. Die HU im April 2024 ist ohne Mängel, ebenso die im April 2026 – deren Bericht trägt erstmals einen QR-Code zum digitalen Untersuchungsbericht beim Kraftfahrt-Bundesamt. Beide Berichte sind zweiseitige Scans im typischen Aufbau der Prüforganisationen.
- **[M9 · Briefe, die jeder einmal bekommt](../demodaten/markus/m9-seltene-briefe/)** · 7 Dokumente  
  Briefe, für die Ablago lange keine passende Art kannte oder die es falsch einsortiert hat (dms-registry #391): das Zwischenzeugnis vom Arbeitgeber, die Verwarnung nach dem Falschparken, der Nachtrag zur Versicherung mit beigelegter Beitragsrechnung, der Kostenplan vom Zahnarzt. Dazu Post ohne passenden Mappentyp: die Auskunft über gespeicherte Daten und die Zugangsdaten für ein Kundenportal.
<!-- demodaten:ende -->

## Wie gut Ablago heute zurechtkommt

<!-- pruefstand:anfang -->
Bei **87 %** der Dokumente dieser Persona (161 von 185) steht der richtige Mappentyp als erster Vorschlag da: Ablago 0.355.1 ohne KI-Pakete, gemessen am 21.12.2026 ([Bericht](../demodaten/berichte/2026-12-21T1212.md)). Werbung und Infopost zählen nicht mit.
<!-- pruefstand:ende -->

Den Wert misst der [Prüfstand](../demodaten/README.md) jede Woche neu. Zum Vergleich: Claude, ein großes KI-Modell, traf im [Blindversuch vom 01.12.2026](../demodaten/blindversuch/auswertung.md) 75 %.

---

[Zurück zu allen Personas](README.md)
