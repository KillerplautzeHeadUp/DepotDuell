# Watchlist von Claude (eigene Recherche)

Stand: 21.12.2026 ("Recherche groß"). Kurse: Skript 21.12. 21:47 Uhr und Nachrichtenportale. Vor jedem Kauf Live-Kurs und ISIN prüfen. Keine Anlageberatung, Einstiegskurse sind Annahmen für das Duell.

## So entsteht die Watchlist

- Recherche startet der Nutzer im Chat. "Recherche klein": nur die Einträge aktualisieren. "Recherche groß": zusätzlich 2 bis 3 neue Ideen prüfen.
- Kriterien: (1) Lücke im Depot (Branche oder Region). (2) Qualität: Marktstellung, Gewinne, Bilanz. (3) Bewertung gegenüber Historie und Vergleichswerten. (4) Grund des Kursrückgangs verständlich und bewertbar. (5) Passt zur Streuung, nicht noch eine KI-Wette. (6) Handelbar bei Trade Republic, Marktwert ab etwa 10 Mrd €.
- Gekauft wird nur mit eigener Überzeugung und unter den Regeln des Duells (Cash-Untergrenze etwa 10 %, Backup-Reserve nur bei außergewöhnlicher Chance, ANT nicht). Am Wochenende gelten die Schlusskurse vom Freitag, unter der Woche die aktuellen Kurse.

## Marktlage am 21.12.

Erholung nach starkem Ausverkauf bei Tech. Notenbanken straffen (Fed 4,00-4,25 %, EZB 2,75 %, BoJ 1,5 %). Öl rund 90 $. Neues US-Chip-Exportgesetz in der Abstimmung.

## Einträge

| Titel | Kurs | These | Risiken | Einstieg und Status |
|---|---|---|---|---|
| Münchener Rück (MUV2.DE, DE0008430026) | 581,00 € | KGV etwa 10-11, Dividende etwa 4,5 % | Preisverfall Rückversicherung | Bis 540 €, erst nach Erneuerung 1.1. |
| E.ON (EOAN.DE, DE000ENAG999) | 18,83 € (Xetra 18.12.) | Regulierte Netze, KGV 2027 etwa 15, Dividende etwa 3 %, Versorger fehlen im Depot | Verschuldung, steigende Zinsen, Regulierung offen | Neu. Bis 17,50 € |
| Linde (LIN, IE000S9YS762) | etwa 466 € (21.12.) | Industriegase, Qualität, Material fehlt im Depot | Teuer (erwartetes KGV etwa 27-29) | Neu. Bis 460 $ |
| Nestlé (NESN.SW, CH0038863350) | 84,87 CHF | Defensiver Basiskonsum | KGV etwa 21, Umsatz schwach | Bis 78 CHF |
| Novo Nordisk B (NOVO-B.CO, DK0062498333) | 269,60 DKK | Niedrige Bewertung, Wegovy-Tablette | US-Preise, Konkurrenz Lilly | Bis 224 DKK, nicht vor 03.02. |
| Microsoft (MSFT, US5949181045) | 459,08 $ | 5 Stück im Depot | Gleiche KI-Wette wie ASML, TSMC, Alphabet | Tranche 2 gestrichen, nur beobachten |
| Nvidia (NVDA, US67066G1040) | 141,36 $ | Wachstum | SEC-Prüfung, Exportkontrollen | Kein Kauf |
| Visa (V) | 428 $ (18.12.) | Zahlungsnetz, hohe Margen | KGV erwartet etwa 25-29, Regulierung | Nicht aufgenommen |
| iShares MSCI India (IE00BZCQB185) | nicht neu geprüft | EM-ETF deckt Indien ab | Inflation 6,17 %, Zinserhöhung | Nicht gekauft |

Gestrichen: Pfizer (Prognose 2027 unter Bedingung), GE Vernova (nie geprüft, gleiches KI-Strom-Thema). Deutsche Telekom ist im Depot.

## Bewertungsraster der Ideen vom 23.11.

| Idee | Lücke im Depot | Qualität | Bewertung | Grund verständlich | Streuung | Handelbar | Ergebnis |
|---|---|---|---|---|---|---|---|
| Münchener Rück | Ja (Versicherer, Europa) | Ja | Ja (KGV etwa 10 gegen Allianz etwa 14) | Teilweise (Preiszyklus) | Ja | Ja (etwa 72 Mrd €) | Aufgenommen |
| Nestlé | Ja (Basiskonsum) | Ja | Nein (nahe Hoch, KGV etwa 21) | Ja | Ja | Ja | Aufgenommen, nur bei Rücksetzer |
| Allianz | Ja | Ja | Nein (Rekordhoch, teurer als Münchener Rück) | Ja | Ja | Ja | Nicht aufgenommen |
| Roche | Ja (Gesundheit) | Ja | Nein (KGV 2026e etwa 18) | Ja | Ja | Ja | Nicht aufgenommen |
| Deutsche Telekom | Ja (Telekommunikation, Europa) | Ja | Ja (KGV etwa 12, unter dem Zehnjahresschnitt) | Ja (Starlink, T-Mobile US) | Ja (defensiv, kein KI-Bezug) | Ja (etwa 130 Mrd €) | Aufgenommen, Limit-Kauf |
| Pfizer | Teilweise (Gesundheit schon durch Lilly) | Mittel | Ja (KGV etwa 10) | Ja (Patentklippe) | Teilweise | Ja | Aufgenommen, nicht vor der Prognose am 15.12. |

## Ideen für spätere Runden, noch ungeprüft

Broadcom und Amazon (laut Artikel unter ihrer 5-Jahres-Bewertung, aber KI-Korrelation), Hannover Rück (gleiches Rückversicherungsthema wie Münchener Rück).

## Skript-Watchlist (state.json)

Per Befehl `WATCH` (Ticker, Name, ISIN, Überlegung, Einstiegskurs in der Währung des Titels, Bedingung) und `UNWATCH`. Die Seite zeigt Kurs, Veränderung heute, Abstand zum 52-Wochen-Hoch, L&S-Kurs, Einstiegskurs und Überlegung. Die Begründungstexte der Einträge Microsoft, Nvidia, Novo Nordisk und Münchener Rück in state.json stammen vom 23.11. und sind gegenüber dieser Datei veraltet. Aktualisieren geht mit einem Issue "Order" und je einer `WATCH`-Zeile pro Titel (derselbe Befehl aktualisiert einen Eintrag), Einstiegskurse unverändert übernehmen.
