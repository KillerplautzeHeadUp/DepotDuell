# Übergabe: Depot-Duell (nur veränderliche Teile)

Stand: 13.12.2026 (Daten vom 11.12. 23:46 Uhr). Bei jedem Check-in aktualisieren.

Regeln, Technik, Befehle und Ablauf stehen in DUELL_REGELN.md (Projektdatei). Kriterien und Einträge der Watchlist stehen in WATCHLIST.md im Repository (Stand 23.11., die Kurse und Einstiegsabstände liefert die Seite live). Bei Widerspruch gilt diese Übergabe. Live-Daten: https://killerplautzeheadup.github.io/DepotDuell/data.json (Zeitstempel "updated" prüfen).

## Stand am 15.12.2026 (data.json vom 15.12. 01:13 Uhr, also Schluss Montag 14.12.; Dienstagskurse fehlen, die Läufe vom 15.12. waren am Abend nicht sichtbar)

- Depotwert 268.937,00 €, Cash 30.520,78 € (11,3 %). Backup-Reserve 30.000 € liegt zusätzlich zum Depotwert und ist unberührt.
- Seit Start (bereinigt um Einzahlungen): Claude −5,09 % (Index 94,91), Welt-ETF −2,56 % (97,44). Nutzer: letzter Eintrag 12.12., Depotwert 283.737 € laut data.json (im Chat gemeldet: 283373, vermutlich Zahlendreher, klären), Einzahlungen damals 6.695,30 €, Index 99,05. Einzahlungen jetzt 7.060,30 € (14.12. gezählt). Aktueller Nutzerwert fehlt.
- Verlauf Claude-Index / Welt-ETF: 20.11. 93,05 / 94,69, 04.12. 97,76 / 100,07, 11.12. 95,31 / 97,72, 15.12. 94,91 / 97,44. Abstand zum Welt-ETF: −2,4 (11.12.), −2,5 (15.12.).
- Risiko laut Skript (42 Messpunkte): größter Rückgang Claude −8,95 %, Welt-ETF −7,19 %, Volatilität 20,7 %, Beta 0,98.
- Kern-Sparplan: Basis-Anteil 50 %, wirksam 50 %. Nächste Claude-Rate Freitag 18.12., nächste Nutzer-Rate Montag 21.12.
- Offene Aufträge: keine. Warnungen im Skript: keine.
- Deutsche Telekom seit 13.12. im Depot: 100 Stück zu 26,96 € (Limit-Auftrag, ausgeführt zum Schlusskurs vom 11.12.), Stop fest 20 % bei 21,57 €. Region und Branche stehen noch auf "Sonstige".

Positionen (Skript-Kurs Schluss 14.12. Yahoo, nicht gegen Handelsplätze von Trade Republic geprüft):

| Position | Stück | Kauf | Kurs | Veränderung | Gewicht |
|---|---|---|---|---|---|
| iShares Core MSCI World | 550 | 129,36 | 126,28 | −2,4 % | 25,8 % |
| iShares Core MSCI EM IMI | 615 | 45,40 | 43,75 | −3,6 % | 10,0 % |
| Xetra-Gold | 205 | 116,37 | 109,68 | −5,8 % | 8,4 % |
| ASML | 19 | 1.393,20 | 1.214,60 | −12,8 % | 8,6 % |
| Eli Lilly | 19 | 1.143,57 | 1.269,01 | +11,0 % | 9,0 % |
| TotalEnergies | 280 | 81,54 | 76,00 | −6,8 % | 7,9 % |
| JPMorgan Chase | 40 | 295,95 | 273,74 | −7,5 % | 4,1 % |
| TSMC | 30 | 373,54 | 300,83 | −19,5 % | 3,4 % |
| Siemens | 45 | 256,80 | 259,95 | +1,2 % | 4,3 % |
| Alphabet (Klasse A) | 22 | 262,70 | 248,14 | −5,5 % | 2,0 % |
| iShares Core MSCI Japan IMI | 131,4985 | 72,74 | 70,46 | −3,1 % | 3,4 % |
| Microsoft | 5 | 449,18 | 398,56 | −11,3 % | 0,7 % |
| Deutsche Telekom | 100 | 26,96 | 27,18 | +0,8 % | 1,0 % |

Stops und Puffer bis zum Stop (Stop-Kurse in Euro): ASML fest 25 % (1.044,90 €, 14,0 %), Eli Lilly mitlaufend 12 % (1.171,01 €, 7,7 %), TotalEnergies fest 20 % (65,23 €, 14,2 %), JPMorgan fest 20 % (236,76 €, 13,5 %), TSMC fest 25 % (280,16 €, 6,9 %), Siemens fest 20 % (205,44 €, 21,0 %), Alphabet fest 25 % (197,02 €, 20,6 %), Microsoft fest 20 % (359,35 €, 9,8 %), Deutsche Telekom fest 20 % (21,57 €, 20,6 %). ETFs und Gold ohne Stop. Kein Puffer unter 5 %, am engsten TSMC und Eli Lilly.

Watchlist laut Skript (14.12., L&S-Kurse 133 Minuten alt): Microsoft 428,19 $ (im Depot, Einstiegsgrenze 490 $ unterschritten), Münchener Rück 572,80 € (Einstieg bis 540 €, 6,1 % darüber), Nestlé 87,37 CHF (bis 78 CHF, 12,0 % darüber), Novo Nordisk B 278,90 DKK (bis 224 DKK, 24,5 % darüber, nicht vor Februar 2027), Nvidia 123,62 $ (kein Einstiegskurs, 49,2 % unter Hoch). Pfizer ist noch nicht auf der Skript-Watchlist.

Marktlage (Quellen: Portale, nicht unabhängig geprüft): Fed am 09.12. um 0,25 Punkte auf 4,00 bis 4,25 % erhöht, US-Inflation November 3,7 %, beides wie erwartet. Pfizer hat am 15.12. die Prognose 2027 vorgelegt: Umsatz 58 bis 61 Mrd $ (2026: 62 bis 64 Mrd $), bereinigter Gewinn je Aktie 2,70 bis 2,90 $ (2026: 2,95 bis 3,05 $, bestätigt), keine Aktienrückkäufe. Nächste Termine: EZB 17.12., Bank of Japan 18.12.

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
- 15.12. Check-in (ohne Dienstagskurse): keine Käufe, keine Verkäufe, Stops unverändert, Backup-Reserve unberührt. Pfizer nicht gekauft: Die Prognose 2027 (EPS 2,70 bis 2,90 $, Umsatz 58 bis 61 Mrd $) liegt unter meiner Bedingung von mindestens etwa 2,95 $ je Aktie. Microsoft Tranche 2 nicht ausgelöst (Kurs 428 $, Trend weiter abwärts, Cash 11,3 % nahe der Untergrenze von etwa 10 %). Eigene Recherche. Keine Order-Zeilen.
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
- Order mit INFO-Zeile für Deutsche Telekom anlegen: `INFO;Deutsche Telekom;Europa;Telekommunikation` (korrigiert Region und Branche auf der Seite).
- Pfizer: Bedingung (EPS 2027 mindestens etwa 2,95 $) nicht erfüllt, Eintrag mit Einstieg bis etwa 27 $ weiter beobachten, nicht aufgenommen in die Skript-Watchlist.
- Nutzer: aktuellen Depotwert per Telegram melden und klären, ob 283.373 oder 283.737 € am 12.12. stimmte.
- Datenalter: data.json zeigte am 15.12. abends noch den Stand vom 15.12. 01:13. Prüfen, ob die Läufe vom Dienstag liefen oder die Seite zwischengespeichert ist (CHECKIN in Telegram).
- Gold: Einstufung halten, keine Änderung. Neu prüfen, wenn die US-Zehnjahresrendite deutlich fällt oder die Fed die Erhöhungen beendet.
- Nvidia-Eintrag in WATCHLIST.md bei der nächsten Recherche aktualisieren (Text nennt 165 $, Kurs 127,53 $). GE Vernova: nicht auf der Skript-Watchlist, Daten alt (797 $ am 10.11.).
- Cash 12,3 % am 11.12., nach dem Telekom-Kauf erwartet etwa 11,3 %: kein Handlungsdruck, Untergrenze etwa 10 %.
- Vorgemerkt auf Zuruf: Ideen für den Depotvergleich (Mehr- und Minderrendite je Position gegenüber Welt-ETF, fairerer Vergleichswert 90 % Welt-ETF plus 10 % Cash und Gewinn in Euro, Beitrag nach Branche und Region).
- Nutzer-Depot: Struktur nur als Relativwerte, Ablage nur privat in einer Projektdatei.
- Anthropic-Aktie (ANT): kein Kauf durch Claude.
- Optional später: echter KI-Agent über die API (grob 0,50 bis 10 $ pro Monat).
