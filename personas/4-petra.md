# 4 · Für die Eltern sorgen – Petra und Geschwister (Fokus)

![Petra mit ihrer Mutter, Geschwister an verschiedenen Orten](grafiken/persona-4-petra.svg)

- **Wer:** Petra (52) und ihre zwei Brüder kümmern sich um die Mutter (81), die allein lebt. Drei Haushalte in verschiedenen Städten.
- **Ziele:** Vollmachten, Arztbriefe, Pflegekasse und Verträge der Mutter an einem Ort. Alle Geschwister sehen dasselbe. Keine Frist (Pflegegrad, Widerspruch) geht verloren.
- **Stolpersteine:** den Zugriff von außen sicher einrichten, sensible Gesundheitsdaten, wer was ändern darf.
- **Braucht:** Ansichten für eine Rolle („Mutter“), Aufgaben an Personen, Zwei-Faktor-Anmeldung, Zugriff von unterwegs, Abwesenheit und Vertretung.

## Ihr Alltag in Papier

Im Demo-Satz: **Petra Krüger** in Seefeld kümmert sich mit ihren Brüdern um ihre Mutter **Gertrud Lange** (81) in Bergstedt (alles erfunden). Die Dokumente liegen unter [`demodaten/ausgabe/petra/`](../demodaten/ausgabe/petra/), die richtige Antwort zu jedem Dokument steht in [`demodaten/petra/`](../demodaten/petra/).

<!-- demodaten:anfang -->
Im Demo-Satz hat diese Persona **59 Dokumente** in 7 Lebensläufen. Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.

- **[P1 · Pflegegrad – Kette mit Frist](../demodaten/petra/p1-pflegegrad/)** · 7 Dokumente  
  Nach einem Sturz beantragt Petra Pflegeleistungen für ihre Mutter. Der Medizinische Dienst kommt auf Pflegegrad 1, Petra legt fristgerecht Widerspruch ein, nach erneuter Begutachtung gibt es rückwirkend Pflegegrad 2. Danach kommen halbjährlich Leistungsübersichten.
- **[P2 · Vollmacht – mit bewusster Lücke](../demodaten/petra/p2-vollmacht/)** · 3 Dokumente · 1 bewusste Lücke  
  Gertrud Lange hat bei einer Notarin eine Vorsorgevollmacht für ihre drei Kinder beurkunden lassen und am selben Tag eine Betreuungsverfügung unterschrieben. Eine Patientenverfügung hat sie nie gemacht – oder sie ist nicht abgelegt.
- **[P3 · Arztbriefe – bewusst allgemein gehalten](../demodaten/petra/p3-arztbriefe/)** · 9 Dokumente  
  Hausärztin und Klinikum schreiben Befundberichte. Nach dem Sturz im November 2024 gibt es einen Entlassungsbrief mit Empfehlungen, die zu Pflegeantrag und Hausnotruf führen. Zwei Medikationspläne – nur der jüngere gilt.
- **[P4 · Rente und Alltag](../demodaten/petra/p4-rente-alltag/)** · 7 Dokumente  
  Jedes Jahr kommt die Rentenanpassung. Nach dem Sturz bekommt die Mutter einen Hausnotruf; die Rechnungen reicht Petra bei der Pflegekasse ein.
- **[P5 · Gesundheit – Physiotherapie, Impfungen, eigene Krankmeldung](../demodaten/petra/p5-gesundheit/)** · 8 Dokumente  
  Nach dem Arztbrief vom September 2025 verordnet die Hausärztin der Mutter Krankengymnastik. Im Herbst 2026 bekommt die Mutter die Grippeimpfung in der Apotheke; Petra fotografiert dafür den Impfpass. Petra selbst ist zwischendurch eine Woche krankgeschrieben.
- **[P6 · Reha der Mutter, Schwerbehindertenausweis, Petras Schilddrüse](../demodaten/petra/p6-reha-schwerbehinderung/)** · 19 Dokumente  
  Nach einem Klinikaufenthalt geht die Mutter in Reha. Danach beantragt Petra einen Schwerbehindertenausweis, widerspricht dem ersten Bescheid und bekommt einen höheren Grad. Nebenbei: Impfungen der Mutter, ihre Geburtsurkunde für die Rente, Petras eigene Medikamentenpläne und eine Krankmeldung.
- **[P7 · Nachlass des Vaters – Testament in amtlicher Verwahrung, Eröffnung, Erbschein, Kontovollmacht über den Tod hinaus](../demodaten/petra/p7-nachlass-vater/)** · 6 Dokumente  
  Walter und Gertrud Lange haben 2011 ein gemeinschaftliches Testament geschrieben und beim Amtsgericht hinterlegt. Walter hatte Petra 2016 eine Kontovollmacht über den Tod hinaus gegeben. Nach seinem Tod im November 2019 eröffnet das Nachlassgericht das Testament und benachrichtigt die Kinder. Die Bank will trotz Vollmacht für die Umschreibung einen Erbnachweis; Gertrud beantragt einen Erbschein. Die Rentenkasse zahlt den Vorschuss für das Sterbevierteljahr.
<!-- demodaten:ende -->

## Wie gut Ablago heute zurechtkommt

<!-- pruefstand:anfang -->
Bei **75 %** der Dokumente dieser Persona (44 von 59) steht der richtige Mappentyp als erster Vorschlag da: Ablago 0.356.0 ohne KI-Pakete, gemessen am 23.12.2026 ([Bericht](../demodaten/berichte/2026-12-23T0515.md)). Werbung und Infopost zählen nicht mit.
<!-- pruefstand:ende -->

Den Wert misst der [Prüfstand](../demodaten/README.md) jede Woche neu. Zum Vergleich: Claude, ein großes KI-Modell, traf im [Blindversuch vom 01.12.2026](../demodaten/blindversuch/auswertung.md) 90 %.

---

[Zurück zu allen Personas](README.md)
