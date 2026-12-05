# Datum

`DatumEingabe` ([dms #1496](https://github.com/motom001/dms/issues/1496)) ist das Datumsfeld von Ablago: Getippt wird wie gewohnt im Datumsfeld des Browsers, gewählt in einem eigenen Kalender, der vor jeder Woche die **Kalenderwoche** nach ISO 8601 zeigt – so lässt sich „Ende KW 50“ schnell eintragen. Es steht in einem [Feld](https://help.ablago.app/entwickler/aktuell/bausteine-feld/) und nimmt dessen Verknüpfung an (`id`, `aria-describedby`, `aria-invalid` gehen an die Eingabe).

## Zweck

Datumsfeld zum Tippen mit eigenem Kalender samt Kalenderwochen (ISO 8601); Klick ins Feld öffnet ihn, die Tastatur bleibt direkt.

**Passende Muster im Musterkatalog:** [A8 Datumsfeld mit Kalender und Kalenderwoche](../grundsaetze/musterkatalog.md#a8), [C18 Lage von Menüs](../grundsaetze/musterkatalog.md#c18), [C4 Formularzeilen](../grundsaetze/musterkatalog.md#c4).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-datum/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/datum/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/datum/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Datum](https://help.ablago.app/entwickler/aktuell/bausteine-datum/) | fertig |
| iOS / iPadOS | `DatePicker` (`.compact`), Kalenderwoche im eigenen Kalender | Vorschlag, App noch nicht begonnen |
| Android | `DatePicker`/`DatePickerDialog` | Vorschlag, App noch nicht begonnen |
| Home Assistant | `DateSelector` | Vorschlag |

Dateien im Web: [`web/src/bausteine/datum/Datum.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/datum/Datum.tsx), [`web/src/bausteine/menue/lage.ts`](https://github.com/motom001/dms/blob/main/web/src/bausteine/menue/lage.ts), [`web/src/bausteine/datum/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/datum/muster.tsx), [`web/test/baustein-datum.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-datum.test.ts).

---

[Zurück zum Katalog](README.md)
