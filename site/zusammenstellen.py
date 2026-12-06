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
"""
import json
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

    (ausgabe / '.nojekyll').write_text('')
    groesse = sum(f.stat().st_size for f in ausgabe.rglob('*') if f.is_file())
    print(f'Hilfeseite zusammengestellt in {ausgabe}: {groesse / 2**20:.0f} MB' + ('' if handbuecher else ' (ohne Handbücher)'))
    if groesse > 900 * 2**20:  # GitHub Pages: höchstens 1 GB je Seite
        sys.exit('Zu groß für GitHub Pages (höchstens 1 GB)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
