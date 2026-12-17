# So arbeiten wir { #so-arbeiten-wir }

Ablago entsteht offen und mit KI-Unterstützung, aber nicht nach dem Muster „KI, mach mal“. Ein Mensch gibt Idee und Ziel vor, Claude (eine KI von Anthropic) liefert Code und Entwürfe, Werkzeuge und ein getrennter Prüfdurchgang suchen Fehler, und der Mensch prüft am Ende, ob das Ergebnis zur Idee passt. Menschen von außen sagen uns regelmäßig, wo wir danebenliegen.

![Kreislauf einer Änderung: Idee und Ziel, Code und Entwurf, automatische Prüfungen, Prüfung aus Sichten, ausprobieren und entscheiden, Release, Rückmeldung von außen, nächste Idee](grafiken/so-arbeiten-wir.svg){ .grafik }

## Warum mit KI { #warum-ki }

Ablago wird zu einem großen Teil mit KI programmiert. Das ist eine bewusste Entscheidung, und wir sagen es offen.

- **Die KI setzt um, was ein Mensch sich ausgedacht hat.** Was Ablago können soll, wie eine Familie ihre Unterlagen ordnet und wann eine Kündigungsfrist wirklich zählt, ist Prozess- und Fachwissen. Das steckt in dem Menschen, der Ablago entwirft. Eine KI kann nur abbilden, was hineingegeben wurde.
- **Der Maintainer ist ausgebildeter Softwareentwickler.** Er versteht, was die KI schreibt, liest die Änderungen und entscheidet. Mit KI geht es wesentlich schneller, nicht anders.
- **Geprüft wird von außen, nicht nach Gefühl.** Jede Änderung läuft durch Linter, strenge Typprüfung, Tests, CodeQL und weitere [Werkzeuge](#werkzeuge). Die [OpenSSF Scorecard](https://scorecard.dev/viewer/?uri=github.com/motom001/dms) bewertet öffentlich, wie das Projekt mit Sicherheit umgeht, und der [Prüfstand](#pruefstand) misst jede Woche mit erfundenen Dokumenten, wie gut Ablago Post erkennt.
- **Der Code ist dokumentiert und soll lesbar bleiben.** Jeder Fachordner hat ein README, Größengrenzen halten Dateien und Funktionen klein, und das [Entwicklerhandbuch](https://help.ablago.app/entwickler/aktuell/) beschreibt den Aufbau.

Du entwickelst selbst Software? Dann interessiert uns besonders, **wie schnell du dich im Code zurechtfindest**. Schreib es uns in den [Diskussionen](https://github.com/motom001/dms/discussions) oder als Issue, auch wenn die Antwort „gar nicht“ lautet.

## 1 · Wer was macht { #aufgabenteilung }

| Wer | Aufgabe |
|---|---|
| **Maintainer** (Mensch) | Gibt Ideen und Ziele vor, setzt Prioritäten, entscheidet Gestaltungsfragen. Probiert Ergebnisse in der laufenden Anwendung aus und prüft, ob sie für [Lena](../personas/1-lena.md) verständlich sind. |
| **Claude** (KI) | Schreibt Code, Tests, Handbuchtexte und Bilder zu diesen Ideen, legt Issues und Pull Requests an, wertet Messungen aus und macht Vorschläge, meist als Auswahl A/B/C. Die Wahl trifft der Maintainer. |
| **Werkzeuge** | Prüfen jede Änderung automatisch, bevor sie in den Hauptzweig darf (siehe [Werkzeuge](#werkzeuge)). |
| **Menschen von außen** | Probieren Ablago aus, lesen den Code und sagen, was sie stört (siehe [Rückmeldung von außen](#von-aussen)). |

Dass Claude mitarbeitet, ist gewollt sichtbar: Commits tragen `Co-Authored-By: Claude`, Kommentare in Pull Requests sind als mit Claude erarbeitet gekennzeichnet.

??? info "Was die KI nicht allein entscheidet"
    - **Was gebaut wird.** Ohne Issue und Ziel vom Maintainer entsteht kein neuer Funktionsumfang.
    - **Gestaltung und Grundsätze.** Die [Grundsätze der Bedienung](../grundsaetze/grundsaetze.md) und der [Musterkatalog](../grundsaetze/musterkatalog.md) werden nur mit dem Maintainer geändert.
    - **Freigaben.** Freigegeben ist ein Issue, wenn es vom Status *Draft* nach *Backlog* geschoben ist. Das dürfen nur Collaborators der Repositories; ein Pull Request zu einem Issue im *Draft* geht automatisch zurück in den Entwurf ([Wo ein Issue steht](https://github.com/motom001/dms/blob/main/CONTRIBUTING.md#wo-ein-issue-steht)).
    - **Sicherheitslücken öffentlich machen.** Funde werden erst intern behoben und dann mit neutralem Titel veröffentlicht ([Sicherheitsrichtlinie](https://github.com/motom001/dms/security/policy)).
    - **Echte Dokumente.** Kein echtes Dokument kommt in ein Repository. Geprüft wird mit [erfundenen Demo-Daten](../demodaten/README.md).

## 2 · Prüfen aus festen Sichten { #sichten }

Jede Änderung wird aus diesen Sichten betrachtet. Bei Bedarf kommen weitere dazu, etwa Barrierefreiheit oder Leistung.

| Sicht | Fragt |
|---|---|
| **Entwicklung** | Ist es sauber gebaut, getestet, passt es in den Aufbau? |
| **Clients und Pakete** | Funktionieren Apps, Home Assistant, Python-Client und Pakete im Katalog weiter? |
| **Qualität** | Versteht Lena es? Stimmen Handbuch, Tipps und Texte? Hält es die Grundsätze ein? |
| **Sicherheit** | Kann jemand an fremde Dokumente, Rechte oder Daten? Was passiert mit bösen Eingaben? |

**Vier-Augen-Prinzip:** Wer eine Änderung gebaut hat, prüft sie nie selbst. Braucht ein Pull Request einen zweiten Blick, trägt er das Label `prüfen: Qualität` oder `prüfen: Sicherheit`. Ein getrennter Prüfdurchgang, der die Änderung nicht gebaut hat, schreibt sein Ergebnis als Kommentar in den Pull Request. Erst danach wird gemergt. Ob geprüft werden muss, steht schon fest, bevor die Arbeit beginnt.

??? info "Typische Anlässe für eine Prüfung"
    - `prüfen: Sicherheit`: Anmeldung, Rechte, Freigaben, Schnittstellen, neue Abhängigkeiten, alles, was fremde Dateien liest (PDF, E-Mail, Office), Workflows mit Schreibrechten.
    - `prüfen: Qualität`: sichtbare Änderungen an der Oberfläche, neue Abläufe, größere Umbauten im Handbuch.
    - Reine Textkorrekturen, Abhängigkeits-Updates von Dependabot und Messberichte brauchen in der Regel keinen zweiten Blick; für sie reicht die grüne CI.
    - Ist ein Pull Request mit Label gemergt, bleibt der Prüfkommentar darin stehen. So ist auch später nachvollziehbar, wer was geprüft hat.

## 3 · Werkzeuge { #werkzeuge }

Kein Pull Request kommt in den Hauptzweig, solange die Pflichtprüfungen nicht grün sind. Dazu kommen Läufe, die wöchentlich oder vor jedem Release das Ganze prüfen. Alles läuft offen in GitHub Actions; jeder kann die Läufe und Protokolle ansehen.

| Bei jedem Pull Request | Wöchentlich oder vor dem Release |
|---|---|
| Statische Analyse: TypeScript streng, OXLint, Prettier, Abhängigkeitsregeln, toter Code | Fuzz-Tests (PDF, Erkennung) mit wechselndem Startwert |
| Tests von Server, Oberfläche und Gemeinsamem, mit PostgreSQL | Web-Scanner (OWASP ZAP) gegen ein frisch gestartetes Ablago |
| Rauchtests durch die ganze Anwendung | Sicherheitsabgleich der ausgelieferten Images |
| Alle Pakete aus dem Katalog mit diesem Stand installieren | Lasttest, Oberfläche messen, Tests mit verstellter Uhr |
| Image bauen und probeweise installieren | Prüfstand der Erkennung mit den Demo-Daten |
| CodeQL, Prüfung neuer Abhängigkeiten auf Lücken und Lizenzen | Lizenzen, Testabdeckung, OpenSSF Scorecard |

<span id="statische-analyse"></span>
??? info "Statische Analyse im Einzelnen"
    - **TypeScript** im strengen Modus (`strict`), mit TypeScript 7.
    - **OXLint** mit den Regeln von typescript-eslint (auch mit Typinformation), dazu eigene Regeln, etwa „Fehler nicht verschlucken“. Größengrenzen für Dateien und Funktionen halten den Code in lesbaren Stücken. Bekannte Altlasten stehen in einer Bestandsliste, die nur kleiner werden darf.
    - **Prettier** für einheitliche Formatierung.
    - **dependency-cruiser** prüft, welcher Fachordner welchen anderen benutzen darf.
    - **knip** findet toten Code und ungenutzte Abhängigkeiten.
    - **Eigene Stilregeln**: keine festen Farben in der Oberfläche, CSS-Klassen nur beim Besitzer, jeder Fachordner mit README.
    - **CodeQL** für TypeScript, JavaScript und die Workflows selbst (in dms, dms-registry, dms-clients und dms-appstore).
    - **shellcheck** für die Skripte im Image.
    - Lokal läuft das Gleiche: `npm run pruefen` (schnelle Regeln in einer Minute), `npm run lint`, `npm run typecheck`. Wie, steht im Entwicklerhandbuch unter [Stil und Abhängigkeiten](https://help.ablago.app/entwickler/aktuell/stil/).

<span id="tests"></span>
??? info "Tests"
    - **Server-Tests** gegen zwei PostgreSQL-Versionen (18 und 19), aufgeteilt auf drei parallele Teile, mit einem echten IMAP-Testserver für den Postabruf.
    - **Rauchtests** bedienen die ganze Anwendung von außen, in einem und in zwei Prozessen.
    - **Tests mit verstellter Uhr**: Monatsende, 29. Februar, Jahreswechsel, Sommerzeit. Kalenderfehler fallen so auf, bevor ein echter Monatsletzter kommt.
    - **Fuzz-Tests** füttern PDF-Verarbeitung und Erkennung mit zufällig veränderten Eingaben. In jedem Pull Request kurz, montags lange.
    - **Testabdeckung** wird wöchentlich gemessen. Sie zeigt, wo Tests fehlen, und macht keinen Lauf rot.
    - **Lasttest** in Stufen von 5.000 bis 1 Million Mappen. Kleine und mittlere Stufe sind eine Zusage: Werden sie langsamer, wird der Lauf rot.
    - **Oberfläche messen**: Die häufigsten Abläufe werden im Browser bedient, auch mit gedrosseltem Prozessor. Wird ein Schritt spürbar langsamer, wird der Lauf rot.
    - **Clients**: Der Home-Assistant-Client läuft mit voller Testabdeckung gegen ein echtes Ablago, der Python-Client gleicht sich täglich mit der Schnittstelle des neuesten stabilen Releases ab.
    - **Pakete**: Jedes Paket im Katalog wird beim Pull Request in dms-registry gebaut, getestet und mit dem Installer von Ablago geprüft, und umgekehrt jede Änderung an Ablago mit allen Paketen.

<span id="sicherheit"></span>
??? info "Sicherheit und Lieferkette"
    - **Web-Scanner (OWASP ZAP)** vor jedem Release: Ein frisches Ablago aus dem eben gebauten Image wird angemeldet als Verwaltende durchsucht. Bleibt ab „mittel“ etwas übrig, hält das das Release auf.
    - **Trivy** prüft jedes Image beim Bau. Der **Sicherheitsabgleich** prüft die ausgelieferten Images `:latest` und `:stabil` zusätzlich regelmäßig mit einer zweiten Datenbank (Grype) und gleicht Kernbestandteile wie poppler, qpdf, Node.js und PostgreSQL direkt mit gemeldeten Lücken ab.
    - **Abhängigkeiten**: Dependabot schlägt Updates wöchentlich vor. Neue Abhängigkeiten werden im Pull Request auf bekannte Lücken und Lizenzen geprüft und müssen begründet werden. Einmal im Quartal entsteht ein Risikosteckbrief aller Bestandteile.
    - **Lieferkette**: Workflows laufen mit möglichst wenig Rechten, fremde Actions sind auf feste Versionen gepinnt. Jedes Image bekommt eine Stückliste (SBOM) und einen Herkunftsnachweis, der sich mit `gh attestation verify` prüfen lässt.
    - **OpenSSF Scorecard** bewertet öffentlich, wie das Projekt mit Sicherheit umgeht: [Ergebnis auf scorecard.dev](https://scorecard.dev/viewer/?uri=github.com/motom001/dms).
    - **Lizenzen**: Jede Lizenz im Image muss auf einer Erlaubt-Liste stehen; jedes Release führt alle Bestandteile mit Lizenz auf.

<span id="pruefstand"></span>
??? info "Prüfstand: Erkennung mit Demo-Daten messen"
    Ob Ablago Post richtig erkennt, messen wir nicht mit Gefühl, sondern mit dem [Demo-Satz](../demodaten/README.md): rund 580 erfundene Dokumente aus dem Leben der Personas, zu jedem die richtige Antwort.

    - Der **Prüfstand** startet jede Woche ein frisches Ablago aus dem neuesten Image, legt alle Dokumente ein und vergleicht das Ergebnis mit den Antworten: Dokumenttyp, Absender, Zielmappe und Felder, auch getrennt nach Persona.
    - Die **Berichte sind öffentlich** unter [demodaten/berichte](https://github.com/motom001/dms-grundlagen/tree/main/demodaten/berichte). Zwei Läufe mit demselben Stand liefern dasselbe Ergebnis; so lässt sich jede Verbesserung nachmessen.
    - Im **Blindversuch** sortiert eine KI alle Dokumente, ohne die Antworten zu kennen. Das zeigt, was erreichbar wäre ([Auswertung](../demodaten/blindversuch/auswertung.md)).
    - Die **XRechnungen** im Satz werden mit dem offiziellen Prüfer der KoSIT geprüft.
    - Regel dabei: erst die Ursache eines Fehlers verstehen und nachstellen, dann ändern. Keine neue Einstellung als Ausweg.

## 4 · Rückmeldung von außen { #von-aussen }

Werkzeuge finden Fehler im Code. Ob Ablago verständlich ist und ob der Code gut ist, sagen uns Menschen. Darum holen wir uns regelmäßig einen Blick von außen, eine Art Audit.

| Wer | Was dabei herauskam |
|---|---|
| **Testpersonen, die den Personas entsprechen**, etwa eine Einsteigerin ohne IT-Hintergrund | Bilder, die zeigen, wie etwas zusammenhängt, helfen mehr als guter Text. Daraus entstanden die Ablaufbilder und Kurzfassungen im Handbuch ([So schreiben wir Handbücher](../grundsaetze/handbuecher-schreiben.md)). |
| **Fachleute aus dem Dokumentenmanagement**, begleitet beim ersten Ausprobieren | Ihr erster Eindruck wird mitgeschrieben und am Ende zu Issues: [Erster Eindruck](erster-eindruck.md). |
| **Softwareentwicklerinnen und -entwickler**, die den Quellcode durchsehen | Strengere Lint-Regeln mit Größengrenzen, große Dateien in kleinere Fachordner zerlegt. |
| **Alle, die ein Issue schreiben** | [Issues richtig anlegen](issues.md) |

Namen von Testpersonen nennen wir nicht. Ihre Rückmeldungen kommen als Issue mit Zielgruppe (Persona) in die Repositories.

## 5 · Vom Merge zum Release { #release }

1. **Jeder Merge** baut das Image `:main`. Es ist zum Testen da, nicht für den Alltag.
2. **Jeden Dienstag** entsteht aus `main` ein Release mit dem Tag `:latest`, vorher läuft der Web-Scanner.
3. **Nach 72 Stunden** ohne schweren Fehler rückt es zu `:stabil` auf. Diesen Tag empfehlen wir für den Alltag.
4. **Sicherheitsrelease**: Ist es dringend, gibt es ein Release außer der Reihe.

Einzelheiten stehen im Entwicklerhandbuch unter [Release](https://help.ablago.app/entwickler/aktuell/release/), die Schwere von Fehlern unter [Issues richtig anlegen](issues.md#was-danach-passiert).
