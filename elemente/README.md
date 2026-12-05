# Bedienelemente

Der Katalog der Bedienelemente von Ablago, für alle Clients. Jedes Element hat eine Seite mit **Zweck**, den passenden Mustern aus dem [Musterkatalog](../grundsaetze/musterkatalog.md), einem **Beispiel** und dem **Code je Client**.

**Wie das zusammenhängt:** Die [Grundsätze](../grundsaetze/grundsaetze.md) sagen, was gelten soll. Der Musterkatalog zeigt, wie es aussieht. Die Elemente sind die Teile, mit denen jeder Client es baut. Im Web heißen sie **Bausteine**; ihre Seiten im Entwicklerhandbuch gehören zur jeweiligen Version von Ablago und beschreiben Bedienung, Barrierefreiheit und Code im Detail ([Bausteine](https://help.ablago.app/entwickler/aktuell/bausteine/)). Hier steht nur, was für alle Clients gleich ist.

**Apps:** iOS und Android folgen den Gewohnheiten ihrer Plattform (siehe „Plattform-Gewohnheiten“ in den [Anwendungsfällen der Apps](../anwendungsfaelle/apps.md)). Die Spalten iOS und Android nennen deshalb das passende Element der Plattform, nicht einen Nachbau des Web-Bausteins. Sie sind Vorschläge, bis die Apps entstehen.

| Element | Zweck |
|---|---|
| [Feld](feld.md) | Rahmen für jedes Eingabeelement: Beschriftung, Eingabe, Fehler, Hinweis, Hilfesymbol |
| [Knopf](knopf.md) | Jeder Knopf: Arten Haupt (blau), Anlegen (grün, „+ …“), Neben, Gefahr (mit Rückfrage), Sonderform; Wege als `KnopfLink` (auch Downloads und Adressen außerhalb); gesperrt in zwei Formen, „läuft“, Ergebnis und Fehler am Knopf |
| [Speicherleiste](speicherleiste.md) | Unten in jedem Formular: „… löschen“ links, Status, „Verwerfen“ mit Rand und der blaue Hauptknopf; Entwurf mit Esc und Warnung beim Verlassen |
| [Reiter](reiter.md) | Register über einem Inhalt, ein aktives Aussehen, Tastatur und `aria` nach WAI-ARIA |
| [Schalter](schalter.md) | Etwas ist an oder aus (Funktion, Dienst, Automatisierung) – Schiebeschalter; für Auswahl und Optionen bleibt der Haken |
| [Etikett](etikett.md) | Reines Kennzeichen ohne Rand und ohne Klick (Leitsatz 8): Arten leise, info, gut, warn, schlecht; gewählter Eintrag mit ✕ |
| [Zahl](zahl.md) | Zahl hinter einem Eintrag der Navigation (Leitsatz 9): Menge leise grau, „wartet“ fett, Warnung gelb; die 0 steht immer da |
| [Kachel](kachel.md) | Ein Weg mit einer Zahl, gleich auf Startseite und Werkbank-Übersicht; grün mit Haken nur, wenn leer „erledigt“ heißt |
| [PaketChip](paketchip.md) | Herkunft aus einem Paket: Symbol und Name hinter dem Namen, Tooltip mit Version, Link zur Paketseite |
| [Eingaben mit Einheit](einheit.md) | Zeitraum (Zahl und Einheit, Einzahl/Mehrzahl) und Prozent (Zahl mit „%“) für die Feldarten Zeitraum und Prozent |
| [Datum](datum.md) | Datumsfeld zum Tippen mit eigenem Kalender samt Kalenderwochen (ISO 8601); Klick ins Feld öffnet ihn, die Tastatur bleibt direkt |
| [Tabelle](tabelle.md) | Zeilen mit Spalten, jede führt zu einer Seite; breit eine Tabelle, schmal eine Liste mit den ersten zwei Spalten (Feldart Tabelle) |
| [Suche](suche.md) | Das Suchfeld aller Listen, das Muster „Liste in der Mitte: Suchfeld oben, Filter darunter“ mit Trefferzahl, Fundstellen und Paketfilter, und das Suchfeld der Kopfzeile (`KopfSuche`) |
| [Umschalter](umschalter.md) | Segmentknopf: zwei bis vier gleichrangige Wahlen, genau eine an – etwa „Fragen · Tipps · Handbuch“ im Assistenten |
| [Bereiche](bereiche.md) | Das Muster „Editor rechts: Sprungleiste + Bereiche“: Sprungleiste mit „Alle aufklappen“, Bereiche zum Auf- und Zuklappen, Gedächtnis je Gerät, Fehler öffnen ihren Bereich |
| [Fassungen](fassungen.md) | Wer hat wann was geändert: Liste mit lesbaren Änderungen, zwei Fassungen vergleichen, wiederherstellen mit Vorschau; gelöschte Einträge unter einer Liste |
| [Menü](menue.md) | Ein Knopf, der Handlungen öffnet – „Mappe ▾“, „⋯“ an Zeilen und Listen: Gruppen, Symbole, gesperrte Punkte mit Grund, Gefahr abgesetzt am Ende mit Rückfrage; am Handy als Blatt |
| [Wahlhaken](wahlhaken.md) | Der Haken, mit dem man Zeilen einer Liste auswählt: ohne sichtbare Beschriftung, Umschalttaste für Bereiche, „teilweise“ im Kopf |
| [Mehrfachauswahl](mehrfachauswahl.md) | Einen oder mehrere Einträge wählen: Suchfeld mit Vorschlägen und „+ … anlegen“, Gewähltes darunter mit ✕ |
| [Platzhalter](platzhalter.md) | Platzhalter eines Texts zum Anklicken: verständlicher Name, gruppiert nach „Allgemein“ und Mappentyp, Einsetzen an der Schreibmarke |
| [Aufklapper](aufklapper.md) | Kopf eines Abschnitts oder Zeile einer Liste, die einen Inhalt auf- und zuklappt – Pfeil, `aria-expanded` und `aria-controls` eingebaut |
| [Schrittleiste](schrittleiste.md) | Leiste über einem Ablauf in Schritten: Nummer, Name, Haken bei erledigten, gesperrte mit Grund, „Schritt 2 von 3: Rechte“ für Screenreader |
| [Rückfrage](rueckfrage.md) | Das Fenster vor einem Schritt mit Folgen: Titel als Frage, Verb auf dem Knopf, rot gefüllt nur bei Gefahr, Fokus auf „Abbrechen“; Wort zum Eintippen, Grund fürs Löschprotokoll, Hinweis mit einem Knopf |

## Neues Element

Entsteht im Web ein neuer Baustein, bekommt er hier eine Seite nach demselben Aufbau (Zweck, Beispiel, Code je Client) und eine Zeile in der Liste. Die Bausteinseite in dms verweist auf diese Seite.
