# Menü

`Menue` ([dms #1211](https://github.com/motom001/dms/issues/1211), [dms #1212](https://github.com/motom001/dms/issues/1212)) ist ein Knopf, der eine Liste von Handlungen öffnet: **Mappe ▾** im Kopf einer Mappe und **⋯** an jeder Dokumentzeile. Alle Menüs sehen gleich aus und bedienen sich gleich.

## Zweck

Ein Knopf, der Handlungen öffnet – „Mappe ▾“, „⋯“ an Zeilen und Listen: Gruppen, Symbole, gesperrte Punkte mit Grund, Gefahr abgesetzt am Ende mit Rückfrage; am Handy als Blatt.

**Passende Muster im Musterkatalog:** [C18 Lage von Menüs](../grundsaetze/musterkatalog.md#c18), [C14 Knopfarten](../grundsaetze/musterkatalog.md#c14), [B4 Rückfragen im eigenen Dialog](../grundsaetze/musterkatalog.md#b4), [D6 Am Handy](../grundsaetze/musterkatalog.md#d6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-menue/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/menue/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/menue/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Menü](https://help.ablago.app/entwickler/aktuell/bausteine-menue/) | fertig |
| iOS / iPadOS | `Menu` bzw. `.contextMenu`, Gefahr mit `role: .destructive` am Ende | Vorschlag, App noch nicht begonnen |
| Android | `DropdownMenu`, am Handy `ModalBottomSheet` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/menue/Menue.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/menue/Menue.tsx), [`web/src/bausteine/menue/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/menue/muster.tsx), [`web/test/baustein-menue-lage.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-menue-lage.test.ts).

---

[Zurück zum Katalog](README.md)
