# Speicherleiste

`Speicherleiste` ist die Leiste unten in jedem Formular zum Anlegen und Bearbeiten ([dms #370](https://github.com/motom001/dms/issues/370), aus Bausteinen seit [dms #1210](https://github.com/motom001/dms/issues/1210)). Sie bleibt beim Rollen sichtbar und zeigt überall dasselbe: **links „… löschen“**, in der Mitte den Stand („Ungespeicherte Änderungen“), **rechts „Verwerfen“ und den blauen Hauptknopf** mit dem Gegenstand im Namen – alle auf einer Linie.

## Zweck

Unten in jedem Formular: „… löschen“ links, Status, „Verwerfen“ mit Rand und der blaue Hauptknopf; Entwurf mit Esc und Warnung beim Verlassen.

**Passende Muster im Musterkatalog:** [C5 Speichern über die Speicherleiste](../grundsaetze/musterkatalog.md#c5), [C12 Hauptknopf unten](../grundsaetze/musterkatalog.md#c12), [C14 Knopfarten](../grundsaetze/musterkatalog.md#c14), [B3 Meldungen sagen, warum und was zu tun ist](../grundsaetze/musterkatalog.md#b3).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-speicherleiste/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/speicherleiste/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/speicherleiste/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Speicherleiste](https://help.ablago.app/entwickler/aktuell/bausteine-speicherleiste/) | fertig |
| iOS / iPadOS | Speichern in der Toolbar (`.confirmationAction`), Verwerfen als `.cancellationAction` | Vorschlag, App noch nicht begonnen |
| Android | Speichern als Hauptknopf unten bzw. in der `TopAppBar` | Vorschlag, App noch nicht begonnen |
| Home Assistant | – (Optionen speichert Home Assistant selbst) | Vorschlag |

Dateien im Web: [`web/src/bausteine/speicherleiste/Speicherleiste.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/speicherleiste/Speicherleiste.tsx), [`web/src/stile/gemeinsam-grundformen.css`](https://github.com/motom001/dms/blob/main/web/src/stile/gemeinsam-grundformen.css), [`web/src/bausteine/speicherleiste/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/speicherleiste/muster.tsx), [`web/test/baustein-speicherleiste.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-speicherleiste.test.ts), [`web/test/entwurf.test.ts`](https://github.com/motom001/dms/blob/main/web/test/entwurf.test.ts).

---

[Zurück zum Katalog](README.md)
