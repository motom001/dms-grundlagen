# So schreiben wir Handbücher { #handbuecher-schreiben }

Ein Handbuch hilft im Moment „ich komme nicht weiter“. Darum steht oben auf jeder Seite in 1–3 Sätzen das Wichtigste, dann eine klare Empfehlung, ein Bild und nummerierte Schritte; alles Weitere liegt zum Aufklappen darunter. Diese Seite ist projektneutral geschrieben: Andere Projekte können sie samt Aussehen als Vorlage übernehmen, die Beispiele stammen aus Ablago.

![Aufbau einer Handbuchseite: Weg zur Übersicht, Kurzfassung, Empfehlung, Bild, Schritte, Einzelheiten zum Aufklappen](grafiken/handbuchseite.svg){ .grafik }

## 1 · Wofür ein Handbuch da ist { #wofuer }

- Wir bauen das Produkt so, dass man das Handbuch möglichst nie braucht. Wer es öffnet, steckt fest und sucht einen Ausweg, keinen Lehrgang.
- Maßstab ist die Einsteigerin (in Ablago [Persona Lena](../personas/1-lena.md)): kein IT-Hintergrund, wenig Zeit, kein Interesse an Technik. Wer mehr wissen will, klappt auf.
- Für echte Notlagen gibt es eine eigene, kurze Seite mit fester Kurzadresse, die sich nie ändert (in Ablago [help.ablago.app/notfall/](https://help.ablago.app/notfall/)). Sie steht auch auf dem ausgedruckten Notfallblatt.

## 2 · Beschreiben, wie es jetzt ist { #jetzt }

- Das Handbuch beschreibt den heutigen Stand und, wo es hilft, wohin wir wollen oder bewusst nicht wollen.
- Keine Geschichte im Text: kein „früher hieß das …“, kein „seit Version …“, keine Entscheidungen mit Datum. Das steht im Änderungsprotokoll (CHANGELOG) und in Git.
- Was Verwaltende beim Aktualisieren alter Installationen tun müssen, steht gesammelt an **einer** Stelle (in Ablago: Adminhandbuch → Aktualisieren). Technisch nötige Mindestversionen und Übergänge einer Schnittstelle bleiben dort, wo man sie braucht.
- Alte Adressen und Lesezeichen funktionieren weiter: Anker bleiben erhalten, auch wenn ein Abschnitt umzieht oder zum Aufklappen wird.

## 3 · Aufbau jeder Seite { #aufbau }

1. **Kurzfassung oben**: 1–3 Sätze. Was ist das, und was tust du hier meistens?
2. **Eine Empfehlung zuerst.** Gibt es mehrere Wege, steht der übliche vorn; die anderen kommen danach oder zum Aufklappen.
3. **Bild vor Text**: ein Zielbild, ein Ablaufbild oder ein Bildschirmfoto (siehe [Bilder](#bilder)).
4. **Schritte nummeriert**, ein Schritt je Zeile, mit den Wörtern, die auf dem Bildschirm stehen (fett).
5. **Befehle in eigenen Blöcken** zum Kopieren, nie mitten im Satz. Ein Block je Schritt.
6. **Einzelheiten zum Aufklappen**: Sonderfälle, Hintergründe, seltene Einstellungen. Der Titel des Kastens sagt, was drinsteht („Am Handy“, „Aufgaben ohne Empfänger“), nicht „Mehr“.
7. **Doppeltes zusammenlegen.** Steht etwas an zwei Stellen, bleibt es an einer, die andere verweist dorthin.
8. **Nichts wild wegwerfen.** Kürzen heißt umordnen und aufklappbar machen. Inhalte fallen nur weg, wenn sie nicht mehr stimmen.

??? example "So sieht das im Quelltext aus (MkDocs Material)"
    ````markdown
    # Zu erledigen

    **Zu erledigen** ist deine Liste für heute: Aufgaben, Erinnerungen
    und Fristen. Ist etwas erledigt, klick **Erledigt**.

    ![Was in Zu erledigen landet](grafiken/zu-erledigen.svg){ .grafik }

    ## Erinnern

    1. Mappe öffnen.
    2. **Mappe ▾ → Erinnern** wählen.
    3. Tag und Text eintragen, **Speichern**.

    <span id="am-handy"></span>
    ??? info "Am Handy"
        Am Handy gibt es **Liste** und **Monat** …
    ````

    Der leere `<span id>` vor dem Kasten hält den alten Anker. Ein kleines Skript öffnet den Kasten, wenn jemand über einen Verweis mit diesem Anker kommt (in Ablago `javascripts/aufklappen.js` im Benutzerhandbuch, Repository motom001/dms).

## 4 · Bilder vor Text { #bilder }

Im Test mit einer Einsteigerin halfen Bilder, die zeigen, **wie etwas zusammenhängt**, mehr als jeder gut formulierte Absatz. Bildschirmfotos waren wichtig, um sich wiederzufinden.

| Art | Wofür | Beispiel in Ablago |
|---|---|---|
| **Zielbild** | Wie hängt was zusammen? Wo will ich hin? | [Haus, Heizung, Vertrag, Rechnung](../warum/wofuer.md) |
| **Ablaufbild** | Welche Schritte nacheinander? | Aufgabe vergeben, Erinnern |
| **Bildschirmfoto** | Wo ist der Knopf, wie sieht es aus? | jede Seite im Benutzerhandbuch |

- **Gezeichnete Bilder als SVG**: weiße Karte mit abgerundeten Ecken, Systemschrift, 420 Pixel breit, damit sie am Handy lesbar bleiben. Ablaufbilder senkrecht mit nummerierten Schritten, der letzte Schritt grün mit Haken.
- **Barrierefrei**: `role="img"`, `aria-label` und `<title>` beschreiben, was das Bild sagt, nicht wie es aussieht. Der Alternativtext im Markdown sagt dasselbe kurz.
- **Hell und dunkel**: Die Karte bringt ihren hellen Hintergrund mit, so bleibt sie auch in der dunklen Darstellung lesbar.
- **Bildschirmfotos** entstehen automatisch aus erfundenen Beispieldaten, nie aus echten Dokumenten. Ein Klick öffnet sie groß.
- **Sprachen**: Jede Sprache bekommt ihr eigenes Bild (`bild.svg`, `bild.en.svg`).

## 5 · Wörter der Leser { #woerter }

- Es gibt **ein Glossar** für alle Begriffe. Oberfläche und Handbuch benutzen dieselben Wörter.
- Zu jedem Begriff stehen die **Wörter, die Menschen von anderswo kennen**, und die Suche findet sie. Beispiel: Wer aus dem Büro „Wiedervorlage“ kennt, findet **Erinnerung** („Andere sagen dazu: Wiedervorlage, Termin“).
- Wir schreiben in der Du-Form, in kurzen Sätzen, ohne Fachwörter. Wo ein Fachwort nötig ist, verweist es ins Glossar.

## 6 · Befehle sind ein Warnsignal { #befehle }

Muss eine Einsteigerin einen Befehl eintippen, eine Datei von Hand bearbeiten oder ein fremdes Programm einrichten, ist das meist **eine Lücke im Produkt**, kein Fall für eine bessere Anleitung.

- Solche Stellen sammeln wir als Issue und lösen sie im Produkt (in Ablago z. B. Demo-Daten direkt in der Oberfläche laden statt über die Kommandozeile).
- Die Installation ist ein eigener, technischer Weg mit eigenem Handbuch. Dort sind Befehle richtig, jeder in seinem Kopierblock.

## 7 · Wege durch die Hilfe { #wege }

- **Brotkrumen** oben auf jeder Seite, die erste führt zur Übersicht aller Handbücher. Das Logo führt ebenfalls dorthin.
- **Links die Navigation**, rechts „Auf dieser Seite“ für lange Seiten.
- **Feste Kurzadressen** für Seiten, die gedruckt oder aus dem Produkt verlinkt werden. Sie werden nie entfernt oder umbenannt.
- **Hilfe-Knöpfe im Produkt** führen auf einen Anker der passenden Seite, nicht nur auf die Seite.

## 8 · Noch offen: der Blickwinkel { #blickwinkel }

Eine Hilfeseite kann vom **Ziel** ausgehen („Ich will eine Rechnung ablegen“) oder vom **Ort** („Was kann ich von hier aus tun?“). Beides hat Vorteile. Wichtig ist, dass ein Handbuch durchgehend bei einem bleibt. Welchen Blickwinkel wir nehmen, entscheiden wir nach Rückmeldungen von Erstnutzern (siehe [Erster Eindruck](../mitmachen/erster-eindruck.md)); bis dahin bleibt die Gliederung, wie sie ist.

## 9 · Look and Feel { #look-and-feel }

Die Hilfeseite soll freundlich und ruhig wirken, nicht wie eine technische Dokumentation.

| Element | So machen wir es |
|---|---|
| **Kopfband** | Einstiegsseiten bekommen oben ein Band mit Logo, kleiner Zeile über dem Titel, Titel, einem Satz Vorspann und einem Bild. Andere Seiten bleiben schlicht. |
| **Logo** | Oben links, führt zur Übersicht. Eine helle und eine dunkle Fassung. |
| **Bewegung** | Eine kleine, ruhige Animation im Kopfband. Sie steht still, wenn das Gerät „Bewegung reduzieren“ eingestellt hat. |
| **Karten statt Tabellen** | Auf Übersichtsseiten wird die erste Tabelle zu anklickbaren Karten. Im Quelltext bleibt es eine Tabelle, die auch auf GitHub lesbar ist. |
| **Hell und dunkel** | Folgt der Einstellung des Geräts, umschaltbar. Eigene Farben in beiden Darstellungen geprüft. |
| **Schrift und Dritte** | Systemschrift, keine Schriften oder Skripte von fremden Diensten. Die Hilfeseite lädt nichts von Dritten. |
| **Nummerierte Kästchen** | Eine nummerierte Liste direkt nach einer Überschrift kann als Reihe von Kästchen erscheinen (z. B. „Starten in 4 Schritten“). |

### Die Dateien dazu { #dateien }

Alles liegt in diesem Repository unter `site/` und lässt sich für ein anderes Projekt übernehmen (MkDocs mit Material):

| Datei | Wofür |
|---|---|
| [`site/mkdocs.yml`](../site/mkdocs.yml) | Theme, Farben hell/dunkel, Brotkrumen (`navigation.path`), Kopierknopf für Befehle, Aufklappen (`pymdownx.details`), Anker wie auf GitHub |
| [`site/overrides/main.html`](../site/overrides/main.html) | Kopfband mit Logo, Vorspann und Bild |
| [`site/overrides/partials/path.html`](../site/overrides/partials/path.html) | Brotkrumen mit Weg zur Übersicht |
| [`site/docs-zusatz/stylesheets/grundlagen.css`](../site/docs-zusatz/stylesheets/grundlagen.css) | Kopfband, Karten, Kästchen, ruhige Animation, reduzierte Bewegung |
| [`site/docs-zusatz/stylesheets/ablago.css`](../site/docs-zusatz/stylesheets/ablago.css) | Farben und Schrift wie im Produkt |
| [`site/seiten.yml`](../site/seiten.yml) | je Seite: Kopfband, Vorspann, Karten, Kästchen |
| [`site/bauen.py`](../site/bauen.py) | setzt die Angaben aus `seiten.yml` in die Seiten |

??? tip "In ein anderes Projekt übernehmen"
    1. Den Ordner `site/` kopieren und in `mkdocs.yml` Name, Adresse und Repository anpassen.
    2. Logo und Farben tauschen: `docs-zusatz/marke/` und die Farbwerte oben in `ablago.css`.
    3. In `seiten.yml` die eigenen Einstiegsseiten eintragen.
    4. Diese Seite als Schreibregel übernehmen und die Beispiele durch eigene ersetzen.
    5. Bauen mit `mkdocs build --strict`, damit tote Verweise und fehlende Anker auffallen.

## Zum Abhaken { #abhaken }

??? info "Prüfliste für eine neue oder überarbeitete Seite"
    - Oben 1–3 Sätze Kurzfassung.
    - Eine Empfehlung zuerst.
    - Mindestens ein Bild: Zielbild, Ablaufbild oder Bildschirmfoto, mit Alternativtext.
    - Schritte nummeriert, Wörter vom Bildschirm fett.
    - Befehle nur in eigenen Kopierblöcken, und nur dort, wo Technik gefragt ist.
    - Sonderfälle und Hintergründe zum Aufklappen, mit sprechendem Titel.
    - Keine Geschichte im Text, alte Anker funktionieren weiter.
    - Neue Begriffe im Glossar, mit Wörtern, die Leser von anderswo kennen.
    - Am Handy angesehen.
