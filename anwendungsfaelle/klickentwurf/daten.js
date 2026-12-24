// Erfundene Daten für den Klickentwurf: Lena Becker aus dem Demo-Satz (demodaten/lena/), mit Tom und Jonas.
// Namen von Firmen und Ämtern stammen aus dem Demo-Satz, Nummern sind erfunden. Heute ist Donnerstag, 17.12.2026.
// Texte mit {de, en} wählt entwurf.js nach der Sprache aus; reine Zeichenketten gelten für beide Sprachen.
window.DATEN = {
  // Mappen. typ: Mappentyp, felder: [Name, Wert] (Wert kann ein Verweis {ref: 'schluessel'} sein), doks: Dokumente.
  mappen: {
    wm: {
      typ: { de: 'Gerät', en: 'Appliance' },
      titel: { de: 'Waschmaschine Wavia WM 714', en: 'Washing machine Wavia WM 714' },
      stern: true,
      felder: [
        [{ de: 'Seriennummer', en: 'Serial number' }, 'WV714-2107-55931'],
        [{ de: 'Händler', en: 'Retailer' }, { ref: 'sommer' }],
        [{ de: 'Gekauft am', en: 'Bought on' }, '14.08.2021'],
        [{ de: 'Preis', en: 'Price' }, { de: '449,00 €', en: '€449.00' }],
        [{ de: 'Garantie bis', en: 'Warranty until' }, { de: '13.08.2026 · abgelaufen', en: '13.08.2026 · expired' }],
      ],
      doks: ['kassenbon', 'reparatur', 'garantie'],
    },
    handy: {
      typ: { de: 'Vertrag', en: 'Contract' },
      titel: { de: 'Handyvertrag Netzstern', en: 'Mobile contract Netzstern' },
      stern: true,
      felder: [
        [{ de: 'Anbieter', en: 'Provider' }, { ref: 'netzstern' }],
        [{ de: 'Tarif', en: 'Plan' }, 'Stern S · 20 GB'],
        [{ de: 'Vertragsnummer', en: 'Contract number' }, 'NS-26-0049183'],
        [{ de: 'Monatlich', en: 'Monthly' }, { de: '12,99 €', en: '€12.99' }],
        [{ de: 'Kündigungsfrist', en: 'Notice period' }, { de: '1 Monat', en: '1 month' }],
        [{ de: 'Beginn', en: 'Start' }, '05.05.2026'],
      ],
      doks: ['netzstern', 'rufnummer'],
    },
    kasse: {
      typ: { de: 'Versicherung', en: 'Insurance' },
      titel: { de: 'Krankenkasse Gesundkasse Nord', en: 'Health insurance Gesundkasse Nord' },
      stern: true,
      felder: [
        [{ de: 'Versichertennummer', en: 'Insurance number' }, 'X000123456'],
        [{ de: 'Kasse', en: 'Insurer' }, { ref: 'gesundkasse' }],
        [{ de: 'Versichert', en: 'Insured' }, { de: 'Lena, Jonas (familienversichert)', en: 'Lena, Jonas (family cover)' }],
      ],
      doks: ['karte', 'mitglied2026'],
    },
    hausrat: {
      typ: { de: 'Vertrag', en: 'Contract' },
      titel: { de: 'Hausratversicherung', en: 'Contents insurance' },
      stern: false,
      felder: [
        [{ de: 'Versicherer', en: 'Insurer' }, { ref: 'lindgruen' }],
        [{ de: 'Versicherungsnummer', en: 'Policy number' }, 'HR-3381-2207'],
        [{ de: 'Jährlich', en: 'Yearly' }, { de: '104,90 €', en: '€104.90' }],
        [{ de: 'Nächste Zahlung', en: 'Next payment' }, '01.01.2027'],
      ],
      doks: ['hausrat2026', 'regulierung'],
    },
    wohnung: {
      typ: { de: 'Wohnung', en: 'Home' },
      titel: { de: 'Mietwohnung', en: 'Rented flat' },
      stern: false,
      felder: [
        [{ de: 'Vermieter', en: 'Landlord' }, { ref: 'wohnbau' }],
        [{ de: 'Mitgliedsnummer', en: 'Member number' }, 'WA-2019-0815'],
        [{ de: 'Nutzungsgebühr', en: 'Monthly rent' }, { de: '742,00 € im Monat', en: '€742.00 a month' }],
      ],
      doks: ['bk2025'],
    },
    strom: {
      typ: { de: 'Vertrag', en: 'Contract' },
      titel: { de: 'Stromvertrag Ahornstrom', en: 'Electricity contract Ahornstrom' },
      stern: false,
      felder: [
        [{ de: 'Anbieter', en: 'Provider' }, { ref: 'ahornstrom' }],
        [{ de: 'Kundennummer', en: 'Customer number' }, 'AS-55109327'],
        [{ de: 'Abschlag', en: 'Instalment' }, { de: '68,00 € im Monat', en: '€68.00 a month' }],
      ],
      doks: ['strom2026'],
    },
    konto: {
      typ: { de: 'Konto', en: 'Account' },
      titel: { de: 'Girokonto Ahornbank', en: 'Current account Ahornbank' },
      stern: false,
      felder: [
        [{ de: 'Bank', en: 'Bank' }, { ref: 'ahornbank' }],
        [{ de: 'Kontonummer', en: 'Account number' }, '0004711815'],
      ],
      doks: ['auszug10'],
    },
    kindergeld: {
      typ: { de: 'Leistung', en: 'Benefit' },
      titel: { de: 'Kindergeld Jonas', en: 'Child benefit Jonas' },
      stern: false,
      felder: [
        [{ de: 'Stelle', en: 'Office' }, { ref: 'famkasse' }],
        [{ de: 'Kindergeldnummer', en: 'Child benefit number' }, '000FK000815'],
        [{ de: 'Monatlich', en: 'Monthly' }, { de: '259,00 €', en: '€259.00' }],
      ],
      doks: ['kgbescheid'],
    },
    // Organisationen (Verweise aus den Feldern)
    sommer: { org: true, titel: 'Elektro Sommer Markt', art: { de: 'Händler', en: 'Retailer' } },
    netzstern: { org: true, titel: 'Netzstern Telekom AG', art: { de: 'Anbieter', en: 'Provider' } },
    gesundkasse: { org: true, titel: 'Gesundkasse Nord', art: { de: 'Krankenkasse', en: 'Health insurer' } },
    lindgruen: { org: true, titel: 'Lindgrün Versicherung AG', art: { de: 'Versicherung', en: 'Insurer' } },
    wohnbau: { org: true, titel: 'Wohnbau Ahornfeld eG', art: { de: 'Vermieter', en: 'Landlord' } },
    ahornstrom: { org: true, titel: 'Ahornstrom GmbH', art: { de: 'Anbieter', en: 'Provider' } },
    ahornbank: { org: true, titel: 'Ahornbank eG', art: { de: 'Bank', en: 'Bank' } },
    famkasse: { org: true, titel: 'Familienkasse Mitte', art: { de: 'Amt', en: 'Authority' } },
  },

  // Dokumente. form: brief (Brief), beleg (Kassenbon), karte (Versichertenkarte). zeilen: was auf der Seite steht.
  doks: {
    kassenbon: {
      titel: { de: 'Kassenbon', en: 'Till receipt' }, seiten: 1, form: 'beleg', absender: 'Elektro Sommer Markt', datum: '14.08.2021',
      zeilen: [
        ['Datum: 14.08.2021 · Beleg 2108-0417', ''],
        ['Waschmaschine Wavia WM 714', '449,00'],
        ['Serien-Nr. WV714-2107-55931', ''],
        ['Garantieverlängerung 5 J.', '59,99'],
        ['Summe EUR', '508,99'],
        ['enthält 19 % MwSt.', '81,27'],
      ],
    },
    reparatur: {
      titel: { de: 'Rechnung Reparatur', en: 'Repair invoice' }, seiten: 1, form: 'brief', absender: 'Hausgeräte-Service Brückner', datum: '10.03.2026',
      betreff: 'Rechnung R-26-0233 · Reparatur Waschvollautomat',
      zeilen: [['Laugenpumpe ersetzt', '142,80 €'], ['Abgerechnet mit', 'Garantieschutz Plus GmbH']],
    },
    garantie: {
      titel: { de: 'Garantieverlängerung', en: 'Extended warranty' }, seiten: 2, form: 'brief', absender: 'Garantieschutz Plus GmbH', datum: '14.08.2021',
      betreff: 'Garantieverlängerung GP-21-308812', zeilen: [['Gerät', 'Wavia WM 714'], ['Laufzeit bis', '13.08.2026']],
    },
    netzstern: {
      titel: { de: 'Vertragszusammenfassung', en: 'Contract summary' }, seiten: 2, form: 'brief', absender: 'Netzstern Telekom AG', datum: '08.04.2026',
      betreff: 'Vertragszusammenfassung „Stern S“', zeilen: [['Vertragsnummer', 'NS-26-0049183'], ['Preis', '12,99 € im Monat'], ['Beginn', '05.05.2026']],
    },
    rufnummer: {
      titel: { de: 'Rufnummer umgezogen', en: 'Number transferred' }, seiten: 1, form: 'brief', absender: 'Netzstern Telekom AG', datum: '05.05.2026',
      betreff: 'Ihre Rufnummer ist umgezogen', zeilen: [['Vertragsnummer', 'NS-26-0049183']],
    },
    karte: {
      titel: { de: 'Versichertenkarte', en: 'Health insurance card' }, seiten: 1, form: 'karte', absender: 'Gesundkasse Nord', datum: '01.01.2025',
      zeilen: [['Lena Becker', ''], ['Versichertennummer', 'X000123456'], ['gültig bis', '12/2030']],
    },
    mitglied2026: {
      titel: { de: 'Mitgliedsbescheinigung 2026', en: 'Membership certificate 2026' }, seiten: 1, form: 'brief', absender: 'Gesundkasse Nord', datum: '05.01.2026',
      betreff: 'Mitgliedsbescheinigung', zeilen: [['Versichertennummer', 'X000123456'], ['Mitglied seit', '01.09.2008']],
    },
    hausrat2026: {
      titel: { de: 'Beitragsrechnung 2026', en: 'Premium invoice 2026' }, seiten: 1, form: 'brief', absender: 'Lindgrün Versicherung AG', datum: '02.12.2025',
      betreff: 'Beitragsrechnung 2026', zeilen: [['Versicherungsnummer', 'HR-3381-2207'], ['Beitrag', '104,90 €'], ['Fällig', '01.01.2026']],
    },
    regulierung: {
      titel: { de: 'Regulierung Fahrrad', en: 'Bicycle claim settled' }, seiten: 1, form: 'brief', absender: 'Lindgrün Versicherung AG', datum: '18.06.2025',
      betreff: 'Schadenfall Fahrraddiebstahl', zeilen: [['Auszahlung', '490,00 €']],
    },
    bk2025: {
      titel: { de: 'Betriebskostenabrechnung 2025', en: 'Service charge statement 2025' }, seiten: 3, form: 'brief', absender: 'Wohnbau Ahornfeld eG', datum: '14.06.2026',
      betreff: 'Betriebskostenabrechnung 2025', zeilen: [['Nachzahlung', '186,40 €'], ['Einwände bis', '14.01.2027']],
    },
    strom2026: {
      titel: { de: 'Jahresabrechnung 2025', en: 'Annual statement 2025' }, seiten: 2, form: 'brief', absender: 'Ahornstrom GmbH', datum: '20.01.2026',
      betreff: 'Jahresabrechnung Strom 2025', zeilen: [['Kundennummer', 'AS-55109327'], ['Neuer Abschlag', '68,00 €']],
    },
    auszug10: {
      titel: { de: 'Kontoauszug Oktober 2026', en: 'Statement October 2026' }, seiten: 2, form: 'brief', absender: 'Ahornbank eG', datum: '31.10.2026',
      betreff: 'Kontoauszug 10/2026', zeilen: [['Kontonummer', '0004711815']],
    },
    kgbescheid: {
      titel: { de: 'Bescheid über Kindergeld', en: 'Child benefit notice' }, seiten: 2, form: 'brief', absender: 'Familienkasse Mitte', datum: '10.09.2026',
      betreff: 'Bescheid über Kindergeld', zeilen: [['Kindergeldnummer', '000FK000815'], ['Kind', 'Jonas Becker']],
    },
  },

  // Neue Post, die schon da ist
  post: [
    {
      id: 'p1', titel: { de: 'Ahornstrom – Abschlag 2027', en: 'Ahornstrom – instalments 2027' }, wann: 'gestern', seiten: 1,
      absender: 'Ahornstrom GmbH', betreff: { de: 'Abschlagsplan 2027', en: 'Instalment plan 2027' }, frist: null,
      vorschlag: 'strom', grund: 'AS-55109327', zeilen: [['Kundennummer', 'AS-55109327'], ['Abschlag ab Januar', '71,00 €']],
    },
    {
      id: 'p2', titel: { de: 'Wohnbau Ahornfeld – Rauchmelder', en: 'Wohnbau Ahornfeld – smoke alarms' }, wann: 'vorgestern', seiten: 1,
      absender: 'Wohnbau Ahornfeld eG', betreff: { de: 'Prüfung der Rauchmelder', en: 'Smoke alarm check' }, frist: null,
      vorschlag: 'wohnung', grund: 'Wohnbau Ahornfeld eG', zeilen: [['Termin', '12.01.2027, 8–12 Uhr']],
    },
  ],

  // Post, die auf dem iPhone auf eine Verbindung wartet
  wartet: [],

  // Der Brief, den Lena im Ablauf 1 fotografiert (zwei Seiten)
  scan: {
    id: 'scan', titel: { de: 'Familienkasse – Kindergeld 2027', en: 'Familienkasse – child benefit 2027' }, seiten: 2,
    absender: 'Familienkasse Mitte', betreff: { de: 'Kindergeld ab Januar 2027', en: 'Child benefit from January 2027' },
    frist: { de: 'Rückmeldung bis 15.01.2027', en: 'Reply by 15.01.2027' },
    fristAufgabe: { titel: { de: 'Rückmeldung an die Familienkasse', en: 'Reply to the Familienkasse' }, bis: '15.01.', tage: 29 },
    vorschlag: 'kindergeld', grund: '000FK000815', zeilen: [['Kindergeldnummer', '000FK000815'], ['Ab 01.01.2027', '259,00 € je Kind']],
  },

  // Was Lena aus anderen Apps teilt
  quellen: {
    mail: {
      app: 'fremd.mail.app', zurueck: 'fremd.mail.zurueck', absender: 'Lindgrün Versicherung AG',
      betreff: { de: 'Ihre Beitragsrechnung 2027', en: 'Your premium invoice 2027' },
      text: { de: 'Guten Tag Frau Becker, anbei erhalten Sie Ihre Beitragsrechnung für 2027. Bitte zahlen Sie bis zum 01.01.2027.', en: 'Dear Ms Becker, please find attached your premium invoice for 2027. Please pay by 01.01.2027.' },
      datei: 'Beitragsrechnung_2027.pdf', groesse: '96 KB',
      post: { id: 'q-mail', titel: { de: 'Lindgrün – Beitragsrechnung 2027', en: 'Lindgrün – premium invoice 2027' }, seiten: 1, absender: 'Lindgrün Versicherung AG', betreff: { de: 'Beitragsrechnung 2027', en: 'Premium invoice 2027' }, frist: { de: 'Zahlen bis 01.01.2027', en: 'Pay by 01.01.2027' }, vorschlag: 'hausrat', grund: 'HR-3381-2207', zeilen: [['Versicherungsnummer', 'HR-3381-2207'], ['Beitrag 2027', '108,40 €']] },
    },
    bank: {
      app: 'fremd.bank.app', zurueck: 'fremd.bank.zurueck', absender: 'Ahornbank eG',
      betreff: { de: 'Kontoauszug 11/2026', en: 'Statement 11/2026' },
      text: { de: 'Ihr Kontoauszug für November 2026 steht bereit.', en: 'Your statement for November 2026 is ready.' },
      datei: 'Kontoauszug_2026-11.pdf', groesse: '212 KB',
      post: { id: 'q-bank', titel: { de: 'Ahornbank – Kontoauszug November', en: 'Ahornbank – statement November' }, seiten: 2, absender: 'Ahornbank eG', betreff: { de: 'Kontoauszug 11/2026', en: 'Statement 11/2026' }, frist: null, vorschlag: 'konto', grund: '0004711815', zeilen: [['Kontonummer', '0004711815']] },
    },
    versicherung: {
      app: 'fremd.versicherung.app', zurueck: 'fremd.versicherung.zurueck', absender: 'Gesundkasse Nord',
      betreff: { de: 'Mitgliedsbescheinigung 2027', en: 'Membership certificate 2027' },
      text: { de: 'Ihre Mitgliedsbescheinigung für 2027 liegt in Ihrem Postfach.', en: 'Your membership certificate for 2027 is in your mailbox.' },
      datei: 'Mitgliedsbescheinigung_2027.pdf', groesse: '64 KB',
      post: { id: 'q-versicherung', titel: { de: 'Gesundkasse – Mitgliedsbescheinigung 2027', en: 'Gesundkasse – membership certificate 2027' }, seiten: 1, absender: 'Gesundkasse Nord', betreff: { de: 'Mitgliedsbescheinigung 2027', en: 'Membership certificate 2027' }, frist: null, vorschlag: 'kasse', grund: 'X000123456', zeilen: [['Versichertennummer', 'X000123456']] },
    },
  },

  // Zu erledigen. art: frist oder aufgabe; bei: ich oder tom
  aufgaben: [
    {
      id: 'a1', art: 'frist', mappe: 'hausrat', bei: 'ich', bis: '01.01.', tage: 15,
      titel: { de: 'Beitrag 2027 zahlen', en: 'Pay 2027 premium' },
      unter: { de: 'sonst ruht der Versicherungsschutz', en: 'otherwise the cover is suspended' },
    },
    {
      id: 'a2', art: 'aufgabe', mappe: 'wohnung', bei: 'ich', bis: '14.01.', tage: 28,
      titel: { de: 'Betriebskosten 2025 prüfen', en: 'Check 2025 service charges' },
      unter: { de: 'Nachzahlung 186,40 € · Einwände bis 14.01.', en: 'Additional payment €186.40 · objections by 14 Jan' },
    },
    {
      id: 'a3', art: 'aufgabe', mappe: 'wm', bei: 'tom', bis: '08.01.', tage: 22,
      titel: { de: 'Flusensieb reinigen lassen', en: 'Have the lint filter cleaned' },
      unter: { de: 'Hinweis aus der Reparaturrechnung', en: 'Note from the repair invoice' },
    },
  ],

  // Zuletzt angesehen (Suche ohne Eingabe)
  zuletzt: ['handy', 'wm'],
  // Vorschläge unter dem Suchfeld
  beispiele: { de: ['Waschmaschine', 'NS-26', 'Versichertenkarte', 'Hausrat'], en: ['Washing machine', 'NS-26', 'insurance card', 'contents'] },
};
