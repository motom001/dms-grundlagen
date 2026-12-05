# Nacharbeit an der Antwort von OpenAI GPT-6 (26.11.2026), angewendet mit
#   python3 werkzeuge/einlesen.py antwort.txt --quelle gpt6-2026-11 --kuerzel g6 --iban-ersetzen \
#           --korrektur werkzeuge/korrekturen/gpt6-2026-11.py
# Was GPT falsch gemacht hat, steht als Kommentar dabei – das ist selbst ein Messergebnis.


def korrigiere(antwort, ordner):
    doks = {d['datei'].split('-')[0]: d for d in antwort['dokumente']}

    # 1. Zwei Mappen, auf die Dokumente verweisen, fehlten in „mappen“.
    for d in (doks['01'], doks['02']):
        k, f = next(iter(d['erwartung']['felder'].items()))
        werte = {x: v for x, v in f.items() if not x.startswith('gefundene_') and x != 'mahnstufe'}
        antwort['mappen'].append({'typ': 'rechnung_bestellung:rechnung', 'schluessel': k, 'werte': werte})

    # 2. Mahnung: Die Rechnungsmappe hält den ursprünglichen Rechnungsbetrag, nicht Rechnung + Mahnkosten.
    f = doks['02']['erwartung']['felder']['zahnarzt_rechnung_2026']
    f['betrag'] = {'betrag': 172.60, 'waehrung': 'EUR'}
    antwort['mappen'][-1]['werte']['betrag'] = {'betrag': 172.60, 'waehrung': 'EUR'}
    doks['02']['hinweise'] = [h for h in doks['02']['hinweise'] if '184,60 Euro und nicht' not in h] + [
        'Rechnungsbetrag ist 172,60 Euro; 184,60 Euro ist der offene Betrag einschließlich 12,00 Euro Mahnkosten.']

    # 3. Ausgangsrechnung von Katrin Vogt: GPT hatte Pixelwerk als Absender UND Empfänger eingetragen.
    doks['08']['absender'] = 'katrin_vogt'

    # 4. Grundsteuerbescheid: Einspruchsfrist-Datum und Status stehen nicht im Dokument (nur „ein Monat nach
    #    Bekanntgabe“); GPTs 19.02.2026 war außerdem falsch gerechnet.
    for werte in (doks['04']['erwartung']['felder']['grundsteuerbescheid_2026'],
                  next(m['werte'] for m in antwort['mappen'] if m['schluessel'] == 'grundsteuerbescheid_2026')):
        werte.pop('einspruch_bis', None); werte.pop('status', None)
    doks['04']['hinweise'] = [h for h in doks['04']['hinweise'] if 'Rechtsbehelfsfrist' not in h] + [
        'Ein festes Fristdatum steht nicht im Bescheid, nur „innerhalb eines Monats nach Bekanntgabe“.']

    # 5. Rechenfehler, die GPT ins Dokument geschrieben hat – bleiben drin (kommt auch im echten Leben vor),
    #    erwartet wird der gedruckte Betrag.
    doks['01']['hinweise'].append('Rechenfehler im Dokument: Eine Gutschrift von 10,04 Euro erhöht hier den Betrag '
                                  '(76,36 + 10,04 = 86,40). Erwartet wird der gedruckte Rechnungsbetrag 86,40 Euro.')
    doks['06']['hinweise'].append('Rechenfehler im Dokument: Umsatzsteuer, Brutto und Nachlass passen nicht zusammen '
                                  '(„− -23,80 €“). Erwartet wird der gedruckte verbindliche Preis 14.280,00 Euro.')

    # 6. Hinweis ohne Bezug zum Dokument (kein reduzierter Preis auf dem Bon).
    doks['09']['hinweise'] = [h for h in doks['09']['hinweise'] if 'reduzierte' not in h]

    # 7. Newsletter ohne passende Mappe: Kurzfassung fehlte.
    doks['05']['erwartung']['kurzfassung'] = ('Newsletter des Kulturforums Ahornfeld mit dem Herbstprogramm für '
                                             'Jugendliche; keine Anmeldung, keine Rechnung.')
