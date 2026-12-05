# Rückfrage

`Rueckfragen` ([dms #355](https://github.com/motom001/dms/issues/355), aus Bausteinen seit [dms #1210](https://github.com/motom001/dms/issues/1210)) ist das Fenster, das vor einem Schritt nachfragt oder einen Hinweis zeigt – statt `confirm()` und `alert()` des Browsers. Titel als Frage, ein oder zwei Sätze zu den Folgen, auf dem Bestätigungsknopf das Verb. Gestellt wird sie von überall mit `rueckfrage()` und `hinweis()` aus `web/src/rueckfrage.tsx`, angezeigt im einen Baustein `Rueckfragen`, den `start.tsx` einmal einbindet. Ein [Gefahr-Knopf](https://help.ablago.app/entwickler/aktuell/bausteine-knopf/#rueckfrage) stellt seine Rückfrage selbst.

## Zweck

Das Fenster vor einem Schritt mit Folgen: Titel als Frage, Verb auf dem Knopf, rot gefüllt nur bei Gefahr, Fokus auf „Abbrechen“; Wort zum Eintippen, Grund fürs Löschprotokoll, Hinweis mit einem Knopf.

**Passende Muster im Musterkatalog:** [B4 Rückfragen im eigenen Dialog](../grundsaetze/musterkatalog.md#b4), [B3 Meldungen sagen, warum und was zu tun ist](../grundsaetze/musterkatalog.md#b3), [C14 Knopfarten (Leitsatz 5: rot gefüllt nur im Moment der Entscheidung)](../grundsaetze/musterkatalog.md#c14), [D3 Sätze, die stimmen](../grundsaetze/musterkatalog.md#d3).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-rueckfrage/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/rueckfrage/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/rueckfrage/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Rückfrage](https://help.ablago.app/entwickler/aktuell/bausteine-rueckfrage/) | fertig |
| iOS / iPadOS | `.confirmationDialog` bzw. `.alert`, Gefahr mit `role: .destructive` | Vorschlag, App noch nicht begonnen |
| Android | `AlertDialog` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/rueckfrage/Rueckfrage.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/rueckfrage/Rueckfrage.tsx), [`web/src/stile/bausteine.css`](https://github.com/motom001/dms/blob/main/web/src/stile/bausteine.css), [`web/src/rueckfrage.tsx`](https://github.com/motom001/dms/blob/main/web/src/rueckfrage.tsx), [`web/src/bausteine/rueckfrage/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/rueckfrage/muster.tsx), [`web/test/baustein-knopf.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-knopf.test.ts), [`web/rauchtest/bereiche/bausteine-und-knoepfe.mjs`](https://github.com/motom001/dms/tree/main/web/rauchtest/bereiche/bausteine-und-knoepfe.mjs).

---

[Zurück zum Katalog](README.md)
