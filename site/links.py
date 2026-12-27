#!/usr/bin/env python3
"""
Prüft die Verweise zwischen unseren Seiten (#35): läuft von den Startseiten aus alle Seiten von ablago.app,
help.ablago.app, catalog.ablago.app und cdn.ablago.app ab und meldet Seiten, Bilder und Sprungziele, die es nicht gibt.
Fremde Adressen ruft es nie auf.

    python3 site/links.py [--bericht bericht.md]     # Ende mit 1, wenn etwas kaputt ist
"""
import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

HOSTS = ('ablago.app', 'help.ablago.app', 'catalog.ablago.app', 'cdn.ablago.app')
START = [f'https://{h}/' for h in HOSTS] + [f'https://{h}/en/' for h in HOSTS]
# Diese Anker liest ein Skript der Seite (Video abspielen, Filter im Katalog), sie stehen nicht als id im HTML.
SKRIPT_ANKER = re.compile(r'[/=]')
HOECHSTENS = 6000
VERSUCHE = 3


class Seite(HTMLParser):
    """Sammelt Verweise, Bilder, Sprungziele und eine Weiterleitung per <meta>."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.verweise: set[str] = set()
        self.bilder: set[str] = set()
        self.ziele: set[str] = set()
        self.weiter: str | None = None
        self.daten: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: v or '' for k, v in attrs}
        for name in ('id', 'name'):
            if a.get(name):
                self.ziele.add(a[name])
        # Die Videoseite baut ihre Liste im Browser: Die Sprungziele stehen als „id“ in den Daten der Seite.
        if tag == 'script' and a.get('type') == 'application/json':
            self.daten = ''
        if tag == 'a' and a.get('href'):
            self.verweise.add(a['href'].strip())
        elif tag in ('img', 'source', 'video') and a.get('src'):
            self.bilder.add(a['src'].strip())
        elif tag == 'meta' and a.get('http-equiv', '').lower() == 'refresh':
            m = re.search(r'url=([^"\']+)', a.get('content', ''), re.I)
            self.weiter = m.group(1).strip() if m else None

    def handle_data(self, data: str) -> None:
        if self.daten is not None:
            self.daten += data

    def handle_endtag(self, tag: str) -> None:
        if tag == 'script' and self.daten is not None:
            try:
                self.ziele |= kennungen(json.loads(self.daten))
            except ValueError:
                pass
            self.daten = None


def kennungen(wert: object) -> set[str]:
    """Alle Werte unter „id“ in den Daten einer Seite."""
    if isinstance(wert, list):
        return set().union(*map(kennungen, wert))
    if isinstance(wert, dict):
        eigene_id = wert.get('id')
        return set().union(*map(kennungen, wert.values()), {eigene_id} if isinstance(eigene_id, str) else set())
    return set()


def holen(url: str, nur_kopf: bool) -> tuple[int, str, str]:
    """Status, endgültige Adresse und Text (nur bei HTML). Netzfehler werden wiederholt, ein 404 nicht."""
    for versuch in range(VERSUCHE):
        try:
            anfrage = urllib.request.Request(url, method='HEAD' if nur_kopf else 'GET', headers={'User-Agent': 'link-check'})
            with urllib.request.urlopen(anfrage, timeout=30) as a:
                text = ''
                if not nur_kopf and 'html' in a.headers.get('Content-Type', ''):
                    text = a.read().decode('utf-8', 'replace')
                return a.status, a.url, text
        except urllib.error.HTTPError as f:
            if f.code < 500 and f.code != 429:
                return f.code, url, ''
            status = f.code
        except (urllib.error.URLError, TimeoutError, OSError):
            status = 0
        time.sleep(2 ** versuch * 2)
    return status, url, ''


def eigene(url: str) -> bool:
    u = urlsplit(url)
    return u.scheme == 'https' and u.netloc in HOSTS


def ist_seite(url: str) -> bool:
    letzte = urlsplit(url).path.rsplit('/', 1)[-1]
    return '.' not in letzte or letzte.endswith('.html')


def ablaufen(holen=holen) -> tuple[dict[str, set[str]], int, int]:
    """Kaputtes Ziel → Seiten, die darauf zeigen; dazu die Zahl der Seiten und der Verweise."""
    status: dict[str, int] = {}
    seiten: dict[str, Seite] = {}
    quellen: dict[str, set[str]] = defaultdict(set)
    offen = list(dict.fromkeys(START))
    gesehen = set(offen)
    with ThreadPoolExecutor(8) as pool:
        while offen:
            naechste: list[str] = []
            for url, (code, ende, text) in zip(offen, pool.map(lambda u: holen(u, not ist_seite(u)), offen)):
                status[url] = code
                if not text or not eigene(ende):
                    continue
                s = Seite()
                s.feed(text)
                seiten[url] = s
                roh = s.verweise | s.bilder | ({s.weiter} if s.weiter else set())
                for ziel in roh:
                    voll = urljoin(ende, html.unescape(ziel))
                    if not eigene(voll):
                        continue
                    quellen[voll].add(url)
                    ohne = urldefrag(voll).url
                    if ohne not in gesehen and len(gesehen) < HOECHSTENS:
                        gesehen.add(ohne)
                        naechste.append(ohne)
            offen = naechste

    # Für den Bericht: Antwortet eine Seite gar nicht, ist meist der Server gerade weg und nicht der Verweis falsch.
    for url, code in status.items():
        if code != 200:
            print(f'{code or "keine Antwort"}  {url}', file=sys.stderr)

    kaputt: dict[str, set[str]] = {}
    for start in START:
        if status.get(start) != 200:
            kaputt[start] = {'(Startseite)'}
    for voll, von in quellen.items():
        ohne, anker = urldefrag(voll)
        if ohne not in status:
            continue
        if status[ohne] != 200:
            kaputt[voll] = von
        elif anker and ohne in seiten and not SKRIPT_ANKER.search(anker):
            s = seiten[ohne]
            if not s.weiter and unquote(anker) not in s.ziele and anker not in s.ziele:
                kaputt[voll] = von
    return kaputt, len(seiten), len(quellen)


def bericht(kaputt: dict[str, set[str]], seiten: int, verweise: int) -> str:
    zeilen = [f'{seiten} Seiten und {verweise} Ziele geprüft, {len(kaputt)} kaputt.', '']
    if kaputt:
        zeilen += ['| Ziel | steht auf |', '| --- | --- |']
        for ziel, von in sorted(kaputt.items(), key=lambda x: (-len(x[1]), x[0]))[:200]:
            erste = sorted(von)[:3]
            mehr = f' und {len(von) - 3} weiteren' if len(von) > 3 else ''
            zeilen.append(f'| {ziel} | {" · ".join(erste)}{mehr} |')
        if len(kaputt) > 200:
            zeilen += ['', f'Dazu {len(kaputt) - 200} weitere.']
    return '\n'.join(zeilen) + '\n'


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bericht', help='Ergebnis zusätzlich als Markdown in diese Datei')
    a = p.parse_args()
    ergebnis = ablaufen()
    text = bericht(*ergebnis)
    print(text)
    if a.bericht:
        with open(a.bericht, 'w', encoding='utf-8') as f:
            f.write(text)
    return 1 if ergebnis[0] else 0


if __name__ == '__main__':
    sys.exit(main())
