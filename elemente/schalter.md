# Schalter

`Schalter` ist der Baustein für alles, was **an oder aus** ist – eine Funktion, ein Dienst, eine Automatisierung ([dms #1188](https://github.com/motom001/dms/issues/1188)). Überall derselbe Schiebeschalter, daneben die Beschriftung **ohne Verb** („WebDAV-Laufwerk“, „Eingangsordner“) und der Zustand als Wort („An“/„Aus“), damit er nicht nur an der Farbe hängt.

## Zweck

Etwas ist an oder aus (Funktion, Dienst, Automatisierung) – Schiebeschalter; für Auswahl und Optionen bleibt der Haken.

**Passende Muster im Musterkatalog:** [A7 Schalter oder Haken](../grundsaetze/musterkatalog.md#a7), [C5 Speichern über die Speicherleiste](../grundsaetze/musterkatalog.md#c5) (nicht gemischt mit Sofort-Schaltern), [C9 Ein Zustand an genau einer Stelle](../grundsaetze/musterkatalog.md#c9).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-schalter/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/schalter/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/schalter/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Schalter](https://help.ablago.app/entwickler/aktuell/bausteine-schalter/) | fertig |
| iOS / iPadOS | `Toggle` | Vorschlag, App noch nicht begonnen |
| Android | `Switch` | Vorschlag, App noch nicht begonnen |
| Home Assistant | `switch`-Entität bzw. `BooleanSelector` | Vorschlag |

Dateien im Web: [`web/src/bausteine/schalter/Schalter.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/schalter/Schalter.tsx), [`web/src/bausteine/schalter/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/schalter/muster.tsx), [`web/test/baustein-schalter.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-schalter.test.ts).

---

[Zurück zum Katalog](README.md)
