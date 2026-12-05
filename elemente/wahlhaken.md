# Wahlhaken

`Wahlhaken` ([dms #1211](https://github.com/motom001/dms/issues/1211), [dms #1212](https://github.com/motom001/dms/issues/1212)) ist der Haken, mit dem man Zeilen einer Liste auswählt – Mappen einer Ansicht, Dokumente einer Mappe, Einträge im Papierkorb. Er steht ohne sichtbare Beschriftung in der Zeile; die Zeile zeigt, worum es geht.

## Zweck

Der Haken, mit dem man Zeilen einer Liste auswählt: ohne sichtbare Beschriftung, Umschalttaste für Bereiche, „teilweise“ im Kopf.

**Passende Muster im Musterkatalog:** [A2 Mehrfachauswahl](../grundsaetze/musterkatalog.md#a2), [A7 Schalter oder Haken](../grundsaetze/musterkatalog.md#a7), [D6 Am Handy](../grundsaetze/musterkatalog.md#d6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-wahlhaken/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/wahlhaken/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/wahlhaken/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Wahlhaken](https://help.ablago.app/entwickler/aktuell/bausteine-wahlhaken/) | fertig |
| iOS / iPadOS | `List` mit `EditMode` (Auswahl mehrerer Zeilen) | Vorschlag, App noch nicht begonnen |
| Android | `Checkbox` in `ListItem` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/wahlhaken/Wahlhaken.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/wahlhaken/Wahlhaken.tsx), [`web/src/bausteine/wahlhaken/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/wahlhaken/muster.tsx).

---

[Zurück zum Katalog](README.md)
