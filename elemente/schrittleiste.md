# Schrittleiste

`Schrittleiste` ist die Leiste über einem **Ablauf in Schritten** ([dms #1515](https://github.com/motom001/dms/issues/1515)): je Schritt Nummer und Name, ein Haken bei erledigten Schritten, der aktuelle markiert. Einrichtungsassistent, „Paket erstellen“ und „Paket installieren“ nutzen genau diesen Baustein.

## Zweck

Leiste über einem Ablauf in Schritten: Nummer, Name, Haken bei erledigten, gesperrte mit Grund, „Schritt 2 von 3: Rechte“ für Screenreader.

**Passende Muster im Musterkatalog:** [C3 Assistenten Schritt für Schritt mit Zurück](../grundsaetze/musterkatalog.md#c3), [C12 Hauptknopf unten](../grundsaetze/musterkatalog.md#c12), [C14 Knopfarten (Leitsatz 6: gesperrt mit Grund)](../grundsaetze/musterkatalog.md#c14).

## Beispiel

- **Web:** Die Musterseite (`/muster` im Testbau, `VITE_MUSTER=1`) zeigt jeden Zustand zum Ausprobieren. Bilder davon, hell und dunkel, stehen auf der Bausteinseite unter [Zustände](https://help.ablago.app/entwickler/aktuell/bausteine-schrittleiste/#zustaende).
- **Apps:** noch keine.

## Code je Client

| Client | Umsetzung | Stand |
|---|---|---|
| Web | [`web/src/bausteine/schrittleiste/`](https://github.com/motom001/dms/tree/main/web/src/bausteine/schrittleiste/) · Bausteinseite mit Bedienung, Barrierefreiheit und Code: [Schrittleiste](https://help.ablago.app/entwickler/aktuell/bausteine-schrittleiste/) | fertig |
| iOS / iPadOS | eigener Kopf über einem `NavigationStack` mit Schritten | Vorschlag, App noch nicht begonnen |
| Android | `LinearProgressIndicator` mit Schrittname | Vorschlag, App noch nicht begonnen |
| Home Assistant | Schritte des Einrichtungsdialogs (`config_flow`, mehrere `step`) | Vorschlag |

Dateien im Web: [`web/src/bausteine/schrittleiste/Schrittleiste.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/schrittleiste/Schrittleiste.tsx), [`web/src/stile/gemeinsam-seiten.css`](https://github.com/motom001/dms/blob/main/web/src/stile/gemeinsam-seiten.css), [`web/src/bausteine/schrittleiste/muster.tsx`](https://github.com/motom001/dms/blob/main/web/src/bausteine/schrittleiste/muster.tsx), [`web/src/werkbank/paket-ablauf/schritte.ts`](https://github.com/motom001/dms/blob/main/web/src/werkbank/paket-ablauf/schritte.ts), [`web/test/paket-ablauf-schritte.test.ts`](https://github.com/motom001/dms/blob/main/web/test/paket-ablauf-schritte.test.ts).

---

[Zurück zum Katalog](README.md)
