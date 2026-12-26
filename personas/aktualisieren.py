#!/usr/bin/env python3
"""
Schreibt in jede Persona-Seite den Abschnitt „Aus den Demo-Daten“ neu: je Lebenslauf Titel, Erzählung,
Zahl der Dokumente und bewusste Lücken – gelesen aus demodaten/<persona>/*/lebenslauf.yaml.

    python3 personas/aktualisieren.py          # schreibt die Seiten
    python3 personas/aktualisieren.py --pruefen  # meldet nur, ob eine Seite veraltet ist (Exit 1)

Dazu den Abschnitt „Wie gut Ablago heute zurechtkommt“: wie oft Ablago ohne KI-Pakete den richtigen Mappentyp zuerst
vorschlägt, aus dem neuesten Bericht des Prüfstands (demodaten/berichte/*.json). Der Prüfstand ruft dieses Skript nach
jedem Lauf selbst auf.

Nur die Teile zwischen den Markierungen <!-- demodaten:… --> und <!-- pruefstand:… --> werden ersetzt.
"""
import json
import re
import sys
from pathlib import Path

import yaml

WURZEL = Path(__file__).resolve().parents[1]
DEMO = WURZEL / 'demodaten'
SEITEN = WURZEL / 'personas'
ANFANG, ENDE = '<!-- demodaten:anfang -->', '<!-- demodaten:ende -->'
PS_ANFANG, PS_ENDE = '<!-- pruefstand:anfang -->', '<!-- pruefstand:ende -->'

# Seite der Persona → Ordner im Demo-Satz
ORDNER = {
    '1-lena.md': 'lena', '2-jonas.md': 'jonas', '3-markus.md': 'markus', '4-petra.md': 'petra',
    '5-oezdemir.md': 'oezdemir', '6-katrin.md': 'katrin', '7-brandt.md': 'brandt',
}


def nummer(pfad: Path) -> list:
    """Reihenfolge der Lebensläufe nach Zahl: l9 vor l10."""
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', pfad.parent.name)]


def zeilen(ordner: str) -> str:
    teile = []
    for datei in sorted((DEMO / ordner).glob('*/lebenslauf.yaml'), key=nummer):
        text = datei.read_text(encoding='utf-8')
        titel = text.splitlines()[0].lstrip('# ').strip()
        daten = yaml.safe_load(text) or {}
        dokumente = len([d for d in datei.parent.glob('[0-9][0-9]-*.md')])
        luecken = daten.get('luecken') or []
        erzaehlung = ' '.join(str(daten.get('erzaehlung', '')).split())
        weg = datei.parent.relative_to(WURZEL).as_posix()
        kopf = f'- **[{titel}](../{weg}/)** · {dokumente} Dokumente'
        if luecken:
            kopf += f' · {len(luecken)} bewusste Lücke' + ('n' if len(luecken) > 1 else '')
        teile.append(kopf + (f'  \n  {erzaehlung}' if erzaehlung else ''))
    summe = sum(len(list(p.parent.glob('[0-9][0-9]-*.md'))) for p in (DEMO / ordner).glob('*/lebenslauf.yaml'))
    return (f'{ANFANG}\n'
            f'Im Demo-Satz hat diese Persona **{summe} Dokumente** in {len(teile)} Lebensläufen. '
            f'Erzeugt von `personas/aktualisieren.py`, nicht von Hand ändern.\n\n'
            + '\n'.join(teile) + f'\n{ENDE}')


def bericht() -> tuple[Path, dict]:
    pfad = sorted((DEMO / 'berichte').glob('*.json'))[-1]
    return pfad, json.loads(pfad.read_text(encoding='utf-8'))


def ergebnis(ordner: str, pfad: Path, daten: dict) -> str:
    richtig = gesamt = 0
    for e in daten['laeufe']['messen']['ergebnisse']:
        # Werbung und Infopost haben keinen richtigen Mappentyp und zählen hier nicht mit.
        if not e['lebenslauf'].startswith(ordner + '/') or not e['erwartet'].get('typId'):
            continue
        gesamt += 1
        richtig += bool(e.get('typen')) and e['typen'][0]['typ'] == e['erwartet']['typ']
    jahr, monat, tag = daten['erstellt'][:10].split('-')
    anteil = round(100 * richtig / gesamt)
    return (f'{PS_ANFANG}\n'
            f'Bei **{anteil} %** der Dokumente dieser Persona ({richtig} von {gesamt}) steht der richtige Mappentyp als erster '
            f'Vorschlag da: Ablago {daten["ablago"]["version"]} ohne KI-Pakete, gemessen am {tag}.{monat}.{jahr} '
            f'([Bericht](../demodaten/berichte/{pfad.stem}.md)). Werbung und Infopost zählen nicht mit.\n{PS_ENDE}')


def main() -> int:
    nur_pruefen = '--pruefen' in sys.argv
    pfad_bericht, daten_bericht = bericht()
    veraltet = []
    for seite, ordner in ORDNER.items():
        pfad = SEITEN / seite
        alt = pfad.read_text(encoding='utf-8')
        neu = re.sub(re.escape(ANFANG) + '.*?' + re.escape(ENDE), lambda _: zeilen(ordner), alt, flags=re.S)
        neu = re.sub(re.escape(PS_ANFANG) + '.*?' + re.escape(PS_ENDE),
                     lambda _: ergebnis(ordner, pfad_bericht, daten_bericht), neu, flags=re.S)
        if neu != alt:
            veraltet.append(seite)
            if not nur_pruefen:
                pfad.write_text(neu, encoding='utf-8')
    if nur_pruefen and veraltet:
        print('Veraltet: ' + ', '.join(veraltet) + ' – python3 personas/aktualisieren.py ausführen')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
