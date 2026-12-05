# Aufklapper

`Aufklapper` ist der **Kopf eines Abschnitts** oder die **Zeile einer Liste**, die einen Inhalt auf- und zuklappt ([dms #1270](https://github.com/motom001/dms/issues/1270)): Pfeil nach rechts (zu) bzw. nach unten (auf), Beschriftung links bündig und umbrechend, beim Darüberfahren eine zarte Fläche. Pfeil, `aria-expanded` und `aria-controls` bringt der Baustein mit; den Inhalt darunter zeigt der Aufrufer. Früher waren das die Sonderformen `aufklappkopf` und `aufklappzeile` am Knopf.

## Zweck

Kopf eines Abschnitts oder Zeile einer Liste, die einen Inhalt auf- und zuklappt – Pfeil, `aria-expanded` und `aria-controls` eingebaut.

**Passende Muster im Musterkatalog:** [C13 Sonderfälle als eingeklappte Gruppe oben](../grundsaetze/musterkatalog.md#c13), [C15 Editor rechts: Sprungleiste + Bereiche](../grundsaetze/musterkatalog.md#c15), [C8 Link oder Knopf](../grundsaetze/musterkatalog.md#c8).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-aufklapper/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/aufklapper/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/aufklapper/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Aufklapper](https://help.ablago.app/entwickler/aktuell/bausteine-aufklapper/) | fertig |
| iOS / iPadOS | `DisclosureGroup` | Vorschlag, App noch nicht begonnen |
| Android | aufklappbare Zeile mit `AnimatedVisibility` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/aufklapper/Aufklapper.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/aufklapper/Aufklapper.tsx), [`web/src/bausteine/aufklapper/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/aufklapper/muster.tsx), [`web/test/baustein-etikett.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-etikett.test.ts).

---

[Zurück zum Katalog](README.md)
