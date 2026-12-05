# Tabelle

`Tabelle` ([dms #1030](https://github.com/motom001/dms/issues/1030)) zeigt Zeilen mit Spalten, jede Zeile führt zu einer Seite – meist einer Mappe. Breit ist sie eine Tabelle, schmal (am Handy oder in einer schmalen Spalte) eine Liste mit den ersten zwei Spalten, wie die Trefferlisten der Ablage. Ohne Zeilen steht ein ruhiger Satz statt einer leeren Tabelle. Genutzt von der Feldart **Tabelle** in der Mappe (`web/src/ablage/Tabellenfeld.tsx`).

## Zweck

Zeilen mit Spalten, jede führt zu einer Seite; breit eine Tabelle, schmal eine Liste mit den ersten zwei Spalten (Feldart Tabelle).

**Passende Muster im Musterkatalog:** [C8 Ein Link führt woanders hin](../grundsaetze/musterkatalog.md#c8), [C11 Verknüpfungen als Abschnitte mit Anzahl](../grundsaetze/musterkatalog.md#c11), [D6 Am Handy](../grundsaetze/musterkatalog.md#d6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-tabelle/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/tabelle/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/tabelle/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Tabelle](https://help.ablago.app/entwickler/aktuell/bausteine-tabelle/) | fertig |
| iOS / iPadOS | `List` (schmal) bzw. `Table` (iPad, breit) | Vorschlag, App noch nicht begonnen |
| Android | `LazyColumn` mit `ListItem` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/tabelle/Tabelle.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/tabelle/Tabelle.tsx), [`web/src/bausteine/tabelle/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/tabelle/muster.tsx), [`web/src/ablage/Tabellenfeld.tsx`](https://github.com/motom001/dms/blob/main/web/src/ablage/Tabellenfeld.tsx).

---

[Zurück zum Katalog](README.md)
