# Suche

Der Baustein **Suche** ([dms #978](https://github.com/motom001/dms/issues/978), [dms #994](https://github.com/motom001/dms/issues/994)) ist das eine Suchfeld aller Listen – in den Trefferlisten der Ablage wie in der Mitte der Werkbank. Dazu gehört das Muster **„Liste in der Mitte: Suchfeld oben, Filter darunter“**: Suchfeld, darunter die Filter der Liste, darunter die Trefferzahl; jeder Treffer zeigt, wo er gefunden wurde. Oben in der Kopfzeile steht das Suchfeld `KopfSuche`.

## Zweck

Das Suchfeld aller Listen, das Muster „Liste in der Mitte: Suchfeld oben, Filter darunter“ mit Trefferzahl, Fundstellen und Paketfilter, und das Suchfeld der Kopfzeile (`KopfSuche`).

**Passende Muster im Musterkatalog:** [C16 Liste in der Mitte: Suchfeld oben, Filter darunter](../grundsaetze/musterkatalog.md#c16), [C1 Dreiteilung links · Mitte · rechts](../grundsaetze/musterkatalog.md#c1), [D1 Einzahl und Mehrzahl](../grundsaetze/musterkatalog.md#d1) (Trefferzahl).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-suche/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/suche/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/suche/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Suche](https://help.ablago.app/entwickler/aktuell/bausteine-suche/) | fertig |
| iOS / iPadOS | `.searchable` an der Liste | Vorschlag, App noch nicht begonnen |
| Android | `SearchBar`/`DockedSearchBar` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/suche/Suche.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/suche/Suche.tsx), [`web/src/bausteine/suche/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/suche/muster.tsx), [`web/test/listensuche.test.ts`](https://github.com/motom001/dms/blob/main/web/test/listensuche.test.ts), [`web/test/baustein-kopfsuche.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-kopfsuche.test.ts).

---

[Zurück zum Katalog](README.md)
