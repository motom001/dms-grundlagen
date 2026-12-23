# Issues richtig anlegen

Jede Rückmeldung zu Ablago ist willkommen, auf Deutsch oder Englisch. Damit sie schnell bei der richtigen Person landet, hilft ein Issue mit diesen Angaben.

## Wohin

| Worum es geht | Repository |
|---|---|
| Ablago selbst: Weboberfläche, Server, Handbücher | [motom001/dms](https://github.com/motom001/dms/issues/new/choose) |
| Pakete im Katalog (Mappentypen, Erkennung, Vorlagen) | [motom001/dms-registry](https://github.com/motom001/dms-registry/issues) |
| Clients (Homey, Python, Apps) | [motom001/dms-clients](https://github.com/motom001/dms-clients/issues) |
| Home Assistant | [motom001/dms-clients-homeassistant](https://github.com/motom001/dms-clients-homeassistant/issues) |
| Diese Grundlagen: Personas, Grundsätze, Anwendungsfälle, Elemente, Demo-Daten | [motom001/dms-grundlagen](https://github.com/motom001/dms-grundlagen/issues) |

Unsicher? Dann in [motom001/dms](https://github.com/motom001/dms/issues/new/choose). Wir verschieben es bei Bedarf.

**Eine mögliche Sicherheitslücke kommt nie in ein öffentliches Issue.** Dafür gilt die [Sicherheitsrichtlinie](https://github.com/motom001/dms/security/policy).

## Was hineingehört

- **Als User Story:** „Als *Rolle* möchte ich *was*, damit *wozu*.“ Die Vorlagen in motom001/dms geben das vor.
- **Für wen:** eine oder mehrere [Personas](../personas/README.md), etwa „Einsteiger-Familie“ oder „Vermieter“. Das hilft beim Abwägen, ob etwas Lena einfacher macht oder schwerer.
- **Bei einem Fehler:** Schritte zum Nachstellen, was du erwartet hast, was stattdessen passiert ist, die Ablago-Version (unter „Über Ablago“ im Menü unter deinem Namen) und die Installationsart. Am einfachsten: *Werkbank → Systemzustand → Version und Updates → „Übersicht für GitHub kopieren“*.
- **Bezug zu den Grundlagen,** wenn es passt: die Nummer eines Anwendungsfalls (z. B. W12 oder Fall 7), eines Musters im [Musterkatalog](../grundsaetze/musterkatalog.md) (z. B. C5) oder ein Dokument aus den [Demo-Daten](../demodaten/README.md) (z. B. `l5-06`).
- **Bildschirmfotos nur mit erfundenen Daten,** etwa aus den Demo-Daten.

## Was danach passiert

Der Maintainer setzt die Labels: die Art (`bug`, `enhancement`, `documentation`), die Zielgruppen und bei Fehlern die Schwere (`schwere: niedrig` bis `schwere: kritisch`). Nach der Schwere richtet sich unter anderem, ob ein Release zu `:stabil` aufrückt. Wie es mit einem Wunsch weitergeht (Diskussion, Freigabe, Umsetzung), steht im [Entwicklerhandbuch](https://help.ablago.app/entwickler/aktuell/).

Wer beim ersten Ausprobieren gleich alles festhalten will, nimmt die Anleitung [Erster Eindruck](erster-eindruck.md): Eine KI hört mit und entwirft am Ende die Issues.
