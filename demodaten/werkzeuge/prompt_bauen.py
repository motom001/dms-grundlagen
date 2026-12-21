#!/usr/bin/env python3
"""Baut den Prompt, mit dem eine andere KI (Gemini, ChatGPT, Mistral …) Demo-Dokumente für Ablago erzeugt.

  python3 werkzeuge/prompt_bauen.py                       > prompt.md   (alle Mappentypen, 20 Dokumente)
  python3 werkzeuge/prompt_bauen.py --anzahl 12 --typen finanzen:kontoauszug,vertraege:vertrag --persona becker

Die Mappentypen und Felder kommen aus dms-registry (daneben oder ABLAGO_REGISTRY=<pfad>), die Personas aus
gemeinsam/personen.yaml. So passt der Prompt immer zum aktuellen Stand der Pakete. Die Antwort der KI liest
werkzeuge/einlesen.py ein.
"""
import argparse, os, pathlib, yaml

WURZEL = pathlib.Path(__file__).resolve().parent.parent
REG = pathlib.Path(os.environ.get('ABLAGO_REGISTRY') or next(
    (p for p in (WURZEL.parent / 'dms-registry', WURZEL.parent.parent / 'dms-registry') if p.is_dir()), WURZEL.parent / 'dms-registry'))

a = argparse.ArgumentParser()
a.add_argument('--anzahl', type=int, default=10)
a.add_argument('--typen', default='', help='Komma-Liste paket:typ; leer = alle Typen mit Dokumenten')
a.add_argument('--persona', default='', help='Komma-Liste von Persona-Schlüsseln; leer = alle')
a.add_argument('--schwerpunkt', default='', help='freier Satz, z. B. „Verwechsler zwischen Rechnung und Mahnung“')
arg = a.parse_args()

typen = {}
for f in sorted(REG.glob('pakete/*/inhalt/mappentypen.yaml')):
    for t in yaml.safe_load(f.read_text()) or []:
        typen[f"{f.parts[-3]}:{t['schluessel']}"] = t
mit_dok = {k: t for k, t in typen.items() if any(r.get('art') == 'dokumente' for r in t['register'])}
gewaehlt = {k: mit_dok[k] for k in arg.typen.split(',') if k in mit_dok} if arg.typen else mit_dok
# Typen, auf die Felder verweisen (Organisation, Person, Konto …), müssen auch als Mappe möglich sein
alle = dict(gewaehlt)
for t in list(gewaehlt.values()):
    for x in t['felder']:
        if isinstance(x, dict) and x.get('typ') == 'referenz':
            for z in ([x['ziel']] if isinstance(x.get('ziel'), str) else (x.get('ziel') or [])) + list(x.get('zielOptional') or []):
                if z in typen:
                    alle.setdefault(z, typen[z])

vorgaben = {}
for f in sorted(REG.glob('pakete/*/inhalt/vorgaben.yaml')):
    for v in yaml.safe_load(f.read_text()) or []:
        vorgaben.setdefault(v.get('typ'), []).append(f"`{v.get('kennung')}` ({(v.get('werte') or {}).get('name', '')})")
vorgabetext = '\n'.join(f"- **{t}**: " + ', '.join(l) for t, l in vorgaben.items())

personen = yaml.safe_load((WURZEL / 'gemeinsam/personen.yaml').read_text())
pers = {k: v for k, v in personen.items() if not k.startswith('an_') and (not arg.persona or k in arg.persona.split(','))}


def feldzeile(x):
    s = f"`{x['key']}` ({x['typ']}"
    if x.get('typ') == 'referenz':
        z = x.get('ziel') or x.get('zielOptional')
        s += f" → {', '.join(z) if isinstance(z, list) else z}"
    s += ')'
    if x.get('optionen'):
        s += ' – nur: ' + ' | '.join(map(str, x['optionen']))
    if x.get('pflicht'):
        s += ' **Pflicht**'
    return s


typtext = []
for k, t in alle.items():
    felder = [x for x in t['felder'] if isinstance(x, dict) and not x.get('berechnet')]
    erkennbar = f" Woran man ihn erkennt: {t['erkennbarAn']}" if t.get('erkennbarAn') else ''
    typtext.append(f"- **{k}** – {t['name']}.{erkennbar}\n  Felder: " + '; '.join(feldzeile(x) for x in felder))

perstext = '\n'.join(f"- `{k}`: {v['name']}, {v['strasse']} {v['hausnummer']}, {v['plz']} {v['ort']} – {v.get('persona', '')}"
                     for k, v in pers.items())

print(f"""# Auftrag: Testdokumente für ein Dokumentenmanagement-System erzeugen

Du erzeugst **{arg.anzahl} realistische, aber vollständig erfundene deutsche Dokumente** aus dem Alltag eines Privathaushalts
oder Kleinbetriebs – so, wie sie per Post, E-Mail oder als Download ankommen. Zu jedem Dokument lieferst du die
**richtige Antwort**: in welche Mappe es gehört und welche Werte darin stehen. Damit wird gemessen, wie gut eine
Software Post einordnet und Felder ausliest.{(' Schwerpunkt: ' + arg.schwerpunkt + '.') if arg.schwerpunkt else ''}

## Was am wichtigsten ist

1. **Eigenes Aussehen.** Gestalte jedes Dokument so, wie *du* einen echten Brief dieser Art kennst: eigene Schriften,
   Logos als Text oder Form, Briefkopf links oder rechts, Infoblock, Fußzeile mit Bankverbindung, Tabellen, Formulare,
   Kästchen, Kassenbon, mehrspaltige Abrechnung, Behördenformular. **Keine gemeinsame Vorlage für alle Dokumente.**
2. **Wie im echten Leben.** Mehrere Daten (Briefdatum, Leistungszeitraum, Fälligkeit), mehrere Beträge (netto,
   brutto, Abschlag, Restbetrag), Nummern mit unterschiedlichen Kennwörtern („Kd.-Nr.“, „Vers.-Nr.“, „Unser Zeichen“)
   oder ganz ohne Kennwort, Fließtext mit Kleingedrucktem, Rechtsbehelfsbelehrung, Werbung am Rand.
3. **Ausdrücklich erwünscht:** Dokumente, die leicht mit einem anderen Typ verwechselt werden (Versicherungsschein ↔
   Beitragsrechnung, Rechnung ↔ Mahnung, Angebot ↔ Auftragsbestätigung, Bescheid ↔ Widerspruch), und ein paar
   Dokumente **ohne passenden Typ** (Werbung, Newsletter, Infobrief).
4. **Formen mischen:** Du schreibst jedes Dokument als **HTML** (oder schlichten Text) direkt in den Chat. Mit `form`
   sagst du, was wir daraus machen: PDF, „Scan“ (schief, grau, verrauscht – mit `scan: schlecht` richtig schlecht),
   „Handyfoto“ (schräg, Schatten, mit `foto: teilweise` abgeschnitten), E-Mail (als .eml-Text, gern mit Verweis auf
   einen Anhang) oder E-Rechnung (XRechnung als CII-XML). **Keine Dateien, keine ZIP, keine Bilder nötig.**

## Feste Regeln

- **Nur erfundene Firmen, Behörden, Praxen und Orte.** Keine echten Marken, Banken, Versicherungen, Ketten oder
  Behörden mit echtem Namen; keine echten Adressen. Orte wie Ahornfeld, Hafenstadt, Feldhausen, Bergstedt, Birkental.
- **Nur diese Empfänger** (Schlüssel und Anschrift genau so verwenden):
{perstext}
- E-Mail- und Web-Adressen enden auf **`.example`**. Telefonnummern im Format `01234 …`.
- IBAN: deutsche IBAN mit **gültiger Prüfziffer**, aber erfundener Bankleitzahl und Kontonummer (nicht die bekannten
  Muster-IBANs aus Lehrbüchern). Steuer-, Versicherten- und Ausweisnummern erkennbar ungültig (z. B. `99 999 999 991`).
- Beträge müssen aufgehen (netto + Steuer = brutto, Summen stimmen). Datumsangaben zwischen 2020 und 2026.
- Sprache deutsch; höchstens jedes zehnte Dokument auf Englisch.

## Mappentypen (nur diese verwenden, Feldnamen genau so)

{chr(10).join(typtext)}

Verweise auf vorgegebene Einträge (z. B. die Vertragsart) schreibst du als `{{ vorgabe: <kennung> }}`. Vorhanden sind:

{vorgabetext}

Werte: Datum `JJJJ-MM-TT`; Betrag `{{ betrag: 59.49, waehrung: EUR }}` (Erstattung/Guthaben je nach Feld negativ);
Zeitraum `{{ anzahl: 3, einheit: monate }}`; Verweis auf eine andere Mappe `{{ beispiel: <schluessel> }}`.
Auswahlfelder nur mit den genannten Werten.

## Was du lieferst

**Nur Text im Chat**, gegliedert durch Trennzeilen, die allein auf einer Zeile stehen. Kein Text außerhalb der Blöcke.
**Setze den Inhalt jedes Blocks in einen Codeblock** (```json, ```html, ```xml oder ```text), damit der Chat das HTML
nicht darstellt – sonst gehen beim Kopieren die Tags verloren.

```
=== ANTWORT ===
{{ … JSON wie unten … }}
=== DOKUMENT 01-jahresabrechnung-strom.html ===
<!doctype html> … das vollständige Dokument …
=== DOKUMENT 02-mahnung-zahnarzt.txt ===
… schlichter Brieftext …
=== WEITER ===
```

- Dateinamen enden auf `.html`, `.txt`, `.eml` oder `.xml` und stimmen mit `datei` im JSON überein.
- HTML: eine A4-Seite, alles in einer Datei (CSS im `<style>`), **keine Bilder von außen**, Logos als Text, SVG oder CSS.
- **In Etappen:** Zuerst der Block `=== ANTWORT ===` für alle Dokumente, dann **höchstens 3 Dokumente pro Antwort**.
  Ist noch etwas offen, endet deine Antwort mit `=== WEITER ===`; ich schreibe dann „weiter“. Nach dem letzten
  Dokument schreibst du `=== ENDE ===`.

`Inhalt des Blocks `=== ANTWORT ===`:

```json
{{
  "quelle": "<Name und Version der KI>",
  "organisationen": {{
    "stadtwerke_birkental": {{ "name": "Stadtwerke Birkental GmbH", "art": "Versorger", "strasse": "Werkstraße",
      "hausnummer": "4", "plz": "34571", "ort": "Birkental", "email": "service@sw-birkental.example",
      "iban": "DE…", "ustid": "DE999999…" }}
  }},
  "mappen": [
    {{ "typ": "basis:organisation", "schluessel": "org_sw", "werte": {{ "name": "Stadtwerke Birkental GmbH", "art": "Versorger" }} }},
    {{ "typ": "vertraege:vertrag", "schluessel": "strom_vertrag",
      "werte": {{ "bezeichnung": "Strom Eschenweg 3", "von": {{ "beispiel": "org_sw" }}, "art": "Strom", "vertragsnummer": "…" }} }}
  ],
  "dokumente": [
    {{
      "datei": "01-jahresabrechnung-strom.pdf",
      "datum": "2026-03-12", "form": "pdf", "seltenheit": "haeufig",
      "absender": "stadtwerke_birkental", "empfaenger": "oezdemir",
      "dokumentart": "Rechnung", "titel": "Jahresabrechnung Strom 2025",
      "erwartung": {{
        "mappe": "re_strom_2025", "weitere_mappen": ["strom_vertrag"],
        "felder": {{ "re_strom_2025": {{ "rechnungsnummer": "…", "datum": "2026-03-12", "betrag": {{ "betrag": 86.4, "waehrung": "EUR" }} }} }},
        "kurzfassung": "Ein bis zwei Sätze, worum es geht."
      }},
      "verwechselbar_mit": ["vertraege:vertrag"],
      "hinweise": ["Welche Werte richtig sind und welche falsch wären, welche Falle drinsteckt."],
      "text": "Der vollständige Text des Dokuments (für Bilder: was darauf zu lesen ist)."
    }}
  ]
}}
```

- `form`: `pdf`, `scan`, `foto`, `email` oder `xrechnung`; dazu optional `"scan": "schlecht"` oder `"foto": "teilweise"`.
- `seltenheit`: `haeufig` (Monatsrechnung, Kontoauszug) oder `selten` (Vertrag, Bescheid, Urkunde).
- `erwartung.mappe`: Schlüssel einer Mappe aus `mappen`, in die das Dokument gehört – oder `keine`, wenn kein Typ
  passt (dann ohne `weitere_mappen` und `felder`). Jede Mappe, die ein Dokument nennt, steht in `mappen`; Mappen, die
  schon vorher da sind (Organisation, Person, Konto, Vertrag), ebenfalls – mit ihren Werten.
- `felder`: nur Werte, die **in diesem Dokument** stehen oder sich daraus eindeutig ergeben.
- Organisationen in `organisationen` beschreiben den Briefkopf; zu jedem Absender gehört eine Mappe `basis:organisation`.
""")
