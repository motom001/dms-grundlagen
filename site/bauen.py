#!/usr/bin/env python3
"""
Stellt die Quellen der Grundlagen für MkDocs zusammen (site/KONZEPT.md).

    python3 site/bauen.py            # schreibt _bau/docs/, danach: mkdocs build -f site/mkdocs.yml --strict

Übernommen werden die Markdown-Seiten und Bilder der Bereiche. Vom Demo-Satz nur die erklärenden Seiten und die
Berichte, nicht die Dokumente selbst. Verweise auf alles, was nicht auf der Hilfeseite liegt (Ordner ohne README,
Skripte, YAML, PDFs …), zeigen danach auf GitHub. Das README eines Ordners wird zu dessen index.md.
"""
import re
import shutil
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
ZIEL = WURZEL / '_bau' / 'docs'
GITHUB = 'https://github.com/motom001/dms-grundlagen'
BEREICHE = ('warum', 'grundsaetze', 'personas', 'anwendungsfaelle', 'elemente', 'mitmachen')
BILDER = ('.svg', '.png', '.jpg', '.jpeg', '.webp')
# Vom Demo-Satz nur Erklärungen und Berichte (die Dokumente selbst sind über 100 MB).
DEMODATEN = ('README.md', 'FORMAT.md', 'blindversuch/README.md', 'blindversuch/auswertung.md', 'berichte/*.md')
VERWEIS = re.compile(r'(!?\[[^\]]*\]\()([^)\s]+)(\))')


def quellen() -> list[Path]:
    dateien = [WURZEL / 'README.md']
    for b in BEREICHE:
        dateien += [p for p in (WURZEL / b).rglob('*') if p.is_file() and (p.suffix == '.md' or p.suffix in BILDER)]
    for muster in DEMODATEN:
        dateien += sorted((WURZEL / 'demodaten').glob(muster))
    return dateien


def ziel_von(quelle: Path) -> Path:
    rel = quelle.relative_to(WURZEL)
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

    return VERWEIS.sub(ersetze, text)


def main() -> int:
    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    dateien = quellen()
    vorhanden = {p.resolve() for p in dateien}
    for q in dateien:
        z = ZIEL / ziel_von(q)
        z.parent.mkdir(parents=True, exist_ok=True)
        if q.suffix == '.md':
            z.write_text(umschreiben(q.read_text(encoding='utf-8'), q.resolve(), vorhanden), encoding='utf-8')
        else:
            shutil.copy(q, z)
    shutil.copytree(WURZEL / 'site' / 'docs-zusatz', ZIEL, dirs_exist_ok=True)
    print(f'{len(dateien)} Dateien nach {ZIEL.relative_to(WURZEL)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
