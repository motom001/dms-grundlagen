# Nacharbeit an der Antwort von Microsoft Copilot (GPT-5.6, 26.11.2026), angewendet mit
#   python3 werkzeuge/einlesen.py antwort.txt --quelle copilot-2026-11 --kuerzel cp --iban-ersetzen \
#           --korrektur werkzeuge/korrekturen/copilot-2026-11.py
# Copilot stellt HTML und XML im Chat dar; beim Kopieren gingen dadurch Tags verloren.
import re


def korrigiere(antwort, ordner):
    doks = {d['datei'].split('-')[0]: d for d in antwort['dokumente']}

    # 1. XRechnung: Im Kopf fehlten beim Kopieren die spitzen Klammern (ExchangedDocumentContext,
    #    ExchangedDocument, SupplyChainTradeTransaction). Inhalt unverändert wiederhergestellt.
    x = ordner / '07-xrechnung-drucksachen.xml'
    t = x.read_text()
    rest = t[t.index('<ram:IncludedSupplyChainTradeLineItem>'):]
    x.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rsm:CrossIndustryInvoice xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100" '
        'xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100" '
        'xmlns:udt="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100">\n'
        '<rsm:ExchangedDocumentContext><ram:GuidelineSpecifiedDocumentContextParameter>'
        '<ram:ID>urn:cen.eu:en16931:2017</ram:ID></ram:GuidelineSpecifiedDocumentContextParameter></rsm:ExchangedDocumentContext>\n'
        '<rsm:ExchangedDocument><ram:ID>KD-2026-009381</ram:ID><ram:TypeCode>380</ram:TypeCode>'
        '<ram:IssueDateTime><udt:DateTimeString format="102">20260506</udt:DateTimeString></ram:IssueDateTime>'
        '<ram:IncludedNote><ram:Content>Rechnung für Drucksachen und Datenprüfung</ram:Content></ram:IncludedNote>'
        '</rsm:ExchangedDocument>\n<rsm:SupplyChainTradeTransaction>\n' + rest)

    # 2. Küchenangebot (Foto): Kopf und <style> gingen verloren, CSS stand als Text davor. Wieder zusammengesetzt;
    #    die Hüllen .photo/.paper/.crop stehen so im CSS von Copilot.
    h = ordner / '08-angebot-einbaukueche.html'
    t = h.read_text()
    i = t.index('<div class="header">')
    css = t[:i].replace('Angebot Einbauküche WK-AN-5581', '', 1).replace('{ box-sizing', '* { box-sizing', 1)
    h.write_text('<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Angebot Einbauküche WK-AN-5581'
                 f'</title><style>{css}</style></head><body><div class="photo"><div class="paper">{t[i:]}'
                 '</div><div class="crop"></div></div></body></html>')

    # 3. Copilot hat seine Beschreibung des Scans in den Brief geschrieben – gehört nicht aufs Papier.
    m = ordner / '02-erste-mahnung-zahnarzt.html'
    m.write_text(re.sub(r'\n*SCANHINWEIS:.*?(?=</pre>)', '\n', m.read_text(), flags=re.S))

    # 4. Nebenkosten: Die Anteile nach Wohnfläche sind nicht genau 78/253 der Gesamtkosten (Copilot-Rundung).
    doks['06']['hinweise'].append('Die Anteile nach Wohnfläche weichen um wenige Cent bis 47 Cent von 78/253 ab '
                                  '(z. B. Hausreinigung 792,92 statt 792,45 Euro); erwartet sind die gedruckten Werte.')
    # 5. Strom: Copilots Layout ging beim Kopieren verloren (nur Text); Dokument ist ein schlichtes Blatt.
    doks['01']['hinweise'].append('Layout beim Kopieren verloren – schlichtes Textblatt mit Copilots Wortlaut.')
