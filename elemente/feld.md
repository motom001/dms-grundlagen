# Feld

`Feld` ist der Rahmen um jedes Eingabeelement ([dms #967](https://github.com/motom001/dms/issues/967)). Er setzt Beschriftung, Hinweis, Fehlermeldung und Hilfesymbol und verknüpft sie für Screenreader – damit jedes Feld gleich aussieht und gleich sagt, was falsch ist und wo es Hilfe gibt.

## Zweck

Rahmen für jedes Eingabeelement: Beschriftung, Eingabe, Fehler, Hinweis, Hilfesymbol.

**Passende Muster im Musterkatalog:** [A3 Positiv formulieren](../grundsaetze/musterkatalog.md#a3), [A4 Was jemand eingibt, bleibt so](../grundsaetze/musterkatalog.md#a4), [A5 Zahlen- und Auswahlfelder prüfen sofort](../grundsaetze/musterkatalog.md#a5), [A6 Pflicht nur, wenn wirklich nötig](../grundsaetze/musterkatalog.md#a6), [A7 Schalter oder Haken](../grundsaetze/musterkatalog.md#a7), [B6 Ruhige Fehlermeldungen](../grundsaetze/musterkatalog.md#b6), [C4 Formularzeilen](../grundsaetze/musterkatalog.md#c4), [C7 Hilfe „?“](../grundsaetze/musterkatalog.md#c7).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-feld/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/feld/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/feld/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Feld](https://help.ablago.app/entwickler/aktuell/bausteine-feld/) | fertig |
| iOS / iPadOS | `Form`/`LabeledContent` mit `TextField`, Fehler als `Text` darunter | Vorschlag, App noch nicht begonnen |
| Android | `OutlinedTextField` mit `label`, `supportingText` und `isError` | Vorschlag, App noch nicht begonnen |
| Home Assistant | Felder im Einrichtungsdialog (`config_flow`, `vol.Schema` mit Beschriftung aus `strings.json`) | Vorschlag |

Dateien im Web: [`web/src/bausteine/feld/Feld.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/feld/Feld.tsx), [`web/src/bausteine/feld/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/feld/muster.tsx), [`web/test/baustein-feld.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-feld.test.ts), [`web/src/werkbank/PaketEinstellungen.tsx`](https://github.com/motom001/dms/blob/main/web/src/werkbank/PaketEinstellungen.tsx).

---

[Zurück zum Katalog](README.md)
