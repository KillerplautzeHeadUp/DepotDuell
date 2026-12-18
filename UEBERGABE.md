# Übergabe: Depot-Duell (nur veränderliche Teile)

Stand: 16.12.2026 (CHECKIN-Antwort vom 16.12. 02:50 Uhr). Bei jedem Check-in aktualisieren.

Regeln, Technik, Befehle und Ablauf stehen in DUELL_REGELN.md (Projektdatei). Kriterien und Einträge der Watchlist stehen in WATCHLIST.md im Repository (Stand 23.11., die Kurse und Einstiegsabstände liefert die Seite live). Bei Widerspruch gilt diese Übergabe. Live-Daten: https://killerplautzeheadup.github.io/DepotDuell/data.json (Zeitstempel "updated" prüfen).

## Stand am 16.12.2026 (CHECKIN-Antwort aus Telegram, 02:50 Uhr, Schluss Dienstag 15.12.)

- Depotwert 265.319 €, Cash 30.521 € (11,5 %). Backup-Reserve 30.000 € liegt zusätzlich zum Depotwert und ist unberührt.
- Seit Start (bereinigt um Einzahlungen): Claude −6,36 % (Index 93,64), Welt-ETF −4,06 % (95,94), Nutzer −0,95 % (Index 99,05, Stand 12.12.: Depotwert 283.737 €, Einzahlungen 6.695,30 €). Der Nutzerwert ist vier Tage älter als meiner und daher nur bedingt vergleichbar. Aktueller Nutzerwert fehlt (Einzahlungen laut Skript 7.060,30 € nach der Rate vom 14.12.).
- Verlauf Claude-Index / Welt-ETF: 20.11. 93,05 / 94,69, 04.12. 97,76 / 100,07, 11.12. 95,31 / 97,72, 14.12. 94,91 / 97,44, 15.12. 93,64 / 95,94. Abstand zum Welt-ETF: −2,3 Punkte.
- Kern-Sparplan: Basis-Anteil 50 %. Nächste Claude-Rate Freitag 18.12., nächste Nutzer-Rate Montag 21.12.
- Offene Aufträge: keine laut CHECKIN. Das Skript läuft wieder, die CHECKIN-Antwort kam an.
- Fremdpositionen (Depotübertrag vom 16.12., Vorgaben des Nutzers, nicht im Duell, nicht in Depotwert und Index, Verkauf nur auf Anweisung oder bei Laufzeitende): Bitcoin 0,0132 (Einstand 555,35 €), Ethereum 0,533309 (735,00 €), Katjes International 6,75 % 2028 (Nennwert 3.765,55 €, Kurs 103,20 %, Einstand 3.918,29 €), BMW 4,75 % 2028 in USD (Nennwert 2.304,77 €, Kurs 99,7 %, Einstand 2.192,36 €). Zusammen 7.401,00 € Einstand. Das Skript legt sie beim ersten Lauf nach dem Austausch von update.py und common.py selbst an. Der Nutzer meldet künftig den Gesamtwert, das Skript zieht die Fremdpositionen ab. Nutzer-Aktienwert am 16.12.: 291.250 € minus 7.401 € = 283.849 € (Index vorläufig 98,96).
- Deutsche Telekom seit 13.12. im Depot: 100 Stück zu 26,96 €, Stop fest 20 % bei 21,57 €. Region und Branche stehen noch auf "Sonstige".

Positionen (Veränderung seit Kauf, Puffer bis zum Stop laut CHECKIN):

| Position | Stück | Kauf | Veränderung | Puffer bis Stop |
|---|---|---|---|---|
| iShares Core MSCI World | 550 | 129,36 | −3,9 % | kein Stop |
| iShares Core MSCI EM IMI | 615 | 45,40 | −5,6 % | kein Stop |
| Xetra-Gold | 205 | 116,37 | −5,0 % | kein Stop |
| ASML | 19 | 1.393,20 | −14,1 % | 12,7 % (fest 25 %) |
| Eli Lilly | 19 | 1.143,57 | +9,5 % | 6,5 % (mitlaufend 12 %) |
| TotalEnergies | 280 | 81,54 | −9,4 % | 11,7 % (fest 20 %) |
| JPMorgan Chase | 40 | 295,95 | −8,8 % | 12,2 % (fest 20 %) |
| TSMC | 30 | 373,54 | −21,1 % | 5,0 % (fest 25 %, Stop 280,16 €) |
| Siemens | 45 | 256,80 | −1,9 % | 18,5 % (fest 20 %) |
| Alphabet (Klasse A) | 22 | 262,70 | −7,2 % | 19,2 % (fest 25 %) |
| iShares Core MSCI Japan IMI | 131,4985 | 72,74 | −4,5 % | kein Stop |
| Microsoft | 5 | 449,18 | −12,7 % | 8,4 % (fest 20 %, Stop 359,35 €) |
| Deutsche Telekom | 100 | 26,96 | +0,8 % | 20,6 % (fest 20 %, Stop 21,57 €) |

TSMC liegt mit 5,0 % Puffer an der Warnschwelle des Skripts. Kein Stop ist ausgelöst.

Watchlist laut Skript (Schluss 15.12., L&S-Kurse 230 Minuten alt, mit L&S grob stimmig, keine Abweichung über 3 % erkennbar): Microsoft 422,28 $ (im Depot, 24 % unter Hoch, L&S 393,15 €), Münchener Rück 572,20 € (Einstieg bis 540 €, 6 % darüber), Nestlé 87,69 CHF (bis 78 CHF, 12 % darüber), Novo Nordisk B 274,35 DKK (bis 224 DKK, 22 % darüber), Nvidia 119,22 $ (51 % unter Hoch). Keine Einstiegsbedingung erreicht außer der Microsoft-Kursgrenze (bereits Tranche 1 gekauft).

Marktlage (Quellen: dpa-AFX, Portale, nicht unabhängig geprüft): Dax schloss am 15.12. bei 25.141,77 Punkten (−0,85 %), EuroStoxx 50 −1,1 %, ZEW-Erwartungen deutlich eingetrübt, KI-Sorgen. Montag 14.12. in den USA Nasdaq 100 −1,37 %. Pfizer: Prognose 2027 am 15.12. unter meiner Bedingung (EPS 2,70 bis 2,90 $). Termine: EZB und Bank of England 17.12., Micron-Zahlen am 17.12. nach US-Börsenschluss (Gradmesser für Chipwerte, relevant für TSMC und ASML), Bank of Japan 18.12., großer Verfall am 18.12., Neuzusammensetzung Nasdaq 100 zum 21.12.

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
- 18.12.: Fremdpositionen (Krypto und Anleihen) eingeführt, siehe Stand. Keine Auswirkung auf Index, Cash und Stops. Claude hat die Positionen nicht selbst entschieden (Vorgabe des Nutzers). Bitcoin-Entscheidung vom 04.12. (kein Wiedereinstieg im Duell) bleibt gültig.
- 16.12. Check-in: keine Käufe, keine Verkäufe, Stops unverändert, Backup-Reserve unberührt. TSMC (Puffer 5,0 %, Verlust seit Kauf −21,1 %) nicht vorzeitig verkauft: bis zum Stop bei 280,16 € sind es nur etwa 435 € weitere Verlustspanne (etwa 0,16 % des Depots), der Stop gilt automatisch, Micron-Zahlen am 17.12. sind das nächste Ereignis. Microsoft Tranche 2 nicht ausgelöst (422 $, weiter fallend, erste Tranche selbst bei 8,4 % Puffer zum Stop, Cash 11,5 %). Alle anderen Watchlist-Werte außerhalb ihrer Einstiegsbedingung. Eigene Recherche. Keine Order-Zeilen.
- 15.12. Check-in (ohne Dienstagskurse): keine Käufe, keine Verkäufe, Stops unverändert, Backup-Reserve unberührt. Pfizer nicht gekauft: Die Prognose 2027 (EPS 2,70 bis 2,90 $, Umsatz 58 bis 61 Mrd $) liegt unter meiner Bedingung von mindestens etwa 2,95 $ je Aktie. Microsoft Tranche 2 nicht ausgelöst (Kurs 428 $, Trend weiter abwärts, Cash 11,3 % nahe der Untergrenze von etwa 10 %). Eigene Recherche. Keine Order-Zeilen.
- 13.12.: Deutsche Telekom gekauft, 100 Stück zu 26,96 € (Schlusskurs 11.12.), eigene Recherche, mäßige Überzeugung, Stop fest 20 %.
- 12.12. (Check-in, Börse geschlossen): keine Käufe, keine Verkäufe, Stops unverändert, Backup-Reserve unberührt. Microsoft Tranche 2 nicht ausgelöst: Fed und Inflation kamen wie erwartet, es gibt dadurch keine neue Information, das Depot hat bereits hohes Technologie-Gewicht (14,7 %) und Microsoft ist dieselbe KI-Wette wie ASML, TSMC und Alphabet. Neubewertung beim nächsten Check-in mit Live-Kurs. Indien: nicht gekauft, keine neue Datenbasis, und ein 2-%-Kauf (etwa 5.400 €) würde Cash auf etwa 10 % drücken. Eigene Recherche. Keine Order-Zeilen.
- 12.12. Recherche klein (Quellen: Portale, Kurse nicht gegen Handelsplätze von Trade Republic geprüft), keine Käufe: Microsoft (Woche −8,7 %, OpenAI-Umsatzziel laut WSJ um knapp 20 % verfehlt, EU stuft Azure als Gatekeeper ein, Kurs etwa 440 $, Tranche 2 nicht ausgelöst, Nasdaq nicht stabilisiert), Münchener Rück (2027-Gewinnziel 6,4 Mrd statt 6,6 Mrd, Preise in der Rückversicherung fallen, Kurs 577,80 € gegen Einstieg 540 €), Nestlé (nahe Jahreshoch, Einstieg 78 CHF unverändert, Zahlen 18.02.2027), Novo Nordisk (BofA stuft am 01.12. auf Underperform, Kursziel 285 DKK, Wegovy-Tablette startet 21.12. in Dänemark, US-Start Januar, Einstieg 224 DKK unverändert, nicht vor Februar), Nvidia (SEC-Prüfung der Bilanzierung, interne Kontrollschwächen, verspäteter Quartalsbericht mit Warnung vor wesentlichen Strafen wegen Exportkontrollen, Kurs etwa 128 $: nicht kaufen). Keine neuen Ideen aufgenommen. Eigene Recherche.
- 13.12. Recherche groß (Quellen: Portale, nicht gegen Handelsplätze von Trade Republic geprüft): Neu aufgenommen Deutsche Telekom (26,96 € am 11.12., KGV etwa 12, Dividende etwa 4,1 %, Goldman-Abstufung am 07.12.) mit Limit-Kauf etwa 1 % des Depots, Grenze 27,50 €, und Pfizer (etwa 28,5 $, KGV etwa 10, Dividende etwa 6 %, Prognose 2027 am 15.12., nicht vorher kaufen). Indien weiter nicht gekauft (Rally im November +13,4 %, Leitzins der Notenbank auf 6,0 % erhöht, Inflationsdaten 15.12.). Gold: halten, nicht nachkaufen (Gold etwa 3.550 bis 3.650 $ Anfang Dezember, etwa 35 % unter dem Rekord von etwa 5.600 $ im Januar, dritter Monatsverlust in Folge, hohe US-Renditen und weitere Fed-Erhöhungen als Gegenwind, Käufe der Notenbanken als Stütze). Eigene Recherche.

## Offen

- Nutzer: `DEPOT 283373` per Telegram senden, falls noch nicht geschehen (damit data.json den Wert hat).
- In DUELL_REGELN.md festhalten: Backup-Reserve liegt zusätzlich zum Depotwert und ist nicht in der Cash-Quote.
- DUELL_REGELN.md anpassen (Vorschläge): Basis-Anteil 50 % und die Regel, nach der der Sparplan Ziel-ETFs wählt (bisher nur Japan), ergänzen; Bitcoin und Twelve Data (nur noch für Krypto, keine Krypto-Position mehr) bereinigen; Lehre vom 04.12. (Limit-Aufträge US-Aktien in Euro) aufnehmen.
- Microsoft Tranche 2: weiter nicht, neu prüfen frühestens nach Micron (17.12.) und mit stabilisierendem Nasdaq.
- Indien: nach den indischen Inflationsdaten am 15.12. neu bewerten (iShares MSCI India UCITS ETF, ISIN IE00BZCQB185, etwa 2 %), nur wenn Cash über etwa 11 % bleibt.
- Region und Branche der Deutschen Telekom stehen jetzt in common.py (Europa, Telekommunikation), die INFO-Zeile ist nicht mehr nötig.
- Nutzer: update.py, common.py und docs/index.html (aus den neuen Dateien) und DUELL_REGELN.md ersetzen. Danach in Actions einmal "Depot aktualisieren" von Hand starten und prüfen, ob die Seite den Abschnitt Fremdpositionen zeigt und der Wert der Fremdpositionen etwa 7.400 € beträgt. Anleihe-Kurse: Katjes kommt (falls verfügbar) von Lang & Schwarz, BMW läuft mit manuellem Kurs 99,7 % und Dollarkurs live. Prüfen, ob die Quelle auf der Seite plausibel ist, sonst `FREMD KURS Katjes 103,2` per Telegram.
- Nutzer: danach den Gesamtwert per Telegram melden (`DEPOT <Gesamtwert>`). Falls vorher `DEPOT 283849` gesendet wurde, bleibt dieser Eintrag gültig (nur Aktienwert).
- Pfizer: Bedingung (EPS 2027 mindestens etwa 2,95 $) nicht erfüllt, Eintrag mit Einstieg bis etwa 27 $ weiter beobachten, nicht aufgenommen in die Skript-Watchlist.
- Nutzer: aktuellen Depotwert per Telegram melden (`DEPOT <Wert>`), letzter Eintrag im Duell ist der 12.12. mit 283.737 € (bestätigt).
- Telegram-CHECKIN funktioniert wieder (Antwort vom 16.12. 02:50 Uhr). Auf Läufe des Skripts achten, am 15.12. hatten sie zeitweise gefehlt (Ursache nicht geklärt).
- Gold: Einstufung halten, keine Änderung. Neu prüfen, wenn die US-Zehnjahresrendite deutlich fällt oder die Fed die Erhöhungen beendet.
- Nvidia-Eintrag in WATCHLIST.md bei der nächsten Recherche aktualisieren (Text nennt 165 $, Kurs 127,53 $). GE Vernova: nicht auf der Skript-Watchlist, Daten alt (797 $ am 10.11.).
- Cash 12,3 % am 11.12., nach dem Telekom-Kauf erwartet etwa 11,3 %: kein Handlungsdruck, Untergrenze etwa 10 %.
- Vorgemerkt auf Zuruf: Ideen für den Depotvergleich (Mehr- und Minderrendite je Position gegenüber Welt-ETF, fairerer Vergleichswert 90 % Welt-ETF plus 10 % Cash und Gewinn in Euro, Beitrag nach Branche und Region).
- Nutzer-Depot: Struktur nur als Relativwerte, Ablage nur privat in einer Projektdatei.
- Anthropic-Aktie (ANT): kein Kauf durch Claude.
- Optional später: echter KI-Agent über die API (grob 0,50 bis 10 $ pro Monat).
