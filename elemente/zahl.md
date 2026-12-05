# Zahl

`Zahl` ist die Zahl hinter einem Eintrag der Navigation – in der Ablage (Zu erledigen, Neue Post, Favoriten, Ansichten) und in der Werkbank (Bereiche). Grundlage ist Leitsatz 9 ([Musterkatalog C14](https://help.ablago.app/entwickler/aktuell/musterkatalog/#c14), [dms #1287](https://github.com/motom001/dms/issues/1287)): **Gelb nur für Warnungen, die 0 steht immer da.**

## Zweck

Zahl hinter einem Eintrag der Navigation (Leitsatz 9): Menge leise grau, „wartet“ fett, Warnung gelb; die 0 steht immer da.

**Passende Muster im Musterkatalog:** [C14 Knopfarten (Leitsatz 9: Zahlen ruhig)](../grundsaetze/musterkatalog.md#c14), [B7 Meldungen nach Schwere](../grundsaetze/musterkatalog.md#b7), [D1 Einzahl und Mehrzahl](../grundsaetze/musterkatalog.md#d1).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-zahl/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/zahl/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/zahl/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Zahl](https://help.ablago.app/entwickler/aktuell/bausteine-zahl/) | fertig |
| iOS / iPadOS | `.badge()` an `TabView`- bzw. `List`-Einträgen | Vorschlag, App noch nicht begonnen |
| Android | `BadgedBox`/`Badge` | Vorschlag, App noch nicht begonnen |
| Home Assistant | `sensor`-Entität mit Zahl | Vorschlag |

Dateien im Web: [`web/src/bausteine/zahl/Zahl.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/zahl/Zahl.tsx), [`web/src/bausteine/zahl/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/zahl/muster.tsx), [`web/test/baustein-etikett.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-etikett.test.ts).

---

[Zurück zum Katalog](README.md)
