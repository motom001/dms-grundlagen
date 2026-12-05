# Fassungen

`Fassungen` und `GeloeschteEintraege` ([dms #1006](https://github.com/motom001/dms/issues/1006)) zeigen, **wer wann was** an einem Eintrag der Werkbank geändert hat: Liste wie die Historie einer Mappe, zwei Fassungen vergleichen, eine frühere wiederherstellen. Jeder Editor mit Fassungen nutzt denselben Baustein – Mappentyp, Ansicht, Nummernkreis, Stempel-Vorlage, Postfach, Paket-Einstellungen, Automatisierung.

## Zweck

Wer hat wann was geändert: Liste mit lesbaren Änderungen, zwei Fassungen vergleichen, wiederherstellen mit Vorschau; gelöschte Einträge unter einer Liste.

**Passende Muster im Musterkatalog:** [E3 Sichtbarkeit schafft Vertrauen](../grundsaetze/musterkatalog.md#e3), [E2 Updates ändern nichts heimlich](../grundsaetze/musterkatalog.md#e2), [B4 Rückfragen im eigenen Dialog](../grundsaetze/musterkatalog.md#b4), [D3 Sätze, die stimmen](../grundsaetze/musterkatalog.md#d3).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-fassungen/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/fassungen/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/fassungen/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Fassungen](https://help.ablago.app/entwickler/aktuell/bausteine-fassungen/) | fertig |
| iOS / iPadOS | `List` mit Änderungen, Vergleich als eigene Ansicht | Vorschlag, App noch nicht begonnen |
| Android | `LazyColumn` mit Änderungen | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/fassungen/Fassungen.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/fassungen/Fassungen.tsx), [`web/src/bausteine/fassungen/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/fassungen/muster.tsx).

---

[Zurück zum Katalog](README.md)
