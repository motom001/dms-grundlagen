# Bereiche

`useBereiche` und `Bereich` ([dms #1000](https://github.com/motom001/dms/issues/1000)) bauen das Muster **„Editor rechts: Sprungleiste + Bereiche“**: oben die Sprungleiste mit allen Bereichen und **Alle aufklappen / Alle zuklappen**, darunter die Bereiche zum Auf- und Zuklappen. Es begann beim Mappentyp ([dms #144](https://github.com/motom001/dms/issues/144)) und bei den Ansichten ([dms #148](https://github.com/motom001/dms/issues/148)); seit [dms #1000](https://github.com/motom001/dms/issues/1000) haben es auch Nummernkreise, Automatisierungen, Benutzer, Stempel, Postfächer und die Datenschutz-Auskünfte.

## Zweck

Das Muster „Editor rechts: Sprungleiste + Bereiche“: Sprungleiste mit „Alle aufklappen“, Bereiche zum Auf- und Zuklappen, Gedächtnis je Gerät, Fehler öffnen ihren Bereich.

**Passende Muster im Musterkatalog:** [C15 Editor rechts: Sprungleiste + Bereiche](../grundsaetze/musterkatalog.md#c15), [C1 Dreiteilung](../grundsaetze/musterkatalog.md#c1), [C5 Speichern über die Speicherleiste](../grundsaetze/musterkatalog.md#c5), [C13 Sonderfälle als eingeklappte Gruppe](../grundsaetze/musterkatalog.md#c13).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-bereiche/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/bereiche/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/bereiche/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Bereiche](https://help.ablago.app/entwickler/aktuell/bausteine-bereiche/) | fertig |
| iOS / iPadOS | `DisclosureGroup` bzw. `Section` in `Form` | Vorschlag, App noch nicht begonnen |
| Android | aufklappbare `Card`s bzw. Abschnitte in `LazyColumn` | Vorschlag, App noch nicht begonnen |
| Home Assistant | Abschnitte im Optionsdialog (`section`) | Vorschlag |

Dateien im Web: [`web/src/bausteine/bereiche/Bereiche.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/bereiche/Bereiche.tsx), [`web/src/bausteine/bereiche/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/bereiche/muster.tsx), [`web/test/baustein-bereiche.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-bereiche.test.ts).

---

[Zurück zum Katalog](README.md)
