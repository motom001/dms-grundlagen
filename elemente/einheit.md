# Eingaben mit Einheit

`ZeitraumEingabe` und `ProzentEingabe` ([dms #1035](https://github.com/motom001/dms/issues/1035)) sind Eingaben für die Feldarten **Zeitraum** und **Prozent**: eine Zahl und ihre Einheit in einer Zeile. Sie stehen in einem [Feld](https://help.ablago.app/entwickler/aktuell/bausteine-feld/) (oder in einem Rahmen, dessen Beschriftung mit `htmlFor` auf ihre `id` zeigt) und nehmen die Verknüpfung des Rahmens an – `id`, `aria-describedby` und `aria-invalid` gehen an die Zahl, denn dort tippt man.

## Zweck

Zeitraum (Zahl und Einheit, Einzahl/Mehrzahl) und Prozent (Zahl mit „%“) für die Feldarten Zeitraum und Prozent.

**Passende Muster im Musterkatalog:** [A4 Was jemand eingibt, bleibt so](../grundsaetze/musterkatalog.md#a4), [A5 Zahlen- und Auswahlfelder prüfen sofort](../grundsaetze/musterkatalog.md#a5), [C4 Formularzeilen](../grundsaetze/musterkatalog.md#c4), [D1 Einzahl und Mehrzahl](../grundsaetze/musterkatalog.md#d1).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-einheit/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/einheit/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/einheit/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Eingaben mit Einheit](https://help.ablago.app/entwickler/aktuell/bausteine-einheit/) | fertig |
| iOS / iPadOS | `TextField` mit `.keyboardType(.numberPad)` und Einheit als `Text` daneben | Vorschlag, App noch nicht begonnen |
| Android | `OutlinedTextField` mit `suffix` | Vorschlag, App noch nicht begonnen |
| Home Assistant | `NumberSelector` mit `unit_of_measurement` | Vorschlag |

Dateien im Web: [`web/src/bausteine/einheit/Einheit.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/einheit/Einheit.tsx), [`web/src/bausteine/einheit/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/einheit/muster.tsx).

---

[Zurück zum Katalog](README.md)
