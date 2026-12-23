#!/usr/bin/env python3
"""
Stellt die Quellen der Grundlagen für MkDocs zusammen (site/KONZEPT.md).

    python3 site/bauen.py            # schreibt _bau/docs/ und _bau/docs-en/, danach:
                                     #   mkdocs build -f site/mkdocs.yml --strict
                                     #   mkdocs build -f site/mkdocs.en.yml --strict

Englisch: Die Seiten unter en/ (gleicher Aufbau wie die deutschen Ordner) werden ein eigener Bau nach /en/. Bilder,
auf die sie außerhalb von en/ verweisen (z. B. warum/grafiken/kippen.en.svg), kommen mit an dieselbe Stelle.

Übernommen werden die Markdown-Seiten und Bilder der Bereiche. Vom Demo-Satz nur die erklärenden Seiten und die
Berichte, nicht die Dokumente selbst. Verweise auf alles, was nicht auf der Hilfeseite liegt (Ordner ohne README,
Skripte, YAML, PDFs …), zeigen danach auf GitHub. Das README eines Ordners wird zu dessen index.md.
"""
import re
import shutil
import sys
from pathlib import Path

import yaml

WURZEL = Path(__file__).resolve().parents[1]
ZIEL = WURZEL / '_bau' / 'docs'
ZIEL_EN = WURZEL / '_bau' / 'docs-en'
EN = WURZEL / 'en'
GITHUB = 'https://github.com/motom001/dms-grundlagen'
BEREICHE = ('warum', 'grundsaetze', 'personas', 'anwendungsfaelle', 'elemente', 'mitmachen')
BILDER = ('.svg', '.png', '.jpg', '.jpeg', '.webp')
KLICKENTWURF = ('.html', '.css', '.js')
# Vom Demo-Satz nur Erklärungen und Berichte (die Dokumente selbst sind über 100 MB).
DEMODATEN = ('ausprobieren.md', 'vorschau/*.webp', 'README.md', 'FORMAT.md', 'blindversuch/README.md', 'blindversuch/auswertung.md', 'berichte/*.md')
SEITEN = WURZEL / 'site' / 'seiten.yml'
VERWEIS = re.compile(r'(!?\[[^\]]*\]\()([^)\s]+)(\))')
# Bilder und Verweise als HTML (z. B. Bildreihen mit Breite in anwendungsfaelle/apps.md) – MkDocs lässt sie, wie sie sind.
VERWEIS_HTML = re.compile(r'(<(?:img|a)\b[^>]*?\b(?:src|href)=")([^"]+)(")')


def quellen() -> list[Path]:
    dateien = [WURZEL / 'README.md']
    for b in BEREICHE:
        dateien += [p for p in (WURZEL / b).rglob('*') if p.is_file() and (p.suffix == '.md' or p.suffix in BILDER)]
    # Klickbare Entwürfe laufen ohne Bau: ihre Seiten, Stile und Skripte kommen unverändert mit.
    dateien += [p for p in (WURZEL / 'anwendungsfaelle').glob('klickentwurf*/*') if p.is_file() and p.suffix in KLICKENTWURF]
    for muster in DEMODATEN:
        dateien += sorted((WURZEL / 'demodaten').glob(muster))
    return dateien


def ziel_von(quelle: Path) -> Path:
    rel = quelle.resolve().relative_to(WURZEL)
    if rel.parts and rel.parts[0] == 'en':
        rel = Path(*rel.parts[1:])
    if rel == Path('README.md'):
        return Path('ueberblick.md')
    if rel.name == 'README.md':
        return rel.with_name('index.md')
    return rel


def umschreiben(text: str, quelle: Path, vorhanden: set[Path]) -> str:
    ordner = quelle.parent

    def ersetze(m: re.Match) -> str:
        vor, ziel, nach = m.groups()
        if re.match(r'^[a-z]+:', ziel) or ziel.startswith('#'):
            return m.group(0)
        weg, _, anker = ziel.partition('#')
        anker = f'#{anker}' if anker else ''
        pfad = (ordner / weg).resolve()
        try:
            rel = pfad.relative_to(WURZEL)
        except ValueError:
            return m.group(0)
        if pfad.is_dir() and (pfad / 'README.md').is_file() and (pfad / 'README.md') in vorhanden:
            pfad, rel = pfad / 'README.md', rel / 'README.md'
        if pfad in vorhanden:
            neu = Path(ziel_von(pfad))
            von = Path(ziel_von(quelle)).parent
            return f'{vor}{Path(*([".."] * len(von.parts)), neu).as_posix() if von.parts else neu.as_posix()}{anker}{nach}'
        art = 'tree' if pfad.is_dir() else 'blob'
        return f'{vor}{GITHUB}/{art}/main/{rel.as_posix()}{anker}{nach}'

    # Die Seite apps.md liegt später unter /apps/: Relative Adressen im HTML brauchen eine Ebene mehr. Fehlt die Datei,
    # bricht der Bau ab – MkDocs selbst prüft HTML nicht.
    hoch = '' if ziel_von(quelle).name == 'index.md' else '../'

    def ersetze_html(m: re.Match) -> str:
        vor, ziel, nach = m.groups()
        if re.match(r'^([a-z]+:|#|/)', ziel):
            return m.group(0)
        if (ordner / ziel).resolve() not in vorhanden:
            raise SystemExit(f'{quelle.relative_to(WURZEL)}: „{ziel}“ gibt es nicht auf der Hilfeseite')
        return f'{vor}{hoch}{ziel}{nach}'

    return VERWEIS_HTML.sub(ersetze_html, VERWEIS.sub(ersetze, text))


def karten(text: str) -> str:
    """Erste Tabelle der Seite → Karten: Spalte mit einem Verweis wird Titel, eine kurze Spalte davor die Zeile oben."""
    zeilen = text.split('\n')
    for i, z in enumerate(zeilen):
        if z.startswith('|') and i + 1 < len(zeilen) and re.match(r'^\|[\s|:-]+\|$', zeilen[i + 1]):
            ende = i + 2
            while ende < len(zeilen) and zeilen[ende].startswith('|'):
                ende += 1
            kopf = [k.strip() for k in z.strip('|').split('|')]
            stueck = ['<div class="g-karten" markdown>', '']
            for zeile in zeilen[i + 2:ende]:
                zellen = [c.strip() for c in zeile.strip().strip('|').split('|')]
                titel = next((c for c in zellen if re.match(r'^\[[^\]]+\]\([^)]+\)', c)), None)
                if titel is None:
                    return text
                rest = [c for c in zellen if c is not titel and c]
                oben = rest.pop(0) if rest and zellen.index(rest[0]) < zellen.index(titel) else None
                verweis = re.match(r'^(\[[^\]]+\]\([^)]+\))(.*)$', titel)
                stueck += ['<div class="g-karte" markdown>', '']
                if oben:
                    stueck += [f'<p class="g-karte__oben">{kopf[zellen.index(oben)]} {oben}</p>' if oben.isdigit() else f'<p class="g-karte__oben">{oben}</p>', '']
                stueck += [f'<p class="g-karte__titel" markdown>{verweis.group(1)}</p>', '']
                text_teil = ' · '.join([verweis.group(2).strip()] * bool(verweis.group(2).strip()) + rest)
                if text_teil:
                    stueck += [text_teil, '']
                stueck += ['</div>', '']
            stueck += ['</div>']
            return '\n'.join(zeilen[:i] + stueck + zeilen[ende:])
    return text


def gestalten(text: str, angaben: dict) -> str:
    if angaben.get('karten'):
        text = karten(text)
    vorne = {k: v for k, v in angaben.items() if k != 'karten'}
    if vorne:
        text = '---\n' + yaml.safe_dump(vorne, allow_unicode=True, sort_keys=False) + '---\n\n' + text
    return text


def quellen_en() -> list[Path]:
    dateien = [p for p in EN.rglob('*') if p.is_file() and (p.suffix == '.md' or p.suffix in BILDER)]
    # Bilder außerhalb von en/, auf die die englischen Seiten verweisen
    for seite in [p for p in dateien if p.suffix == '.md']:
        for m in VERWEIS.finditer(seite.read_text(encoding='utf-8')):
            ziel = m.group(2).partition('#')[0]
            if re.match(r'^[a-z]+:', ziel) or not ziel:
                continue
            pfad = (seite.parent / ziel).resolve()
            if pfad.suffix in BILDER and pfad.is_file() and EN not in pfad.parents and pfad not in dateien:
                dateien.append(pfad)
    return dateien


def bauen(dateien: list[Path], ziel_ordner: Path, gestaltung: dict) -> None:
    if ziel_ordner.exists():
        shutil.rmtree(ziel_ordner)
    vorhanden = {p.resolve() for p in dateien}
    for q in dateien:
        z = ziel_ordner / ziel_von(q)
        z.parent.mkdir(parents=True, exist_ok=True)
        if q.suffix == '.md':
            text = umschreiben(q.read_text(encoding='utf-8'), q.resolve(), vorhanden)
            text = gestalten(text, gestaltung.get(ziel_von(q).as_posix(), {}))
            z.write_text(text, encoding='utf-8')
        else:
            shutil.copy(q, z)
    shutil.copytree(WURZEL / 'site' / 'docs-zusatz', ziel_ordner, dirs_exist_ok=True)
    print(f'{len(dateien)} Dateien nach {ziel_ordner.relative_to(WURZEL)}')


def main() -> int:
    gestaltung = yaml.safe_load(SEITEN.read_text(encoding='utf-8')) or {}
    bauen(quellen(), ZIEL, {k: v for k, v in gestaltung.items() if not k.startswith('en/')})
    bauen(quellen_en(), ZIEL_EN, {k.removeprefix('en/'): v for k, v in gestaltung.items() if k.startswith('en/')})
    return 0


if __name__ == '__main__':
    sys.exit(main())
