# Mehrfachauswahl

`Mehrfachauswahl` ([dms #1211](https://github.com/motom001/dms/issues/1211); vorher in `web/src/ablage/`) wählt einen oder mehrere Einträge: oben ein Suchfeld mit Lupe und Vorschlägen, darunter das Gewählte, jeder Eintrag mit einem kleinen Knopf ✕. So wählt man Mappen in einem Verweisfeld oder die Mappentypen der erweiterten Suche.

## Zweck

Einen oder mehrere Einträge wählen: Suchfeld mit Vorschlägen und „+ … anlegen“, Gewähltes darunter mit ✕.

**Passende Muster im Musterkatalog:** [A1 Mappen, Personen, Organisationen auswählen = wie ein Verweisfeld](../grundsaetze/musterkatalog.md#a1), [A2 Mehrfachauswahl](../grundsaetze/musterkatalog.md#a2), [C18 Lage von Menüs](../grundsaetze/musterkatalog.md#c18), [C6 „+ …“ nur, wo man etwas anlegt](../grundsaetze/musterkatalog.md#c6).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-mehrfachauswahl/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/mehrfachauswahl/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/mehrfachauswahl/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Mehrfachauswahl](https://help.ablago.app/entwickler/aktuell/bausteine-mehrfachauswahl/) | fertig |
| iOS / iPadOS | Suchfeld mit Vorschlägen, Gewähltes als Kapseln mit ✕ | Vorschlag, App noch nicht begonnen |
| Android | `InputChip` mit ✕ unter einem Suchfeld | Vorschlag, App noch nicht begonnen |
| Home Assistant | `SelectSelector` mit `multiple: true` | Vorschlag |

Dateien im Web: [`web/src/bausteine/mehrfachauswahl/Mehrfachauswahl.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/mehrfachauswahl/Mehrfachauswahl.tsx), [`web/src/bausteine/mehrfachauswahl/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/mehrfachauswahl/muster.tsx), [`web/test/baustein-mehrfachauswahl-lage.test.ts`](https://github.com/motom001/dms/blob/main/web/test/baustein-mehrfachauswahl-lage.test.ts).

---

[Zurück zum Katalog](README.md)
