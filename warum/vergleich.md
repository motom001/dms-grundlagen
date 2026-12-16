# Ablago und eine klassische Dokumentenverwaltung { #vergleich }

Eine klassische Dokumentenverwaltung stellt das **Dokument** in den Mittelpunkt: Jeder Scan bekommt Schlagwörter, einen Absender und einen Typ, und die Suche findet ihn wieder. Ablago stellt die **Sache** in den Mittelpunkt, um die es geht: den Vertrag, das Auto, die Heizung. Dokumente hängen an dieser Mappe, und Mappen verweisen aufeinander.

Beides ist sinnvoll. Wer vor allem Papier loswerden und wiederfinden will, ist mit einer klassischen Dokumentenverwaltung gut bedient. Wer Fristen, Zusammenhänge und eine Familie mit eigenen Konten im Blick behalten will, für den ist Ablago gebaut.

!!! info "Wie diese Seite gemeint ist"
    Die Spalte „Klassische Dokumentenverwaltung“ beschreibt, was solche Programme typischerweise mitbringen, nicht ein einzelnes Produkt. Viele können über Erweiterungen mehr. Fehlt etwas oder stimmt etwas nicht mehr, sag es uns in den [Diskussionen](https://github.com/motom001/dms/discussions).

## Auf einen Blick { #auf-einen-blick }

| | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| **Im Mittelpunkt** | das Dokument mit Schlagwörtern | die Mappe (Vertrag, Auto, Gerät), an der Dokumente hängen |
| **Ordnung** | Schlagwörter, Absender, Dokumenttyp, Speicherpfad | Mappentypen mit eigenen Feldern, Registern und Verweisen |
| **Fristen** | meist über Felder oder Erweiterungen | eingebaut: Kündigungsfristen, Garantien, Erinnerungen, Kalender |
| **Für wen** | eine Person oder ein kleines Team | Familie oder kleiner Betrieb, jede Person mit eigenem Konto und eigenen Rechten |
| **Betrieb** | selbst gehostet, Docker | selbst gehostet: Docker, NAS-App-Stores, Windows, Raspberry Pi |
| **Lizenz** | häufig Copyleft (GPL, AGPL) | Apache-2.0, freizügig ([was das heißt](#lizenz)) |

## Unterlagen erfassen { #erfassen }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Hochladen im Browser | ja | ja |
| Eingangsordner für den Scanner | ja | ja |
| Abruf aus einem E-Mail-Postfach | ja | ja, auch mehrere Postfächer |
| Fotografieren am Handy | meist über eine eigene App | im Browser, ohne App |
| Mails aus Outlook ins Fenster ziehen | selten | ja |
| Stapelscan in einzelne Briefe teilen | oft über Trennblätter | ja, mit Trennblatt oder von Hand |
| Texterkennung (OCR) | ja | ja, als Paket in vielen Sprachen |
| E-Rechnung (XRechnung, ZUGFeRD) lesen | selten | ja |

## Ordnen { #ordnen }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Was ein Dokument ist | Schlagwörter, Absender, Typ | Mappe eines Mappentyps (Vertrag, Rechnung, Fahrzeug …) |
| Eigene Felder | ja, je Dokument | ja, je Mappentyp, mit Pflichtfeldern und Prüfungen |
| Zusammenhänge | über gleiche Schlagwörter | Mappen verweisen aufeinander: von der Heizung zum Wartungsvertrag zu jeder Rechnung |
| Fertige Vorlagen | selten | Pakete aus dem Katalog: Haushalt, Haus, Fahrzeuge, Vermietung, Ämter … |
| Vorschlag beim Zuordnen | ja, oft lernend | ja: Mappentyp, Zielmappe und Werte wie Betrag und Datum |
| Mehrere Fassungen eines Dokuments | selten | ja, frühere Fassungen bleiben erhalten |

## Wiederfinden { #wiederfinden }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Volltextsuche, auch in Scans | ja | ja |
| Gespeicherte Ansichten und Filter | ja | ja, je Mappentyp, sortier- und filterbar |
| Ähnliche Dokumente | teils | ja |
| Ablage als Laufwerk am Rechner | selten | ja |

## Fristen und Aufgaben { #fristen }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Kündigungsfristen und Garantien | über eigene Felder oder Erweiterungen | eingebaut, mit „Zu erledigen“ |
| Erinnerungen an einer Mappe | selten | ja, mit täglicher Zusammenfassung |
| Kalender mit Monat und Jahr | selten | ja |
| Aufgaben an andere vergeben | selten | ja, mit Vertretung bei Abwesenheit |
| Automatisierungen | ja, Regeln beim Eingang | ja, Regeln beim Eingang und nach Zeitplan |

## Gemeinsam nutzen { #gemeinsam }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Mehrere Konten | ja | ja |
| Rechte | je Dokument, Person oder Gruppe | je Mappentyp und Ansicht, mit Regeln und Probelauf |
| Notizen und Erwähnungen | Notizen | Notizen, Erwähnungen und Historie |
| Freigabe per Link | ja | ja |

## Sicherheit und eigene Daten { #sicherheit }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Läuft bei dir | ja | ja |
| Keine Telemetrie | meist | ja, keine Verbindung ins Internet von sich aus |
| Zwei-Faktor-Anmeldung | teils | ja, auch Passkeys |
| Sicherung | meist selbst einzurichten | eingebaut: verschlüsselt, nach Zeitplan, mit Probe-Wiederherstellung und Notfallblatt |
| Passwörter in Unterlagen | nein | verschlüsselt in der Mappe |
| Export in offenen Formaten | ja | ja, für jede Person und als Vollexport |

## Für Selbständige und kleine Betriebe { #betrieb }

| Funktion | Klassische Dokumentenverwaltung | Ablago |
|---|---|---|
| Archivmodus mit Löschsperre | selten | ja |
| Vorlage Verfahrensdokumentation | nein | ja |
| Auskunft nach Art. 15 DSGVO | nein | ja, als ZIP mit Deckblatt |
| Anmeldung über einen Anbieter (OpenID Connect) | teils | ja |

## Lizenz: was du mit dem Code machen darfst { #lizenz }

Ablago steht unter der Lizenz **Apache-2.0**. Viele klassische Dokumentenverwaltungen nutzen eine **Copyleft-Lizenz** wie GPL-3.0 oder AGPL-3.0. Für die Nutzung zu Hause macht das keinen Unterschied: Beide sind kostenlos, und du darfst sie frei verwenden. Wichtig wird es, wenn du den Code weitergibst, in ein eigenes Produkt einbaust oder Ablago für andere betreibst.

| Art der Lizenz | Beispiele | Was sie erlaubt | Was sie verlangt |
|---|---|---|---|
| **Freizügig** (permissiv) | Apache-2.0, MIT | nutzen, ändern, weitergeben, auch in eigenen und verkauften Produkten | Lizenz- und Urheberhinweise behalten; eigener Code darf geschlossen bleiben. Apache-2.0 regelt zusätzlich Patente ausdrücklich. |
| **Copyleft** | GPL-3.0, AGPL-3.0 | nutzen, ändern, weitergeben | Wer weitergibt, muss Änderungen und darauf aufbauende Programme unter derselben Lizenz offenlegen; bei der AGPL gilt das schon, wenn man das Programm anderen als Dienst im Netz anbietet. |
| **Quelltext einsehbar** (nicht offen) | verschiedene | den Code lesen | Nutzung, Änderung oder Weitergabe sind eingeschränkt, etwa nur privat oder nur gegen Lizenzgebühr. |

Wir haben Apache-2.0 bewusst gewählt: Ein Dienstleister, der Ablago für Kunden einrichtet, ein Betrieb, der es an eigene Programme anbindet, oder jemand, der ein Paket verkauft, soll das ohne rechtliche Hürden tun können. Name und Logo von Ablago sind von der Lizenz nicht abgedeckt. Das ist keine Rechtsberatung; es gilt der Text der jeweiligen Lizenz.

## Wo eine klassische Dokumentenverwaltung vorn liegt { #wo-klassisch-vorn }

Ehrlich gesagt: Ablago ist jung. Die bekannten klassischen Dokumentenverwaltungen gibt es seit Jahren, mit einer großen Gemeinschaft, vielen Anleitungen, Apps von Dritten und Erweiterungen. Wer nur Papier scannen und wiederfinden will, kommt dort schnell ans Ziel. Ablago lohnt sich, sobald es um Zusammenhänge, Fristen und mehrere Personen geht.

Ob Ablago zu dir passt, zeigt der [5-Minuten-Test](wofuer.md#der-5-minuten-test). Was Ablago im Einzelnen kann, steht auf [Was Ablago kann](kann.md).
