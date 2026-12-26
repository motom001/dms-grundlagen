#!/usr/bin/env python3
"""
Baut die Demo-Daten als Release-Anhänge (#11): je Persona eine ZIP (`lena.zip`), je Lebenslauf eine kleine ZIP
(`lena-l2-handyvertrag.zip`) und das Verzeichnis `demodaten.json`, das Ablago liest (dms #1918).

    python3 demodaten/werkzeuge/release.py [--ziel dist] [--tag demodaten-2026-12-17] [--commit <sha>] [--selbstpruefung]

`--selbstpruefung` packt danach jede ZIP einzeln aus und lässt `pruefen.py` darin laufen: So steht fest, dass jede ZIP
ohne die anderen auskommt (alle Mappen, auf die sie verweist, und alle Absender sind dabei).

Jede ZIP steht für sich: Sie hat den Aufbau von `demodaten/` (LIESMICH.md, gemeinsam/, <persona>/<lebenslauf>/ mit den
Lösungen, ausgabe/<persona>/<lebenslauf>/ mit den Dokumenten). Die ZIPs sind reproduzierbar: feste Reihenfolge und
feste Zeitstempel, gleicher Inhalt gibt gleiche Prüfsumme.
"""
import argparse
import datetime
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

WURZEL = Path(__file__).resolve().parents[2]
DEMO = WURZEL / 'demodaten'
REPO = 'https://github.com/motom001/dms-grundlagen'
LIZENZ = {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/deed.de'}
FORMAT = 1

# Ordner im Demo-Satz → Seite der Persona und der Name, den Ablago zeigt. `extern` (Antworten fremder KI-Assistenten)
# gehört nicht dazu.
PERSONAS = {
    'lena': ('1-lena.md', 'Lena'),
    'jonas': ('2-jonas.md', 'Jonas'),
    'markus': ('3-markus.md', 'Markus'),
    'petra': ('4-petra.md', 'Petra'),
    'oezdemir': ('5-oezdemir.md', 'Herr Özdemir'),
    'katrin': ('6-katrin.md', 'Katrin'),
    'brandt': ('7-brandt.md', 'Tischlerei Brandt'),
}
FEST = (2026, 1, 1, 0, 0, 0)


def kopf(md: Path) -> dict:
    """YAML-Kopf eines Dokuments (zwischen den ersten beiden ---)."""
    teile = md.read_text(encoding='utf-8').split('---\n', 2)
    return (yaml.safe_load(teile[1]) or {}) if len(teile) >= 3 else {}


def wer(persona: str) -> str:
    """Der Satz „Wer:“ von der Persona-Seite, ohne Auszeichnung."""
    text = (WURZEL / 'personas' / PERSONAS[persona][0]).read_text(encoding='utf-8')
    m = re.search(r'^- \*\*Wer:\*\*\s*(.+)$', text, re.M)
    return re.sub(r'[*_`]', '', m.group(1)).strip() if m else ''


def nach_nummer(name: str) -> list:
    """Reihenfolge der Lebensläufe nach Zahl: l9 vor l10."""
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', name)]


def lebenslauf(ordner: Path) -> dict:
    text = (ordner / 'lebenslauf.yaml').read_text(encoding='utf-8')
    daten = yaml.safe_load(text) or {}
    erste = text.splitlines()[0].lstrip('# ').strip()  # „L2 · Handyvertrag – Vertrag → Rechnung → Kündigung“
    kurz, _, unter = erste.partition(' – ')
    titel = kurz.split('·', 1)[-1].strip()
    dokumente = [kopf(md) for md in sorted(ordner.glob('[0-9][0-9]-*.md'))]
    formen: dict[str, int] = {}
    for d in dokumente:
        formen[d.get('form', 'pdf')] = formen.get(d.get('form', 'pdf'), 0) + 1
    pakete = sorted({str(m['typ']).split(':')[0] for m in daten.get('mappen') or [] if ':' in str(m.get('typ', ''))})
    return {
        'kennung': erste.split('·', 1)[0].strip(),
        'titel': titel,
        'untertitel': unter.strip(),
        'beschreibung': ' '.join(str(daten.get('erzaehlung', '')).split()),
        'zeitraum': str(daten.get('zeitraum', '')),
        'dokumente': len(dokumente),
        'formen': dict(sorted(formen.items())),
        'pakete': pakete,
    }


def dateien(persona: str, lebenslaeufe: list[str]) -> list[tuple[str, Path]]:
    """(Pfad in der ZIP, Datei) – Lösungen, Dokumente und gemeinsam/."""
    liste = [(f'gemeinsam/{p.name}', p) for p in sorted((DEMO / 'gemeinsam').glob('*.yaml'))]
    for l in lebenslaeufe:
        for p in sorted((DEMO / persona / l).iterdir()):
            if p.is_file():
                liste.append((f'{persona}/{l}/{p.name}', p))
        for p in sorted((DEMO / 'ausgabe' / persona / l).glob('*')):
            if p.is_file():
                liste.append((f'ausgabe/{persona}/{l}/{p.name}', p))
    return liste


def liesmich(titel: str, beschreibung: str, quelle: str) -> str:
    return (
        f'# Ablago-Demo-Daten: {titel}\n\n{beschreibung}\n\n'
        'Alles erfunden: Personen, Firmen, Anschriften, Nummern und Kontoverbindungen gibt es nicht.\n\n'
        'Aufbau:\n\n'
        '- `ausgabe/<persona>/<lebenslauf>/`: die Dokumente (PDF, Scan, Foto, E-Mail, E-Rechnung)\n'
        '- `<persona>/<lebenslauf>/`: je Dokument die richtige Antwort (YAML-Kopf) und `lebenslauf.yaml` mit den Mappen\n'
        '- `gemeinsam/`: Absender und Personen, auf die sich die Dokumente beziehen\n\n'
        f'Format: {REPO}/blob/main/demodaten/FORMAT.md\n\n'
        f'Herkunft: {quelle}\n'
        f'Lizenz: {LIZENZ["name"]} ({LIZENZ["url"]}), Namensnennung: „Ablago-Demo-Daten, {REPO}“\n'
    )


def packe(ziel: Path, eintraege: list[tuple[str, Path]], text: str) -> tuple[int, str]:
    puffer = io.BytesIO()
    with zipfile.ZipFile(puffer, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        def schreibe(name: str, daten: bytes):
            info = zipfile.ZipInfo(name, FEST)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, daten)
        schreibe('LIESMICH.md', text.encode('utf-8'))
        for name, pfad in eintraege:
            schreibe(name, pfad.read_bytes())
    daten = puffer.getvalue()
    ziel.write_bytes(daten)
    return len(daten), hashlib.sha256(daten).hexdigest()


def summe(teile: list[dict]) -> dict:
    formen: dict[str, int] = {}
    for t in teile:
        for f, n in t['formen'].items():
            formen[f] = formen.get(f, 0) + n
    return {
        'dokumente': sum(t['dokumente'] for t in teile),
        'formen': dict(sorted(formen.items())),
        'pakete': sorted({p for t in teile for p in t['pakete']}),
    }


def baue(ziel: Path, tag: str, commit: str) -> dict:
    ziel.mkdir(parents=True, exist_ok=True)
    baum = f'{REPO}/tree/{commit or "main"}/demodaten'
    eintraege = []
    for persona, (_, name) in PERSONAS.items():
        ordner = sorted((p.name for p in (DEMO / persona).iterdir() if (p / 'lebenslauf.yaml').exists()), key=nach_nummer)
        teile = {l: lebenslauf(DEMO / persona / l) for l in ordner}
        kinder = []
        for l, x in teile.items():
            kennung = f'{persona}-{l}'
            titel = f'{name}: {x["titel"]}'
            beschreibung = x['beschreibung'] or x['untertitel']
            groesse, sha = packe(ziel / f'{kennung}.zip', dateien(persona, [l]), liesmich(titel, beschreibung, f'{baum}/{persona}/{l}'))
            kinder.append({
                'id': kennung,
                'art': 'lebenslauf',
                'persona': persona,
                'titel': titel,
                'untertitel': x['untertitel'],
                'beschreibung': beschreibung,
                'zeitraum': x['zeitraum'],
                'datei': f'{kennung}.zip',
                'groesse': groesse,
                'sha256': sha,
                'dokumente': x['dokumente'],
                'formen': x['formen'],
                'pakete': x['pakete'],
                'herkunft': f'{baum}/{persona}/{l}',
            })
        s = summe(list(teile.values()))
        beschreibung = wer(persona)
        groesse, sha = packe(ziel / f'{persona}.zip', dateien(persona, ordner), liesmich(name, beschreibung, f'{baum}/{persona}'))
        eintraege.append({
            'id': persona,
            'art': 'persona',
            'persona': persona,
            'titel': name,
            'beschreibung': beschreibung,
            'datei': f'{persona}.zip',
            'groesse': groesse,
            'sha256': sha,
            **s,
            'lebenslaeufe': [k['id'] for k in kinder],
            'herkunft': f'{baum}/{persona}',
        })
        eintraege.extend(kinder)
    verzeichnis = {
        'format': FORMAT,
        'tag': tag,
        'erstellt': datetime.datetime.now(datetime.UTC).replace(microsecond=0).isoformat().replace('+00:00', 'Z'),
        'commit': commit,
        'quelle': baum,
        'lizenz': LIZENZ,
        'namensnennung': f'Ablago-Demo-Daten, {REPO}',
        'eintraege': eintraege,
    }
    (ziel / 'demodaten.json').write_text(json.dumps(verzeichnis, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return verzeichnis


def selbstpruefung(ziel: Path) -> list[str]:
    """Jede ZIP für sich auspacken und prüfen; zurück kommen die ZIPs mit Fehlern samt Ausgabe."""
    schlecht = []
    for z in sorted(ziel.glob('*.zip')):
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(z) as f:
                f.extractall(tmp)
            shutil.copy(DEMO / 'pruefen.py', tmp)
            r = subprocess.run([sys.executable, '-I', 'pruefen.py'], cwd=tmp, capture_output=True, text=True,
                               env={**os.environ, 'ABLAGO_REGISTRY': os.environ.get('ABLAGO_REGISTRY', str(WURZEL.parent / 'dms-registry'))})
            if r.returncode:
                schlecht.append(f'{z.name}:\n{r.stdout}{r.stderr}')
    return schlecht


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    a.add_argument('--ziel', default=str(WURZEL / 'dist'))
    a.add_argument('--tag', default='demodaten-' + datetime.date.today().isoformat())
    a.add_argument('--commit', default='')
    a.add_argument('--selbstpruefung', action='store_true')
    x = a.parse_args()
    v = baue(Path(x.ziel), x.tag, x.commit)
    personas = [e for e in v['eintraege'] if e['art'] == 'persona']
    print(f'{len(personas)} Personas, {len(v["eintraege"]) - len(personas)} Lebensläufe, '
          f'{sum(e["dokumente"] for e in personas)} Dokumente → {x.ziel}')
    if x.selbstpruefung:
        schlecht = selbstpruefung(Path(x.ziel))
        print('\n'.join(schlecht) if schlecht else 'Jede ZIP prüft für sich in Ordnung.')
        return 1 if schlecht else 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
