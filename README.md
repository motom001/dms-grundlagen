# Ablago – Grundlagen

Versionsunabhängiges Wissen rund um [Ablago](https://github.com/motom001/dms), das für alle Clients gilt: warum es Ablago gibt, für wen wir bauen, nach welchen Grundsätzen sich jede Oberfläche richtet, welche Anwendungsfälle jeder Client abdecken soll und mit welchen Daten wir das prüfen.

Was zu einer bestimmten Version von Ablago gehört, bleibt bei Ablago selbst: das Benutzer- und das Administratorhandbuch für die Weboberfläche und die Bausteinseiten mit ihrem Code. Die Handbücher der Clients liegen bei den Clients.

| Bereich | Inhalt |
|---|---|
| [Warum Ablago](warum/) | Warum ein DMS, was Ablago kann |
| [Grundsätze](grundsaetze/) | Grundsätze der Bedienung, Musterkatalog |
| [Personas](personas/) | Für wen wir bauen: neun Personas in Langform, mit ihrem Alltag in Papier aus den Demo-Daten |
| [Anwendungsfälle](anwendungsfaelle/) | Was Menschen mit Ablago tun wollen, je Client (Web, iOS, Android, Home Assistant) |
| [Bedienelemente](elemente/) | Katalog der Bedienelemente: Zweck, Beispiel und Code je Client |
| [Demo-Daten](demodaten/) | Demo-Satz „Lebensläufe“: rund 580 erfundene Dokumente je Persona, mit richtiger Antwort zu jedem Dokument, Prüfstand-Berichten und Blindversuch |
| [Mitmachen](mitmachen/) | Erster Eindruck, Issues richtig anlegen, Zustimmung zum CLA |
| [Hilfeseite bauen](site/) | Bau der Hilfeseite, die das versionierte Web-Handbuch einbindet |
| [English](en/) | English versions of the pages that were English before: What is a DMS for?, What Ablago can do, usability principles, pattern catalogue, personas |

Die Bereiche hängen zusammen: Eine Persona hat Anwendungsfälle, ein Anwendungsfall braucht Bedienelemente, und die Demo-Daten zeigen, wie gut Ablago den Alltag der Persona heute schon trägt.

## Demodaten zum Ausprobieren

Wer Ablago mit realistischer Post testen will, bindet den Ordner einer Persona beim Start als Eingangsordner ein, z. B. `-v ./demodaten/ausgabe/lena:/eingang`. Die Dokumente landen dann in „Neue Post“. Was Ablago dabei richtig erkennen sollte, steht in den `NN-*.md` neben jedem Dokument. Mehr dazu in [`demodaten/README.md`](demodaten/README.md).

Alle Personen, Firmen, Orte, Konten und Nummern sind erfunden.

## Lizenz

Inhalte unter [CC BY 4.0](LICENSES/CC-BY-4.0.txt), Programme unter der [Apache License 2.0](LICENSES/Apache-2.0.txt). Details in [LICENSE](LICENSE).
