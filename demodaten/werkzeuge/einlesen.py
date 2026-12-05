#!/usr/bin/env python3
"""Liest die Antwort einer anderen KI in den Demo-Satz ein.

Eingabe ist entweder
  - eine Textdatei (.txt/.md), in die die Chat-Antworten der KI kopiert wurden – mit den Trennzeilen
    `=== ANTWORT ===`, `=== DOKUMENT <name> ===`, `=== WEITER ===` und `=== ENDE ===` (siehe prompt_bauen.py), oder
  - eine ZIP-Datei oder ein Ordner mit antwort.json und dokumente/.

  python3 werkzeuge/einlesen.py antwort.txt --quelle chatgpt-2026-11 --kuerzel c1 --nur-pruefen

  python3 werkzeuge/einlesen.py antwort.zip --quelle gemini-2026-11 --kuerzel g1
  python3 werkzeuge/einlesen.py antwort.zip --quelle gemini-2026-11 --kuerzel g1 --nur-pruefen

Ergebnis:
  extern/<quelle>/lebenslauf.yaml            Mappen (Schlüssel mit Vorsilbe x<kuerzel>_, damit nichts kollidiert)
  extern/<quelle>/NN-<name>.md               Kopf mit Erwartung (wie FORMAT.md) und Text des Dokuments
  ausgabe/extern/<quelle>/NN-<name>.<endung> die Datei der KI unverändert; HTML wird zu PDF, Scan oder Foto
  gemeinsam/organisationen.yaml              neue Absender als x<kuerzel>_<schlüssel>

Danach läuft pruefen.py. Zusätzlich prüft das Skript, was nur bei fremden Dokumenten schiefgehen kann:
echte Marken, Adressen ohne .example, Empfänger außerhalb der Personas, IBAN-Prüfziffern.
Die Dokumente tragen im Kopf `quelle:` – erzeuge.py lässt sie in Ruhe.
"""
import argparse, io, json, pathlib, re, shutil, subprocess, sys, tempfile, zipfile, yaml

WURZEL = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL))

# Marken und Einrichtungen, die in Testdokumenten nicht vorkommen dürfen (Auswahl, Groß-/Kleinschreibung egal)
ECHTE_NAMEN = ['allianz', 'axa', 'ergo', 'huk', 'debeka', 'signal iduna', 'generali', 'r+v', 'provinzial', 'devk',
               'sparkasse', 'volksbank', 'raiffeisen', 'commerzbank', 'deutsche bank', 'postbank', 'ing-diba', 'ing',
               'dkb', 'comdirect', 'targobank', 'consorsbank', 'n26', 'hypovereinsbank', 'santander', 'paypal', 'klarna',
               'telekom', 'vodafone', 'o2', 'telefónica', '1&1', 'congstar', 'e.on', 'rwe', 'enbw', 'vattenfall',
               'aok', 'barmer', 'techniker krankenkasse', 'dak', 'ikk', 'bkk', 'obi', 'bauhaus', 'hornbach', 'toom', 'hagebau',
               'ikea', 'amazon', 'otto', 'zalando', 'mediamarkt', 'saturn', 'aldi', 'lidl', 'rewe', 'edeka', 'kaufland',
               'netto marken', 'penny', 'dm-drogerie', 'rossmann', 'adac', 'tüv', 'dekra', 'deutsche bahn', 'lufthansa',
               'deutsche rentenversicherung', 'bundesagentur', 'finanzamt münchen', 'finanzamt berlin', 'gez',
               'ard zdf', 'schufa', 'apple', 'google', 'microsoft', 'adobe', 'netflix', 'spotify']
BEKANNTE_MUSTER_IBAN = ['DE89370400440532013000', 'DE02120300000000202051', 'DE12500105170648489890']
# Bankleitzahlen echter Banken, die KIs gern nehmen (Commerzbank, ING, DKB, Postbank, Deutsche Bank, Sparkassen …)
ECHTE_BLZ = {'37040044', '50010517', '12030000', '10010010', '50070010', '50070024', '20041133', '10050000',
             '37050198', '50050201', '70150000', '76010085', '44010046', '60010070', '10070000', '10070024',
             '20040000', '20050000'}


def iban_ok(i):
    i = re.sub(r'\s', '', str(i)).upper()
    if not re.fullmatch(r'[A-Z]{2}\d{2}[A-Z0-9]{10,30}', i):
        return False
    return int(''.join(str(int(c, 36)) for c in i[4:] + i[:4])) % 97 == 1


def vorsilbe(wert, p, mappen):
    """{beispiel: k} → {beispiel: p+k}, wenn k eine Mappe der Antwort ist (rekursiv in Listen und dicts)."""
    if isinstance(wert, dict):
        if set(wert) == {'beispiel'} and wert['beispiel'] in mappen:
            return {'beispiel': p + wert['beispiel']}
        return {k: vorsilbe(v, p, mappen) for k, v in wert.items()}
    if isinstance(wert, list):
        return [vorsilbe(v, p, mappen) for v in wert]
    return wert


def text_aus(datei):
    endung = datei.suffix.lower()
    if endung == '.pdf':
        return subprocess.run(['pdftotext', '-layout', str(datei), '-'], capture_output=True, text=True).stdout.strip()
    if endung in ('.html', '.htm'):
        h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', '', datei.read_text(errors='replace'))
        h = re.sub(r'(?i)<(br|/p|/div|/h\d|/tr|/li|/table)[^>]*>', '\n', h)
        h = re.sub(r'(?i)</t[dh]>', ' | ', h)
        import html as _h
        return re.sub(r'\n{3,}', '\n\n', _h.unescape(re.sub(r'<[^>]+>', '', h))).strip()
    if endung == '.eml':
        import email
        m = email.message_from_bytes(datei.read_bytes())
        teil = next((t for t in m.walk() if t.get_content_type() == 'text/plain'), None)
        return f"Betreff: {m['Subject']}\n\n" + (teil.get_payload(decode=True).decode(errors='replace') if teil else '')
    if endung == '.xml':
        return datei.read_text(errors='replace')[:4000]
    return ''


# Trennzeilen auch mitten in der Zeile (manche Chats verlieren beim Kopieren die Zeilenumbrüche);
# „ANTWORT – ERGÄNZUNG 2“ zählt als weiterer ANTWORT-Block.
TRENNER = re.compile(r'={3,}\s*(ANTWORT[^=\n]*|WEITER|ENDE|DOKUMENT\s+([\w.-]+))\s*={3,}')
# Markdown-Maskierung aus Rich-Text-Kopien (\_ \< \[ \! \\n …) rückgängig machen
MASKE = re.compile(r'\\([\\`*_{}\[\]()#+\-.!<>|~])')
BLATT = ('<!doctype html><meta charset="utf-8"><style>body{font:11pt/1.45 "DejaVu Sans",sans-serif;margin:22mm 20mm}'
         'pre{font:inherit;white-space:pre-wrap}</style><pre>{}</pre>')


def iban_neu(alt):
    """Erfundene, gültige deutsche IBAN – fest aus der alten abgeleitet, damit gleiche IBANs gleich bleiben."""
    import hashlib
    h = int(hashlib.sha1(alt.encode()).hexdigest(), 16)
    blz, kto = f'9{h % 10**7:07d}', f'{(h // 10**7) % 10**10:010d}'
    pz = 98 - int(f'{blz}{kto}131400') % 97
    return f'DE{pz:02d}{blz}{kto}'


def iban_ersetzen(antwort, ordner):
    """Ersetzt problematische IBANs in antwort und in allen Dokumenten (mit und ohne Leerzeichen)."""
    muster = re.compile(r'\bDE\d{2}(?: ?\d{4}){4} ?\d{2}\b')
    dateien = [f for f in ordner.iterdir() if f.suffix.lower() in ('.html', '.htm', '.txt', '.eml', '.xml')]
    alle = set(muster.findall(json.dumps(antwort, ensure_ascii=False)))
    for f in dateien:
        alle |= set(muster.findall(f.read_text(errors='replace')))
    tausch = {}
    for i in alle:
        roh = re.sub(r'\s', '', i)
        if not iban_ok(roh) or roh in BEKANNTE_MUSTER_IBAN or roh[4:12] in ECHTE_BLZ:
            neu = iban_neu(roh)
            tausch[i] = neu if ' ' not in i else ' '.join(neu[k:k + 4] for k in range(0, 22, 4))
    if not tausch:
        return
    def ersetze(t):
        for a, b in sorted(tausch.items(), key=lambda x: -len(x[0])):
            t = t.replace(a, b)
        return t
    neu = json.loads(ersetze(json.dumps(antwort, ensure_ascii=False)))
    antwort.clear(); antwort.update(neu)
    for f in dateien:
        f.write_text(ersetze(f.read_text(errors='replace')))
    print('HINWEIS', f'{len(tausch)} IBANs ersetzt: ' + ', '.join(f'{a} → {b}' for a, b in tausch.items()))


def ohne_zaun(t):
    """Entfernt ```-Zäune, die KIs gern um Blöcke setzen."""
    t = t.strip()
    m = re.fullmatch(r'```[\w-]*\n(.*?)\n?```', t, re.S)
    return m.group(1) if m else t


def aus_text(datei, ziel):
    """Zerlegt die kopierten Chat-Antworten in antwort.json und dokumente/."""
    t = datei.read_text(errors='replace').replace('\r\n', '\n')
    if re.search(r'\\[_<\[]', t):
        t = MASKE.sub(r'\1', t)
        print('HINWEIS', 'Markdown-Maskierung (\\_ \\< …) entfernt')
    teile = list(TRENNER.finditer(t))
    if not teile:
        sys.exit('Keine Trennzeilen (=== ANTWORT === / === DOKUMENT … ===) gefunden')
    antwort, dok = None, {}
    for i, m in enumerate(teile):
        inhalt = t[m.end():teile[i + 1].start() if i + 1 < len(teile) else len(t)]
        if m.group(1).startswith('ANTWORT'):
            roh = ohne_zaun(inhalt)
            roh = roh[roh.find('{'):roh.rfind('}') + 1]
            try:
                teil = json.loads(roh)
            except json.JSONDecodeError as e:
                sys.exit(f'ANTWORT-Block ist kein gültiges JSON: {e}')
            if antwort is None:
                antwort = teil
            else:   # weitere ANTWORT-Blöcke (aus Folgeantworten) ergänzen
                antwort.setdefault('organisationen', {}).update(teil.get('organisationen') or {})
                antwort.setdefault('mappen', []).extend(teil.get('mappen') or [])
                antwort.setdefault('dokumente', []).extend(teil.get('dokumente') or [])
        elif m.group(2):
            name = pathlib.PurePosixPath(m.group(2)).name.rstrip('\\')
            if not re.fullmatch(r'[\w.-]+\.(html?|txt|eml|xml)', name, re.I):
                sys.exit(f'Dokumentname {name} ungültig (erlaubt: .html, .txt, .eml, .xml)')
            inhalt = ohne_zaun(inhalt).rstrip().rstrip('\\').rstrip()
            if name.lower().endswith(('.html', '.htm', '.txt')):
                inhalt = re.sub(r'^\s*```\w*\s*$', '', inhalt, flags=re.M).replace('```', '')
            if name.lower().endswith(('.html', '.htm')) and not re.search(r'<[a-zA-Z!]', inhalt):
                # Der Chat hat das HTML schon dargestellt; kopiert wurde nur der sichtbare Text (und das CSS als Text)
                inhalt = '\n'.join(z for z in inhalt.split('\n') if not re.search(r'\{[^}]*:[^}]*\}', z))
                name = name.rsplit('.', 1)[0] + '.txt'
                print('HINWEIS', f'{name}: HTML ohne Tags (schon dargestellt kopiert) – nehme den Text als schlichtes Blatt')
            dok[name] = inhalt
    if antwort is None:
        sys.exit('ANTWORT-Block fehlt')
    (ziel / 'dokumente').mkdir(parents=True)
    import html as _h
    for d in antwort.get('dokumente', []):
        n = d.get('datei', '')
        if n not in dok:   # gleiche Nummer/gleicher Name, andere Endung (z. B. .html im JSON, .eml im Block)
            gleich = [k for k in dok if pathlib.Path(k).stem == pathlib.Path(n).stem]
            if len(gleich) == 1:
                print('HINWEIS', f'{n}: Block heißt {gleich[0]} – verwende den Block')
                d['datei'] = n = gleich[0]
        kopf = dok.get(n, '').strip().split('\n', 1)[0]
        if n.endswith('.eml') and n in dok and d.get('text') and ('\n' not in dok[n].strip()
                                                                    or ('From:' in kopf and 'Subject:' in kopf)):
            print('HINWEIS', f'{n}: E-Mail-Kopf ohne Zeilenumbrüche – nehme den Text aus ANTWORT')
            dok[n] = d['text']
        # Klartext wird ein schlichtes Blatt
        if n.lower().endswith('.txt') and n in dok:
            neu = n[:-4] + '.html'
            dok[neu] = BLATT.replace('{}', _h.escape(dok.pop(n)))
            d['datei'] = neu
    for n, inhalt in dok.items():
        (ziel / 'dokumente' / n).write_text(inhalt)
    zuviel = set(dok) - {d.get('datei') for d in antwort.get('dokumente', [])}
    for n in sorted(zuviel):
        print('WARNUNG', f'{n}: Dokument ohne Eintrag in ANTWORT – bleibt draußen, falls keine Korrektur ihn ergänzt')
    (ziel / 'antwort.json').write_text(json.dumps(antwort, ensure_ascii=False))
    return ziel


EINPASSEN = r"""
(art) => {
  const mm = 96 / 25.4, A4B = 210 * mm, A4H = 297 * mm;
  // Ränder aus @page lesen (KIs setzen sie oft dort statt am body)
  let r = {top: 0, right: 0, bottom: 0, left: 0};
  for (const sh of document.styleSheets) { let regeln; try { regeln = sh.cssRules } catch (e) { continue }
    for (const x of regeln) if (x.type === 6) for (const k of Object.keys(r)) {
      const v = x.style.getPropertyValue('margin-' + k) || x.style.getPropertyValue('margin').split(' ')[0];
      if (v) { const t = document.createElement('div'); t.style.width = v; document.body.appendChild(t);
               r[k] = t.getBoundingClientRect().width; t.remove(); } } }
  const de = document.documentElement;
  if (art === 'raender') return r;
  if (art === 'bild') {   // Bildschirmfoto: Ränder als Innenabstand, ganze A4-Seite
    document.body.style.boxSizing = 'border-box';
    document.body.style.padding = `${r.top}px ${r.right}px ${r.bottom}px ${r.left}px`;
    r = {top: 0, right: 0, bottom: 0, left: 0};
  }
  const breite = A4B - r.left - r.right, hoehe = A4H - r.top - r.bottom - (art === 'bild' ? 0 : 8);   // beim Druck etwas Luft gegen Rundung
  // Fußzeilen u. Ä., die unten festgenagelt sind und Text überdecken, ans Ende des Textflusses holen
  const texte = [...document.querySelectorAll('body *')].filter(e =>
    [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
  let geholt = 0;
  for (const e of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(e);
    if (!['absolute', 'fixed'].includes(cs.position) || cs.bottom === 'auto') continue;
    const a = e.getBoundingClientRect();
    const ueber = texte.some(t => !e.contains(t) && !t.contains(e) && (() => { const b = t.getBoundingClientRect();
      return b.width && b.height && a.left < b.right && b.left < a.right && a.top < b.bottom - 2 && b.top + 2 < a.bottom; })());
    if (!ueber) continue;
    const eltern = e.offsetParent;
    if (eltern && eltern !== document.body && eltern !== de) {
      // hängt am Seitenkasten der KI (position: relative): dem Kasten unten Platz für die Fußzeile geben
      const pb = parseFloat(getComputedStyle(eltern).paddingBottom) || 0;
      eltern.style.paddingBottom = (pb + a.height + 4 * mm) + 'px';
    } else {   // am Papier festgenagelt: in den Textfluss holen
      e.style.position = 'static'; e.style.marginTop = '6mm'; e.style.width = 'auto';
    }
    geholt++;
  }
  // Grau um die Seite ist Bildschirmvorschau der KI, kein Papier
  de.style.background = 'white'; document.body.style.background = 'white';
  // Seitenkästen der KI (so breit wie A4, mindestens fast so hoch) – füllen nach dem Verkleinern die Seite
  const kaesten = [...document.querySelectorAll('body *')].filter(e => {
    const cs = getComputedStyle(e);
    return e.getBoundingClientRect().width >= breite - 2 && parseFloat(cs.minHeight) >= hoehe * 0.9; });
  // Knapp zu lang? Dann verkleinern (höchstens auf 74 %), echte mehrseitige Dokumente bleiben mehrseitig
  let zoom = 1;
  for (let i = 0; i < 3; i++) {
    const h = de.scrollHeight;
    if (h <= hoehe + (art === 'bild' ? 1 : 0)) break;
    const z = zoom * hoehe / h * 0.995;
    if (z < 0.74) break;
    zoom = z; de.style.zoom = zoom; de.style.width = (breite / zoom) + 'px';
    for (const k of kaesten) { k.style.width = 'auto'; k.style.minHeight = (hoehe / zoom - 2) + 'px'; }
  }
  return {geholt, zoom: Math.round(zoom * 100) / 100, breite, hoehe};
}
"""


def rendern(s, html, kopf, ziel_ohne_endung, erzeuge):
    """Rendert das HTML einer KI als PDF, Scan oder Foto und passt es auf eine A4-Seite ein."""
    bild = kopf['form'] in ('foto', 'scan')
    s.emulate_media(media='screen' if bild else 'print')
    s.set_viewport_size({'width': 794, 'height': 1123})
    s.set_content(html, wait_until='load')
    if not bild:   # im Satzspiegel messen – so breit legt Chromium die Seite beim Drucken an
        r = s.evaluate(EINPASSEN, 'raender')
        s.set_viewport_size({'width': round(794 - r['left'] - r['right']), 'height': round(1123 - r['top'] - r['bottom'])})
    info = s.evaluate(EINPASSEN, 'bild' if bild else 'pdf')
    if info['geholt'] or info['zoom'] < 1:
        print('HINWEIS', f"{ziel_ohne_endung.name}: {info['geholt']} Fußzeile(n) in den Textfluss geholt, Zoom {info['zoom']}")
    if kopf['form'] == 'email':   # HTML-Mail: Text- und HTML-Teil wie bei einem echten Newsletter
        import email.message, email.utils, datetime
        o, pe = erzeuge.ORGS[kopf['absender']], erzeuge.PERS[kopf['empfaenger']]
        m = email.message.EmailMessage()
        m['From'] = email.utils.formataddr((o['name'], o.get('email') or 'post@absender.example'))
        m['To'] = email.utils.formataddr((pe['name'], 'post@empfaenger.example'))
        m['Subject'] = kopf['titel']
        j, mo, t = map(int, str(kopf['datum']).split('-'))
        m['Date'] = email.utils.format_datetime(datetime.datetime(j, mo, t, 9, 30, tzinfo=datetime.timezone(datetime.timedelta(hours=1))))
        m.set_content(s.evaluate('() => document.body.innerText'))
        m.add_alternative(html, subtype='html')
        ziel_ohne_endung.with_suffix('.eml').write_bytes(bytes(m))
        return
    if kopf['form'] == 'foto':
        ziel_ohne_endung.with_suffix('.jpg').write_bytes(
            erzeuge.als_foto(s.screenshot(type='png'), kopf['id'], kopf.get('foto') == 'teilweise'))
    elif kopf['form'] == 'scan':
        ziel_ohne_endung.with_suffix('.pdf').write_bytes(
            erzeuge.als_scan(s.screenshot(type='png'), kopf['id'], kopf.get('scan') == 'schlecht'))
    else:
        s.pdf(path=str(ziel_ohne_endung.with_suffix('.pdf')), format='A4', print_background=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('quelle_datei', help='Textdatei mit den kopierten Antworten, ZIP oder Ordner')
    a.add_argument('--quelle', required=True, help='Ordnername, z. B. gemini-2026-11')
    a.add_argument('--kuerzel', required=True, help='kurz, eindeutig, z. B. g1 – wird Vorsilbe der Ids und Schlüssel')
    a.add_argument('--nur-pruefen', action='store_true', help='nichts schreiben, nur melden')
    a.add_argument('--iban-ersetzen', action='store_true',
                   help='ungültige IBANs, Muster-IBANs und IBANs echter Banken überall durch erfundene gültige ersetzen')
    a.add_argument('--korrektur', help='Python-Datei mit korrigiere(antwort): Nacharbeit für genau diese Antwort')
    arg = a.parse_args()
    if not re.fullmatch(r'[a-z][a-z0-9]{0,5}', arg.kuerzel):
        sys.exit('kuerzel: 1–6 Kleinbuchstaben/Ziffern, mit Buchstabe am Anfang')

    tmp = pathlib.Path(tempfile.mkdtemp())
    q = pathlib.Path(arg.quelle_datei)
    if q.suffix == '.zip':
        with zipfile.ZipFile(q) as z:
            for n in z.namelist():   # keine Pfade außerhalb des Zielordners
                if n.startswith('/') or '..' in pathlib.PurePosixPath(n).parts:
                    sys.exit(f'Unsicherer Pfad in der ZIP: {n}')
            z.extractall(tmp)
        kandidaten = list(tmp.rglob('antwort.json'))
        if not kandidaten:
            sys.exit('antwort.json fehlt in der ZIP')
        basis = kandidaten[0].parent
    elif q.suffix.lower() in ('.txt', '.md'):
        basis = aus_text(q, tmp / 'text')
    else:
        basis = q
    if not str(basis).startswith(str(tmp)):   # nie in den Dateien der Quelle ändern
        shutil.copytree(basis, tmp / 'kopie')
        basis = tmp / 'kopie'
    antwort = json.loads((basis / 'antwort.json').read_text())
    if arg.korrektur:
        ns = dict(globals())   # Hilfen wie iban_neu stehen der Korrektur zur Verfügung
        exec(pathlib.Path(arg.korrektur).read_text(), ns)
        ns['korrigiere'](antwort, basis / 'dokumente')
        print('HINWEIS', f'Korrektur {arg.korrektur} angewendet')
    if arg.iban_ersetzen:
        iban_ersetzen(antwort, basis / 'dokumente')
    import html as _h
    for d in antwort.get('dokumente', []):   # auch Einträge, die erst die Korrektur ergänzt hat
        f = basis / 'dokumente' / d.get('datei', '')
        if f.suffix.lower() == '.txt' and f.is_file():
            f.with_suffix('.html').write_text(BLATT.replace('{}', _h.escape(f.read_text())))
            d['datei'] = f.with_suffix('.html').name

    p = f'x{arg.kuerzel}_'
    warn, fehler = [], []
    orgs_neu = {p + k: v for k, v in (antwort.get('organisationen') or {}).items()}
    personen = yaml.safe_load((WURZEL / 'gemeinsam/personen.yaml').read_text())
    # Ausgehende Schreiben (Persona → Firma/Amt): wie bei den eigenen Lebensläufen wird der Absender eine
    # Organisation „<persona>_privat“ und der Empfänger ein Eintrag „an_…“ in personen.yaml.
    personen_neu = {}
    org_roh = antwort.setdefault('organisationen', {})
    for d in antwort.get('dokumente', []):
        ab, an = d.get('absender'), d.get('empfaenger')
        if ab in personen and not ab.startswith('an_') and (an in org_roh or (an in personen and not an.startswith('an_'))):
            pe, o = personen[ab], (org_roh[an] if an in org_roh else personen[an])
            org_roh.setdefault(ab + '_privat', {'name': pe['name'], 'art': 'Privatperson', **{f: pe.get(f) for f in
                               ('strasse', 'hausnummer', 'plz', 'ort')}})
            personen_neu['an_' + p + an] = {'persona': 'Empfänger (Firma)', 'name': o['name'],
                                            **{f: o.get(f) for f in ('strasse', 'hausnummer', 'plz', 'ort')}}
            d['absender'], d['empfaenger'] = ab + '_privat', 'an_' + p + an
            print('HINWEIS', f"{d.get('datei')}: ausgehendes Schreiben – Absender {ab}_privat, Empfänger an_{p}{an}")
    personen.update(personen_neu)
    vorhanden = {m['schluessel'] for m in antwort.get('mappen', [])}
    gebraucht = set(re.findall(r'"beispiel":\s*"([^"]+)"', json.dumps(antwort, ensure_ascii=False)))
    for k in sorted(gebraucht - vorhanden):
        if k in personen and not k.startswith('an_'):
            pe = personen[k]
            teile = pe['name'].split()
            werte = {'vorname': teile[0], 'nachname': teile[1] if len(teile) > 1 else teile[0],
                     **{f: pe.get(f) for f in ('strasse', 'hausnummer', 'plz', 'ort')}}
            antwort['mappen'].append({'typ': 'basis:person', 'schluessel': k, 'werte': werte})
            print('HINWEIS', f'Verweis auf Persona {k} – Mappe basis:person ergänzt')
    orgs_neu = {p + k: v for k, v in org_roh.items()}
    mappen_k = {m['schluessel'] for m in antwort.get('mappen', [])}

    # Prüfungen, die nur bei fremden Dokumenten nötig sind
    def marke(text, wo):
        t = f' {str(text).lower()} '
        for n in ECHTE_NAMEN:
            if re.search(r'(?<!\w)' + re.escape(n) + r'(?!\w)', t):
                warn.append(f'{wo}: enthält „{n.strip()}“ – echte Marke? Bitte prüfen oder ersetzen lassen.')
        for i in BEKANNTE_MUSTER_IBAN:
            if i in re.sub(r'\s', '', t).upper():
                warn.append(f'{wo}: bekannte Muster-IBAN {i}')
        for dom in re.findall(r'[\w.-]+@([\w.-]+)|(?:www\.)([\w.-]+\.[a-z]{2,})', t):
            d = (dom[0] or dom[1]).rstrip('.')
            if d and not d.endswith('.example'):
                warn.append(f'{wo}: Adresse {d} endet nicht auf .example')
        for i in re.findall(r'\bDE\d{2}(?: ?\d{4}){4} ?\d{2}\b', str(text)):
            if not iban_ok(i):
                fehler.append(f'{wo}: IBAN {i} hat keine gültige Prüfziffer')
            elif re.sub(r'\s', '', i)[4:12] in ECHTE_BLZ:
                warn.append(f'{wo}: IBAN {i} nutzt die Bankleitzahl einer echten Bank')

    for k, o in orgs_neu.items():
        for f in ('name', 'strasse', 'hausnummer', 'plz', 'ort'):
            if not o.get(f):
                fehler.append(f'Organisation {k}: {f} fehlt')
        marke(json.dumps(o, ensure_ascii=False), f'Organisation {k}')
    for m in antwort.get('mappen', []):
        marke(json.dumps(m.get('werte'), ensure_ascii=False), f"Mappe {m.get('schluessel')}")

    docs = antwort.get('dokumente', [])
    if not docs:
        fehler.append('keine Dokumente in antwort.json')
    for n, d in enumerate(docs, 1):
        wo = d.get('datei', f'Dokument {n}')
        datei = basis / 'dokumente' / d.get('datei', '')
        if not datei.is_file():
            fehler.append(f'{wo}: Dokument fehlt (kein Block === DOKUMENT {wo} ===)')
        if d.get('empfaenger') not in personen:
            fehler.append(f"{wo}: Empfänger {d.get('empfaenger')} ist keine Persona")
        if d.get('absender') not in (antwort.get('organisationen') or {}):
            fehler.append(f"{wo}: Absender {d.get('absender')} fehlt in organisationen")
        e = d.get('erwartung') or {}
        if not e.get('kurzfassung'):
            fehler.append(f'{wo}: erwartung.kurzfassung fehlt')
        for m in [e.get('mappe'), *(e.get('weitere_mappen') or []), *((e.get('felder') or {}).keys())]:
            if m and m != 'keine' and m not in mappen_k:
                fehler.append(f'{wo}: Mappe {m} fehlt in mappen')
        marke(d.get('text', '') + ' ' + (text_aus(datei) if datei.is_file() else ''), wo)

    print(f"{antwort.get('quelle', '?')}: {len(docs)} Dokumente, {len(orgs_neu)} Organisationen, {len(mappen_k)} Mappen")
    for w in sorted(set(warn)):
        print('WARNUNG', w)
    for f in dict.fromkeys(fehler):
        print('FEHLER ', f)
    if fehler or arg.nur_pruefen:
        sys.exit(1 if fehler else 0)

    # Schreiben
    ziel = WURZEL / 'extern' / arg.quelle
    aus = WURZEL / 'ausgabe' / 'extern' / arg.quelle
    if ziel.exists():
        sys.exit(f'{ziel} gibt es schon – andere --quelle wählen oder den Ordner vorher löschen')
    ziel.mkdir(parents=True)
    aus.mkdir(parents=True, exist_ok=True)

    schon = yaml.safe_load((WURZEL / 'gemeinsam/personen.yaml').read_text())
    personen_neu = {k: v for k, v in personen_neu.items() if k not in schon}
    if personen_neu:
        pd = WURZEL / 'gemeinsam/personen.yaml'
        pd.write_text(pd.read_text().rstrip('\n') + '\n' + yaml.safe_dump(personen_neu, allow_unicode=True, sort_keys=False))
    org_datei = WURZEL / 'gemeinsam/organisationen.yaml'
    orgs = yaml.safe_load(org_datei.read_text())
    neu = {k: {**v, 'stil': v.get('stil') or {'farbe': '#444', 'schrift': 'sans', 'logo': ''}} for k, v in orgs_neu.items() if k not in orgs}
    if neu:
        org_datei.write_text(org_datei.read_text().rstrip('\n') + '\n' + yaml.safe_dump(neu, allow_unicode=True, sort_keys=False))

    ll = {'persona': 'extern', 'ding': f"Dokumente von {antwort.get('quelle', arg.quelle)}", 'quelle': antwort.get('quelle', arg.quelle),
          'erzaehlung': 'Von einer anderen KI erzeugt (werkzeuge/prompt_bauen.py), eingelesen mit werkzeuge/einlesen.py.',
          'mappen': [{'typ': m['typ'], 'schluessel': p + m['schluessel'], 'werte': vorsilbe(m.get('werte') or {}, p, mappen_k)}
                     for m in antwort.get('mappen', [])],
          'luecken': [], 'testfragen': [], 'aehnlich': [], 'fallen': []}
    (ziel / 'lebenslauf.yaml').write_text(f"# Extern · {antwort.get('quelle', arg.quelle)}\n"
                                          + yaml.safe_dump(ll, allow_unicode=True, sort_keys=False, width=120))

    import erzeuge
    html_docs = []
    for n, d in enumerate(sorted(docs, key=lambda d: str(d.get('datum'))), 1):
        datei = basis / 'dokumente' / d['datei']
        name = f"{n:02d}-{re.sub(r'[^a-z0-9-]', '-', datei.stem.lower().split('-', 1)[-1])[:40].strip('-')}"
        e = d.get('erwartung') or {}
        erw = {'mappe': e['mappe'] if e.get('mappe') == 'keine' else p + e['mappe']}
        if e.get('weitere_mappen'):
            erw['weitere_mappen'] = [p + w for w in e['weitere_mappen']]
        if e.get('felder'):
            erw['felder'] = {p + k: vorsilbe(v, p, mappen_k) for k, v in e['felder'].items()}
        erw['kurzfassung'] = e.get('kurzfassung', '')
        kopf = {'id': f'{arg.kuerzel}-{n:02d}', 'quelle': antwort.get('quelle', arg.quelle), 'datum': str(d['datum']),
                'form': d.get('form', 'pdf'), 'seltenheit': d.get('seltenheit', 'selten'), 'absender': p + d['absender'],
                'empfaenger': d['empfaenger'], 'dokumentart': d.get('dokumentart', ''), 'titel': d.get('titel', name),
                'erwartung': erw}
        for k in ('verwechselbar_mit', 'hinweise', 'sprache', 'scan', 'foto'):
            if d.get(k):
                kopf[k] = d[k]
        # Bei HTML zählt, was gerendert wird – KIs schreiben Text und HTML gern mit unterschiedlichen Zahlen
        text = (text_aus(datei) if datei.suffix.lower() in ('.html', '.htm') else '') or d.get('text') or text_aus(datei) or '(kein Text)'
        (ziel / f'{name}.md').write_text('---\n' + yaml.safe_dump(kopf, allow_unicode=True, sort_keys=False, width=120)
                                         + '---\n\n' + text.strip() + '\n')
        if datei.suffix.lower() in ('.html', '.htm'):
            html_docs.append((name, kopf, datei))
        else:
            shutil.copy(datei, aus / f'{name}{datei.suffix.lower()}')

    if html_docs:   # HTML der KI als PDF, Scan oder Foto ausgeben – mit ihrem eigenen Aussehen
        (ziel / 'html').mkdir(exist_ok=True)   # Quelle aufheben, damit man ohne Rohantwort neu erzeugen kann
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            s = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2.08)
            for name, kopf, datei in html_docs:
                shutil.copy(datei, ziel / 'html' / f'{name}.html')
                rendern(s, datei.read_text(errors='replace'), kopf, aus / name, erzeuge)
            b.close()

    print(f'geschrieben: {ziel.relative_to(WURZEL)} und {aus.relative_to(WURZEL)}')
    r = subprocess.run([sys.executable, str(WURZEL / 'pruefen.py')], capture_output=True, text=True)
    print(r.stdout[-3000:])


if __name__ == '__main__':
    main()
