# Lkw-Ölverdrängung (HDV): Überarbeitete Entscheidungen

Stand 27.12.2026. Ersetzt die Entscheidungsnotiz vom 24.12.2026. Neu ist Entscheidung I (Fahrleistung schwere Lkw). Angepasst sind Punkt 2 sowie A, B und G, weil sie durch spätere Entscheidungen überholt sind; die Änderungen sind jeweils gekennzeichnet. Bezug: Konzept „261220_RECH_HDV-Oelverdrängung-Konzept“ (letzte Fassung), Klartext-Fassung vom 24.12.2026, Pkw-Entscheidungen „261227_PKW-Überarbeitete-Entscheidungen“ und Prüfbericht von CC zur Fahrleistung schwerer Lkw vom 27.12.2026.

## Bereits im Konzept festgelegt

1. Einzige Verkaufsreihe ist der ICCT Global EV Market Monitor, quartalsweise ab Q1 2020. Fahrzeuge vor 2020 fehlen, das ist akzeptiert.
2. Die Gesamtgrafik rechnet in Kraftstoffbarrel (Benzin plus Diesel). (Geändert 27.12.: Seit der Pkw-Entscheidung P4 rechnet auch die Pkw-Grafik in Kraftstoffbarrel. Ein Rohöläquivalent erscheint nur in der Jahreskachel, über den Verarbeitungsgewinn, Faktor 0,961.)
3. Brennstoffzellen-Lkw werden wie Batterie-Lkw behandelt.
4. Kpler (230.000 b/d, Jahreswert 2026) ist Gegenprobe, keine Rechengröße.
5. Drei Skripte: Pkw-Skript unverändert, neues Lkw-Skript, Kombinationsskript auf Quartalsbasis.

## Entscheidungen vom 24.12.2026

**A: Pkw-Modell.** Option 1. Das Pkw-Modell bleibt vorerst unverändert, die Lücke zu IEA und Goldman Sachs wird offen ausgewiesen. Ein eigener Rechercheauftrag zu anderen Studien läuft. Nach dem Bau des Modells wird damit abgeglichen und gegebenenfalls justiert.
(Geändert 27.12.: Das Pkw-Modell ist inzwischen überarbeitet, siehe „261227_PKW-Überarbeitete-Entscheidungen“, P1 bis P9.)

**B: Kachel auf der Startseite.** Vertagt. Das Modell entsteht zunächst in einem eigenen Test-Repository. Erst nach dem Test wird es in das CEM-Repository und die Website übernommen. Die Kachel wird dann entschieden.
(Geändert 27.12.: Im Test-Repository gibt es seit 25.12. eine Jahreskachel mit zwei Werten, Kraftstoff und Rohöläquivalent. Die fehlenden Perioden des Jahres werden mit den Verkäufen der letzten Ist-Periode fortgeschrieben. Über die Übernahme in die Live-Website ist noch nicht entschieden.)

**D: Busse.** Bleiben im Modell außen vor. Website und Methodik erhalten eine Anmerkung zum Wissensstand, sinngemäß: Möglich wäre später, den Bestand des Verkehrsministeriums (551.400 New-Energy-Busse Ende 2025) als feste Größe einzusetzen. Damit kämen grob 161.000 Barrel pro Tag hinzu. Weil Verbrauch, Fahrleistung und der Anteil früherer Gasbusse geschätzt sind, liegt die Schätzspanne zwischen 83.000 und 280.000 Barrel. Die 551.400 enthalten zudem Plug-in-Hybride.
Hinweis: Die Spanne entsteht aus ±20 Prozent auf drei geschätzte Werte und ist keine aus Quellen belegte Spanne.

**G: Zeitraum.** ICCT bleibt der Standard. Die Gesamtzahl (Pkw plus Lkw) beruht auf Quartalen und endet mit dem letzten ICCT-Quartal, derzeit Q2 2026. Veröffentlicht ICCT neue Daten, werden die Pkw-Werte bis zu diesem Quartal nachgezogen. Keine Fortschreibung aus Fremdquellen, keine Projektion.
Folge: Der Vergleich mit Kpler (Jahreswert 2026) ist erst nach Veröffentlichung von Q4 2026 sauber möglich.
(Geändert 27.12.: G gilt weiter für alle Grafiken. Ausnahme ist allein die Jahreskachel (siehe B), die fehlende Quartale mit den Verkäufen des letzten ICCT-Quartals fortschreibt und das ausweist.)

**H: Energiebilanz.** Ja, sie kommt in die erste Version.
- WTT Diesel = 1,26 (JEC WTW v5): freigegeben.
- Betonmischer: kein eigener Wert nötig. ID-637 ordnet Betonmischer ausdrücklich den Kippern zu (Fußnote 2). Mischer erhalten deshalb dieselben Werte wie Kipper, beim Diesel wie beim Strom.
- Kipper: Strom- und Dieselwert aus derselben Klasse 16 bis 20 t (siehe E). Stromverbrauch laut ID-637 Tabelle B2 (2024): 81,3 kWh/100 km.
- Schwere Lkw gewichtet: 0,73 × 169,0 + 0,27 × 81,3 ≈ 145 kWh/100 km.
- Mittellkw: 28,7 kWh/100 km (ID-637, 3,5 bis 4,5 t), sofern F so entschieden wird.
- Netzfaktor und Ladeverluste: aus dem Pkw-Modell übernehmen, damit die Bilanz einheitlich ist.

**C: Verdrängungsfaktor δ.** Option 2. Schwere Lkw δ = 0,78 (Gas-Lkw fahren rund 22 Prozent der Lkw-Kilometer, Stand 2024). Mittellkw δ = 1, weil Gas dort kaum eine Rolle spielt.
Begründung: Option 1 (δ = 1) ignoriert die Gas-Lkw und ist sicher zu hoch. Option 3 (δ = 0,61) wendet einen einzigen Halbjahreswert (H1 2026) auf alle Jahrgänge seit 2020 an und kürzt die frühen, gasschwachen Jahrgänge zu stark. Option 2 beruht auf dem Bestand und ist stabil.
Bekannte Schwäche: Ein neuer E-Lkw ersetzt einen Neukauf, nicht einen Durchschnitts-Lkw aus dem Bestand. Da Gas bei Neukäufen ab 2023 stärker war als im Bestand, überschätzt 0,78 die Verdrängung eher leicht. Ein δ je Verkaufsjahrgang (Diesel geteilt durch Diesel plus Gas bei den Neuverkäufen des jeweiligen Jahres) läge geschätzt bei 0,65 bis 0,70. Das senkt die Schwerlkw-Schicht um rund 26.000 b/d, die Gesamtzahl um etwa 4 bis 5 Prozent. Das ist klein gegenüber den Unsicherheiten bei Fahrleistung und Pkw-Modell. Im Methodentext vermerken, Jahrgangs-δ als spätere Verfeinerung.
Gegenprobe: Der Vergleich mit Kpler läuft mit δ = 1, weil Kpler 1:1 rechnet.

**E: Dieselverbrauch schwere Lkw.** Option 2 (vorsichtige Lesart): rund 36,6 l/100 km (ICCT ID-637, Tabelle A1, simulierter CHTC-Wert, gewichtet nach dem Sattelzug-Anteil Jan. bis Okt. 2026).
Rechnung: 0,73 × 39,5 (Sattelzug 46 bis 49 t) + 0,27 × 28,7 (Rest als Kipper und Mischer 16 bis 20 t) ≈ 36,6 l. Der Sattelzug-Anteil stammt aus Jan. bis Okt. 2026; die getrennten Kipper- und Mischeranteile (16 und 10 Prozent) stammen aus 2024 und werden deshalb nicht verwendet. Annahme: Der Rest von 27 Prozent besteht vollständig aus Kippern und Mischern.
Korrekturen gegenüber früheren Einträgen (37,6 l, dann 36,7 l): Der Mischer wurde dort mit geschätzten 35 l gerechnet. ID-637 ordnet Betonmischer aber den Kippern zu (Fußnote 2). Damit entfällt die Schätzung, und Mischer erhalten den Kipperwert. Die zweite Korrektur beseitigt die Mischung von Anteilen aus 2024 und 2026.
Begründung: vorsichtige Annahme, nicht „belegt“. Die Quelle ID-637 ist für beide Kipperklassen dieselbe. Offen ist allein die Gewichtsklasse der E-Kipper und E-Mischer, die ID-637 nicht ausweist. Option 2 setzt die leichtere Klasse an. Das gleicht die leichte Überschätzung durch δ = 0,78 (Entscheidung C) teilweise aus.
Verworfen: Rhodium 32,5 l, weil der Wert die Mitte einer selbst gesetzten Annahmespanne ist (Artikel vom 1.7.2025), ohne Fahrzeugklasse und ohne Messung.
Wirkung: schwere Lkw rund 166.000 b/d (δ = 0,78, Mitte 2026). Mit der schweren Kipperklasse (43,6 l) läge der gewichtete Verbrauch bei rund 40,6 l und die Schicht bei rund 184.000 b/d, also rund 18.000 b/d oder gut 3 Prozent der Gesamtzahl höher.

> **Notiz für die Methodik (E):** Der Dieselverbrauch der ersetzten schweren Lkw beruht auf simulierten Werten der ICCT-Studie ID-637 (Liu u. a., Nov. 2026, Tabelle A1, CHTC-Zyklus), gewichtet nach dem Sattelzug-Anteil der 2026 verkauften schweren E-Lkw (rund 73 Prozent, Jan. bis Okt. 2026). Der Rest von 27 Prozent wird als Kipperklasse angesetzt, da ID-637 Betonmischer den Kippern zuordnet (Fußnote 2). Annahme: Dieser Rest besteht vollständig aus Kippern und Mischern. Für Kipper und Mischer wird vorsichtig der Wert der leichteren Klasse (16 bis 20 t, 28,7 l) angesetzt, da ihre Gewichtsverteilung nicht bekannt ist. Mit dem Wert der schweren Klasse (25 bis 31 t, 43,6 l) läge der gewichtete Verbrauch bei rund 40,6 l und das Ergebnis um gut 3 Prozent höher. Bekannte Unsicherheit: Die ID-637-Werte sind Simulationen bei festgelegter Beladung, keine Messwerte aus dem Flottenbetrieb. Die Energiebilanz verwendet für jede Fahrzeugklasse den Stromwert derselben Klasse (ID-637 Tabelle B2).

**F: Mittellkw.** Option 2: ICCT ID-637, Solo-Lkw 3,5 bis 4,5 t. Diesel 11,0 l/100 km (Tabelle A1, simulierter CHTC-Wert), Fahrleistung 42.000 km/Jahr (Tabelle C1), Strom 28,7 kWh/100 km (Tabelle B2), δ = 1.
Begründung: vorsichtige Annahme, wie bei E. Die E-Lkw der ICCT-Kategorie „Medium trucks“ (3,5 bis 12 t) sind überwiegend Stadtlieferwagen. ICCT meldet für Utility Vehicles (überwiegend Lieferwagen) einen ZE-Anteil von 25 Prozent (H1 2025), für Solo-Lkw nur 5 Prozent und für mittlere Kipper 2 bis 3 Prozent (Market Spotlight H1 2025 und H1 2026). Stadtlogistikfahrzeuge mit 3,5 bis 4,5 t erreichten 2024 einen New-Energy-Anteil von 31 Prozent (ICCT ID-413). Die Klasse 3,5 bis 4,5 t trifft damit den Kern der E-Flotte im Segment. Eine Aufschlüsselung nach Tonnen gibt ICCT nicht.
Verworfen: Rhodium (20 l, 36.500 km). Die Werte sind die Mitte einer selbst gesetzten Annahmespanne (15 bis 25 l, 100 km an 365 Tagen), ohne Fahrzeugklasse, und passen nicht zum dominierenden Fahrzeugtyp. Keine Sensitivität.
Wirkung: Mittellkw rund 39.000 b/d (Mitte 2026, rund 488.000 Fahrzeuge).

> **Notiz für die Methodik (F):** Für mittlere Lkw (ICCT-Kategorie 3,5 bis 12 t) verwendet das Modell die Werte der ICCT-Studie ID-637 für Solo-Lkw mit 3,5 bis 4,5 t (11,0 l Diesel je 100 km, 42.000 km im Jahr, 28,7 kWh je 100 km). Die E-Lkw dieser Kategorie sind laut ICCT-Marktberichten überwiegend Stadtlieferwagen dieser Gewichtsklasse. Schwerere Fahrzeuge bis 12 t werden dadurch leicht unterbewertet. Geschätzte Wirkung: etwa 1 Prozent der Gesamtzahl (Annahme zur Veranschaulichung: 20 Prozent schwerere Fahrzeuge mit rund 20 l). Gas spielt in diesem Segment kaum eine Rolle, deshalb δ = 1.

## Entscheidung vom 27.12.2026

**I: Fahrleistung schwere Lkw.** Umstellung auf die Fahrleistungen aus ICCT ID-637, gewichtet wie der Dieselverbrauch (E): **0,73 × 119.000 km (Sattelzug 46 bis 49 t) + 0,27 × 33.500 km (Kipper 16 bis 20 t) ≈ 95.900 km pro Jahr** (bisher 65.000 km). Die 65.000 km bleiben als untere Sensitivität.

Problem: Verbrauch und Gewichtung stammen aus ID-637, die Fahrleistung bisher aus einer anderen Quelle, einem CATARC-Bericht (Zhao und Ren 2022, zitiert in ICCT ID-455, S. 8). Dort gelten die 65.000 km für schwere Lkw „im Langstreckenverkehr auf Autobahnen“, ohne Segment, ohne Datenjahr und ohne beschriebene Methode. ID-637 nennt für dieselben Fahrzeugklassen, für die wir den Verbrauch verwenden, eigene Fahrleistungen (Tabelle C1, S. 42).

Befund (Prüfbericht CC, Originaltext):
- Die Werte in ID-637 Tabelle C1 sind Annahmen des Kostenmodells, keine Messungen: Grundlage ist eine frühere ICCT-Kostenstudie (Mao et al. 2021), angepasst mit Tagesfahrleistungen eines Beraters. Sie gelten für die ersten fünf Betriebsjahre und für Diesel und Elektro gleich.
- Gemessene Werte elektrischer Lkw (ICCT ID-546, 2026) liegen bei den ID-637-Werten: Kipper in Zhengzhou 30.000 km (ID-637: 33.500); Sattelzüge im Kohleverkehr 68.000 bis 180.000 km; laut Meta-Analyse fahren elektrische Lkw im Massenguttransport auf festen Strecken im Schnitt über 400 km am Tag (hochgerechnet rund 146.000 km; ID-637: 119.000).
- Ein niedriger Messwert (32.000 km, Autoteile-Logistik, ID-455) gilt ausdrücklich für eine geringe Auslastung mit zwei bis drei Fahrten im Monat.
- In ID-637 gehören 65.000 km zur Klasse Solo-Lkw 16 bis 20 t, die das Modell nicht verwendet. Die Übereinstimmung mit dem CATARC-Wert ist zufällig.

Begründung: Die 65.000 km sind für Kipper zu hoch und für Sattelzüge zu niedrig; im gewichteten Mittel heben sich die Fehler nur zufällig teilweise auf. Für ID-637 sprechen drei Gründe: Verbrauch und Fahrleistung kommen aus derselben Quelle und denselben Fahrzeugklassen (dieselbe Logik wie P1 beim Pkw), gemessene Werte elektrischer Lkw bestätigen die Größenordnung je Segment, und die Werte gelten für die ersten fünf Betriebsjahre, während die elektrische Lkw-Flotte fast vollständig jünger als drei Jahre ist.

Verworfen:
- 65.000 km als Basiswert: Quelle ohne Segment, Datenjahr und Methode; passt zu keinem der beiden Segmente.
- Beide Werte gleichberechtigt als Sensitivität (Vorschlag CC): Das Modell braucht einen Basiswert, und die Belege sprechen für einen der beiden.

Offene Spannung: Mit 95.900 km liegen die Lkw im Jahresmittel 2026 bei rund 0,31 mb/d Diesel. Zusammen mit dem bisherigen Bus-Überschlag (0,12 bis 0,16 mb/d) läge die Dieselverdrängung über den 0,375 mb/d, die die IEA für 2026 nennt (WEO 2026, Box 1.3), obwohl die IEA insgesamt höher liegt. Die IEA-Parameter für chinesische Lkw sind nicht bekannt, ihr Wert ist kein Maßstab. Bei der Belegung der Busdaten ist das aber zu berücksichtigen; die Busse dürften eher am unteren Ende liegen.

Wirkung: Strombedarf der schweren Lkw steigt im gleichen Verhältnis (+48 Prozent), die Nettobilanz entsprechend weniger stark.

| | bisher (65.000 km) | neu (95.900 km) |
|---|---|---|
| schwere Lkw Q2 2026 | 165.838 b/d | rund 245.000 b/d |
| gesamt Q2 2026 (Pkw + Lkw) | 722.950 b/d | rund 802.000 b/d |
| Jahreskachel 2026, Kraftstoff | 277,2 Mio. Barrel (0,76 mb/d) | rund 309 Mio. Barrel (0,85 mb/d) |
| Jahreskachel 2026, Rohöläquivalent | 266,3 Mio. Barrel | rund 297 Mio. Barrel (0,81 mb/d) |

Überschlag; maßgeblich ist der Lauf des geänderten Skripts.

> **Notiz für die Methodik (I):** Für schwere Lkw rechnet das Modell mit rund 96.000 km pro Jahr. Der Wert ist das Mittel aus den Fahrleistungen, die die ICCT-Studie ID-637 für Sattelzüge (119.000 km) und Kipper (33.500 km) ansetzt, gewichtet wie der Dieselverbrauch mit den Verkaufsanteilen 2026 (73 und 27 Prozent). Es sind Annahmen der Studie für die ersten fünf Betriebsjahre, keine Messwerte. Gemessene Fahrleistungen elektrischer Lkw in China liegen in derselben Größenordnung: rund 30.000 km für Kipper im Bauschutttransport, 68.000 bis 180.000 km für Sattelzüge im Kohleverkehr (ICCT ID-546). Untere Sensitivität: 65.000 km, der Durchschnitt schwerer Lkw im Langstreckenverkehr laut einem Bericht von CATARC (zitiert in ICCT ID-455).

## Noch in Diskussion

Keine. Alle Entscheidungen A bis I sind getroffen. Offen ist die Übernahme in die Live-Website (B).

## Rhodium-Quelle (H-06-Flag 3)

Datum geklärt: 1. Juli 2025, Autor Rogan Quinn. Die Werte sind Annahmespannen (Verbrauch je km und Tagesstrecken je Klasse, Ergebnis ±20 Prozent), keine gemessenen Flottenwerte. Rhodiums eigenes Ergebnis (über 1 Mio. b/d) beschreibt den Bestand von Mitte 2025, und die Einheit ist unklar. Es ist deshalb kein Vergleichswert.

## Vorläufige Größenordnung

Stand Testmodell HDV-Test (V1.2, 27.12.2026), vor Umsetzung von I, in Kraftstoffbarrel pro Tag, Q2 2026: Pkw 518.163, schwere Lkw 165.838, mittlere Lkw 38.949, zusammen 722.950.

Mit I (Überschlag): schwere Lkw rund 245.000, zusammen rund 802.000.
