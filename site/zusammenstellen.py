#!/usr/bin/env python3
"""
Stellt help.ablago.app zusammen (site/KONZEPT.md):

    python3 site/zusammenstellen.py <ausgabe> <grundlagen> [<handbuecher>]

  <grundlagen>   mkdocs-Ausgabe der Grundlagen (_bau/site)
  <handbuecher>  entpacktes handbuch.tar.gz aus dem neuesten Release von motom001/dms: benutzer/, admin/,
                 installieren/, entwickler/, je mit en/. Fehlt es (Probe im Pull Request), entsteht die Seite nur mit
                 den Grundlagen.

Aufbau wie bisher aus dms (veroeffentlichen.py dort), nur dass Startseite, Suche und Kurzadressen jetzt hier liegen:

  /index.html, /en/, /404.html, /suche.*   Startseite und Suche über alles (site/start/)
  /notfall/, /emergency/                   Kurzadressen vom Notfallblatt – nie entfernen oder umbenennen
  /<handbuch>/index.html → aktuell/        /<handbuch>/aktuell/[en/] aus dms
  /ueberblick/, /warum/, /personas/ …      Grundlagen
  /en/ueberblick/, /en/warum/ …           englische Grundlagen (site/mkdocs.en.yml)

Jede Seite, auch die der Handbücher, bekommt den gemeinsamen Kopf und Fuß aller Ablago-Seiten aus site/rahmen/. Diesen
Ordner schreibt motom001/dms-website (werkzeuge/rahmen.py --bereich hilfe); bitte nur dort ändern.
Dazu kommen Schrift und Überschriften aus site/schriften/.
"""
import json
import re
import shutil
import sys
from pathlib import Path

HANDBUECHER = ('benutzer', 'admin', 'installieren', 'entwickler')
ORDNER = 'aktuell'
SPRACHEN = ('en',)
# Stehen auf dem Notfallblatt, also auf Papier: nie entfernen oder umbenennen, nur das Ziel darf sich ändern.
KURZADRESSEN = {
    'notfall': 'admin/aktuell/was-ist-passiert/',
    'emergency': 'admin/aktuell/en/was-ist-passiert/',
}
START = Path(__file__).resolve().parent / 'start'
RAHMEN = Path(__file__).resolve().parent / 'rahmen'
# Source Sans 3 und die Überschriften, wie auf ablago.app; liegt online unter /schriften/
SCHRIFTEN = Path(__file__).resolve().parent / 'schriften'
# Zeile unter dem gemeinsamen Fuß
ZUSATZ = {
    'de': '<p><a href="https://github.com/motom001/dms/releases">Was ist neu?</a> · '
          '<a href="https://github.com/motom001/dms/issues?q=label%3Anutzt-das-dms">Wer nutzt Ablago? Erzähl, wie du es nutzt</a></p>',
    'en': '<p><a href="https://github.com/motom001/dms/releases">What’s new?</a> · '
          '<a href="https://github.com/motom001/dms/issues?q=label%3Anutzt-das-dms">Who uses Ablago? Tell us how you use it</a></p>',
}
# Material: Der gemeinsame Kopf hat den Sprachschalter schon, der zweite entfällt. Vor dem Kopf steht nur „Zum Inhalt“.
MATERIAL_STIL = '<style>.md-header .md-select{display:none}</style>'

UMLEITUNG = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Weiter …</title>
<meta http-equiv="refresh" content="0; url={ziel}">
<link rel="canonical" href="{ziel}">
<script>location.replace({ziel_js} + location.hash)</script>
</head><body><p><a href="{ziel}">Weiter</a></p></body></html>
"""


def umleiten(datei: Path, ziel: str) -> None:
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_text(UMLEITUNG.format(ziel=ziel, ziel_js=json.dumps(ziel)), encoding='utf-8')


def teil(name: str, sprache: str, de: str, en: str) -> str:
    text = (RAHMEN / f'{name}.{sprache}.html').read_text(encoding='utf-8')
    return text.replace('{{DE}}', de).replace('{{EN}}', en).replace('{{ZUSATZ}}', ZUSATZ[sprache])


def sprachziel(datei: Path, ausgabe: Path, text: str, andere: str) -> str:
    """Dieselbe Seite in der anderen Sprache; gibt es sie nicht, deren Startseite."""
    verweis = next((v for v in re.findall(r'<link rel="alternate"[^>]*>', text) if f'hreflang="{andere}"' in v), None)
    if verweis:
        return re.search(r'href="([^"]*)"', verweis)[1]
    pfad = datei.relative_to(ausgabe)
    hoch = '../' * (len(pfad.parts) - 1)
    gegenstueck = Path(*pfad.parts[1:]) if andere == 'de' else Path('en') / pfad
    if not (ausgabe / gegenstueck).is_file():
        gegenstueck = Path('en/index.html' if andere == 'en' else 'index.html')
    return (hoch + gegenstueck.as_posix()).removesuffix('index.html') or './'


def einmal(text: str, stelle: str, neu: str, datei: Path) -> str:
    if text.count(stelle) != 1:
        sys.exit(f'{datei}: „{stelle}“ steht {text.count(stelle)}-mal da statt einmal, der gemeinsame Rahmen passt nicht')
    return text.replace(stelle, neu)


def rahmen_einsetzen(ausgabe: Path) -> int:
    """Gemeinsamer Kopf und Fuß in jede Seite außer den Umleitungen."""
    shutil.copy(RAHMEN / 'rahmen.css', ausgabe / 'rahmen.css')
    shutil.copytree(SCHRIFTEN, ausgabe / 'schriften')
    seiten = 0
    for datei in sorted(ausgabe.rglob('*.html')):
        text = datei.read_text(encoding='utf-8')
        if '<meta http-equiv="refresh"' in text:
            continue
        material = '<header class="md-header' in text
        if not material and '<!-- fuss -->' not in text:  # keine Seite, sondern z. B. ein Beispiel zum Herunterladen
            continue
        fehlerseite = datei == ausgabe / '404.html'
        hoch = '' if fehlerseite else '../' * (len(datei.relative_to(ausgabe).parts) - 1)
        if fehlerseite:  # gilt für jede Adresse: beide Sprachen, ihr Skript zeigt die passende
            je = [('de', ' data-sprache="de">'), ('en', ' data-sprache="en" hidden>')]
            kopf, fuss = ('\n'.join(re.sub(r'(<(?:header|footer) class="ar-[^>]*)>', lambda m, a=a: m[1] + a, teil(n, s, './', 'en/'))
                                    for s, a in je) for n in ('kopf', 'fuss'))
        else:
            sprache = re.search(r'<html lang="(de|en)', text)[1]
            andere = 'en' if sprache == 'de' else 'de'
            ziel = sprachziel(datei, ausgabe, text, andere)
            kopf, fuss = (teil(n, sprache, ziel, ziel) for n in ('kopf', 'fuss'))
        text = einmal(text, '</head>', f'<link rel="stylesheet" href="{hoch}rahmen.css"><link rel="stylesheet" href="{hoch}schriften/schrift.css">{MATERIAL_STIL if material else ""}\n</head>', datei)
        if material:
            text = einmal(text, '<header class="md-header', kopf + '<header class="md-header', datei)
            text = re.sub(r'(<footer class="md-footer">.*?</footer>)', lambda m: m[1] + '\n' + fuss, text, count=1, flags=re.S)
        else:
            text = re.sub(r'<!-- kopf:[^>]*-->', lambda _: kopf, text, count=1).replace('<!-- fuss -->', fuss)
        datei.write_text(text, encoding='utf-8')
        seiten += 1
    return seiten


def main() -> int:
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    ausgabe, grundlagen = Path(sys.argv[1]), Path(sys.argv[2])
    handbuecher = Path(sys.argv[3]) if len(sys.argv) == 4 else None
    if ausgabe.exists():
        shutil.rmtree(ausgabe)
    ausgabe.mkdir(parents=True)

    if handbuecher:
        for h in HANDBUECHER:
            for s in ('', *SPRACHEN):
                if not (handbuecher / h / s / 'index.html').is_file():
                    sys.exit(f'Handbuch {h}/{s} fehlt in {handbuecher}')
            shutil.copytree(handbuecher / h, ausgabe / h / ORDNER)
            umleiten(ausgabe / h / 'index.html', f'{ORDNER}/')
        for kurz, ziel in KURZADRESSEN.items():
            if not (ausgabe / ziel / 'index.html').is_file():
                sys.exit(f'Kurzadresse /{kurz}/: Ziel {ziel} fehlt im Handbuch')
            umleiten(ausgabe / kurz / 'index.html', f'../{ziel}')

    # Grundlagen: alles außer der eigenen 404 (die Seite „nicht gefunden“ kommt aus start/ und kennt alte Adressen).
    # Englische Grundlagen (site/mkdocs.en.yml) liegen in <grundlagen>/en/ und kommen nach /en/ neben die englische
    # Startseite; deren index.html kommt danach aus start/en/.
    for f in grundlagen.iterdir():
        if f.name in HANDBUECHER or f.name in KURZADRESSEN:
            sys.exit(f'Grundlagen belegen {f.name}/, das gehört den Handbüchern')
        if f.name in ('404.html', 'sitemap.xml', 'sitemap.xml.gz'):
            continue
        if f.name in SPRACHEN:
            (ausgabe / f.name).mkdir(exist_ok=True)
            for g in f.iterdir():
                if g.name in HANDBUECHER or g.name in ('index.html', '404.html', 'sitemap.xml', 'sitemap.xml.gz'):
                    continue
                (shutil.copytree if g.is_dir() else shutil.copy)(g, ausgabe / f.name / g.name)
            continue
        (shutil.copytree if f.is_dir() else shutil.copy)(f, ausgabe / f.name)

    for f in START.iterdir():  # Startseite, Logo, Favicons, 404 und Suche
        if f.is_file():
            shutil.copy(f, ausgabe / f.name)
    for s in SPRACHEN:
        (ausgabe / s).mkdir(exist_ok=True)
        shutil.copy(START / s / 'index.html', ausgabe / s / 'index.html')

    print(f'Gemeinsamer Kopf und Fuß auf {rahmen_einsetzen(ausgabe)} Seiten')
    (ausgabe / '.nojekyll').write_text('')
    groesse = sum(f.stat().st_size for f in ausgabe.rglob('*') if f.is_file())
    print(f'Hilfeseite zusammengestellt in {ausgabe}: {groesse / 2**20:.0f} MB' + ('' if handbuecher else ' (ohne Handbücher)'))
    if groesse > 900 * 2**20:  # GitHub Pages: höchstens 1 GB je Seite
        sys.exit('Zu groß für GitHub Pages (höchstens 1 GB)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
