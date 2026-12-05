# Etikett

`Etikett` ist ein **reines Kennzeichen**: Art, Verweisart, Zustand wie „Warnung“, „Hinweis“, „aus Paket“ ([dms #1289](https://github.com/motom001/dms/issues/1289)). Kleine Schrift, höchstens eine zarte Fläche, **kein Rand**, eckiger als ein Knopf und **nicht klickbar**. Grundlage ist Leitsatz 8: **Ein Rand heißt „Knopf“.** Was sich anklicken lässt, ist ein [Knopf](https://help.ablago.app/entwickler/aktuell/bausteine-knopf/) oder ein `KnopfLink`, nie ein Etikett.

## Zweck

Reines Kennzeichen ohne Rand und ohne Klick (Leitsatz 8): Arten leise, info, gut, warn, schlecht; gewählter Eintrag mit ✕.

**Passende Muster im Musterkatalog:** [A1 Auswahl wie ein Verweisfeld](../grundsaetze/musterkatalog.md#a1) (gewählte Einträge mit ✕), [C14 Knopfarten: Rand heißt Knopf](../grundsaetze/musterkatalog.md#c14), [D4 Zustand zeigen, ohne Daten zu ändern](../grundsaetze/musterkatalog.md#d4).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-etikett/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/etikett/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/etikett/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Etikett](https://help.ablago.app/entwickler/aktuell/bausteine-etikett/) | fertig |
| iOS / iPadOS | kleines `Text` mit Hintergrund (Kapsel), ohne Aktion | Vorschlag, App noch nicht begonnen |
| Android | `AssistChip` ohne Aktion bzw. `Badge` | Vorschlag, App noch nicht begonnen |
| Home Assistant | Attribut einer Entität | Vorschlag |

Dateien im Web: [`web/src/bausteine/etikett/Etikett.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/etikett/Etikett.tsx), [`web/src/bausteine/etikett/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/etikett/muster.tsx), [`web/test/baustein-etikett.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-etikett.test.ts).

---

[Zurück zum Katalog](README.md)
