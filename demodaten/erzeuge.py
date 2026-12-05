#!/usr/bin/env python3
"""Erzeugt aus den Dokumenten des Demo-Satzes PDFs zum Einspielen in Ablago.

  python3 erzeuge.py                      alle Lebensläufe
  python3 erzeuge.py markus/m1-heizung    nur einen

Ausgabe: ausgabe/<persona>/<lebenslauf>/<NN-name>.pdf
- form pdf: Brief als PDF mit Textebene (Briefkopf und Fußzeile aus organisationen.yaml)
- form scan: Seite als Bild (leicht schief, Rauschen, ohne Textebene) – Futter für die Texterkennung;
  mit `scan: schlecht` deutlich schlechter (Fax-Qualität, schief, unscharf)
- form foto: Handyfoto als .jpg (perspektivisch verzerrt, ungleich hell, auf Untergrund); `foto: teilweise` schneidet ab
- form email: .eml mit Absender, Empfänger, Datum, Betreff; `anhang: {name, text}` hängt ein PDF an
- form xrechnung: .xml im Format UN/CEFACT CII (XRechnung 3.0) aus dem Block `erechnung`
- form zugferd: PDF mit eingebetteter factur-x.xml (ZUGFeRD 2 / Factur-X EN 16931) aus dem Block `erechnung`
- sprache: en setzt Datum und Sprache des Briefs auf Englisch
Braucht: PyYAML, markdown, Pillow, Playwright (Chromium), img2pdf.
"""
import io, random, re, sys, pathlib, html, email.message, email.utils, datetime
from decimal import Decimal, ROUND_HALF_UP
import yaml, markdown, img2pdf, pikepdf
from PIL import Image, ImageFilter, ImageOps, ImageDraw
from playwright.sync_api import sync_playwright

WURZEL = pathlib.Path(__file__).parent
AUS = WURZEL / 'ausgabe'
ORGS = yaml.safe_load((WURZEL / 'gemeinsam/organisationen.yaml').read_text())
PERS = yaml.safe_load((WURZEL / 'gemeinsam/personen.yaml').read_text())


MONATE_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def datum_de(iso, sprache='de'):
    j, m, t = str(iso).split('-')
    if sprache == 'en':
        return f'{int(t)} {MONATE_EN[int(m) - 1]} {j}'
    return f'{t}.{m}.{j}'


def blatt_html(kopf, text):
    """Ohne Briefkopf und Anschriftfeld (layout: blatt) – für Formulare, Ausweise, Urkunden, Seiten aus Heften."""
    rumpf = markdown.markdown(text, extensions=['tables', 'nl2br'])
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{html.escape(kopf["titel"])}</title><style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans', 'Liberation Sans', sans-serif; font-size: 10pt; color: #1a1a1a; }}
.seite {{ width: 210mm; min-height: 297mm; padding: 20mm 22mm; line-height: 1.45; }}
table {{ border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 9.5pt; }}
th, td {{ border: 0.5pt solid #888; padding: 2mm; text-align: left; vertical-align: top; }}
th {{ background: #eee; }}
</style></head><body><div class="seite">{rumpf}</div></body></html>"""


def brief_html(kopf, text):
    if kopf.get('layout') == 'blatt':
        return blatt_html(kopf, text)
    if kopf.get('layout') == 'hu-bericht':
        return hu_html(kopf)
    if kopf.get('layout') == 'zb1':
        return zb1_html(kopf)
    o = ORGS[kopf['absender']]
    p = PERS[kopf['empfaenger']]
    stil = o.get('stil') or {}
    farbe = stil.get('farbe', '#333')
    schrift = "'DejaVu Serif', serif" if stil.get('schrift') == 'serif' else "'DejaVu Sans', 'Liberation Sans', sans-serif"
    logo = stil.get('logo', '')
    zeile = f"{o['name']} · {o['strasse']} {o['hausnummer']} · {o['plz']} {o['ort']}"
    fuss = [f"{o['name']}", f"{o['strasse']} {o['hausnummer']}, {o['plz']} {o['ort']}"]
    kontakt = [x for x in [f"Tel. {o['telefon']}" if o.get('telefon') else '', o.get('email', ''), o.get('internet', '')] if x]
    bank = [x for x in [f"IBAN {o['iban']}" if o.get('iban') else '', f"USt-IdNr. {o['ustid']}" if o.get('ustid') else ''] if x]
    rumpf = markdown.markdown(text, extensions=['tables', 'nl2br'])
    logo_html = f'<div class="logo">{html.escape(logo)}</div>' if logo else ''
    return f"""<!doctype html><html lang="{kopf.get('sprache', 'de')}"><head><meta charset="utf-8"><title>{html.escape(kopf["titel"])}</title><style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: {schrift}; font-size: 10pt; color: #1a1a1a; }}
.seite {{ position: relative; width: 210mm; min-height: 297mm; padding: 18mm 20mm 32mm 25mm; }}
.kopf {{ display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 2px solid {farbe}; padding-bottom: 4mm; }}
.firma {{ font-size: 15pt; font-weight: bold; color: {farbe}; }}
.unter {{ font-size: 8.5pt; color: #555; margin-top: 1mm; }}
.logo {{ width: 16mm; height: 16mm; border-radius: 3mm; background: {farbe}; color: #fff; font-size: 22pt; font-weight: bold; display: flex; align-items: center; justify-content: center; }}
.fenster {{ position: absolute; top: 45mm; left: 25mm; width: 85mm; }}
.absz {{ font-size: 6.5pt; white-space: nowrap; overflow: hidden; color: #555; border-bottom: 0.3pt solid #999; padding-bottom: 1mm; margin-bottom: 2mm; }}
.info {{ position: absolute; top: 50mm; right: 20mm; width: 60mm; font-size: 9pt; text-align: right; color: #333; }}
.inhalt {{ margin-top: 72mm; line-height: 1.45; }}
.inhalt h1, .inhalt h2 {{ font-size: 11pt; }}
.inhalt table {{ border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 9pt; }}
.inhalt th, .inhalt td {{ border-bottom: 0.4pt solid #bbb; padding: 1.5mm 2mm; text-align: left; vertical-align: top; }}
.inhalt th {{ background: #f2f2f2; }}
.inhalt td:last-child, .inhalt th:last-child {{ text-align: right; white-space: nowrap; }}
.fuss {{ position: absolute; bottom: 10mm; left: 25mm; right: 20mm; border-top: 0.5pt solid {farbe}; padding-top: 2mm; font-size: 7pt; color: #555; display: flex; justify-content: space-between; gap: 6mm; }}
</style></head><body><div class="seite">
<div class="kopf"><div><div class="firma">{html.escape(o['name'])}</div><div class="unter">{html.escape(o.get('beschreibung', ''))}</div></div>{logo_html}</div>
<div class="fenster"><div class="absz">{html.escape(zeile)}</div>
{html.escape(p['name'])}<br>{html.escape(p['strasse'])} {html.escape(p['hausnummer'])}<br>{html.escape(p['plz'])} {html.escape(p['ort'])}</div>
<div class="info">{html.escape(o['ort'])}, {datum_de(kopf['datum'], kopf.get('sprache', 'de'))}</div>
<div class="inhalt">{rumpf}</div>
<div class="fuss"><div>{'<br>'.join(map(html.escape, fuss))}</div><div>{'<br>'.join(map(html.escape, kontakt))}</div><div>{'<br>'.join(map(html.escape, bank))}</div></div>
</div></body></html>"""


def scan_jpeg(png, saat, schlecht=False):
    """Eine Seite wie gescannt (JPEG); als_scan bzw. als_scan_seiten machen daraus ein PDF."""
    r = random.Random(saat)
    bild = Image.open(io.BytesIO(png)).convert('L')
    # Papier leicht grau, Schrift nicht ganz schwarz
    bild = bild.point(lambda v: int(30 + v * 0.86))
    winkel = r.uniform(1.6, 2.8) * r.choice([-1, 1]) if schlecht else r.uniform(-1.2, 1.2)
    bild = bild.rotate(winkel, resample=Image.BICUBIC, expand=False, fillcolor=250)
    # Rauschen: einzelne dunkle und helle Punkte
    rausch = Image.effect_noise(bild.size, 60 if schlecht else 40)
    bild = Image.blend(bild, rausch, 0.13 if schlecht else 0.07)
    if schlecht:
        # wie ein Fax oder ein alter Kopierer: grob abgetastet, hart, Streifen
        w, h = bild.size
        bild = bild.resize((int(w * 0.45), int(h * 0.45)), Image.BILINEAR).resize((w, h), Image.NEAREST)
        bild = bild.point(lambda v: 0 if v < 120 else (255 if v > 190 else v))
        zeichne = ImageDraw.Draw(bild)
        for _ in range(3):
            y = r.randint(0, h - 1)
            zeichne.line([(0, y), (w, y)], fill=r.randint(150, 200), width=r.randint(1, 3))
    bild = bild.filter(ImageFilter.GaussianBlur(0.9 if schlecht else 0.5))
    puffer = io.BytesIO()
    bild.save(puffer, format='JPEG', quality=45 if schlecht else 70, dpi=(150, 150) if schlecht else (200, 200))
    return puffer.getvalue()


def als_scan(png, saat, schlecht=False):
    return als_scan_seiten([png], saat, schlecht)


def als_scan_seiten(pngs, saat, schlecht=False):
    """Mehrseitiger Scan: jede Seite eigens verrauscht und gedreht."""
    a4 = (img2pdf.mm_to_pt(210), img2pdf.mm_to_pt(297))
    seiten = [scan_jpeg(b, saat if n == 0 else f'{saat}-{n}', schlecht) for n, b in enumerate(pngs)]   # Seite 1 wie bisher
    return img2pdf.convert(seiten, layout_fun=img2pdf.get_layout_fun(a4))



def qr_svg(text):
    """QR-Code als eingebettetes Bild (segno, PNG als data-URI – skaliert ohne Abschneiden)."""
    import base64
    import segno
    puffer = io.BytesIO()
    segno.make(text, error='m').save(puffer, kind='png', scale=8, border=2)
    return f'<img alt="QR" src="data:image/png;base64,{base64.b64encode(puffer.getvalue()).decode()}">'


def zb1_html(kopf):
    """layout: zb1 – Zulassungsbescheinigung Teil I (Fahrzeugschein) im amtlichen Raster: links Halter, Kennzeichen und
    „Nächste HU (Monat und Jahr)“, rechts zwei Spalten mit den Feldkürzeln (B, 2.1, E, D.1 …) klein vor dem Wert, unten
    Feld 22. Angaben im Block zb1: Schlüssel = Feldkürzel. Anlass: Erkennung strukturierter Formulare über die Kürzel."""
    e = html.escape
    z = {str(k): ('' if v is None else str(v)) for k, v in (kopf.get('zb1') or {}).items()}
    g = lambda k: e(z.get(k, ''))
    def zeile(*zellen):   # zellen: (kürzel, breite in %)
        return '<div class="z">' + ''.join(f'<div class="c" style="width:{w}%"><span class="k">{"" if k in ("D.2b", "D.2c", "5b") else e(k)}</span><span class="v">{g(k)}</span></div>' for k, w in zellen) + '</div>'
    mitte = ''.join([
        zeile(('B', 46), ('2.1', 22), ('2.2', 32)), zeile(('J', 60), ('4', 40)), zeile(('E', 78), ('3', 22)),
        zeile(('D.1', 100)), zeile(('D.2', 100)), zeile(('D.2b', 100)), zeile(('D.2c', 100)), zeile(('D.3', 100)),
        zeile(('2', 100)), zeile(('5', 100)), zeile(('5b', 100)), zeile(('V.9', 100)), zeile(('14', 100)),
        zeile(('P.3', 100)), zeile(('10', 40), ('14.1', 30), ('P.1', 30))])
    rechts = ''.join([
        zeile(('L', 25), ('9', 20), ('P.2/P.4', 35), ('T', 20)), zeile(('18', 55), ('19', 45)), zeile(('20', 55), ('G', 45)),
        zeile(('12', 40), ('13', 35), ('Q', 25)), zeile(('V.7', 34), ('F.1', 33), ('F.2', 33)),
        zeile(('7.1', 34), ('7.2', 33), ('7.3', 33)), zeile(('8.1', 34), ('8.2', 33), ('8.3', 33)),
        zeile(('U.1', 34), ('U.2', 33), ('U.3', 33)), zeile(('O.1', 34), ('O.2', 33), ('S.1', 17), ('S.2', 16)),
        zeile(('15.1', 100)), zeile(('15.2', 100)), zeile(('15.3', 100)), zeile(('R', 60), ('11', 40)),
        zeile(('K', 100)), zeile(('6', 50), ('17', 15), ('16', 35)), zeile(('21', 100))])
    stempel = ''.join(f'<div class="st" style="left:{5 + (i % 3) * 31 + (i // 3) * 4}%;top:{14 + (i // 3) * 40 + (i % 2) * 6}%;transform:rotate({(-7, 5, -3, 8, -5)[i % 5]}deg){';border:0;font:italic 15pt cursive;color:#1b2f6b' if '(handschr.)' in t else ''}">{e(t.replace(' (handschr.)', ''))}</div>'
                      for i, t in enumerate(kopf.get('zb1_stempel') or []))
    rueck = (f'<div class="rueck"><div class="kopf">Raum für weitere amtlich zugelassene Eintragungen</div>{stempel}</div>'
             if kopf.get('zb1_stempel') else '')
    links = f"""<div class="links"><div class="titel">Zulassungsbescheinigung Teil I</div><div class="klein" style="text-align:center">(Fahrzeugschein)</div>
<div class="nr"><span class="klein">Nr.</span> <b>{e(kopf.get('zb1_nr', ''))}</b></div>
<div class="eu"><span>Europäische<br>Gemeinschaft</span><span class="d">D</span><span>Bundesrepublik<br>Deutschland</span></div>
<div class="sprachen">Permiso de circulación. Parte I / Osvědčení o registraci – Část I / Registreringsattest. Del I / Registration certificate. Part I / Certificat d’immatriculation. Partie I / Carta di circolazione. Parte I / Kentekenbewijs. Deel I / Dowód Rejestracyjny. Część I</div>
<div class="lab">A Amtliches Kennzeichen</div><div class="kz">{g('A')}</div>
<div class="lab">C.1.1 Name oder Firmenname</div><div class="wert">{g('C.1.1')}</div>
<div class="lab">C.1.2 Vorname(n)</div><div class="wert">{g('C.1.2')}</div>
<div class="lab">C.1.3 Anschrift</div><div class="wert">{g('C.1.3a')}<br>{g('C.1.3b')}</div>
<div class="hu"><span class="lab">X Nächste HU<br>(Monat und Jahr):</span> <span class="wert">{g('X')}</span></div>
<div class="ort"><span class="wert">{g('ort')}</span> <span class="lab">I Datum:</span> <span class="wert">{g('I')}</span></div>
<div class="lab" style="margin-top:2mm">C.4c Der Inhaber der Zulassungsbescheinigung wird nicht als Eigentümer des Fahrzeugs ausgewiesen.</div></div>"""
    stil = """
@page { size: A4; margin: 0; }
body { margin: 0; background: #fff; font-family: 'Liberation Sans', 'DejaVu Sans', sans-serif; }
.zb { position: relative; width: 297mm; height: 150mm; margin: 4mm; box-sizing: border-box; border: 0.4mm solid #9cc28c;
  background: repeating-linear-gradient(35deg, #f3f8ec 0 1.2mm, #eaf3e0 1.2mm 1.6mm), #f3f8ec; color: #222; overflow: hidden;
  transform: scale(0.66); transform-origin: 0 0; }
.zb::after { content: ''; position: absolute; inset: 0; background: repeating-radial-gradient(circle at 70% 40%, rgba(230,160,140,.10) 0 .6mm, transparent .6mm 2.4mm); pointer-events: none; }
.links { position: absolute; left: 0; top: 0; width: 84mm; height: 100%; padding: 4mm 4mm; box-sizing: border-box; border-right: 0.4mm solid #9cc28c; }
.titel { color: #6aa84f; font-weight: bold; font-size: 16pt; }
.klein, .sprachen { color: #6aa84f; font-size: 6pt; }
.sprachen { text-align: center; margin: 2mm 0; line-height: 1.25; }
.nr b { font-size: 13pt; color: #333; } .eu { display: flex; align-items: center; justify-content: center; gap: 3mm; color: #6aa84f; font-weight: bold; font-size: 9pt; margin-top: 2mm; }
.eu .d { border: 0.5mm solid #6aa84f; border-radius: 50%; width: 13mm; height: 8mm; text-align: center; line-height: 8mm; font-size: 14pt; font-weight: normal; }
.lab { color: #4f8a3a; font-size: 6.5pt; } .wert { font-size: 13pt; color: #333; margin: 0.5mm 0 2mm 3mm; }
.kz { border: 0.4mm solid #6aa84f; font-size: 17pt; font-weight: bold; padding: 1mm 6mm; margin: 0.5mm 0 2mm; color: #333; }
.hu { margin-top: 2mm; } .hu .wert, .ort .wert { display: inline-block; margin: 0 2mm; }
.mitte { position: absolute; left: 86mm; top: 7mm; width: 102mm; } .rechts { position: absolute; left: 190mm; top: 7mm; width: 106mm; }
.z { display: flex; border-bottom: 0.3mm solid #8dbb7a; height: 6.6mm; } .c { position: relative; border-left: 0.3mm solid #8dbb7a; box-sizing: border-box; overflow: hidden; white-space: nowrap; }
.k { position: absolute; left: 0.6mm; top: 0.4mm; font-size: 5pt; color: #4f8a3a; } .v { position: absolute; left: 6mm; bottom: 0.6mm; font-size: 11.5pt; color: #333; letter-spacing: 0.1mm; }
.f22 { position: absolute; left: 86mm; right: 1mm; top: 113mm; } .f22 .v { font-size: 10.5pt; position: static; padding-left: 6mm; white-space: normal; display: block; line-height: 1.5; }
.rueck { position: relative; width: 297mm; height: 150mm; margin: 4mm; border: 0.4mm solid #9cc28c; background: #f3f8ec; transform: scale(0.66); transform-origin: 0 0; }
.rueck .kopf { color: #4f8a3a; font-size: 7pt; padding: 3mm; }
.st { position: absolute; border: 0.7mm solid #3a5fa0; color: #3a5fa0; border-radius: 3mm; padding: 2mm 4mm; font: bold 12pt sans-serif; text-align: center; opacity: .85; }
"""
    f22 = f'<div class="f22"><div class="c" style="border-left:0"><span class="k">22</span><span class="v">{g("22")}</span></div></div>'
    rumpf = f'<div class="zb">{links}<div class="mitte">{mitte}</div><div class="rechts">{rechts}</div>{f22}</div>'
    if kopf.get('zb1_seite') == 'rueck':
        rumpf = rueck.replace('class="rueck"', 'class="zb rueck"')
    return f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{e(kopf["titel"])}</title><style>{stil}</style></head><body><div class="seite">{rumpf}</div></body></html>'


def hu_html(kopf):
    """layout: hu-bericht – Prüfbericht zur Hauptuntersuchung wie von Prüforganisationen gedruckt (Anlass: dms #1713,
    #1714, registry#277/#278): Wasserzeichen aus dem Namen der Prüfstelle, zweispaltiger Kopf mit Fahrzeugdaten,
    Überschrift erst in der Seitenmitte, „nächste HU fällig <Monat Jahr>“, „(4) km-St.“, optional QR-Code mit dem
    Link zum digitalen Bericht, Seite 2 mit Erläuterungen (dort „geringe Mängel“ als Bedingung)."""
    o, p, h = ORGS[kopf['absender']], PERS[kopf['empfaenger']], kopf['hu']
    e = html.escape
    if h.get('vorlage') == 'b':
        return hu_html_b(kopf, o, p, h)
    if h.get('vorlage') == 'c':
        return hu_html_c(kopf, o, p, h)
    kurz = h.get('wasserzeichen', o['name'].split(',')[0].upper())
    zeichen = ''.join(f'<span>{e(kurz)}</span>' for _ in range(160))
    datum = datum_de(kopf['datum'])
    fz = [('(1)FIN', h['fin']), ('(2)Kennz.', h['kennzeichen']), ('(3)Prüfort', f"{o['plz']} {o['ort']}"),
          ('', f"{o['strasse']} {o['hausnummer']}, {datum}"), ('(4)km-St.', h['km']), ('(5)Fz-Kl.', h['klasse']),
          ('Herst.', h['hersteller']), ('Typ', h['typ']), ('EZ', h['ez']), ('Dat.letzt.HU', h.get('letzte_hu', '–')),
          ('Werkstatt-Nr.', h.get('werkstatt', '–')), ('Prüfort-Nr.', h.get('pruefort_nr', '–'))]
    fz_html = ''.join(f'<tr><td>{e(a)}</td><td>{e(str(b))}</td></tr>' for a, b in fz)
    maengel = h.get('maengel') or []
    qr = ''
    if h.get('qr'):
        qr = (f'<div class="qr">{qr_svg(h["qr"])}<div>Zugriff auf den digitalen<br>Untersuchungsbericht beim<br>'
              f'Kraftfahrt-Bundesamt.<br>DUB Such-ID: {e(h["such_id"])}</div></div>')
    ergebnis_satz = ('ohne festgestellte Mängel' if not maengel else h.get('ergebnis_text', 'mit geringen Mängeln'))
    stil = f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans Mono', 'Courier New', monospace; font-size: 9pt; color: #111; }}
.seite {{ position: relative; width: 210mm; height: 297mm; padding: 14mm 16mm; overflow: hidden; page-break-after: always; background: #f4f8f2; }}
.wz {{ position: absolute; inset: 0; display: flex; flex-wrap: wrap; gap: 4mm 9mm; padding: 6mm; color: #d6e6d4; font: bold 9pt sans-serif; z-index: 0; }}
.inh {{ position: relative; z-index: 1; }}
.kopf {{ display: flex; justify-content: space-between; }}
.marke {{ font: bold 20pt sans-serif; color: {(o.get('stil') or {}).get('farbe', '#1D6B3A')}; text-align: right; }}
.zwei {{ display: flex; justify-content: space-between; margin-top: 8mm; }}
table.fz td {{ padding: 0 2mm 0 0; vertical-align: top; }}
table.fz td:first-child {{ font-size: 7pt; color: #444; }}
.mitte {{ display: flex; justify-content: space-between; margin-top: 10mm; gap: 8mm; }}
.mitte > div {{ width: 50%; }}
.gross {{ font-size: 13pt; font-weight: bold; }}
.qr {{ display: flex; gap: 3mm; align-items: center; margin-top: 6mm; font-size: 8pt; }}
.qr img {{ width: 26mm; height: 26mm; image-rendering: pixelated; }}
.klein {{ font: 7.6pt/1.35 sans-serif; text-align: justify; }}
table.erl td {{ border: 0.4pt solid #888; padding: 2mm; vertical-align: top; font: 7.6pt/1.35 sans-serif; }}
"""
    seite1 = f"""<div class="seite"><div class="wz">{zeichen}</div><div class="inh">
<div class="kopf"><div>Amtlich anerkannte Überwachungsorganisation<br>{e(o['name'])}<br>{e(o['strasse'])} {e(o['hausnummer'])}, {e(o['plz'])} {e(o['ort'])}<br>Tel.: {e(o.get('telefon', ''))}</div>
<div class="marke">{e(kurz)}<div style="font-size:9pt;color:#111">{e(h['kontrollnr'])}</div></div></div>
<div class="zwei"><div style="margin-top:22mm">{e(p['name'])}<br>{e(p['strasse'])} {e(p['hausnummer'])}<br>{e(p['plz'])} {e(p['ort'])}</div>
<table class="fz">{fz_html}</table></div>
<div class="mitte"><div>Hauptuntersuchung gemäß § 29 StVZO<br><span style="font-size:7pt">Prüfbescheinigung nach Richtlinie 2014/45/EU<br>Roadworthiness Certificate according to 2014/45/EU</span><br>
Berichts-Nr. {e(h['bericht_nr'])}<br>vom {datum}, {e(h.get('uhrzeit', '10:42'))}<br>HU-Prüfziff. {e(h['pruefziffer'])}<br>Seite 1 von 2</div>
<div>Ergebnis:<br>{e(ergebnis_satz)}<br><span class="gross">D {e(h['kennzeichen'])}</span><br>nächste HU fällig {e(h['naechste_text'])}</div></div>
<div class="mitte"><div>Sehr geehrte Kundin, sehr geehrter Kunde,<br><br>(7) Ihr Fahrzeug ist {e(ergebnis_satz)}.
{'' if maengel else 'Eine Wiedervorführung ist nicht erforderlich.'} Die Plakette wurde zugeteilt und angebracht.<br>
(8) Die nächste Hauptuntersuchung ist fällig im {e(h['naechste_text'])}.<br><br>(9) {e(o['name'].split(',')[0])}<br>Ihr Prüfingenieur</div>
<div>Hinweise:<br>{'<br>'.join('-' + e(x) for x in (maengel or h.get('hinweise', ['Bremswirkung (Betriebsbremse) (Prüfungsfahrt) in Ordnung'])))}<br>*****{qr}</div></div>
<p style="margin-top:12mm">Wir wünschen Ihnen eine gute Fahrt.</p></div></div>"""
    seite2 = f"""<div class="seite"><div class="wz">{zeichen}</div><div class="inh"><p class="gross">Erläuterungen zum Untersuchungsbericht</p>
<table class="erl"><tr><td style="width:28%">Umfang der Untersuchung</td><td>Die Hauptuntersuchung umfasst die Prüfung der Vorschriftsmäßigkeit und Verkehrssicherheit des Fahrzeugs nach § 29 StVZO und Anlage VIII. Die Untersuchung erfolgt als zerlegungsfreie Sicht-, Wirkungs- und Funktionsprüfung.</td></tr>
<tr><td>Mängelbeseitigung und Nachprüfung</td><td>Weist das Prüfungsergebnis geringe Mängel (GM) aus, sind diese unverzüglich, spätestens jedoch innerhalb eines Monats beheben zu lassen. Werden erhebliche Mängel (EM) oder gefährliche Mängel (VM) festgestellt, sind auch diese unverzüglich beheben zu lassen, und das Fahrzeug ist zur Nachprüfung spätestens bis zum Ablauf von einem Monat nach dem Tag der HU wieder vorzuführen. Wurde das Fahrzeug als verkehrsunsicher (VU) eingestuft, darf es nicht mehr am öffentlichen Straßenverkehr teilnehmen.</td></tr>
<tr><td>Prüfplakette</td><td>Die Prüfplakette zeigt Monat und Jahr der nächsten Hauptuntersuchung. Die Frist endet mit Ablauf des angegebenen Monats.</td></tr>
<tr><td>Digitaler Untersuchungsbericht</td><td>Für Untersuchungen ab dem 25.11.2025 können die Daten beim Kraftfahrt-Bundesamt abgerufen werden; die Zugangsdaten stehen auf Seite 1, sofern ein QR-Code angebracht ist.</td></tr></table>
<p class="klein" style="margin-top:8mm">{e(o['name'])} · {e(o['strasse'])} {e(o['hausnummer'])} · {e(o['plz'])} {e(o['ort'])} · {e(o.get('email', ''))}</p></div></div>"""
    return f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{e(kopf["titel"])}</title><style>{stil}</style></head><body>{seite1}{seite2}</body></html>'


def hu_html_b(kopf, o, p, h):
    """Zweite Vorlage für HU-Berichte (hu.vorlage: b), im Aufbau großer Prüfgesellschaften: QR-Code oben links mit
    Bericht-Nr., Org.Code und DUBSuchID im Klartext daneben, Union Codes (1)–(10) rechts, Ergebnis und nächste HU in
    einer Leiste, Gebühren mit „Dies ist keine Rechnung“, auf Seite 2 ein zweiter QR-Code (Datenschutz-Link)."""
    e = html.escape
    farbe = (o.get('stil') or {}).get('farbe', '#1D3F8B')
    datum = datum_de(kopf['datum'])
    rechts = [('(1)Fz-Id.Nr.:', h['fin']), ('(2)Amtl. Kennz.:', f"{h['kennzeichen']}   (D)"),
              ('(3) Ausstellungsdatum:', f"{datum} {h.get('uhrzeit', '10:42')} Uhr"), ('Prüfort:', f"{o['plz']} {o['ort']}"),
              ('(4) km-Stand:', h['km']), ('(5) Klasse:', h['klasse']), ('Hersteller:', h['hersteller']), ('Typ:', h['typ']),
              ('Letzte HU:', h.get('letzte_hu', '–')), ('EZ:', h['ez'])]
    rechts_html = ''.join(f'<tr><td>{e(a)}</td><td><b>{e(str(b))}</b></td></tr>' for a, b in rechts)
    qr1 = qr_svg(h['qr']) if h.get('qr') else ''
    gebuehren = ''.join(f'<tr><td>{e(" – ".join(g[:-1]))}</td><td style="text-align:right">{e(g[-1])}</td></tr>'
                        for g in h.get('gebuehren', []))   # [Bezeichnung …, Betrag]
    stil = f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans', 'Liberation Sans', sans-serif; font-size: 8.6pt; color: #111; }}
.seite {{ position: relative; width: 210mm; height: 297mm; padding: 14mm 14mm 14mm 20mm; overflow: hidden; page-break-after: always; }}
.rand {{ position: absolute; left: 0; top: 0; bottom: 0; width: 9mm; background: #dfe6f3; }}
.logo {{ position: absolute; right: 14mm; top: 10mm; width: 22mm; height: 22mm; border-radius: 50%; background: {farbe}; color: #fff; font: bold 13pt sans-serif; display: flex; align-items: center; justify-content: center; }}
.zwei {{ display: flex; justify-content: space-between; gap: 6mm; }}
.qrz {{ display: flex; gap: 3mm; align-items: center; margin-top: 2mm; }}
.qrz img {{ width: 25mm; height: 25mm; image-rendering: pixelated; }}
table.r td {{ padding: 0.3mm 2mm 0.3mm 0; vertical-align: top; }}
.leiste {{ display: flex; justify-content: space-between; border-top: 1.2pt solid #111; border-bottom: 1.2pt solid #111; padding: 2mm 0; margin-top: 4mm; font-size: 10pt; }}
table.g {{ width: 100%; border-collapse: collapse; margin-top: 4mm; }}
table.g td {{ padding: 0.8mm 0; border-bottom: 0.3pt solid #999; }}
.fuss {{ position: absolute; bottom: 12mm; left: 20mm; right: 14mm; text-align: center; font-size: 8pt; }}
"""
    seite1 = f"""<div class="seite"><div class="rand"></div><div class="logo">{e(h.get('wasserzeichen', 'P'))}</div>
{'<div style="position:absolute;top:10mm;left:90mm;font-weight:bold">ZWEITSCHRIFT</div>' if h.get('zweitschrift') else ''}
<div class="zwei" style="margin-top:6mm"><div style="width:48%">{e(o['name'])}<br>{e(o['strasse'])} {e(o['hausnummer'])}<br>DE {e(o['plz'])} {e(o['ort'])}<br>Telefon {e(o.get('telefon', ''))}
<div style="font-size:11pt;margin-top:2mm"><b>Bericht-Nr.: {e(h['bericht_nr'])}</b></div>
<div class="qrz">{qr1}<div>Ihr QR-Code zum digitalen Prüfbericht<br>iKFZ-Prüfz.: {e(h['pruefziffer'])}<br>Org.Code: {e(h['org_code'])}<br>DUBSuchID: {e(h.get('such_id', ''))}</div></div>
<div style="margin-top:12mm"><b>{e(p['name'].upper())}</b><br>{e(p['strasse'])} {e(p['hausnummer'])}<br>{e(p['plz'])} {e(p['ort'])}</div></div>
<div style="width:50%;margin-top:12mm"><table class="r">{rechts_html}</table><div style="text-align:right">Seite 1 von {h.get('seiten', 2)}</div></div></div>
<div style="margin-top:14mm;text-align:right;font-size:8pt">Prüfbescheinigung nach Richtlinie 2014/45/EU<br>Roadworthiness certificate according to Directive 2014/45/EU</div>
<div style="font-size:12pt"><b>Hauptuntersuchung § 29 StVZO</b></div>
<div class="leiste"><div>(7) Ergebnis:<br><b>{e(h.get('ergebnis_text', 'ohne festgestellte Mängel'))}</b></div><div>(8) Nächste HU<br><b>{e(h['naechste_text'])}</b></div><div>Prüfplakette<br><b>zugeteilt</b></div></div>
<p>Sehr geehrte Kundin, sehr geehrter Kunde,<br>es bestehen keine Bedenken gegen die Vorschriftsmäßigkeit Ihres Fahrzeuges.</p>
<p>Die Plakette wurde zugeteilt.<br>Das Fahrzeug ist im {e(h['naechste_text'])} zur nächsten Hauptuntersuchung vorzuführen.</p>
<p>(9) Es betreute Sie {e(h.get('pruefer', 'Herr Prüfer'))} ({e(o['name'].split(',')[0])})</p>
<p style="margin-top:6mm">(10) Hinweise:<br>{'<br>'.join('- ' + e(x) for x in h.get('hinweise', []))}</p>
<table class="g"><tr><td><b>Gebühr</b></td><td style="text-align:right"><b>Brutto</b></td></tr>{gebuehren}
<tr><td>Leistungsdatum: {datum} · USt-IdNr.: {e(o.get('ustid', ''))}</td><td style="text-align:right"><b>Gesamt: {e(h.get('gesamt', ''))}</b></td></tr></table>
<p style="font-size:8pt">Dies ist keine Rechnung und berechtigt nicht zum Vorsteuerabzug.</p>
<div class="fuss">Ihre Technische Prüfstelle für den Kfz-Verkehr – {e(o['name'].split(',')[0])}</div></div>"""
    seite2 = f"""<div class="seite"><div class="rand"></div><div class="logo">{e(h.get('wasserzeichen', 'P'))}</div>
<div style="margin-top:6mm"><b>Bericht-Nr.: {e(h['bericht_nr'])}</b> · (2) Amtl. Kennz.: {e(h['kennzeichen'])} · Seite 2 von 2</div>
<p style="margin-top:10mm"><b>Angaben zur Untersuchung</b><br>{e(h.get('seite2', 'Anhänger ohne eigenen Antrieb – keine Untersuchung des Abgasverhaltens.'))}</p>
<p><b>Gesamtergebnis der Untersuchung</b> &nbsp; i.O.</p>
<div class="qrz" style="margin-top:20mm">{qr_svg(h.get('qr_datenschutz', 'https://www.example.org/datenschutz'))}<div>Hinweise zu unseren Untersuchungen sowie Informationen zum Datenschutz finden Sie unter<br>{e(h.get('qr_datenschutz', ''))}</div></div>
<div class="fuss">Ihre Technische Prüfstelle für den Kfz-Verkehr – {e(o['name'].split(',')[0])}</div></div>"""
    if h.get('seiten', 2) == 1:
        seite2 = ''
    return f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{e(kopf["titel"])}</title><style>{stil}</style></head><body>{seite1}{seite2}</body></html>'


def hu_html_c(kopf, o, p, h):
    """Dritte Vorlage (hu.vorlage: c), im Aufbau norddeutscher Prüfgesellschaften: farbiger Kopf links, Kasten
    „KBA Abrufdaten zum digitalen Untersuchungsbericht“ mit QR-Code und beschrifteten Zugangsdaten, Union Codes mit
    Doppelpunkt, „(8) Nächste HU / Plakette : Mai 2028 / ja“, Mängelliste (6) mit Einstufung und „*) behoben“,
    Berechnung mit MwSt, Legende „GM = Geringe Mängel …“ in der Fußzeile, Plakettenaufkleber. Mit
    art: gap wird es das Blatt „Gasanlagenprüfung … in Verbindung mit einer Hauptuntersuchung“."""
    e = html.escape
    farbe = (o.get('stil') or {}).get('farbe', '#0A5CA8')
    datum = datum_de(kopf['datum'])
    gap = h.get('art') == 'gap'
    zeilen = [('Prüfziffer iKFZ', h['pruefziffer'], False), ('(1) Fz-Ident.-Nr.', h['fin'], True),
              ('(2) Amtl. Kennz.', f"D {h['kennzeichen']}", True), ('(3) Datum / Ende der HU', f"{datum}, {h.get('uhrzeit', '10:54')} Uhr", False),
              ('(4) km-Stand', h['km'], False), ('(5) Fz-Art / Typ / Var / Ver / Ausf', h['typ'], False)]
    if not gap:
        zeilen += [('(7) Ergebnis', h.get('ergebnis_text', 'Ohne erkennbare Mängel'), True),
                   ('(8) Nächste HU / Plakette', f"{h['naechste_text']} / ja", True)]
    else:
        zeilen += [('(7) Ergebnis', h.get('ergebnis_text', 'Ohne erkennbare Mängel'), True),
                   ('(8) Nächste Prüfung', h['naechste_text'], True)]
    zeilen += [('Fz-Hersteller', h['hersteller'], False), ('Erstzulassung / zGM', h['ez'], False),
               ('Letzte HU', h.get('letzte_hu', ''), False), ('Auftrags-Nr./Intern', '', False)]
    z_html = ''.join(f'<tr><td{" class=f" if f else ""}>{e(a)}</td><td>:</td><td{" class=f" if f else ""}>{e(str(b))}</td></tr>' for a, b, f in zeilen)
    kasten = ''
    if h.get('qr'):
        kasten = (f'<div class="kasten"><div>{qr_svg(h["qr"])}</div><div><b>KBA Abrufdaten zum digitalen Untersuchungsbericht (DUB)</b><br>'
                  f'abrufbar unter: <b>https://www.kba-online.de/dub/</b><table class="k"><tr><td>DUBSuchID</td><td>: {e(h["such_id"])}</td></tr>'
                  f'<tr><td>PrüfberichtsNummer</td><td>: {e(h["bericht_nr"])}</td></tr><tr><td>Überwachungsinstitution</td><td>: {e(h["org_code"])}</td></tr></table></div></div>')
    maengel = ''.join(f'<tr><td>{e(m[0])}</td><td>{e(m[1])}</td><td style="text-align:right">{e(m[2])}</td></tr>' for m in h.get('maengel_liste', []))
    maengel_html = (f'<p>an Ihrem Fahrzeug wurden folgende Mängel festgestellt:</p><b>(6)</b><table class="m">{maengel}</table>'
                    if maengel else '<p>an Ihrem Fahrzeug wurden zum Prüfzeitpunkt keine Mängel festgestellt.</p>')
    if h.get('behoben'):
        maengel_html += '<p>Die mit * gekennzeichneten Mängel waren zum oben angegebenen Zeitpunkt behoben. Ihr Fahrzeug wurde für vorschriftsmäßig und verkehrssicher befunden. Die Prüfplakette wurde am Fahrzeug angebracht.</p>'
    titel = ('Gasanlagenprüfung eines Kfz mit Gasantrieb in Verbindung mit einer Hauptuntersuchung' if gap
             else 'Hauptuntersuchung gemäß § 29 StVZO mit einer Abgasuntersuchung - Ottomotor')
    berechnung = ''.join(f'<tr><td>{e(a)}</td><td style="text-align:right">{e(b)}</td></tr>' for a, b in h.get('berechnung', []))
    stil = f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans', 'Liberation Sans', sans-serif; font-size: 8.6pt; color: #111; }}
.seite {{ position: relative; width: 210mm; height: 297mm; padding: 0 12mm 12mm 14mm; overflow: hidden; }}
.band {{ position: absolute; left: 14mm; top: 0; width: 62mm; height: 26mm; background: {farbe}; color: #fff; font: bold 20pt sans-serif; display: flex; align-items: flex-end; padding: 0 0 3mm 4mm; }}
.kasten {{ position: absolute; left: 82mm; top: 6mm; right: 12mm; border: 0.8pt solid #333; padding: 2mm; display: flex; gap: 4mm; font-size: 8pt; }}
.kasten img {{ width: 24mm; height: 24mm; image-rendering: pixelated; }}
table.k td {{ padding: 0 2mm 0 0; }}
.links {{ position: absolute; left: 14mm; top: 34mm; width: 62mm; font-size: 8pt; line-height: 1.35; }}
.rechts {{ position: absolute; left: 82mm; top: 38mm; right: 12mm; }}
.rechts td {{ padding: 0.3mm 2mm 0.3mm 0; vertical-align: top; }}
.rechts td.f {{ font-weight: bold; font-size: 10pt; }}
.haupt {{ position: absolute; left: 14mm; right: 12mm; top: 112mm; }}
.titel {{ font-weight: bold; font-size: 10.5pt; border-bottom: 0.8pt solid #111; padding-bottom: 1mm; }}
table.m td {{ padding: 0.5mm 4mm 0.5mm 0; }}
table.b {{ width: 100%; border-collapse: collapse; margin-top: 4mm; }}
table.b td {{ padding: 0.5mm 0; }}
.plakette {{ position: absolute; left: 14mm; top: 84mm; border: 0.8pt solid {farbe}; padding: 1mm 2mm; text-align: center; font-size: 7pt; }}
.plakette b {{ display: block; font: bold 12pt serif; color: #1a3a8a; }}
.fuss {{ position: absolute; left: 14mm; right: 12mm; bottom: 10mm; font-size: 6.6pt; color: #333; display: flex; justify-content: space-between; gap: 4mm; border-top: 0.4pt solid #999; padding-top: 2mm; }}
"""
    seite = f"""<div class="seite"><div class="band">{e(h.get('wasserzeichen', 'FPN'))}</div>{kasten}
<div class="links"><b>(9) {e(o['name'])}</b><br>Überwachungsorganisation<br>{e(o['strasse'])} {e(o['hausnummer'])}, {e(o['plz'])} {e(o['ort'])}<br><br>
(3) Prüfort: {e(o['name'].split(',')[0])}<br>{e(h.get('pruefort', o['ort']))}<br><br>Halter: {e(p['name'])}<br>{e(p['strasse'])} {e(p['hausnummer'])}<br>{e(p['plz'])} {e(p['ort'])}</div>
<div class="rechts"><table>{z_html}</table></div>
<div class="haupt"><div class="titel">{e(titel)}</div><div style="font-size:8pt">Prüfbescheinigung nach Richtlinie 2014/45/EU - Roadworthiness certificate according to Directive 2014/45/EU</div>
<p style="font-size:9.5pt">Sehr geehrte Kundin, sehr geehrter Kunde,</p>{'<p>wir haben für Sie die oben angegebene Untersuchung durchgeführt.</p>' if gap else maengel_html}
{'<p><b>(10)</b> Ergänzende Hinweise:<br>' + '<br>'.join('- ' + e(x) for x in h.get('hinweise', [])) + '</p>' if h.get('hinweise') else ''}
<p>Wir wünschen Ihnen eine gute Fahrt!</p><p>(9) Ihr Sachverständiger: {e(h.get('pruefer', ''))}</p>
<p style="margin-top:6mm">Berechnung (EUR):</p><table class="b">{berechnung}</table>
<p style="font-size:7.6pt">{e(h.get('beleg_hinweis', ''))}</p></div>
{'' if gap else f'<div class="plakette">{e(h.get("wasserzeichen", "FPN"))}<br>Nächste HU:<b>{e(h["plakette"])}</b></div>'}
<div class="fuss"><div>Blatt 1 von 1<br>{e(o['name'])} · {e(o['strasse'])} {e(o['hausnummer'])} · {e(o['plz'])} {e(o['ort'])}</div>
<div>{'' if gap else '¹⁾ GM = Geringe Mängel · EM = Erhebliche Mängel<br>VM = Gefährliche Mängel · VU = verkehrsunsicher'}</div>
<div>USt-IdNr.: {e(o.get('ustid', ''))}<br>IBAN-Code: {e(o.get('iban', ''))}</div></div></div>"""
    return f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{e(kopf["titel"])}</title><style>{stil}</style></head><body>{seite}</body></html>'


def als_foto(png, saat, teilweise=False):
    """Handyfoto: Blatt auf einem Untergrund, perspektivisch verzerrt, ungleich ausgeleuchtet, als JPEG."""
    r = random.Random(saat)
    blatt = Image.open(io.BytesIO(png)).convert('RGB')
    w, h = blatt.size
    if teilweise:
        blatt = blatt.crop((0, 0, w, int(h * r.uniform(0.62, 0.78))))
        w, h = blatt.size
    # Licht von einer Seite, Schatten auf der anderen
    licht = Image.linear_gradient('L').resize((w, h)).rotate(r.choice([0, 90, 180, 270]), expand=False)
    licht = licht.point(lambda v: int(150 + v * 0.42))
    blatt = Image.composite(blatt, Image.new('RGB', (w, h), (95, 90, 80)), licht)
    rand = int(w * 0.12)
    grund = Image.new('RGB', (w + 2 * rand, h + 2 * rand), r.choice([(120, 92, 64), (70, 70, 74), (180, 175, 165)]))
    grund.paste(blatt, (rand, rand))
    W, H = grund.size
    # Perspektive: obere Kante schmaler, leicht verdreht
    d = [r.uniform(0.02, 0.07) * W for _ in range(4)]
    ziel = [(d[0], d[1] * 0.5), (W - d[2], d[3] * 0.4), (W, H), (0, H)]
    quelle = [(0, 0), (W, 0), (W, H), (0, H)]
    import numpy as np
    A = []
    for (x, y), (u, v) in zip(ziel, quelle):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    koeff = np.linalg.solve(np.array(A), np.array(quelle).reshape(8))
    bild = grund.transform((W, H), Image.PERSPECTIVE, tuple(koeff), Image.BICUBIC, fillcolor=(40, 40, 40))
    bild = bild.rotate(r.uniform(-4, 4), resample=Image.BICUBIC, fillcolor=(40, 40, 40))
    bild = bild.filter(ImageFilter.GaussianBlur(r.uniform(0.6, 1.1)))
    bild.thumbnail((1600, 1600))
    puffer = io.BytesIO()
    bild.save(puffer, format='JPEG', quality=78)
    return puffer.getvalue()


def nur_text(md):
    """Markdown grob in Klartext (für E-Mails)."""
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', md)
    t = re.sub(r'^\|?[-: |]+\|?$', '', t, flags=re.M)
    t = re.sub(r'^\| ?(.*?) ?\|$', lambda m: '  '.join(x.strip() for x in m.group(1).split('|')), t, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'


def ascii_teil(t):
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss'), ('Ä', 'Ae'), ('Ö', 'Oe'), ('Ü', 'Ue')):
        t = t.replace(a, b)
    return re.sub(r'[^a-z0-9.-]', '', t.lower())


def als_eml(kopf, text, anhang_pdf=None):
    o, p = ORGS[kopf['absender']], PERS[kopf['empfaenger']]
    m = email.message.EmailMessage()
    betreff = kopf['titel']
    zeilen = text.strip().splitlines()
    if zeilen and zeilen[0].startswith('Betreff:'):
        betreff = zeilen[0].split(':', 1)[1].strip()
        text = '\n'.join(zeilen[1:]).strip()
    absender = o.get('email') or f"post@{ascii_teil(o['name'])[:20]}.example"
    vor = ascii_teil(p['name'].split()[0])
    m['From'] = email.utils.formataddr((o['name'], absender))
    m['To'] = email.utils.formataddr((p['name'], f"{vor}@familie-{ascii_teil(p['name'].split()[-1])}.example"))
    j, mo, t = map(int, str(kopf['datum']).split('-'))
    m['Date'] = email.utils.format_datetime(datetime.datetime(j, mo, t, 9, 41, tzinfo=datetime.timezone(datetime.timedelta(hours=1))))
    m['Subject'] = betreff
    m['Message-ID'] = f"<{kopf['id']}@{absender.split('@')[-1]}>"
    m.set_content(nur_text(text))
    if anhang_pdf:
        m.add_attachment(anhang_pdf[1], maintype='application', subtype='pdf', filename=anhang_pdf[0])
    return m.as_bytes()


def summen(er):
    """Positionen → Netto je Steuersatz, Steuer je Satz, Gesamt (kaufmännisch gerundet)."""
    zwei = Decimal('0.01')
    saetze = {}
    for pos in er['positionen']:
        netto = (Decimal(str(pos['menge'])) * Decimal(str(pos['preis']))).quantize(zwei, ROUND_HALF_UP)
        pos['_netto'] = netto
        saetze[Decimal(str(pos.get('satz', 19)))] = saetze.get(Decimal(str(pos.get('satz', 19))), Decimal(0)) + netto
    steuer = {s: (n * s / 100).quantize(zwei, ROUND_HALF_UP) for s, n in saetze.items()}
    netto = sum(saetze.values())
    return saetze, steuer, netto, netto + sum(steuer.values())


def iban_mit_pruefziffer(bban, land='DE'):
    """Erfundene IBAN mit gültiger Prüfziffer (ISO 13616, mod 97)."""
    zahl = int(''.join(str(int(c, 36)) for c in bban + land + '00'))
    return f"{land}{98 - zahl % 97:02d}{bban}"


def cii_xml(kopf, profil='xrechnung'):
    """Rechnung als UN/CEFACT Cross Industry Invoice (EN 16931); profil xrechnung oder zugferd."""
    er, o, p = kopf['erechnung'], ORGS[kopf['absender']], PERS[kopf['empfaenger']]
    saetze, steuer, netto, brutto = summen(er)
    guideline = ('urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0' if profil == 'xrechnung'
                 else 'urn:cen.eu:en16931:2017')
    d = lambda iso: str(iso).replace('-', '')
    e = html.escape
    pos_xml = ''
    for i, pos in enumerate(er['positionen'], 1):
        pos_xml += f"""
    <ram:IncludedSupplyChainTradeLineItem>
      <ram:AssociatedDocumentLineDocument><ram:LineID>{i}</ram:LineID></ram:AssociatedDocumentLineDocument>
      <ram:SpecifiedTradeProduct><ram:Name>{e(pos['text'])}</ram:Name></ram:SpecifiedTradeProduct>
      <ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>{Decimal(str(pos['preis'])):.2f}</ram:ChargeAmount></ram:NetPriceProductTradePrice></ram:SpecifiedLineTradeAgreement>
      <ram:SpecifiedLineTradeDelivery><ram:BilledQuantity unitCode="{pos.get('einheit', 'C62')}">{pos['menge']}</ram:BilledQuantity></ram:SpecifiedLineTradeDelivery>
      <ram:SpecifiedLineTradeSettlement>
        <ram:ApplicableTradeTax><ram:TypeCode>VAT</ram:TypeCode><ram:CategoryCode>{'S' if pos.get('satz', 19) else 'Z'}</ram:CategoryCode><ram:RateApplicablePercent>{pos.get('satz', 19)}</ram:RateApplicablePercent></ram:ApplicableTradeTax>
        <ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>{pos['_netto']:.2f}</ram:LineTotalAmount></ram:SpecifiedTradeSettlementLineMonetarySummation>
      </ram:SpecifiedLineTradeSettlement>
    </ram:IncludedSupplyChainTradeLineItem>"""
    steuer_xml = ''.join(f"""
      <ram:ApplicableTradeTax><ram:CalculatedAmount>{steuer[s]:.2f}</ram:CalculatedAmount><ram:TypeCode>VAT</ram:TypeCode><ram:BasisAmount>{n:.2f}</ram:BasisAmount><ram:CategoryCode>{'S' if s else 'Z'}</ram:CategoryCode><ram:RateApplicablePercent>{s}</ram:RateApplicablePercent></ram:ApplicableTradeTax>"""
                         for s, n in sorted(saetze.items(), reverse=True))
    zahlung = er.get('zahlung', {})
    iban = re.sub(r'\s', '', zahlung.get('iban') or o.get('iban') or '')
    # Lastschrift (KoSIT, dms #1746): belastetes Konto (BT-91), Mandat (BT-89) und Gläubiger-ID (BT-90) sind Pflicht.
    # Erfunden: Konto mit gültiger Prüfziffer aus der Kundennummer, Gläubiger-ID im Muster der Bundesbank.
    lastschrift = zahlung.get('art') == 'lastschrift'
    if lastschrift:
        ziffern = re.sub(r'\D', '', str(er.get('kundennummer', er['nummer'])))[-10:].rjust(10, '0')
        konto = re.sub(r'\s', '', zahlung.get('konto') or iban_mit_pruefziffer('12345678' + ziffern))
        mandat = zahlung.get('mandat') or f"{er.get('kundennummer', er['nummer'])}-SEPA"
        glaeubiger = zahlung.get('glaeubiger_id') or 'DE98ZZZ09999999999'
    zahl_xml = (f"""<ram:SpecifiedTradeSettlementPaymentMeans><ram:TypeCode>{'59' if lastschrift else '58'}</ram:TypeCode>"""
                + (f"<ram:PayerPartyDebtorFinancialAccount><ram:IBANID>{konto}</ram:IBANID></ram:PayerPartyDebtorFinancialAccount>" if lastschrift else '')
                + (f"<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>{iban}</ram:IBANID></ram:PayeePartyCreditorFinancialAccount>" if iban and not lastschrift else '')
                + "</ram:SpecifiedTradeSettlementPaymentMeans>")
    glaeubiger_xml = f"<ram:CreditorReferenceID>{e(glaeubiger)}</ram:CreditorReferenceID>\n      " if lastschrift else ''
    mandat_xml = f"<ram:DirectDebitMandateID>{e(mandat)}</ram:DirectDebitMandateID>" if lastschrift else ''
    zeitraum = (f"<ram:BillingSpecifiedPeriod><ram:StartDateTime><udt:DateTimeString format=\"102\">{d(er['leistung_von'])}</udt:DateTimeString></ram:StartDateTime>"
                f"<ram:EndDateTime><udt:DateTimeString format=\"102\">{d(er['leistung_bis'])}</udt:DateTimeString></ram:EndDateTime></ram:BillingSpecifiedPeriod>") if er.get('leistung_von') else ''
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rsm:CrossIndustryInvoice xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100" xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100" xmlns:udt="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100">
  <rsm:ExchangedDocumentContext>
    <ram:BusinessProcessSpecifiedDocumentContextParameter><ram:ID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</ram:ID></ram:BusinessProcessSpecifiedDocumentContextParameter>
    <ram:GuidelineSpecifiedDocumentContextParameter><ram:ID>{guideline}</ram:ID></ram:GuidelineSpecifiedDocumentContextParameter>
  </rsm:ExchangedDocumentContext>
  <rsm:ExchangedDocument>
    <ram:ID>{e(er['nummer'])}</ram:ID>
    <ram:TypeCode>{er.get('typcode', 380)}</ram:TypeCode>
    <ram:IssueDateTime><udt:DateTimeString format="102">{d(kopf['datum'])}</udt:DateTimeString></ram:IssueDateTime>{''.join(f"<ram:IncludedNote><ram:Content>{e(n)}</ram:Content></ram:IncludedNote>" for n in er.get('hinweise', []))}
  </rsm:ExchangedDocument>
  <rsm:SupplyChainTradeTransaction>{pos_xml}
    <ram:ApplicableHeaderTradeAgreement>
      <ram:BuyerReference>{e(str(er.get('kaeufer_referenz', er.get('kundennummer', '-'))))}</ram:BuyerReference>
      <ram:SellerTradeParty>
        <ram:Name>{e(o['name'])}</ram:Name>
        <ram:DefinedTradeContact><ram:PersonName>Buchhaltung</ram:PersonName><ram:TelephoneUniversalCommunication><ram:CompleteNumber>{e(o.get('telefon', '01234 0'))}</ram:CompleteNumber></ram:TelephoneUniversalCommunication><ram:EmailURIUniversalCommunication><ram:URIID>{e(o.get('email', 'rechnung@example.org'))}</ram:URIID></ram:EmailURIUniversalCommunication></ram:DefinedTradeContact>
        <ram:PostalTradeAddress><ram:PostcodeCode>{o['plz']}</ram:PostcodeCode><ram:LineOne>{e(o['strasse'])} {o['hausnummer']}</ram:LineOne><ram:CityName>{e(o['ort'])}</ram:CityName><ram:CountryID>DE</ram:CountryID></ram:PostalTradeAddress>
        <ram:URIUniversalCommunication><ram:URIID schemeID="EM">{e(o.get('email', 'rechnung@example.org'))}</ram:URIID></ram:URIUniversalCommunication>
        <ram:SpecifiedTaxRegistration><ram:ID schemeID="VA">{e(o.get('ustid', 'DE999999999'))}</ram:ID></ram:SpecifiedTaxRegistration>
      </ram:SellerTradeParty>
      <ram:BuyerTradeParty>
        <ram:Name>{e(p['name'])}</ram:Name>
        <ram:PostalTradeAddress><ram:PostcodeCode>{p['plz']}</ram:PostcodeCode><ram:LineOne>{e(p['strasse'])} {p['hausnummer']}</ram:LineOne><ram:CityName>{e(p['ort'])}</ram:CityName><ram:CountryID>DE</ram:CountryID></ram:PostalTradeAddress>
        <ram:URIUniversalCommunication><ram:URIID schemeID="EM">buchhaltung@example.org</ram:URIID></ram:URIUniversalCommunication>
      </ram:BuyerTradeParty>
    </ram:ApplicableHeaderTradeAgreement>
    <ram:ApplicableHeaderTradeDelivery>{f'<ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><udt:DateTimeString format="102">{d(er["lieferdatum"])}</udt:DateTimeString></ram:OccurrenceDateTime></ram:ActualDeliverySupplyChainEvent>' if er.get('lieferdatum') else ''}</ram:ApplicableHeaderTradeDelivery>
    <ram:ApplicableHeaderTradeSettlement>
      {glaeubiger_xml}<ram:InvoiceCurrencyCode>EUR</ram:InvoiceCurrencyCode>
      {zahl_xml}{steuer_xml}
      {zeitraum}
      <ram:SpecifiedTradePaymentTerms>{f'<ram:Description>{e(er["zahlungsbedingung"])}</ram:Description>' if er.get('zahlungsbedingung') else ''}{f'<ram:DueDateDateTime><udt:DateTimeString format="102">{d(er["faellig"])}</udt:DateTimeString></ram:DueDateDateTime>' if er.get('faellig') else ''}{mandat_xml}</ram:SpecifiedTradePaymentTerms>
      <ram:SpecifiedTradeSettlementHeaderMonetarySummation>
        <ram:LineTotalAmount>{netto:.2f}</ram:LineTotalAmount>
        <ram:TaxBasisTotalAmount>{netto:.2f}</ram:TaxBasisTotalAmount>
        <ram:TaxTotalAmount currencyID="EUR">{sum(steuer.values()):.2f}</ram:TaxTotalAmount>
        <ram:GrandTotalAmount>{brutto:.2f}</ram:GrandTotalAmount>
        <ram:DuePayableAmount>{brutto:.2f}</ram:DuePayableAmount>
      </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
    </ram:ApplicableHeaderTradeSettlement>
  </rsm:SupplyChainTradeTransaction>
</rsm:CrossIndustryInvoice>
""".encode()


def bette_xml_ein(pdf_datei, xml):
    """factur-x.xml als zugehörige Datei (AFRelationship Alternative) einbetten, mit Factur-X-Angabe im XMP."""
    with pikepdf.open(pdf_datei, allow_overwriting_input=True) as pdf:
        spez = pikepdf.AttachedFileSpec(pdf, xml, mime_type='text/xml', description='Factur-X/ZUGFeRD Rechnung')
        pdf.attachments['factur-x.xml'] = spez
        f = pdf.Root.Names.EmbeddedFiles.Names[1]
        f.AFRelationship = pikepdf.Name('/Alternative')
        pdf.Root.AF = pikepdf.Array([f])
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta.register_xml_namespace('urn:factur-x:pdfa:CrossIndustryDocument:invoice:1p0#', 'fx')
            meta['fx:DocumentType'] = 'INVOICE'
            meta['fx:DocumentFileName'] = 'factur-x.xml'
            meta['fx:Version'] = '1.0'
            meta['fx:ConformanceLevel'] = 'EN 16931'
        pdf.save(pdf_datei)


def setze_metadaten(datei, kopf):
    """Titel, Absender und Datum des Dokuments statt Erzeugungszeitpunkt (sonst stünde überall der heutige Tag)."""
    j, m, t = str(kopf['datum']).split('-')
    stempel = f'D:{j}{m}{t}100000+01\'00\''
    with pikepdf.open(datei, allow_overwriting_input=True) as pdf:
        pdf.docinfo['/Title'] = kopf['titel']
        pdf.docinfo['/Author'] = ORGS[kopf['absender']]['name']
        pdf.docinfo['/Creator'] = ''
        pdf.docinfo['/Producer'] = ''
        pdf.docinfo['/CreationDate'] = stempel
        pdf.docinfo['/ModDate'] = stempel
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta['dc:title'] = kopf['titel']
            meta['dc:creator'] = [ORGS[kopf['absender']]['name']]
            meta['xmp:CreateDate'] = f'{j}-{m}-{t}T10:00:00+01:00'
            meta['xmp:ModifyDate'] = f'{j}-{m}-{t}T10:00:00+01:00'
        pdf.save(datei)


def erzeuge(ordner, seite):
    ziel = AUS / ordner.relative_to(WURZEL)
    ziel.mkdir(parents=True, exist_ok=True)
    n = 0
    for d in sorted(ordner.glob('[0-9][0-9]-*.md')):
        _, k, text = d.read_text().split('---\n', 2)
        kopf = yaml.safe_load(k)
        if kopf.get('quelle'):
            n += 1
            continue   # von einer anderen KI erzeugt (werkzeuge/einlesen.py) – Datei liegt schon unter ausgabe/
        for alt in ziel.glob(d.stem + '.*'):
            alt.unlink()   # Endung kann sich mit der Form ändern
        form = kopf['form']
        if form == 'xrechnung':
            (ziel / (d.stem + '.xml')).write_bytes(cii_xml(kopf, 'xrechnung'))
            n += 1
            continue
        if form == 'email':
            anhang = None
            if kopf.get('anhang'):
                a = kopf['anhang']
                seite.set_content(brief_html({**kopf, 'titel': a['name']}, a['text'].strip()), wait_until='load')
                anhang = (a['name'], seite.pdf(format='A4', print_background=True))
            (ziel / (d.stem + '.eml')).write_bytes(als_eml(kopf, text, anhang))
            n += 1
            continue
        seite.set_content(brief_html(kopf, text.strip()), wait_until='load')
        if form == 'foto':
            if kopf.get('layout') == 'zb1':   # nur das Faltblatt fotografieren, nicht die ganze A4-Seite
                png = seite.locator('.zb').screenshot(type='png')
            else:
                png = seite.screenshot(full_page=False, type='png')
            (ziel / (d.stem + '.jpg')).write_bytes(als_foto(png, kopf['id'], kopf.get('foto') == 'teilweise'))
            n += 1
            continue
        pdf_datei = ziel / (d.stem + '.pdf')
        if form == 'scan':
            n_seiten = seite.locator('.seite').count()
            if n_seiten > 1:   # mehrseitige Vorlage (layout: hu-bericht): jede Seite einzeln scannen
                pngs = [seite.locator('.seite').nth(k).screenshot(type='png') for k in range(n_seiten)]
                pdf_datei.write_bytes(als_scan_seiten(pngs, kopf['id'], kopf.get('scan') == 'schlecht'))
            else:
                png = seite.screenshot(full_page=False, type='png')
                pdf_datei.write_bytes(als_scan(png, kopf['id'], kopf.get('scan') == 'schlecht'))
        else:
            seite.pdf(path=str(pdf_datei), format='A4', print_background=True,
                      tagged=True, outline=False)
            setze_metadaten(pdf_datei, kopf)   # Scans tragen keine Angaben des Absenders
            if form == 'zugferd':
                bette_xml_ein(pdf_datei, cii_xml(kopf, 'zugferd'))
        n += 1
    return n


def main():
    auswahl = [WURZEL / a for a in sys.argv[1:]] or sorted(p.parent for p in WURZEL.glob('*/*/lebenslauf.yaml'))
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        seite = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2.08)
        for o in auswahl:
            print(f'{o.relative_to(WURZEL)}: {erzeuge(o, seite)} PDFs')
        b.close()


if __name__ == '__main__':
    main()
