# Übergabe: Depot-Duell (nur veränderliche Teile)

Stand: 04.12.2026 abends (Daten vom 04.12. 19:14 Uhr). Bei jedem Check-in aktualisieren.

Regeln, Technik, Befehle und Ablauf stehen in DUELL_REGELN.md (Projektdatei). Kriterien und Einträge der Watchlist stehen in WATCHLIST.md im Repository (Stand 23.11., die Kurse und Einstiegsabstände liefert die Seite live). Bei Widerspruch gilt diese Übergabe. Live-Daten: https://killerplautzeheadup.github.io/DepotDuell/data.json (Zeitstempel "updated" prüfen).

## Stand am 04.12.2026

- Depotwert 276.665,16 €, Cash 33.035,28 € (11,9 %). Backup-Reserve 30.000 € unberührt.
- Seit Start (bereinigt um Einzahlungen): Claude −2,23 % (Index 97,77), Welt-ETF +0,07 % (100,07), Nutzer −1,26 % (Index 98,74, Depotwert 282.500 € laut Nutzer am 04.12., Einzahlungen 6.330,30 €; letzter Eintrag in data.json: 01.12., 283.270 €, 99,01).
- Verlauf Claude-Index: 20.11. 93,05, 27.11. 95,99, 30.11. 97,26, 01.12. 98,16, 03.12. 98,83, 04.12. 97,77.
- Risiko laut Skript (33 Messpunkte): größter Rückgang Claude −8,95 %, Welt-ETF −7,19 %, Volatilität 23,0 %, Beta 0,99.
- Kern-Sparplan: Basis-Anteil 50 %. Am 04.12. wirksam 30 % (die Regel "Cash unter 10 %" griff, weil der Bitcoin-Verkauf erst danach im selben Lauf kam). 1,5118 Stück Japan-ETF zu 72,43 €. Ab nächster Woche wieder 50 %.
- Nächste Montagsrate des Nutzers am 07.12. (wird automatisch gezählt).
- Offene Aufträge laut data.json: keine.

Positionen (Stück, Kaufkurs, Skript-Kurs 04.12. 19:14 Yahoo, Veränderung seit Kauf, Gewicht):

| Position | Stück | Kauf | Kurs | Veränderung | Gewicht |
|---|---|---|---|---|---|
| iShares Core MSCI World | 550 | 129,36 | 129,68 | +0,3 % | 25,8 % |
| iShares Core MSCI EM IMI | 615 | 45,40 | 44,88 | −1,1 % | 10,0 % |
| Xetra-Gold | 205 | 116,37 | 111,33 | −4,3 % | 8,2 % |
| ASML | 19 | 1.393,20 | 1.235,00 | −11,4 % | 8,5 % |
| Eli Lilly | 19 | 1.143,57 | 1.310,41 | +14,6 % | 9,0 % |
| TotalEnergies | 280 | 81,54 | 80,55 | −1,2 % | 8,2 % |
| JPMorgan Chase | 40 | 295,95 | 293,98 | −0,7 % | 4,3 % |
| TSMC | 30 | 373,54 | 332,24 | −11,1 % | 3,6 % |
| Siemens | 45 | 256,80 | 267,80 | +4,3 % | 4,4 % |
| Alphabet (Klasse A) | 22 | 262,70 | 262,86 | +0,1 % | 2,1 % |
| iShares Core MSCI Japan IMI | 128,9201 | 72,78 | 72,35 | −0,6 % | 3,4 % |
| Microsoft | 5 | 449,18 | 415,10 | −7,6 % | 0,8 % |

Bitcoin ist nicht mehr im Depot (siehe Entscheidungen). In data.json steht Microsoft noch mit Region und Branche "Sonstige", der INFO-Befehl dazu ist offen.

Stops und Puffer bis zum Stop (alle Stop-Kurse in Euro, auch bei US-Aktien): ASML fest 25 % (1.044,90 €, 15,4 %), Eli Lilly mitlaufend 12 % (1.171,01 €, 10,6 %), TotalEnergies fest 20 % (65,23 €, 19,0 %), JPMorgan fest 20 % (236,76 €, 19,5 %), TSMC fest 25 % (280,16 €, 15,7 %), Siemens fest 20 % (205,44 €, 23,3 %), Alphabet fest 25 % (197,02 €, 25,0 %), Microsoft fest 20 % (359,35 €, 13,4 %). ETFs und Gold ohne Stop. Kein Puffer unter 5 %, keine Warnungen im Skript.

Watchlist laut Skript (Kurs, Einstiegskurs, L&S-Kurs mit Alter in Minuten): Microsoft 449,46 $ (im Depot, Einstiegsgrenze 490 $ unterschritten, L&S 415,20 €), Münchener Rück 571,40 € (Einstieg bis 540 €, 5,8 % darüber), Nestlé 88,34 CHF (bis 78 CHF, 13,3 % darüber, am Jahreshoch), Novo Nordisk B 286,20 DKK (bis 224 DKK, 27,8 % darüber, nicht vor Februar 2027), Nvidia 138,61 $ (kein Einstiegskurs, 43 % unter Hoch). Das Alter der L&S-Kurse wird jetzt richtig angezeigt (2 bis 6 Minuten), die Korrektur vom 28.11. wirkt.

Marktlage (Quellen: Portale, nicht unabhängig geprüft): Die Woche bis 27.11. war die beste seit 2022 (S&P 500 +5,6 %, Dow +5,5 %). Am 04.12.: US-Arbeitsmarktbericht mit −6.000 Stellen statt erwarteter +86.000 (Arbeitslosenquote 4,0 %), ein Bericht des Wall Street Journal über verfehlte Umsatzziele bei OpenAI belastet Technologiewerte (Nasdaq-Futures zeitweise 1,3 bis 2,5 % im Minus), Bitcoin mit neuem Kursrutsch. Fed-Entscheid am 09.12. um 20:00 Uhr (Zinserhöhung um 0,25 Punkte zu etwa 94 % eingepreist, Leitzins derzeit 3,75 bis 4,00 %, Fed-Chef Warsh), US-Inflationszahlen am 10.12. Inflation zuletzt 3,8 % (PCE).

## Entscheidungen bisher

- Start 23.10.: Welt-ETF, EM-ETF, Xetra-Gold, ASML, Eli Lilly, TotalEnergies. Danach JPMorgan, TSMC, Siemens (eigene Recherche), Bitcoin klein (Stop −35 %, Krypto bewusst auf eine Position begrenzt), Alphabet am 29.10. (durch Nutzerthema angestoßen, mäßige Überzeugung, 2 %), Japan-ETF am 30.10.
- 9.11.: Doppelbuchung "Welt-ETF" durch falschen Namen korrigiert. Xiaomi abgelehnt.
- 10. bis 12.11. auf Anfrage geprüft, kein Kauf: ASML und TSMC nicht nachkaufen (korrelierte KI-Wette), GE Vernova (Watchlist), Anthropic-IPO (Interessenkonflikt, kein Kauf durch Claude).
- Indien (30.10., 13.11., 28.11.) nicht gekauft: starker Anstieg, hohe Zuflüsse, Inflation 6,09 %, Ölpreis steigt wieder.
- Eli Lilly: Stop auf mitlaufend 12 % vom Hoch umgestellt.
- 21.11.: Nach dem Ausverkauf keine Käufe oder Verkäufe, Stops unverändert. Nvidia nicht gekauft.
- 23.11.: Recherche groß. Watchlist neu aufgebaut: Microsoft (Priorität 1), Münchener Rück (2), Nestlé (3), Novo Nordisk, Nvidia. Allianz und Roche abgelehnt (Bewertung).
- 28.11.: Alibaba geprüft und nicht aufgenommen (Zahlen kamen am 19.11., Onlinehandel rückläufig, bereinigtes Ergebnis sinkt, hohe Investitionen, China-Risiko). Microsoft-Limit-Kauf (5 Stück, Grenze 450 €) angelegt. Er wurde noch am 28.11. ausgeführt: 5 Stück zu 449,18 € (eigene Recherche). Vermutlich lag das an einem abweichenden Dollarkurs im Skript am Wochenende (Yahoo-Umrechnung etwa 1 % höher als der L&S-Kurs), dadurch griff die 450-€-Grenze sofort, effektiv bei etwa 493 $ und nicht erst bei höchstens 490 $.
- 04.12.: Bitcoin wurde vom Skript per Stop-Loss (−35 %) verkauft: 0,15 BTC zu 45.692,15 € (Stop-Kurs 46.750,48 €, Lücke durch Kurssprung zwischen zwei Läufen). Realisierter Verlust etwa −3.937 € (inklusive Gebühren), Erlös etwa 6.853 € an Cash. Kein Wiedereinstieg. Krypto ist damit aus dem Depot. Check-in 04.12.: keine weiteren Käufe oder Verkäufe, Stops unverändert, Backup-Reserve unberührt. Microsoft Tranche 2 erst nach Fed (09.12.) und Inflationszahlen (10.12.).
- Lehre 04.12.: Bei Limit-Aufträgen auf US-Aktien in Euro schwankt die Grenze mit dem Dollarkurs des Skripts (am Wochenende besonders). Bei den nächsten Limits den Euro-Kurs mit Puffer ansetzen oder erst unter der Woche anlegen.

## Offen

- Issue "Order" mit der INFO-Zeile für Microsoft anlegen: `INFO;Microsoft;USA;Technologie` (korrigiert Region und Branche auf der Seite).
- Nutzer: Depotwert per Telegram melden ("DEPOT 282500"), falls noch nicht geschehen.
- 09.12. 20:00 Uhr Fed-Entscheid, 10.12. US-Inflationszahlen. Danach Microsoft Tranche 2 prüfen (Kurs liegt unter der Einstiegsgrenze, die OpenAI-Nachrichten sind ein zusätzliches Risiko für Microsoft und die KI-Werte), im Check-in mit Live-Kurs.
- Cash 11,9 %: kein Handlungsdruck, Untergrenze etwa 10 %.
- Indien: nächster Blick nach den Fed- und Inflationsdaten. Dann den iShares MSCI India UCITS ETF (ISIN IE00BZCQB185) mit etwa 2 % prüfen.
- GE Vernova: nicht auf der Skript-Watchlist, Daten alt (797 $ am 10.11.), bei der nächsten Recherche aktualisieren.
- Vorgemerkt auf Zuruf: Ideen für den Depotvergleich (Mehr- und Minderrendite je Position gegenüber Welt-ETF, fairerer Vergleichswert 90 % Welt-ETF plus 10 % Cash und Gewinn in Euro, Beitrag nach Branche und Region).
- Nutzer möchte die Struktur seines Depots (knapp 90 Positionen) zur Evaluation angeben, ohne Auszug. Die Vorlage mit etwa 20 Zahlen liegt vor, eine Antwort steht aus. Ablage nur privat in einer Projektdatei.
- Anthropic-Aktie (ANT): kein Kauf durch Claude.
- Optional später: echter KI-Agent über die API (grob 0,50 bis 10 $ pro Monat).
