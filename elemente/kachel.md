# Kachel

`Kachel` ist ein Weg mit einer Zahl – auf der **Startseite der Ablage** und auf der **Übersicht der Werkbank** gleich ([dms #1271](https://github.com/motom001/dms/issues/1271), [dms #1284](https://github.com/motom001/dms/issues/1284)). Fläche wie der Inhalt, Rand, oben der Titel, groß die Zahl in der Akzentfarbe, darunter leise eine Zeile. Die ganze Kachel ist ein Link. Mehrere Kacheln stehen in `Kacheln`, einem Raster; unter etwa 420 px Breite wird jede Kachel zur Zeile (Titel links, Zahl rechts).

## Zweck

Ein Weg mit einer Zahl, gleich auf Startseite und Werkbank-Übersicht; grün mit Haken nur, wenn leer „erledigt“ heißt.

**Passende Muster im Musterkatalog:** [C8 Ein Link führt woanders hin](../grundsaetze/musterkatalog.md#c8), [B8 Hinweis in der Übersicht](../grundsaetze/musterkatalog.md#b8), [D3 Sätze, die stimmen](../grundsaetze/musterkatalog.md#d3).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-kachel/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/kachel/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/kachel/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Kachel](https://help.ablago.app/entwickler/aktuell/bausteine-kachel/) | fertig |
| iOS / iPadOS | `NavigationLink` mit Zahl in einer `List`-Zeile oder als Widget | Vorschlag, App noch nicht begonnen |
| Android | `Card` mit `onClick` | Vorschlag, App noch nicht begonnen |
| Home Assistant | Kachel im Dashboard (Sensor mit Zahl) | Vorschlag |

Dateien im Web: [`web/src/bausteine/kachel/Kachel.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/kachel/Kachel.tsx), [`web/src/bausteine/kachel/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/kachel/muster.tsx), [`web/test/baustein-etikett.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-etikett.test.ts).

---

[Zurück zum Katalog](README.md)
