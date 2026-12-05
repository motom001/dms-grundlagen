# Reiter

`Reiter` ist der Baustein für Register über einem Inhalt ([dms #1210](https://github.com/motom001/dms/issues/1210)): genau ein Reiter ist aktiv, darunter steht sein Inhalt (`ReiterFlaeche`). Es gibt **ein aktives Aussehen** für alle Stellen – Fläche wie der Inhalt, Rand, oben eine Linie in der Akzentfarbe (Blau ist auch Auswahl, [Leitsatz 1](https://help.ablago.app/entwickler/aktuell/bausteine/#leitsaetze)). Vorher sah der aktive Reiter in der Mappe (farbige Linie je Art) anders aus als bei der Texterkennung (grau).

## Zweck

Register über einem Inhalt, ein aktives Aussehen, Tastatur und `aria` nach WAI-ARIA.

**Passende Muster im Musterkatalog:** [C10 Gleiches gleich](../grundsaetze/musterkatalog.md#c10), [C11 Verknüpfungen als Abschnitte mit Anzahl](../grundsaetze/musterkatalog.md#c11), [C17 Umschalter für gleichrangige Wahlen](../grundsaetze/musterkatalog.md#c17) (Abgrenzung).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-reiter/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/reiter/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/reiter/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Reiter](https://help.ablago.app/entwickler/aktuell/bausteine-reiter/) | fertig |
| iOS / iPadOS | `TabView` mit `.page` oder `Picker` mit `.segmented`, je nach Ebene | Vorschlag, App noch nicht begonnen |
| Android | `TabRow`/`PrimaryTabRow` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – | kommt dort nicht vor |

Dateien im Web: [`web/src/bausteine/reiter/Reiter.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/reiter/Reiter.tsx), [`web/src/bausteine/reiter/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/reiter/muster.tsx), [`web/test/baustein-reiter.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-reiter.test.ts).

---

[Zurück zum Katalog](README.md)
