# Umschalter

`Umschalter` ([dms #1002](https://github.com/motom001/dms/issues/1002)) ist ein Segmentknopf: zwei bis vier gleichrangige Wahlen nebeneinander, genau eine ist an. Er ändert, **wie** etwas arbeitet – etwa „Fragen · Tipps · Handbuch“ im Assistenten unten rechts (`web/src/begleiter/Begleiter.tsx`, [dms #1219](https://github.com/motom001/dms/issues/1219)) oder „Liste · Monat · Jahr“ in Zu erledigen.

## Zweck

Segmentknopf: zwei bis vier gleichrangige Wahlen, genau eine an – etwa „Fragen · Tipps · Handbuch“ im Assistenten.

**Passende Muster im Musterkatalog:** [C17 Umschalter für zwei bis vier gleichrangige Wahlen](../grundsaetze/musterkatalog.md#c17), [D6 Am Handy](../grundsaetze/musterkatalog.md#d6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-umschalter/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/umschalter/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/umschalter/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Umschalter](https://help.ablago.app/entwickler/aktuell/bausteine-umschalter/) | fertig |
| iOS / iPadOS | `Picker` mit `.segmented` | Vorschlag, App noch nicht begonnen |
| Android | `SingleChoiceSegmentedButtonRow` | Vorschlag, App noch nicht begonnen |
| Home Assistant | `SelectSelector` mit wenigen Werten | Vorschlag |

Dateien im Web: [`web/src/bausteine/umschalter/Umschalter.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/umschalter/Umschalter.tsx), [`web/src/bausteine/umschalter/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/umschalter/muster.tsx), [`web/test/baustein-umschalter.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-umschalter.test.ts).

---

[Zurück zum Katalog](README.md)
