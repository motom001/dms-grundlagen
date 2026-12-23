# 5 · Vermieter – Herr Özdemir (Fokus)

![Herr Özdemir vor seinem Mietshaus mit Photovoltaik](grafiken/persona-5-oezdemir.svg)

- **Wer:** angestellt, besitzt zwei kleine Mehrfamilienhäuser mit sechs Wohnungen und einer Photovoltaik-Anlage. Ein Steuerberater macht die Anlage V.
- **Ziele:** Nebenkostenabrechnung, Mieterwechsel, Handwerkerrechnungen je Objekt, Belege je Steuerjahr, Zählerstände.
- **Stolpersteine:** der Aufbau der Mappentypen (Objekt → Wohnung → Mietvertrag → Mieter), der Export im richtigen Format.
- **Braucht:** ein Paket „Vermietung“, Export für den Steuerberater, Fristen, Vorlagen.

## Ihr Alltag in Papier

Im Demo-Satz: **Kemal Özdemir**, Birkenallee 31 in Ahornfeld, mit Haus A (Ulmenstraße 10) und Haus B (alles erfunden). Die Dokumente liegen unter [`demodaten/ausgabe/oezdemir/`](../demodaten/ausgabe/oezdemir/), die richtige Antwort zu jedem Dokument steht in [`demodaten/oezdemir/`](../demodaten/oezdemir/).

<!-- demodaten:anfang -->
Im Demo-Satz hat diese Persona **61 Dokumente** in 7 Lebensläufen. Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.

- **[Ö1 · Mieterwechsel Wohnung 2 im Haus Ulmenstraße 10](../demodaten/oezdemir/oe1-mieterwechsel/)** · 6 Dokumente  
  Frank Neumann wohnt seit 2016 in Wohnung 2 und kündigt Ende 2024 zum 31.03.2025. Bei der Abnahme fallen zwei Bohrlöcher in den Badfliesen auf. Im April wird renoviert, ab Mai wohnt Julia Hartmann dort, zu einer höheren Miete. Die Kaution von Herrn Neumann wird im Juni abgerechnet, ein Teil bleibt bis zur Betriebskostenabrechnung einbehalten.
- **[Ö2 · Nebenkosten Haus A – Belege rein, Abrechnungen raus](../demodaten/oezdemir/oe2-nebenkosten/)** · 17 Dokumente  
  Für Haus A kommen über das Jahr Grundsteuerbescheid, Versicherung, Müll, Wasser und Hausmeister-Rechnungen. Daraus macht Herr Özdemir je Wohnung eine Betriebskostenabrechnung, für 2024 im Oktober 2025 und für 2025 im September 2026. Bei Wohnung 2 wechselt 2025 der Mieter (Ö1).
- **[Ö3 · Zähler – Fotos am Zähler und Ablesebelege](../demodaten/oezdemir/oe3-zaehler/)** · 7 Dokumente  
  Zum Jahresende fotografiert Herr Özdemir Hauptwasserzähler und Allgemeinstrom im Keller. Der Messdienst liest die Heizkostenverteiler ab und hinterlässt einen Beleg. Bei Wohnung 2 gab es 2025 eine Zwischenablesung wegen des Mieterwechsels.
- **[Ö4 · Haus B – Dachrinne mit Gewährleistung und eine Lücke bei den Rauchmeldern](../demodaten/oezdemir/oe4-haus-b/)** · 5 Dokumente · 1 bewusste Lücke  
  Die alten Dachrinnen an Haus B sind undicht. Herr Özdemir holt ein Angebot ein, lässt im September 2024 erneuern, nimmt ab und bezahlt die etwas höhere Schlussrechnung. Im Mai 2025 prüft der Messdienst die Rauchmelder – für Wohnung 2 fehlt der Nachweis, weil dort niemand öffnete.
- **[Ö5 · Grundsteuer – Bescheid, Einspruch und Erlass](../demodaten/oezdemir/oe5-grundsteuer/)** · 8 Dokumente  
  Herr Özdemir hält die Wohnfläche im Grundsteuerwertbescheid für falsch und legt Einspruch ein; das Finanzamt ändert den Bescheid. Für die leerstehende Wohnung beantragt er bei der Stadt einen Teilerlass.
- **[Ö6 · Haus B: Unterlagen, Zähler und der Transporter](../demodaten/oezdemir/oe6-haus-b-zaehler-transporter/)** · 15 Dokumente  
  Für Haus B sammelt Herr Özdemir Kaufvertrag, Grundbuch, Energieausweis und Lageplan. Die Zähler liest er selbst ab oder bekommt Ablesekarten. Für den Hausmeisterdienst hat er einen kleinen Transporter mit Hauptuntersuchung. Gegen den Abwassergebührenbescheid legt er Widerspruch ein.
- **[Ö7 · Oldtimer – alter Fahrzeugbrief, Oldtimer-Gutachten nach § 23 StVZO und neue Zulassung mit H-Kennzeichen](../demodaten/oezdemir/oe7-oldtimer/)** · 3 Dokumente  
  Herr Özdemir hat das Coupé seines Vaters übernommen. Der alte Fahrzeugbrief von 1979 liegt noch im Ordner. 2025 lässt er das Auto als Oldtimer begutachten und mit H-Kennzeichen zulassen; dafür bekommt er eine neue Zulassungsbescheinigung Teil I.
<!-- demodaten:ende -->

## Wie gut Ablago heute zurechtkommt

<!-- pruefstand:anfang -->
Bei **70 %** der Dokumente dieser Persona (43 von 61) steht der richtige Mappentyp als erster Vorschlag da: Ablago 0.355.1 ohne KI-Pakete, gemessen am 21.12.2026 ([Bericht](../demodaten/berichte/2026-12-21T1212.md)). Werbung und Infopost zählen nicht mit.
<!-- pruefstand:ende -->

Den Wert misst der [Prüfstand](../demodaten/README.md) jede Woche neu. Zum Vergleich: Claude, ein großes KI-Modell, traf im [Blindversuch vom 01.12.2026](../demodaten/blindversuch/auswertung.md) 67 %.

---

[Zurück zu allen Personas](README.md)
