---
id: ge-09
quelle: Gemini
datum: '2026-04-14'
form: xrechnung
seltenheit: haeufig
absender: xge_bauzentrum_feldhausen
empfaenger: brandt
dokumentart: E-Rechnung
titel: XRechnung BZ-2026-4409 Multiplexplatten
erwartung:
  mappe: xge_re_bauzentrum_brandt
  felder:
    xge_re_bauzentrum_brandt:
      rechnungsnummer: BZ-2026-4409
      datum: '2026-04-14'
      faellig_am: '2026-05-14'
      betrag:
        betrag: 714.0
        waehrung: EUR
  kurzfassung: XRechnung des Bauzentrums an die Tischlerei Brandt über 6 Multiplexplatten, 600 Euro netto, 714 Euro brutto.
hinweise:
- Erwartung von uns ergänzt (Gemini hat zu diesem Dokument keinen Eintrag geliefert), aus Geminis Mappe und dem Dokumenttext.
- Käufernummer K-9921 und Leitweg BRANDT-WERK-2026-04 sind nicht die Rechnungsnummer.
- XML von uns repariert (falsches Schluss-Tag, CalculatedRate ersetzt).
---

<?xml version="1.0" encoding="UTF-8"?>
<rsm:CrossIndustryInvoice xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100"
                        xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100"
                        xmlns:udt="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100">
  <rsm:ExchangedDocumentContext>
    <ram:GuidelineSpecifiedDocumentContextParameter>
      <ram:ID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0</ram:ID>
    </ram:GuidelineSpecifiedDocumentContextParameter>
  </rsm:ExchangedDocumentContext>
  <rsm:ExchangedDocument>
    <ram:ID>BZ-2026-4409</ram:ID>
    <ram:TypeCode>380</ram:TypeCode>
    <ram:IssueDateTime>
      <udt:DateTimeString format="102">20260414</udt:DateTimeString>
    </ram:IssueDateTime>
  </rsm:ExchangedDocument>
  <rsm:SupplyChainTradeTransaction>
    <ram:ApplicableHeaderTradeAgreement>
      <ram:BuyerReference>BRANDT-WERK-2026-04</ram:BuyerReference>
      <ram:SellerTradeParty>
        <ram:Name>Bauzentrum Feldhausen KG</ram:Name>
        <ram:SpecifiedTaxRegistration>
          <ram:ID schemeID="VA">DE999444333</ram:ID>
        </ram:SpecifiedTaxRegistration>
        <ram:PostalTradeAddress>
          <ram:PostcodeCode>34580</ram:PostcodeCode>
          <ram:LineOne>Industriestraße 27</ram:LineOne>
          <ram:CityName>Feldhausen</ram:CityName>
          <ram:CountryID>DE</ram:CountryID>
        </ram:PostalTradeAddress>
      </ram:SellerTradeParty>
      <ram:BuyerTradeParty>
        <ram:ID>K-9921</ram:ID>
        <ram:Name>Tischlerei Brandt GmbH</ram:Name>
        <ram:PostalTradeAddress>
          <ram:PostcodeCode>34575</ram:PostcodeCode>
          <ram:LineOne>Werkstraße 5</ram:LineOne>
          <ram:CityName>Eichenau</ram:CityName>
          <ram:CountryID>DE</ram:CountryID>
        </ram:PostalTradeAddress>
      </ram:BuyerTradeParty>
    </ram:ApplicableHeaderTradeAgreement>
    <ram:ApplicableHeaderTradeDelivery>
      <ram:ActualDeliverySupplyChainEvent>
        <ram:OccurrenceDateTime>
          <udt:DateTimeString format="102">20260414</udt:DateTimeString>
        </ram:OccurrenceDateTime>
      </ram:ActualDeliverySupplyChainEvent>
    </ram:ApplicableHeaderTradeDelivery>
    <ram:ApplicableHeaderTradeSettlement>
      <ram:InvoiceCurrencyCode>EUR</ram:InvoiceCurrencyCode>
      <ram:SpecifiedTradeSettlementPaymentMeans>
        <ram:TypeCode>58</ram:TypeCode>
        <ram:PayeePartyCreditorFinancialAccount>
          <ram:IBANID>DE65906516902356047634</ram:IBANID>
        </ram:PayeePartyCreditorFinancialAccount>
      </ram:SpecifiedTradeSettlementPaymentMeans>
      <ram:ApplicableTradeTax>
        
        <ram:TypeCode>VAT</ram:TypeCode>
        <ram:BasisAmount>600.00</ram:BasisAmount>
        <ram:CalculatedAmount>114.00</ram:CalculatedAmount>
        <ram:CategoryCode>S</ram:CategoryCode>
        <ram:RateApplicablePercent>19.00</ram:RateApplicablePercent>
      </ram:ApplicableTradeTax>
      <ram:SpecifiedTradePaymentTerms>
        <ram:DueDateDateTime>
          <udt:DateTimeString format="102">20260514</udt:DateTimeString>
        </ram:DueDateDateTime>
      </ram:SpecifiedTradePaymentTerms>
      <ram:SpecifiedTradeSettlementHeaderMonetarySummation>
        <ram:LineTotalAmount>600.00</ram:LineTotalAmount>
        <ram:TaxBasisTotalAmount>600.00</ram:TaxBasisTotalAmount>
        <ram:TaxTotalAmount currencyID="EUR">114.00</ram:TaxTotalAmount>
        <ram:GrandTotalAmount>714.00</ram:GrandTotalAmount>
        <ram:DuePayableAmount>714.00</ram:DuePayableAmount>
      </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
    </ram:ApplicableHeaderTradeSettlement>
    <ram:IncludedSupplyChainTradeLineItem>
      <ram:AssociatedDocumentLineDocument>
        <ram:LineID>1</ram:LineID>
      </ram:AssociatedDocumentLineDocument>
      <ram:SpecifiedTradeProduct>
        <ram:Name>Birken-Multiplexplatten 18 mm (2500 x 1250 mm, 6 Stück)</ram:Name>
      </r
