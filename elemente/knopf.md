# Knopf

`Knopf` ist der Baustein für jeden Knopf ([dms #968](https://github.com/motom001/dms/issues/968), nachgeschärft in [dms #1210](https://github.com/motom001/dms/issues/1210)). Er legt die Art fest (Haupt, Anlegen, Neben, Gefahr, Sonderform), zeigt gesperrt, „läuft“ und das Ergebnis überall gleich und setzt `aria` selbst – damit jeder Knopf gleich zeigt, was er tut, ob er gerade arbeitet oder warum er nicht geht. Die [Leitsätze](https://help.ablago.app/entwickler/aktuell/bausteine/#leitsaetze) gelten für jeden Knopf.

## Zweck

Jeder Knopf: Arten Haupt (blau), Anlegen (grün, „+ …“), Neben, Gefahr (mit Rückfrage), Sonderform; Wege als `KnopfLink` (auch Downloads und Adressen außerhalb); gesperrt in zwei Formen, „läuft“, Ergebnis und Fehler am Knopf.

**Passende Muster im Musterkatalog:** [B2 Ergebnis dort, wo geklickt wurde](../grundsaetze/musterkatalog.md#b2), [B4 Rückfragen im eigenen Dialog](../grundsaetze/musterkatalog.md#b4), [C6 „+ …“ nur, wo man etwas anlegt](../grundsaetze/musterkatalog.md#c6), [C8 Link oder Knopf](../grundsaetze/musterkatalog.md#c8), [C12 Hauptknopf unten](../grundsaetze/musterkatalog.md#c12), [C14 Knopfarten](../grundsaetze/musterkatalog.md#c14), [D6 Am Handy](../grundsaetze/musterkatalog.md#d6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-knopf/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/knopf/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/knopf/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Knopf](https://help.ablago.app/entwickler/aktuell/bausteine-knopf/) | fertig |
| iOS / iPadOS | `Button` mit `.borderedProminent` (Haupt) und `.bordered` (Neben), `role: .destructive` für Gefahr | Vorschlag, App noch nicht begonnen |
| Android | `Button` (Haupt), `OutlinedButton` (Neben), `TextButton` | Vorschlag, App noch nicht begonnen |
| Home Assistant | Knöpfe der Plattform (Dienste, `button`-Entitäten) | Vorschlag |

Dateien im Web: [`web/src/bausteine/knopf/Knopf.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/knopf/Knopf.tsx), [`web/src/bausteine/rueckfrage/Rueckfrage.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/rueckfrage/Rueckfrage.tsx), [`web/src/rueckfrage.tsx`](https://github.com/motom001/dms/blob/main/web/src/rueckfrage.tsx), [`web/src/bausteine/knopf/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/knopf/muster.tsx), [`web/src/bausteine/knopf/typpruefung.ts`](https://github.com/motom001/dms/blob/main/web/src/bausteine/knopf/typpruefung.ts), [`web/test/baustein-knopf.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-knopf.test.ts), [`web/rauchtest/bereiche/bausteine-und-knoepfe.mjs`](https://github.com/motom001/dms/tree/main/web/rauchtest/bereiche/bausteine-und-knoepfe.mjs).

---

[Zurück zum Katalog](README.md)
