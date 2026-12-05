# Platzhalter

`Platzhalter` ([dms #1177](https://github.com/motom001/dms/issues/1177)) zeigt die Platzhalter eines Texts zum Anklicken – überall gleich: in der Titel-Vorlage und bei „Zusammengesetzt“ im Mappentyp, in den Karten der Automatisierungen (Aufgabe, Feld ändern, URL aufrufen, E-Mail senden) und in den Ablaufvorlagen. Niemand muss `{feld}`-Namen aus einer langen Zeile abschreiben.

## Zweck

Platzhalter eines Texts zum Anklicken: verständlicher Name, gruppiert nach „Allgemein“ und Mappentyp, Einsetzen an der Schreibmarke.

**Passende Muster im Musterkatalog:** [D2 Keine internen Kürzel](../grundsaetze/musterkatalog.md#d2), [D5 Begriffe aus dem Glossar](../grundsaetze/musterkatalog.md#d5), [C10 Gleiches gleich](../grundsaetze/musterkatalog.md#c10).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-platzhalter/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/platzhalter/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/platzhalter/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Platzhalter](https://help.ablago.app/entwickler/aktuell/bausteine-platzhalter/) | fertig |
| iOS / iPadOS | – | Vorschlag, App noch nicht begonnen |
| Android | – | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/platzhalter/Platzhalter.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/platzhalter/Platzhalter.tsx), [`web/src/bausteine/platzhalter/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/platzhalter/muster.tsx).

---

[Zurück zum Katalog](README.md)
