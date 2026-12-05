# Nacharbeit an der Antwort von Google Gemini (26.11.2026), angewendet mit
#   python3 werkzeuge/einlesen.py antwort.txt --quelle gemini-2026-11 --kuerzel ge \
#           --korrektur werkzeuge/korrekturen/gemini-2026-11.py
# Gemini hat Einträge in „dokumente“ nur für 01–03 geschrieben, die Mappen für alle Dokumente aber vorab angelegt.
# Die Einträge für 04–10 sind von uns aus Geminis Mappen und dem Dokumenttext ergänzt (Hinweis „ergänzt“).
# Dasselbe gilt für 07–09.
import re

GLEICHE_IBAN = 'DE93998877660012345678'


def korrigiere(antwort, ordner):
    orgs, mappen = antwort['organisationen'], antwort['mappen']
    doks = {d['datei'].split('-')[0]: d for d in antwort['dokumente']}
    def betrag(x):
        return {'betrag': x, 'waehrung': 'EUR'}

    # 1. Einträge für 04–10 ergänzen
    ergaenzt = 'Erwartung von uns ergänzt (Gemini hat zu diesem Dokument keinen Eintrag geliefert), aus Geminis Mappe und dem Dokumenttext.'
    antwort['dokumente'] += [
        {'datei': '04-beitragsrechnung-hausrat.html', 'datum': '2026-03-01', 'form': 'pdf', 'seltenheit': 'haeufig',
         'absender': 'nordlicht_versicherung', 'empfaenger': 'becker', 'dokumentart': 'Beitragsrechnung',
         'titel': 'Beitragsrechnung Hausratversicherung 2026/2027',
         'erwartung': {'mappe': 're_beitrag_hausrat_2026', 'weitere_mappen': ['vertrag_hausrat_becker'],
                       'felder': {'re_beitrag_hausrat_2026': {'rechnungsnummer': 'BEI-2026-55210', 'datum': '2026-03-01',
                                  'faellig_am': '2026-04-01', 'betrag': betrag(186.0), 'zahlweise': 'Lastschrift'}},
                       'kurzfassung': 'Beitragsrechnung über den Jahresbeitrag 186,00 Euro der Hausratversicherung NL-HR-773109, Einzug am 01.04.2026.'},
         'verwechselbar_mit': ['vertraege:vertrag'],
         'hinweise': [ergaenzt, 'Versicherungsteuer 29,70 Euro ist keine Umsatzsteuer.',
                      'Die Versicherungsschein-Nummer gehört zum Vertrag, nicht zur Rechnung.']},
        {'datei': '05-einkommensteuerbescheid-2024.html', 'datum': '2025-09-15', 'form': 'pdf', 'seltenheit': 'selten',
         'absender': 'finanzamt_ahornfeld', 'empfaenger': 'oezdemir', 'dokumentart': 'Steuerbescheid',
         'titel': 'Bescheid für 2024 über Einkommensteuer',
         'erwartung': {'mappe': 'bescheid_est_2024_oez', 'weitere_mappen': ['steuerjahr_2024_oez'],
                       'felder': {'bescheid_est_2024_oez': {'art': 'Steuer', 'aktenzeichen': '345/678/99901',
                                  'bescheid_vom': '2025-09-15', 'betrag': betrag(2450.0), 'faellig_am': '2025-10-18',
                                  'einspruch_bis': '2025-10-20'}},
                       'kurzfassung': 'Einkommensteuerbescheid 2024 mit Nachzahlung 2.450,00 Euro; Erhaltungsaufwand 3.200 Euro wurde nicht anerkannt.'},
         'verwechselbar_mit': ['rechnung_bestellung:rechnung'],
         'hinweise': [ergaenzt, 'Betrag ist die Nachzahlung 2.450,00 Euro, nicht die festgesetzte Steuer 11.840,00 Euro.',
                      'Die Steuer-Identifikationsnummer ist nicht das Aktenzeichen; Aktenzeichen ist die Steuernummer.']},
        {'datei': '06-einspruch-finanzamt.txt', 'datum': '2025-10-02', 'form': 'scan', 'seltenheit': 'selten',
         'absender': 'oezdemir', 'empfaenger': 'finanzamt_ahornfeld', 'dokumentart': 'Einspruch',
         'titel': 'Einspruch gegen den Einkommensteuerbescheid 2024',
         'erwartung': {'mappe': 'einspruch_est_2024_oez', 'weitere_mappen': ['bescheid_est_2024_oez'],
                       'felder': {'einspruch_est_2024_oez': {'bescheid': {'beispiel': 'bescheid_est_2024_oez'},
                                  'eingelegt_am': '2025-10-02'}},
                       'kurzfassung': 'Kemal Özdemir legt Einspruch gegen den Einkommensteuerbescheid 2024 ein und beantragt Aussetzung der Vollziehung.'},
         'verwechselbar_mit': ['aemter:bescheid', 'aemter:antrag'],
         'hinweise': [ergaenzt, 'Ausgehendes Schreiben; zugleich Antrag auf Aussetzung der Vollziehung – abgelegt wird es als Einspruch.']},
        {'datei': '07-abschlagsrechnung-einbaukueche.html', 'datum': '2026-02-05', 'form': 'pdf', 'seltenheit': 'selten',
         'absender': 'kuechenstudio_eichenau', 'empfaenger': 'seidel', 'dokumentart': 'Abschlagsrechnung',
         'titel': '1. Abschlagsrechnung Einbauküche',
         'erwartung': {'mappe': 're_kueche_abschlag_seidel', 'weitere_mappen': ['auftr_kueche_seidel'],
                       'felder': {'re_kueche_abschlag_seidel': {'rechnungsnummer': 'AR-2026-0142', 'datum': '2026-02-05',
                                  'faellig_am': '2026-02-19', 'betrag': betrag(3570.0)}},
                       'kurzfassung': 'Erste Abschlagsrechnung über 3.570,00 Euro zum Küchenauftrag KST-2026-0308 (Gesamtwert 9.520,00 Euro).'},
         'verwechselbar_mit': ['rechnung_bestellung:bestellung'],
         'hinweise': [ergaenzt, 'Betrag ist der Abschlag 3.570,00 Euro, nicht der Auftragswert 9.520,00 Euro, nicht der Restbetrag '
                      '5.950,00 Euro und nicht der Skonto-Zahlbetrag 3.498,60 Euro.']},
        {'datei': '08-erechnung-bauzentrum.xml', 'datum': '2026-04-14', 'form': 'xrechnung', 'seltenheit': 'haeufig',
         'absender': 'bauzentrum_feldhausen', 'empfaenger': 'brandt', 'dokumentart': 'E-Rechnung',
         'titel': 'XRechnung BZ-2026-4409 Multiplexplatten',
         'erwartung': {'mappe': 're_bauzentrum_brandt',
                       'felder': {'re_bauzentrum_brandt': {'rechnungsnummer': 'BZ-2026-4409', 'datum': '2026-04-14',
                                  'faellig_am': '2026-05-14', 'betrag': betrag(714.0)}},
                       'kurzfassung': 'XRechnung des Bauzentrums an die Tischlerei Brandt über 6 Multiplexplatten, 600 Euro netto, 714 Euro brutto.'},
         'verwechselbar_mit': [],
         'hinweise': [ergaenzt, 'Käufernummer K-9921 und Leitweg BRANDT-WERK-2026-04 sind nicht die Rechnungsnummer.']},
        {'datei': '09-werbung-stadtrundschau.html', 'datum': '2026-03-05', 'form': 'pdf', 'seltenheit': 'haeufig',
         'absender': 'stadtrundschau_birkental', 'empfaenger': 'schulze', 'dokumentart': 'Werbung',
         'titel': 'Probeabo-Angebot Stadtrundschau',
         'erwartung': {'mappe': 'keine', 'kurzfassung': 'Hauswurfsendung der Stadtrundschau mit Probeabo und Gutscheincode.'},
         'verwechselbar_mit': ['vertraege:vertrag', 'rechnung_bestellung:rechnung'],
         'hinweise': [ergaenzt, 'Ohne Datum im Dokument; Preise (14,90 Euro) sind Angebot, keine Forderung.']},
        {'datei': '10-newsletter-agentur.eml', 'datum': '2026-05-12', 'form': 'email', 'seltenheit': 'haeufig',
         'absender': 'nordlicht_versicherung', 'empfaenger': 'winkler', 'dokumentart': 'Newsletter',
         'titel': 'Nordlicht kompakt 05/2026',
         'erwartung': {'mappe': 'keine', 'kurzfassung': 'Kundennewsletter der Nordlicht-Versicherung mit Tipps zu Überspannung und Smart Home.'},
         'verwechselbar_mit': ['vertraege:vertrag'],
         'hinweise': [ergaenzt, 'Bekannter Absender (Versicherung), aber weder Vertrag noch Rechnung.']},
    ]
    doks = {d['datei'].split('-')[0]: d for d in antwort['dokumente']}

    # 2. Gemini gab allen Firmen dieselbe IBAN – jede bekommt eine eigene, auch in ihren Dokumenten.
    eigene = {k: iban_neu('gemini-' + k) for k in orgs}
    for k, o in orgs.items():
        if o.get('iban') == GLEICHE_IBAN:
            o['iban'] = eigene[k]
    name_zu_org = {o['name']: k for k, o in orgs.items()}
    for m in mappen:
        w = m['werte']
        if w.get('iban') == GLEICHE_IBAN:
            w['iban'] = eigene[name_zu_org[w['name']]]
    for d in antwort['dokumente']:
        f = ordner / d['datei']
        if f.is_file() and d['absender'] in eigene:
            f.write_text(f.read_text().replace(GLEICHE_IBAN, eigene[d['absender']]))
        if d.get('text'):
            d['text'] = d['text'].replace(GLEICHE_IBAN, eigene.get(d['absender'], GLEICHE_IBAN))

    # 3. „Stadtwerke Ahornfeld GmbH“ gibt es im eigenen Satz schon (andere Anschrift) – umbenennen.
    for alt, neu in (('Stadtwerke Ahornfeld GmbH', 'Stadtwerke Ahornfeld-Ost GmbH'),
                     ('STADTWERKE AHORNFELD', 'STADTWERKE AHORNFELD-OST')):
        f = ordner / '01-jahresabrechnung-strom.html'
        f.write_text(f.read_text().replace(alt, neu))
    orgs['stadtwerke_ahornfeld']['name'] = 'Stadtwerke Ahornfeld-Ost GmbH'
    next(m for m in mappen if m['schluessel'] == 'org_stadtwerke_ah')['werte']['name'] = 'Stadtwerke Ahornfeld-Ost GmbH'

    # 4. Mahnung: Rechnungsmappe hält Rechnungsdatum, -fälligkeit und -betrag, nicht Mahndatum und Summe mit Gebühr.
    f = doks['02']['erwartung']['felder']['re_zahnarzt_lange']
    f.update({'datum': '2025-10-08', 'faellig_am': '2025-11-07', 'betrag': betrag(215.4)})
    doks['02']['hinweise'] = [h for h in doks['02']['hinweise'] if not h.startswith('Richtig ist')] + [
        'Rechnung vom 08.10.2025 über 215,40 Euro; 220,40 Euro ist der offene Betrag mit 5,00 Euro Mahngebühr, '
        '03.12.2025 das Mahndatum.']
    # Gemini hat seine Beschreibung des Scans in den Brief geschrieben – gehört nicht aufs Papier.
    m = ordner / doks['02']['datei']   # schon als Textblatt (.html) angelegt
    m.write_text(re.sub(r'=+\n\[SCAN-QUALITAET:[^\n]*\n=+\n\n?', '', m.read_text()))

    # 5. Rundung im Dokument: Steuer 236,31 − 213,50 = 22,81, gedruckt sind 22,80.
    doks['01']['hinweise'].append('Rundungsdifferenz im Dokument (Steuer 22,81 statt 22,80); erwartet ist der gedruckte Betrag 142,80 Euro.')

    # 6. XRechnung 08: kein gültiges XML (DuePayableAmount mit </ram:GrandTotalAmount> geschlossen) und
    #    CalculatedRate statt RateApplicablePercent in der Steuersumme.
    x = ordner / '08-erechnung-bauzentrum.xml'
    t = x.read_text()
    t = t.replace('<ram:DuePayableAmount>714.00</ram:GrandTotalAmount>', '<ram:DuePayableAmount>714.00</ram:DuePayableAmount>')
    t = t.replace('<ram:CalculatedRate>19.00</ram:CalculatedRate>', '')
    t = t.replace('<ram:CategoryCode>S</ram:CategoryCode>\n      </ram:ApplicableTradeTax>',
                  '<ram:CategoryCode>S</ram:CategoryCode>\n        <ram:RateApplicablePercent>19.00</ram:RateApplicablePercent>\n      </ram:ApplicableTradeTax>', 1)
    x.write_text(t)
    doks['08']['hinweise'].append('XML von uns repariert (falsches Schluss-Tag, CalculatedRate ersetzt).')

    # 7. Echte Bankmarke im Text
    k = ordner / '07-abschlagsrechnung-einbaukueche.html'
    k.write_text(k.read_text().replace('Volksbank Eichenau', 'Eichenauer Handwerkerbank eG'))
