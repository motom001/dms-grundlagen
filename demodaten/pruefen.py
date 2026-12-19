#!/usr/bin/env python3
"""Prüft den Demo-Satz: Kopf jedes Dokuments, Verweise auf Absender, Empfänger, Mappen und Dokument-Ids.

Liegt dms-registry daneben (oder steht der Pfad in ABLAGO_REGISTRY), prüft es zusätzlich, ob jeder Mappentyp und jedes
Feld in `werte` und `erwartung.felder` in den aktuellen Paketen existiert. `--abdeckung` listet je Mappentyp mit
Dokumenten-Register, wie viele Dokumente des Satzes dort abgelegt werden.
"""
import os, re, sys, pathlib, collections, yaml


# Bankleitzahlen echter Banken – im Demo-Satz nur erfundene (gleiche Liste wie werkzeuge/einlesen.py)
ECHTE_BLZ = {'37040044', '50010517', '12030000', '10010010', '50070010', '50070024', '20041133', '10050000',
             '37050198', '50050201', '70150000', '76010085', '44010046', '60010070', '10070000', '10070024',
             '20040000', '20050000'}


def iban_ok(iban):
    """Prüfziffer nach ISO 13616 (mod 97)."""
    i = re.sub(r'\s', '', str(iban)).upper()
    if not re.fullmatch(r'[A-Z]{2}\d{2}[A-Z0-9]{10,30}', i):
        return False
    z = ''.join(str(int(c, 36)) for c in i[4:] + i[:4])
    return int(z) % 97 == 1


IBAN_IM_TEXT = re.compile(r'\bDE\d{2}(?: ?\d{4}){4} ?\d{2}\b')

WURZEL = pathlib.Path(__file__).parent
FORMEN = {'pdf', 'scan', 'foto', 'email', 'xrechnung', 'zugferd'}
PFLICHT = ['id', 'datum', 'form', 'seltenheit', 'absender', 'empfaenger', 'dokumentart', 'titel', 'erwartung']
fehler = []
orgs = yaml.safe_load((WURZEL / 'gemeinsam/organisationen.yaml').read_text())
personen = yaml.safe_load((WURZEL / 'gemeinsam/personen.yaml').read_text())
ids = {}
REG = pathlib.Path(os.environ.get('ABLAGO_REGISTRY') or next(
    (p for p in (WURZEL.parent / 'dms-registry', WURZEL.parent.parent / 'dms-registry') if p.is_dir()), WURZEL.parent / 'dms-registry'))
typen = {}
for f in sorted(REG.glob('pakete/*/inhalt/mappentypen.yaml')):
    for t in yaml.safe_load(f.read_text()) or []:
        typen[f"{f.parts[-3]}:{t['schluessel']}"] = t
abdeckung = collections.Counter()
global_mappen = {}
for ll in sorted(WURZEL.glob('*/*/lebenslauf.yaml')):
    lauf = yaml.safe_load(ll.read_text())
    mappen = {m['schluessel'] for m in lauf.get('mappen', [])}
    typ_von = {m['schluessel']: m.get('typ') for m in lauf.get('mappen', [])}
    # Der Prüfstand kennt jede Mappe über alle Lebensläufe hinweg nur einmal (erster gewinnt)
    for m in lauf.get('mappen', []):
        name = (m.get('werte') or {}).get('name') if isinstance(m.get('werte'), dict) else None
        da = global_mappen.get(m['schluessel'])
        if da and (da[1] != m.get('typ') or (name and da[2] and name.rstrip('.') not in da[2] and da[2] not in name)):
            fehler.append(f"{ll}: Mappe {m['schluessel']} ist in {da[0]} schon anders belegt ({da[1]} {da[2] or ''})")
        elif not da:
            global_mappen[m['schluessel']] = (ll.parent.name, m.get('typ'), name)
    if typen:
        for m in lauf.get('mappen', []):
            t = typen.get(m.get('typ'))
            if not t:
                fehler.append(f"{ll}: Mappentyp {m.get('typ')} gibt es in dms-registry nicht"); continue
            felder = {x['key']: x for x in t['felder'] if isinstance(x, dict)}
            for k, v in (m.get('werte') or {}).items():
                f = felder.get(k)
                if not f:
                    fehler.append(f"{ll}: Feld {k} fehlt in {m['typ']}"); continue
                if f.get('berechnet'):
                    fehler.append(f"{ll}: {m['schluessel']}.{k} berechnet das Paket – nicht in werte setzen")
                if f.get('optionen') and isinstance(v, str) and v not in f['optionen']:
                    fehler.append(f"{ll}: {m['schluessel']}.{k} = „{v}“ steht nicht in der Auswahl ({', '.join(f['optionen'])})")
                if k == 'iban' and not iban_ok(v):
                    fehler.append(f"{ll}: {m['schluessel']}.iban {v} hat keine gültige Prüfziffer")
                elif k == 'iban' and str(v).replace(' ', '')[4:12] in ECHTE_BLZ:
                    fehler.append(f"{ll}: {m['schluessel']}.iban {v} nutzt die Bankleitzahl einer echten Bank")
                if f.get('typ') == 'referenz' and not isinstance(v, (dict, list)):
                    fehler.append(f"{ll}: {m['schluessel']}.{k} ist ein Verweis – {{ beispiel: … }} oder {{ vorgabe: … }} statt „{v}“")
                ziele = f.get('ziel') or []
                ziele = (ziele if isinstance(ziele, list) else [ziele]) + list(f.get('zielOptional') or [])
                if f.get('typ') == 'referenz' and ziele and isinstance(v, dict) and v.get('beispiel') in typ_von:
                    ist = typ_von[v['beispiel']]
                    if not any(ist == z or ist.split(':')[-1] == z.split(':')[-1] for z in ziele):
                        fehler.append(f"{ll}: {m['schluessel']}.{k} verweist auf {typ_von[v['beispiel']]}, erlaubt: {', '.join(ziele)}")
    for m in lauf.get('mappen', []):
        for wert in (m.get('werte') or {}).values():
            if isinstance(wert, dict) and 'beispiel' in wert and wert['beispiel'] not in mappen:
                fehler.append(f"{ll}: Verweis auf unbekannte Mappe {wert['beispiel']}")
    eigene = set()
    for d in sorted(ll.parent.glob('[0-9][0-9]-*.md')):
        teile = d.read_text().split('---\n', 2)
        if len(teile) < 3:
            fehler.append(f'{d}: kein YAML-Kopf'); continue
        k = yaml.safe_load(teile[1])
        for p in PFLICHT:
            if p not in k: fehler.append(f'{d}: {p} fehlt')
        if k.get('id') in ids: fehler.append(f"{d}: id {k['id']} doppelt (auch {ids[k['id']]})")
        ids[k.get('id')] = d; eigene.add(k.get('id'))
        if k.get('form') in ('xrechnung', 'zugferd') and not k.get('quelle') and not (k.get('erechnung') or {}).get('positionen'):
            fehler.append(f'{d}: form {k.get("form")} braucht erechnung.positionen')
        if k.get('form') not in FORMEN: fehler.append(f"{d}: form {k.get('form')} unbekannt")
        if k.get('absender') not in orgs: fehler.append(f"{d}: absender {k.get('absender')} fehlt in organisationen.yaml")
        if k.get('empfaenger') not in personen: fehler.append(f"{d}: empfaenger {k.get('empfaenger')} fehlt in personen.yaml")
        e = k.get('erwartung') or {}
        if e.get('mappe') == 'keine' and (e.get('weitere_mappen') or e.get('felder')):
            fehler.append(f'{d}: mappe: keine darf weder weitere_mappen noch felder haben')
        for v in k.get('verwechselbar_mit') or []:
            if typen and v not in typen: fehler.append(f'{d}: verwechselbar_mit {v} gibt es nicht')
        for m in [e.get('mappe'), *e.get('weitere_mappen', []), *(e.get('felder') or {}).keys()]:
            if m and m != 'keine' and m not in mappen: fehler.append(f'{d}: Mappe {m} fehlt in lebenslauf.yaml')
        if e.get('mappe') in typ_von: abdeckung[typ_von[e['mappe']]] += 1
        for w in e.get('weitere_mappen', []):
            if w in typ_von: abdeckung[typ_von[w]] += 1
        for m, felder in (e.get('felder') or {}).items():
            t = typen.get(typ_von.get(m))
            if t and isinstance(felder, dict):
                keys = {x['key'] for x in t['felder'] if isinstance(x, dict)}
                for k in felder:
                    if k not in keys: fehler.append(f"{d}: Feld {k} fehlt in {typ_von[m]}")
        for treffer in IBAN_IM_TEXT.findall(text if 'text' in dir() else d.read_text()):
            if not iban_ok(treffer): fehler.append(f"{d}: IBAN {treffer} im Text hat keine gültige Prüfziffer")
            elif treffer.replace(' ', '')[4:12] in ECHTE_BLZ: fehler.append(f"{d}: IBAN {treffer} nutzt die Bankleitzahl einer echten Bank")
        if not e.get('kurzfassung'): fehler.append(f'{d}: kurzfassung fehlt')
        if not teile[2].strip(): fehler.append(f'{d}: Text fehlt')
    for abschnitt in ('testfragen',):
        for t in lauf.get(abschnitt, []):
            for i in t.get('treffer', []) + t.get('auch_gut', []):
                if i not in eigene: fehler.append(f"{ll}: Testfrage „{t['frage']}“ nennt unbekanntes Dokument {i}")
    for paar in lauf.get('aehnlich', []) + lauf.get('fallen', []):
        for i in paar:
            if i not in eigene: fehler.append(f'{ll}: Paar nennt unbekanntes Dokument {i}')
if '--abdeckung' in sys.argv and typen:
    for k, t in typen.items():
        if any(r.get('art') == 'dokumente' for r in t['register']):
            print(f"{abdeckung[k]:4d}  {k}  ({t['name']})")
# extern/ hält Antworten fremder KI-Assistenten fest, so wie sie kamen – Fehler darin sind Befund, kein Fehler des Satzes.
extern = [f for f in fehler if f'{os.sep}extern{os.sep}' in f]
fehler = [f for f in fehler if f not in extern]
if extern:
    print('Hinweise zu extern/ (Antworten fremder KI-Assistenten, unverändert):\n' + '\n'.join(extern))
print('\n'.join(fehler) if fehler else f'in Ordnung: {len(ids)} Dokumente')
sys.exit(1 if fehler else 0)
