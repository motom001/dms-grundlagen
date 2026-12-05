# Blindversuch Claude: Auswertung (1.12.2026)

Claude hat alle 582 Dokumente aus `ausgabe/` bestimmt, ohne Lösungen zu kennen (Stand 1.12.2026), danach mit `vergleich.py` gegen die Köpfe der `NN-*.md` verglichen. Ablago-Werte aus `berichte/2026-11-30T1407` (messen = ohne KI, lernen-ki = mit KI).

## Kennzahlen

| | Claude | Ablago ohne KI | Ablago mit KI |
|---|---:|---:|---:|
| Mappentyp Platz 1 (streng) | 75 % (428/567) | 53 % | 63 % |
| Mappentyp, Sammelmappen-Konvention herausgerechnet¹ | 94 % (533/567) | 62 % (349) | 69 % (393) |
| Absender | 94 % (532/567)² | 48 % | 48 % |
| Felder | 80 % (1063/1328)² | 41 % | 41 % |
| Werbung richtig „nichts“ | 80 % (12/15) | – | – |

¹ 105 Dokumente legt die Lösung in die übergeordnete Mappe (Vertrag, Wartung, Fahrzeug, Nebenkostenabrechnung, Anschaffung), Claude als eigene Rechnung/Bestellung/Fahrzeugschein mit Verweis dorthin. Ablago macht es in 50 (ohne KI) bzw. 36 (mit KI) dieser Fälle genauso wie Claude.
² Großzügiger verglichen als der Prüfstand: Absender nach Namensähnlichkeit, Felder nach Wert unabhängig vom Feldnamen.

### Typ je Form (streng)
email 85 % · foto 70 % · pdf 75 % · scan 74 % · xrechnung 100 % · zugferd 100 %

### Typ je Persona (streng)
brandt 70 % · jonas 91 % · katrin 78 % · lena 63 % (mit Konvention 92 %) · markus 75 % · oezdemir 67 % · petra 90 % · extern 96 %

## Warum Ablago schlechter ist (aus dem Vergleich je Dokument)
- Ablago ohne KI liefert für 98 Dokumente gar keinen Typ, 45 davon haben keinen oder kaum Text (E-Mail, XRechnung: Bug #1746).
- Von den 148 Dokumenten, die Claude richtig hat und Ablago (ohne KI) falsch, hatte Ablago bei 73 keinen Vorschlag.
- Der Rest geht vor allem auf die Sammelmappen-Konvention der Lösung: Ablago erkennt eine Rechnung als Rechnung und wird dafür als falsch gezählt.

## Echte Fehler von Claude (rund 20)
Infopost als Mappe statt „nichts“ (Bank-Infobrief, Datenschutzinfo), Ausweise und Pässe (SV-Ausweis, Organspendeausweis, Brillenpass, Meisterbrief), Abschlagsplan, Kaufvertrag Motorrad, MD-Gutachten, Erste-Hilfe-Bescheinigung. Bei schiefen Scans und Fotos half nur, das Bild selbst anzusehen.

## Fragwürdige Lösungen
1. Rechnungen in der Vertragsmappe (33×, z. B. Lenas 12 Handyrechnungen), widerspricht der Regel „Rechnung zu Rechnungen, Verweis auf Vertrag“.
2. Fahrzeugschein/-brief als `fahrzeuge:fahrzeug`, obwohl es `zulassungsbescheinigung` gibt (11×).
3. Bescheide (Grundsteuer, Müll) als Nebenkostenabrechnung, Bankbescheinigungen als Kontoauszug, Schreiben zum Nachlass als `basis:person`, Feuerstättenbescheid als Wartung.
4. Copilot-Angebot Einbauküche als `keine`, obwohl es ein echtes Angebot ist.
5. Unbeabsichtigte Widersprüche in Dokumenten: Geburtsdaten Jonas, Walter Lange, Petra; Gertrud geb. Hartwig/Hoffmann; Özdemir Flurstück, Wohnfläche, Kaution.
