#!/usr/bin/env python3
"""
Schreibt die Seite „Demo-Daten zum Ausprobieren“ (#25), deutsch und englisch: je Persona, wer das ist, welche Mappen und
wie viele Dokumente dabei sind, wie groß die ZIP ist und drei Dokumente als Vorschaubild. Ablago verweist von
Werkbank → Demo-Daten hierher.

    python3 demodaten/ausprobieren.py            # schreibt beide Seiten
    python3 demodaten/ausprobieren.py --bilder   # dazu die Vorschaubilder neu (braucht pdftoppm und Pillow)
    python3 demodaten/ausprobieren.py --pruefen  # meldet nur, ob eine Seite veraltet ist (Exit 1)

Alle Zahlen kommen aus dem Demo-Satz, wie in werkzeuge/release.py. Fehlt für einen neuen Mappentyp oder Lebenslauf ein
Name, bricht das Skript mit einem Hinweis ab.
"""
import collections
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent
sys.path.insert(0, str(HIER / 'werkzeuge'))
from release import PERSONAS, REPO, dateien, lebenslauf, packe, wer  # noqa: E402

SEITEN = {'de': HIER / 'ausprobieren.md', 'en': WURZEL / 'en' / 'demodaten' / 'ausprobieren.md'}
BILDER = HIER / 'vorschau'
BREITE = 420

# Je Persona drei Dokumente zum Ansehen: Datei unter ausgabe/<persona>/, deutsch, englisch.
VORSCHAU = {
    'lena': [
        ('l1-waschmaschine/01-kassenbon.jpg', 'Kassenbon der Waschmaschine, als Foto', 'Till receipt for the washing machine, a photo'),
        ('l3-mietwohnung/07-nebenkostenabrechnung-2025.pdf', 'Nebenkostenabrechnung', 'Service charge statement'),
        ('l6-familie-aemter/05-kindergeldbescheid.pdf', 'Kindergeldbescheid', 'Child benefit notice'),
    ],
    'jonas': [
        ('j1-schule/05-schuelerausweis.jpg', 'Schülerausweis, als Foto', 'Student card, a photo'),
        ('j1-schule/04-zeugnis-jahr-11.pdf', 'Zeugnis der 11. Klasse', 'School report, year 11'),
        ('j2-ferienjob/02-lohnabrechnung.pdf', 'Lohnabrechnung vom Ferienjob', 'Payslip from the holiday job'),
    ],
    'markus': [
        ('m1-heizung/21-wartungsrechnung-2025.pdf', 'Wartungsrechnung der Heizung', 'Invoice for servicing the heating'),
        ('m3-auto/12-hu-bericht-2025.pdf', 'Bericht der Hauptuntersuchung', 'Vehicle inspection report'),
        ('m2-gasvertrag/02-jahresabrechnung-2022.jpg', 'Jahresabrechnung Gas, als Foto', 'Annual gas bill, a photo'),
    ],
    'petra': [
        ('p1-pflegegrad/05-abhilfebescheid-pg2.pdf', 'Bescheid über den Pflegegrad', 'Notice on the care level'),
        ('p3-arztbriefe/09-medikationsplan-2026-10.pdf', 'Medikationsplan der Mutter', "The mother's medication plan"),
        ('p2-vollmacht/01-vorsorgevollmacht.pdf', 'Vorsorgevollmacht', 'Lasting power of attorney'),
    ],
    'oezdemir': [
        ('oe1-mieterwechsel/03-mietvertrag-hartmann.pdf', 'Mietvertrag einer Wohnung', 'Rental agreement for a flat'),
        ('oe3-zaehler/03-zaehler-wasser-2025.jpg', 'Ablesung vom Wasserzähler, als Foto', 'Water meter reading, a photo'),
        ('oe5-grundsteuer/01-grundsteuerwertbescheid.pdf', 'Grundsteuerwertbescheid', 'Property tax value notice'),
    ],
    'katrin': [
        ('k1-kunde-agentur/02-angebot-a-2024-07.pdf', 'Angebot an eine Agentur', 'Quote to an agency'),
        ('k2-eingangsrechnungen/15-lehmann-2025-09.pdf', 'Rechnung der Druckerei', "The printer's invoice"),
        ('k3-steuer/02-steuerbescheid-2024.pdf', 'Steuerbescheid', 'Tax assessment'),
    ],
    'brandt': [
        ('t1-einbaukueche/03-angebot.pdf', 'Angebot für eine Einbauküche', 'Quote for a fitted kitchen'),
        ('t2-holzhaendler/03-lieferschein-01.pdf', 'Lieferschein vom Holzhändler', "The timber merchant's delivery note"),
        ('t8-fuhrpark/03-fahrzeugschein.jpg', 'Fahrzeugschein, als Foto', 'Vehicle registration certificate, a photo'),
    ],
}

# Persona auf Englisch: Name und der Satz „Wer:“ (deutsch kommt er von der Persona-Seite).
PERSONA_EN = {
    'lena': ('Lena', 'Lena Becker (38) and Tom (40) with their son Jonas (16), rented flat. Lena takes care of the paperwork. No IT background.'),
    'jonas': ('Jonas', 'Jonas (16), Lena\'s son, or Tom, who “just wants to have a quick look”. Uses almost only the phone.'),
    'markus': ('Markus', 'Markus (45), good with IT, runs a NAS with Docker. Own house, family, a few vehicles.'),
    'petra': ('Petra', 'Petra (52) and her two brothers look after their mother (81), who lives alone. Three households in different towns.'),
    'oezdemir': ('Mr Özdemir', 'Employed, owns two small apartment buildings with six flats and a photovoltaic system. A tax adviser handles the rental income.'),
    'katrin': ('Katrin', 'Graphic designer, sole trader, one part-time employee.'),
    'brandt': ('Brandt joinery', '12 employees, office manager Ms Brandt, an external IT service provider looks after Microsoft 365 and a small server.'),
}

# Mappentypen: Einzahl und Mehrzahl, deutsch und englisch.
TYPEN = {
    'aemter:antrag': ('Antrag', 'Anträge', 'application', 'applications'),
    'aemter:ausweis': ('Ausweis', 'Ausweise', 'ID card', 'ID cards'),
    'aemter:bescheid': ('Bescheid', 'Bescheide', 'official notice', 'official notices'),
    'aemter:bescheinigung': ('Bescheinigung', 'Bescheinigungen', 'certificate', 'certificates'),
    'aemter:urkunde': ('Urkunde', 'Urkunden', 'official record', 'official records'),
    'aemter:widerspruch': ('Widerspruch', 'Widersprüche', 'objection', 'objections'),
    'basis:organisation': ('Organisation', 'Organisationen', 'organisation', 'organisations'),
    'basis:person': ('Person', 'Personen', 'person', 'people'),
    'fahrzeuge:fahrzeug': ('Fahrzeug', 'Fahrzeuge', 'vehicle', 'vehicles'),
    'fahrzeuge:fahrzeugpapiere': ('Fahrzeugpapier', 'Fahrzeugpapiere', 'vehicle document', 'vehicle documents'),
    'fahrzeuge:gutachten': ('Gutachten', 'Gutachten', 'expert report', 'expert reports'),
    'fahrzeuge:hauptuntersuchung': ('Hauptuntersuchung', 'Hauptuntersuchungen', 'vehicle inspection', 'vehicle inspections'),
    'fahrzeuge:rueckruf': ('Rückruf', 'Rückrufe', 'recall', 'recalls'),
    'fahrzeuge:zulassungsbescheinigung': ('Fahrzeugschein', 'Fahrzeugscheine', 'registration certificate', 'registration certificates'),
    'finanzen:freistellungsauftrag': ('Freistellungsauftrag', 'Freistellungsaufträge', 'exemption order', 'exemption orders'),
    'finanzen:konto': ('Konto', 'Konten', 'account', 'accounts'),
    'finanzen:kontoauszug': ('Kontoauszug', 'Kontoauszüge', 'bank statement', 'bank statements'),
    'finanzen:steuerjahr': ('Steuerjahr', 'Steuerjahre', 'tax year', 'tax years'),
    'finanzen:steuernachweis': ('Steuernachweis', 'Steuernachweise', 'tax document', 'tax documents'),
    'gesundheit:arbeitsunfaehigkeit': ('Krankmeldung', 'Krankmeldungen', 'sick note', 'sick notes'),
    'gesundheit:befund': ('Befund', 'Befunde', 'medical finding', 'medical findings'),
    'gesundheit:behandlungsfall': ('Behandlung', 'Behandlungen', 'treatment', 'treatments'),
    'gesundheit:gesundheitspass': ('Gesundheitspass', 'Gesundheitspässe', 'health record', 'health records'),
    'gesundheit:impfung': ('Impfung', 'Impfungen', 'vaccination', 'vaccinations'),
    'gesundheit:medikamentenplan': ('Medikamentenplan', 'Medikamentenpläne', 'medication plan', 'medication plans'),
    'gesundheit:therapie': ('Therapie', 'Therapien', 'therapy', 'therapies'),
    'auskunft:auskunftsersuchen': ('Auskunftsersuchen', 'Auskunftsersuchen', 'data access request', 'data access requests'),
    'compliance:verfahren': ('Verfahren', 'Verfahren', 'procedure', 'procedures'),
    'haus:immobilie': ('Immobilie', 'Immobilien', 'property', 'properties'),
    'haus:wartung': ('Wartung', 'Wartungen', 'service record', 'service records'),
    'haus:zaehlerstand': ('Zählerstand', 'Zählerstände', 'meter reading', 'meter readings'),
    'haushalt:anschaffung': ('Anschaffung', 'Anschaffungen', 'purchase', 'purchases'),
    'haushalt:arbeitsmedizin': ('Arbeitsmedizin', 'Arbeitsmedizin', 'occupational health check', 'occupational health checks'),
    'haushalt:arbeitsverhaeltnis': ('Arbeitsverhältnis', 'Arbeitsverhältnisse', 'job', 'jobs'),
    'haushalt:bildung': ('Bildung', 'Bildung', 'education record', 'education records'),
    'haushalt:vorsorge': ('Altersvorsorge', 'Altersvorsorge', 'pension', 'pensions'),
    'kontierung:kostenstelle': ('Kostenstelle', 'Kostenstellen', 'cost centre', 'cost centres'),
    'kontierung:organisationseinheit': ('Organisationseinheit', 'Organisationseinheiten', 'organisational unit', 'organisational units'),
    'nachlass:nachlass': ('Nachlass', 'Nachlässe', 'estate', 'estates'),
    'rechnung_bestellung:bestellung': ('Bestellung', 'Bestellungen', 'order', 'orders'),
    'rechnung_bestellung:lieferschein': ('Lieferschein', 'Lieferscheine', 'delivery note', 'delivery notes'),
    'rechnung_bestellung:rechnung': ('Rechnung', 'Rechnungen', 'invoice', 'invoices'),
    'verfuegungen:verfuegung': ('Verfügung', 'Verfügungen', 'advance directive', 'advance directives'),
    'vermietung:mietobjekt': ('Mietobjekt', 'Mietobjekte', 'rental property', 'rental properties'),
    'vermietung:nebenkostenabrechnung': ('Nebenkostenabrechnung', 'Nebenkostenabrechnungen', 'service charge statement', 'service charge statements'),
    'vermietung:wohnung': ('Wohnung', 'Wohnungen', 'flat', 'flats'),
    'vertraege:vertrag': ('Vertrag', 'Verträge', 'contract', 'contracts'),
    'vollmachten:vollmacht': ('Vollmacht', 'Vollmachten', 'power of attorney', 'powers of attorney'),
}

# Lebensläufe auf Englisch, nach ihrer Kennung (deutsch kommen die Titel aus lebenslauf.yaml).
LEBENSLAEUFE_EN = {
    'L1': 'Washing machine', 'L2': 'Mobile contract', 'L3': 'Rented flat', 'L4': 'Home contents insurance',
    'L5': 'Current account and credit card', 'L6': 'Family and authorities', 'L7': 'Online orders and service charges',
    'L8': 'Advertising and mailshots', 'L9': 'Work at the nursery and health',
    'J1': 'School', 'J2': 'Holiday job', 'J3': 'Health, braces and driving licence at 17',
    'M1': 'Heating', 'M2': 'Gas contract', 'M3': 'Car', 'M4': 'Papers, work and health', 'M5': 'Current account',
    'M6': 'Insurance and utilities', 'M7': 'Tricky fields', 'M8': 'Motorcycle', 'M9': 'Rare letters',
    'P1': 'Care level', 'P2': 'Power of attorney', 'P3': "Doctors' letters", 'P4': 'Pension and everyday life', 'P5': 'Health',
    'P6': "The mother's rehab, disability card, Petra's thyroid", 'P7': "The father's estate",
    'Ö1': 'Change of tenant', 'Ö2': 'Service charges, building A', 'Ö3': 'Meters', 'Ö4': 'Building B', 'Ö5': 'Property tax',
    'Ö6': 'Building B: documents, meters and the van', 'Ö7': 'Classic car',
    'K1': 'Agency customer', 'K2': 'Incoming invoices', 'K3': 'Tax', 'K4': 'Professional liability insurance',
    'K5': 'Papers, accounts and pension of a self-employed person', 'K6': 'Abroad, English letters and e-invoices', 'K7': 'Car',
    'T1': 'Fitted kitchen for a customer', 'T2': 'Timber merchant', 'T3': 'Panel saw', 'T4': 'Tool order',
    'T5': 'Occupational safety', 'T6': 'Panel supplier', 'T7': 'Company papers', 'T8': 'Vehicle fleet', 'T9': 'Office',
}

TEXT = {
    'de': {
        'kopf': '# Demo-Daten zum Ausprobieren\n\n'
                'Probiere Ablago mit fertigen Unterlagen aus, bevor du eigene ablegst. {personas} Personas bringen ihre Mappen, Briefe, '
                'Rechnungen, Fotos und E-Mails mit, zusammen {dokumente} Dokumente, rund {mb} MB.\n\n'
                '!!! info "Alles ist erfunden"\n'
                '    Personen, Familien, Firmen, Anschriften, Nummern und Kontoverbindungen gibt es nicht.\n\n'
                '**So kommst du dran:** In Ablago unter **Werkbank → Demo-Daten** auf **Verfügbare Demo-Daten abrufen** klicken, eine Persona '
                'oder einzelne Lebensläufe wählen und laden. Ablago installiert die nötigen Pakete mit. Du kannst alles jederzeit dort wieder '
                'entfernen; was du selbst angelegt hast, bleibt. Mehr dazu im '
                '[Administratorhandbuch](https://help.ablago.app/admin/aktuell/demodaten/). Ohne Internet lädst du die ZIP-Datei auf einem '
                f'anderen Gerät von [GitHub]({REPO}/releases) herunter und wählst sie auf derselben Seite aus.\n',
        'zahlen': '**{dokumente} Dokumente** · **{mappen} Mappen** · etwa **{mb} MB**',
        'mappen': '**Mappen:** ', 'weitere': 'und {n} weitere', 'geschichten': '**Lebensläufe:** ',
        'mehr': '[Mehr über {name}](../personas/{seite})',
        'fuss': '## Herkunft\n\nDie Demo-Daten liegen offen auf [GitHub](README.md) und stehen unter CC BY 4.0. Wie sie aufgebaut sind, '
                'erklärt [Der Demo-Satz](README.md).\n',
    },
    'en': {
        'kopf': '# Demo data to try out\n\n'
                'Try Ablago with ready-made documents before you file your own. {personas} personas bring their folders, letters, invoices, '
                'photos and emails, {dokumente} documents in total, about {mb} MB.\n\n'
                '!!! info "Everything is invented"\n'
                '    The people, families, companies, addresses, numbers and bank details do not exist. The documents are in German.\n\n'
                '**How to get them:** In Ablago, go to **Workbench → Demo data**, click **Fetch available demo data**, choose a persona or '
                'single life stories and load them. Ablago installs the packages they need. You can remove everything there again at any time; '
                'what you created yourself stays. More in the '
                '[administrator manual](https://help.ablago.app/admin/aktuell/en/demodaten/). Without internet, download the ZIP file on '
                f'another device from [GitHub]({REPO}/releases) and choose it on the same page.\n',
        'zahlen': '**{dokumente} documents** · **{mappen} folders** · about **{mb} MB**',
        'mappen': '**Folders:** ', 'weitere': 'and {n} more', 'geschichten': '**Life stories:** ',
        'mehr': None,
        'fuss': f'## Origin\n\nThe demo data is public on [GitHub]({REPO}/tree/main/demodaten) and licensed under CC BY 4.0.\n',
    },
}
MAPPEN_GENANNT = 7


def bildname(persona: str, datei: str) -> str:
    return f'{persona}-{Path(datei).stem}.webp'


def daten(persona: str) -> dict:
    ordner = sorted(p.parent.name for p in (HIER / persona).glob('*/lebenslauf.yaml'))
    laeufe = [lebenslauf(HIER / persona / o) for o in ordner]
    # Dieselbe Mappe steht in mehreren Lebensläufen (z. B. die Person selbst): einmal zählen.
    mappen = set()
    for o in ordner:
        for m in (yaml.safe_load((HIER / persona / o / 'lebenslauf.yaml').read_text(encoding='utf-8')) or {}).get('mappen') or []:
            mappen.add((m['typ'], m['schluessel']))
    typen = collections.Counter(t for t, _ in mappen)
    fremd = sorted(set(typen) - set(TYPEN)) + sorted({x['kennung'] for x in laeufe} - set(LEBENSLAEUFE_EN))
    if fremd:
        sys.exit(f'Namen fehlen in demodaten/ausprobieren.py: {", ".join(fremd)}')
    with tempfile.TemporaryDirectory() as tmp:
        groesse, _ = packe(Path(tmp) / 'x.zip', dateien(persona, ordner), '')
    return {
        'laeufe': laeufe,
        'typen': sorted(typen.items(), key=lambda x: (-x[1], x[0])),
        'mappen': len(mappen),
        'dokumente': sum(x['dokumente'] for x in laeufe),
        'mb': groesse / 1e6,
    }


def abschnitt(persona: str, d: dict, sprache: str) -> str:
    x, en = TEXT[sprache], sprache == 'en'
    seite, name = PERSONAS[persona]
    beschreibung = wer(persona)
    if en:
        name, beschreibung = PERSONA_EN[persona]
    genannt = [f'{n} {TYPEN[t][(2 if en else 0) + (n > 1)]}' for t, n in d['typen'][:MAPPEN_GENANNT]]
    rest = sum(n for _, n in d['typen'][MAPPEN_GENANNT:])
    if rest:
        genannt[-1] += ' ' + x['weitere'].format(n=rest)
    bilder = '../../demodaten/vorschau' if en else 'vorschau'
    zeilen = [f'## {name} {{ #{persona} }}', '', beschreibung[0].upper() + beschreibung[1:], '',
              x['zahlen'].format(dokumente=d['dokumente'], mappen=d['mappen'], mb=max(1, round(d['mb']))), '',
              '<div class="g-vorschau" markdown>', '']
    for datei, de, englisch in VORSCHAU[persona]:
        titel = englisch if en else de
        zeilen += [f'[![{titel}]({bilder}/{bildname(persona, datei)}){{ loading=lazy }}<span>{titel}</span>]'
                   f'({REPO}/blob/main/demodaten/ausgabe/{persona}/{datei})', '']
    zeilen += ['</div>', '', x['mappen'] + ', '.join(genannt), '',
               x['geschichten'] + ' · '.join(LEBENSLAEUFE_EN[l['kennung']] if en else l['titel'] for l in d['laeufe']), '']
    if x['mehr']:
        zeilen += [x['mehr'].format(name=name, seite=seite), '']
    return '\n'.join(zeilen)


def seite(alle: dict, sprache: str) -> str:
    x = TEXT[sprache]
    zahlen = {'de': 'Sieben', 'en': 'Seven'}[sprache] if len(alle) == 7 else len(alle)
    kopf = x['kopf'].format(personas=zahlen, dokumente=sum(d['dokumente'] for d in alle.values()),
                            mb=round(sum(d['mb'] for d in alle.values())))
    hinweis = '<!-- Erzeugt von demodaten/ausprobieren.py, nicht von Hand ändern. -->\n\n'
    return hinweis + kopf + '\n' + '\n'.join(abschnitt(p, d, sprache) for p, d in alle.items()) + '\n' + x['fuss']


def male_bilder() -> None:
    from PIL import Image, ImageOps

    BILDER.mkdir(exist_ok=True)
    for alt in BILDER.glob('*.webp'):
        alt.unlink()
    for persona, liste in VORSCHAU.items():
        for datei, _, _ in liste:
            quelle = HIER / 'ausgabe' / persona / datei
            with tempfile.TemporaryDirectory() as tmp:
                if quelle.suffix == '.pdf':
                    subprocess.run(['pdftoppm', '-png', '-singlefile', '-r', '110', quelle, f'{tmp}/s'], check=True)
                    quelle = Path(tmp) / 's.png'
                with Image.open(quelle) as roh:
                    bild = ImageOps.exif_transpose(roh).convert('RGB')
                bild.thumbnail((BREITE, BREITE * 2))
                bild.save(BILDER / bildname(persona, datei), 'WEBP', quality=72, method=6)


def main() -> int:
    if '--bilder' in sys.argv:
        male_bilder()
    alle = {p: daten(p) for p in PERSONAS}
    fehlt = [b for p, l in VORSCHAU.items() for b in (bildname(p, d) for d, _, _ in l) if not (BILDER / b).is_file()]
    if fehlt:
        print(f'Vorschaubilder fehlen: {", ".join(fehlt)} – python3 demodaten/ausprobieren.py --bilder ausführen')
        return 1
    veraltet = []
    for sprache, pfad in SEITEN.items():
        neu = seite(alle, sprache)
        if pfad.is_file() and pfad.read_text(encoding='utf-8') == neu:
            continue
        veraltet.append(pfad.relative_to(WURZEL).as_posix())
        if '--pruefen' not in sys.argv:
            pfad.parent.mkdir(parents=True, exist_ok=True)
            pfad.write_text(neu, encoding='utf-8')
    if veraltet and '--pruefen' in sys.argv:
        print(f'Veraltet: {", ".join(veraltet)} – python3 demodaten/ausprobieren.py ausführen')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
