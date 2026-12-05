# PaketChip

`PaketChip` zeigt, **woher ein Eintrag stammt** – überall gleich ([dms #1192](https://github.com/motom001/dms/issues/1192)): Paket-Symbol und Paketname als kleiner Chip direkt hinter dem Namen, Tooltip „aus dem Paket Basis, Version 1.4.0“, Klick führt zur Paketseite. Er sieht aus wie ein [Etikett](https://help.ablago.app/entwickler/aktuell/bausteine-etikett/) – ohne Rand, eckig ([dms #1289](https://github.com/motom001/dms/issues/1289), Leitsatz 8: Rand heißt Knopf); als Link wird er beim Darüberfahren blau und unterstrichen. Selbst angelegte Einträge haben **keinen** Chip; was Ablago selbst mitbringt, trägt **„Ablago“**. Für die Herkunft gibt es **keine eigene Zeile**.

## Zweck

Herkunft aus einem Paket: Symbol und Name hinter dem Namen, Tooltip mit Version, Link zur Paketseite.

**Passende Muster im Musterkatalog:** [E2 Updates ändern nichts heimlich](../grundsaetze/musterkatalog.md#e2), [E3 Sichtbarkeit schafft Vertrauen](../grundsaetze/musterkatalog.md#e3), [C14 Rand heißt Knopf](../grundsaetze/musterkatalog.md#c14).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-paketchip/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/paketchip/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/paketchip/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [PaketChip](https://help.ablago.app/entwickler/aktuell/bausteine-paketchip/) | fertig |
| iOS / iPadOS | kleines Symbol mit Namen hinter dem Titel | Vorschlag, App noch nicht begonnen |
| Android | `AssistChip` mit Symbol | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/paketchip/PaketChip.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/paketchip/PaketChip.tsx), [`web/src/bausteine/paketchip/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/paketchip/muster.tsx), [`web/test/baustein-paketchip.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-paketchip.test.ts).

---

[Zurück zum Katalog](README.md)
