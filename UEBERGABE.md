# Übergabe: Depot-Duell (nur veränderliche Teile)

Stand: 13.12.2026 (Daten vom 11.12. 23:46 Uhr). Bei jedem Check-in aktualisieren.

Regeln, Technik, Befehle und Ablauf stehen in DUELL_REGELN.md (Projektdatei). Kriterien und Einträge der Watchlist stehen in WATCHLIST.md im Repository (Stand 23.11., die Kurse und Einstiegsabstände liefert die Seite live). Bei Widerspruch gilt diese Übergabe. Live-Daten: https://killerplautzeheadup.github.io/DepotDuell/data.json (Zeitstempel "updated" prüfen).

## Stand am 11.12.2026 (Börsenschluss Freitag)

- Depotwert 270.065,92 €, Cash 33.217,78 € (12,3 %). Backup-Reserve 30.000 € unberührt und zusätzlich zum Depotwert (weder im Depotwert noch in der Cash-Quote enthalten, laut Nutzer am 12.12.).
- Seit Start (bereinigt um Einzahlungen): Claude −4,69 % (Index 95,31), Welt-ETF −2,28 % (97,72). Nutzer: Depotwert 283.373 € (gemeldet am 12.12. im Chat, Telegram-Meldung `DEPOT 283373` gegebenenfalls noch nötig), Einzahlungen 6.695,30 €, Index 98,92 (−1,08 %). Der Nutzer liegt damit 3,6 Punkte vor Claude und 1,2 Punkte vor dem Welt-ETF. Vorheriger Eintrag 04.12.: 98,74.
- Verlauf Claude-Index / Welt-ETF: 20.11. 93,05 / 94,69, 04.12. 97,76 / 100,07, 07.12. 96,81 / 98,58, 09.12. 96,73 / 99,02, 11.12. 95,31 / 97,72. Abstand zum Welt-ETF seit 04.12. etwa gleich geblieben (−2,3 auf −2,4 Punkte). Freitag 11.12.: Depot −1,1 %, Welt-ETF −0,8 %.
- Risiko laut Skript (39 Messpunkte): größter Rückgang Claude −8,95 %, Welt-ETF −7,19 %, Volatilität 21,5 %, Beta 0,98.
- Kern-Sparplan: Basis-Anteil 50 %, wirksam 50 %. Am 11.12. 2,5784 Stück Japan-ETF zu 70,78 €. Alle Sparplan-Käufe seit 06.11. gingen in den Japan-ETF. Ist-Gewichte im Kern: Welt 65,8 %, Schwellenländer 25,5 %, Japan 8,7 % (Ziel 60/20/20).
- Nächste Montagsrate des Nutzers am 14.12. (wird automatisch gezählt). Nächste Claude-Rate am 18.12.
- Offene Aufträge laut data.json: keine. Warnungen im Skript: keine.

Positionen (Stück, Kaufkurs, Skript-Kurs 11.12. 23:46 Yahoo, nicht gegen Handelsplätze von Trade Republic gegengeprüft, Veränderung seit Kauf, Gewicht):

| Position | Stück | Kauf | Kurs | Veränderung | Gewicht |
|---|---|---|---|---|---|
| iShares Core MSCI World | 550 | 129,36 | 126,64 | −2,1 % | 25,8 % |
| iShares Core MSCI EM IMI | 615 | 45,40 | 43,94 | −3,2 % | 10,0 % |
| Xetra-Gold | 205 | 116,37 | 110,63 | −4,9 % | 8,4 % |
| ASML | 19 | 1.393,20 | 1.214,80 | −12,8 % | 8,5 % |
| Eli Lilly | 19 | 1.143,57 | 1.274,08 | +11,4 % | 9,0 % |
| TotalEnergies | 280 | 81,54 | 76,13 | −6,6 % | 7,9 % |
| JPMorgan Chase | 40 | 295,95 | 280,70 | −5,2 % | 4,2 % |
| TSMC | 30 | 373,54 | 306,71 | −17,9 % | 3,4 % |
| Siemens | 45 | 256,80 | 260,10 | +1,3 % | 4,3 % |
| Alphabet (Klasse A) | 22 | 262,70 | 249,14 | −5,2 % | 2,0 % |
| iShares Core MSCI Japan IMI | 131,4985 | 72,74 | 70,24 | −3,4 % | 3,4 % |
| Microsoft | 5 | 449,18 | 407,66 | −9,2 % | 0,8 % |
| Deutsche Telekom (neu 13.12., in state.json gebucht, data.json noch nicht aktualisiert) | 100 | 26,96 | 26,96 | 0,0 % | 1,0 % |

Größte Beiträge (unrealisiert, €): Eli Lilly +2.480, ASML −3.390, TSMC −2.005, TotalEnergies −1.515, Welt-ETF −1.497, Xetra-Gold −1.177, EM-ETF −896. Realisiert: Bitcoin etwa −3.937 € (Stop 04.12.).

Stops und Puffer bis zum Stop (Stop-Kurse in Euro): ASML fest 25 % (1.044,90 €, 14,0 %), Eli Lilly mitlaufend 12 % (1.171,01 €, 8,1 %), TotalEnergies fest 20 % (65,23 €, 14,3 %), JPMorgan fest 20 % (236,76 €, 15,7 %), TSMC fest 25 % (280,16 €, 8,7 %), Siemens fest 20 % (205,44 €, 21,0 %), Alphabet fest 25 % (197,02 €, 20,9 %), Microsoft fest 20 % (359,35 €, 11,9 %). ETFs und Gold ohne Stop. Kein Puffer unter 5 %.

Watchlist laut Skript: Microsoft 439,91 $ (im Depot, Einstiegsgrenze 490 $ unterschritten, L&S 407,90 €), Münchener Rück 577,80 € (Einstieg bis 540 €, 7,0 % darüber), Nestlé 87,31 CHF (bis 78 CHF, 11,9 % darüber), Novo Nordisk B 286,55 DKK (bis 224 DKK, 27,9 % darüber, nicht vor Februar 2027), Nvidia 127,53 $ (kein Einstiegskurs, 47,6 % unter Hoch; der Begründungstext nennt noch 165 $ vom 23.11. und ist veraltet).

Marktlage (Quellen: Portale, nicht unabhängig geprüft): Fed hat am 09.12. den Leitzins um 0,25 Punkte auf 4,00 bis 4,25 % erhöht (wie erwartet). US-Inflation November am 10.12.: 3,7 % zum Vorjahr, Kernrate 2,9 %, −0,1 % zum Vormonat, jeweils wie erwartet. Zum Wochenende Verluste an den Börsen (Zinssorgen, KI-Sorgen). Nächste Termine: EZB 17.12. (Erhöhung erwartet), Bank of Japan 18.12.

## Entscheidungen bisher

- Start 23.10.: Welt-ETF, EM-ETF, Xetra-Gold, ASML, Eli Lilly, TotalEnergies. Danach JPMorgan, TSMC, Siemens (eigene Recherche), Bitcoin klein (Stop −35 %, Krypto bewusst auf eine Position begrenzt), Alphabet am 29.10. (durch Nutzerthema angestoßen, mäßige Überzeugung, 2 %), Japan-ETF am 30.10.
- 9.11.: Doppelbuchung "Welt-ETF" durch falschen Namen korrigiert. Xiaomi abgelehnt.
- 10. bis 12.11. auf Anfrage geprüft, kein Kauf: ASML und TSMC nicht nachkaufen (korrelierte KI-Wette), GE Vernova (Watchlist), Anthropic-IPO (Interessenkonflikt, kein Kauf durch Claude).
- Indien (30.10., 13.11., 28.11.) nicht gekauft: starker Anstieg, hohe Zuflüsse, Inflation 6,09 %, Ölpreis steigt wieder.
- Eli Lilly: Stop auf mitlaufend 12 % vom Hoch umgestellt.
- 21.11.: Nach dem Ausverkauf keine Käufe oder Verkäufe, Stops unverändert. Nvidia nicht gekauft.
- 23.11.: Recherche groß. Watchlist neu aufgebaut: Microsoft (Priorität 1), Münchener Rück (2), Nestlé (3), Novo Nordisk, Nvidia. Allianz und Roche abgelehnt (Bewertung).
- 28.11.: Alibaba geprüft und nicht aufgenommen. Microsoft-Limit-Kauf (5 Stück, Grenze 450 €) angelegt und noch am 28.11. ausgeführt: 5 Stück zu 449,18 € (eigene Recherche), wegen abweichendem Dollarkurs im Skript am Wochenende effektiv bei etwa 493 $.
- 04.12.: Bitcoin vom Skript per Stop-Loss (−35 %) verkauft: 0,15 BTC zu 45.692,15 €, realisierter Verlust etwa −3.937 €. Kein Wiedereinstieg, Krypto ist aus dem Depot. Keine weiteren Käufe oder Verkäufe.
- Lehre 04.12.: Bei Limit-Aufträgen auf US-Aktien in Euro schwankt die Grenze mit dem Dollarkurs des Skripts (am Wochenende besonders). Bei den nächsten Limits den Euro-Kurs mit Puffer ansetzen oder erst unter der Woche anlegen.
- 13.12.: Deutsche Telekom gekauft, 100 Stück zu 26,96 € (Schlusskurs 11.12.), eigene Recherche, mäßige Überzeugung, Stop fest 20 %.
- 12.12. (Check-in, Börse geschlossen): keine Käufe, keine Verkäufe, Stops unverändert, Backup-Reserve unberührt. Microsoft Tranche 2 nicht ausgelöst: Fed und Inflation kamen wie erwartet, es gibt dadurch keine neue Information, das Depot hat bereits hohes Technologie-Gewicht (14,7 %) und Microsoft ist dieselbe KI-Wette wie ASML, TSMC und Alphabet. Neubewertung beim nächsten Check-in mit Live-Kurs. Indien: nicht gekauft, keine neue Datenbasis, und ein 2-%-Kauf (etwa 5.400 €) würde Cash auf etwa 10 % drücken. Eigene Recherche. Keine Order-Zeilen.
- 12.12. Recherche klein (Quellen: Portale, Kurse nicht gegen Handelsplätze von Trade Republic geprüft), keine Käufe: Microsoft (Woche −8,7 %, OpenAI-Umsatzziel laut WSJ um knapp 20 % verfehlt, EU stuft Azure als Gatekeeper ein, Kurs etwa 440 $, Tranche 2 nicht ausgelöst, Nasdaq nicht stabilisiert), Münchener Rück (2027-Gewinnziel 6,4 Mrd statt 6,6 Mrd, Preise in der Rückversicherung fallen, Kurs 577,80 € gegen Einstieg 540 €), Nestlé (nahe Jahreshoch, Einstieg 78 CHF unverändert, Zahlen 18.02.2027), Novo Nordisk (BofA stuft am 01.12. auf Underperform, Kursziel 285 DKK, Wegovy-Tablette startet 21.12. in Dänemark, US-Start Januar, Einstieg 224 DKK unverändert, nicht vor Februar), Nvidia (SEC-Prüfung der Bilanzierung, interne Kontrollschwächen, verspäteter Quartalsbericht mit Warnung vor wesentlichen Strafen wegen Exportkontrollen, Kurs etwa 128 $: nicht kaufen). Keine neuen Ideen aufgenommen. Eigene Recherche.
- 13.12. Recherche groß (Quellen: Portale, nicht gegen Handelsplätze von Trade Republic geprüft): Neu aufgenommen Deutsche Telekom (26,96 € am 11.12., KGV etwa 12, Dividende etwa 4,1 %, Goldman-Abstufung am 07.12.) mit Limit-Kauf etwa 1 % des Depots, Grenze 27,50 €, und Pfizer (etwa 28,5 $, KGV etwa 10, Dividende etwa 6 %, Prognose 2027 am 15.12., nicht vorher kaufen). Indien weiter nicht gekauft (Rally im November +13,4 %, Leitzins der Notenbank auf 6,0 % erhöht, Inflationsdaten 15.12.). Gold: halten, nicht nachkaufen (Gold etwa 3.550 bis 3.650 $ Anfang Dezember, etwa 35 % unter dem Rekord von etwa 5.600 $ im Januar, dritter Monatsverlust in Folge, hohe US-Renditen und weitere Fed-Erhöhungen als Gegenwind, Käufe der Notenbanken als Stütze). Eigene Recherche.

## Offen

- Nutzer: `DEPOT 283373` per Telegram senden, falls noch nicht geschehen (damit data.json den Wert hat).
- In DUELL_REGELN.md festhalten: Backup-Reserve liegt zusätzlich zum Depotwert und ist nicht in der Cash-Quote.
- DUELL_REGELN.md anpassen (Vorschläge): Basis-Anteil 50 % und die Regel, nach der der Sparplan Ziel-ETFs wählt (bisher nur Japan), ergänzen; Bitcoin und Twelve Data (nur noch für Krypto, keine Krypto-Position mehr) bereinigen; Lehre vom 04.12. (Limit-Aufträge US-Aktien in Euro) aufnehmen.
- Microsoft Tranche 2 prüfen mit Live-Kurs (Kurs liegt unter der Einstiegsgrenze, Risiko KI-Werte).
- Indien: nach den indischen Inflationsdaten am 15.12. neu bewerten (iShares MSCI India UCITS ETF, ISIN IE00BZCQB185, etwa 2 %), nur wenn Cash über etwa 11 % bleibt.
- Deutsche Telekom: Nutzer meldet am 13.12. den Kauf von 100 Stück zum Xetra-Schlusskurs 26,96 € (Kosten 2.696 € plus 1 € Gebühr). Stop fest 20 % wäre 21,57 €. Laut Screenshot des Nutzers steht der Kauf einmal in state.json unter trades (13.12., 100 Stück, 26,96 €, Gebühr 1 €, Vermerk Limit-Auftrag), also als Limit-Auftrag ausgeführt und kein Doppelkauf sichtbar. Beim nächsten Lauf in data.json prüfen: Position mit Stop 21,57 €, Cash etwa 30.520 € (11,3 %), keine offenen Aufträge. Pfizer: nach der Prognose am 15.12. prüfen.
- Gold: Einstufung halten, keine Änderung. Neu prüfen, wenn die US-Zehnjahresrendite deutlich fällt oder die Fed die Erhöhungen beendet.
- Nvidia-Eintrag in WATCHLIST.md bei der nächsten Recherche aktualisieren (Text nennt 165 $, Kurs 127,53 $). GE Vernova: nicht auf der Skript-Watchlist, Daten alt (797 $ am 10.11.).
- Cash 12,3 % am 11.12., nach dem Telekom-Kauf erwartet etwa 11,3 %: kein Handlungsdruck, Untergrenze etwa 10 %.
- Vorgemerkt auf Zuruf: Ideen für den Depotvergleich (Mehr- und Minderrendite je Position gegenüber Welt-ETF, fairerer Vergleichswert 90 % Welt-ETF plus 10 % Cash und Gewinn in Euro, Beitrag nach Branche und Region).
- Nutzer-Depot: Struktur nur als Relativwerte, Ablage nur privat in einer Projektdatei.
- Anthropic-Aktie (ANT): kein Kauf durch Claude.
- Optional später: echter KI-Agent über die API (grob 0,50 bis 10 $ pro Monat).
