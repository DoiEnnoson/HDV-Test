# HDV-Ölverdrängung: Entscheidungsnotiz

Stand 24.12.2026. Bezug: Konzept „261220_RECH_HDV-Oelverdrängung-Konzept“ (letzte Fassung) und Klartext-Fassung vom 24.12.2026.

## Bereits im Konzept festgelegt

1. Einzige Verkaufsreihe ist der ICCT Global EV Market Monitor, quartalsweise ab Q1 2020. Fahrzeuge vor 2020 fehlen, das ist akzeptiert.
2. Die Gesamtgrafik rechnet in Kraftstoffbarrel (Benzin plus Diesel). Die bestehende Pkw-Grafik bleibt unverändert in Rohöläquivalent.
3. Brennstoffzellen-Lkw werden wie Batterie-Lkw behandelt.
4. Kpler (230.000 b/d, Jahreswert 2026) ist Gegenprobe, keine Rechengröße.
5. Drei Skripte: Pkw-Skript unverändert, neues Lkw-Skript, Kombinationsskript auf Quartalsbasis.

## Entscheidungen vom 24.12.2026

**A: Pkw-Modell.** Option 1. Das Pkw-Modell bleibt vorerst unverändert, die Lücke zu IEA und Goldman Sachs wird offen ausgewiesen. Ein eigener Rechercheauftrag zu anderen Studien läuft. Nach dem Bau des Modells wird damit abgeglichen und gegebenenfalls justiert.

**B: Kachel auf der Startseite.** Vertagt. Das Modell entsteht zunächst in einem eigenen Test-Repository. Erst nach dem Test wird es in das CEM-Repository und die Website übernommen. Die Kachel wird dann entschieden.

**D: Busse.** Bleiben im Modell außen vor. Website und Methodik erhalten eine Anmerkung zum Wissensstand, sinngemäß: Möglich wäre später, den Bestand des Verkehrsministeriums (551.400 New-Energy-Busse Ende 2025) als feste Größe einzusetzen. Damit kämen grob 161.000 Barrel pro Tag hinzu. Weil Verbrauch, Fahrleistung und der Anteil früherer Gasbusse geschätzt sind, liegt die Schätzspanne zwischen 83.000 und 280.000 Barrel. Die 551.400 enthalten zudem Plug-in-Hybride.
Hinweis: Die Spanne entsteht aus ±20 Prozent auf drei geschätzte Werte und ist keine aus Quellen belegte Spanne.

**G: Zeitraum.** ICCT bleibt der Standard. Die Gesamtzahl (Pkw plus Lkw) beruht auf Quartalen und endet mit dem letzten ICCT-Quartal, derzeit Q2 2026. Veröffentlicht ICCT neue Daten, werden die Pkw-Werte bis zu diesem Quartal nachgezogen. Keine Fortschreibung aus Fremdquellen, keine Projektion.
Folge: Der Vergleich mit Kpler (Jahreswert 2026) ist erst nach Veröffentlichung von Q4 2026 sauber möglich.

**H: Energiebilanz.** Ja, sie kommt in die erste Version.
- WTT Diesel = 1,26 (JEC WTW v5): freigegeben.
- Betonmischer: kein eigener Wert nötig. ID-637 ordnet Betonmischer ausdrücklich den Kippern zu (Fußnote 2). Mischer erhalten deshalb dieselben Werte wie Kipper, beim Diesel wie beim Strom.
- Kipper: Strom- und Dieselwert aus derselben Klasse 16 bis 20 t (siehe E). Stromverbrauch laut ID-637 Tabelle B2 (2024): 81,3 kWh/100 km.
- Schwere Lkw gewichtet: (0,73 × 169,0) + (0,27 × 81,3) ≈ 145 kWh/100 km.
- Mittellkw: 28,7 kWh/100 km (ID-637, 3,5 bis 4,5 t), sofern F so entschieden wird.
- Netzfaktor und Ladeverluste: aus dem Pkw-Modell übernehmen, damit die Bilanz einheitlich ist.

**C: Verdrängungsfaktor δ.** Option 2. Schwere Lkw δ = 0,78 (Gas-Lkw fahren rund 22 Prozent der Lkw-Kilometer, Stand 2024). Mittellkw δ = 1, weil Gas dort kaum eine Rolle spielt.
Begründung: Option 1 (δ = 1) ignoriert die Gas-Lkw und ist sicher zu hoch. Option 3 (δ = 0,61) wendet einen einzigen Halbjahreswert (H1 2026) auf alle Jahrgänge seit 2020 an und kürzt die frühen, gasschwachen Jahrgänge zu stark. Option 2 beruht auf dem Bestand und ist stabil.
Bekannte Schwäche: Ein neuer E-Lkw ersetzt einen Neukauf, nicht einen Durchschnitts-Lkw aus dem Bestand. Da Gas bei Neukäufen ab 2023 stärker war als im Bestand, überschätzt 0,78 die Verdrängung eher leicht. Ein δ je Verkaufsjahrgang (Diesel geteilt durch Diesel plus Gas bei den Neuverkäufen des jeweiligen Jahres) läge geschätzt bei 0,65 bis 0,70. Das senkt die Schwerlkw-Schicht um rund 26.000 b/d, die Gesamtzahl um etwa 4 bis 5 Prozent. Das ist klein gegenüber den Unsicherheiten bei Fahrleistung und Pkw-Modell. Im Methodentext vermerken, Jahrgangs-δ als spätere Verfeinerung.
Gegenprobe: Der Vergleich mit Kpler läuft mit δ = 1, weil Kpler 1:1 rechnet.

**E: Dieselverbrauch schwere Lkw.** Option 2 (vorsichtige Lesart): rund 36,6 l/100 km (ICCT ID-637, Tabelle A1, simulierter CHTC-Wert, gewichtet nach dem Fahrzeugmix der E-Lkw Jan. bis Okt. 2026).
Rechnung: (0,73 × 39,5 Sattelzug 46 bis 49 t) + (0,27 × 28,7 Kipper und Mischer 16 bis 20 t) ≈ 36,6 l. Sattelzug-Anteil (73 Prozent) aus Jan. bis Okt. 2026; der verbleibende Rest von 27 Prozent wird einheitlich als Kipperklasse angesetzt (Kipper- und Mischeranteile aus 2024; da ID-637 Mischer den Kippern zuordnet, entfällt die Trennung). Keine Division durch 0,99 nötig, da 73 + 27 = 100 Prozent. Annahme: Der Rest von 27 Prozent besteht vollständig aus Kippern und Mischern.
Korrektur gegenüber dem ersten Eintrag (37,6 l): Der Mischer wurde dort mit geschätzten 35 l gerechnet. ID-637 ordnet Betonmischer aber den Kippern zu (Fußnote 2). Damit entfällt die Schätzung, und Mischer erhalten den Kipperwert.
Begründung: vorsichtige Annahme, nicht „belegt“. Die Quelle ID-637 ist für beide Kipperklassen dieselbe. Offen ist allein die Gewichtsklasse der E-Kipper und E-Mischer, die ID-637 nicht ausweist. Option 2 setzt die leichtere Klasse an. Das gleicht die leichte Überschätzung durch δ = 0,78 (Entscheidung C) teilweise aus.
Verworfen: Rhodium 32,5 l, weil der Wert die Mitte einer selbst gesetzten Annahmespanne ist (Artikel vom 1.7.2025), ohne Fahrzeugklasse und ohne Messung.
Wirkung: schwere Lkw rund 166.000 b/d (δ = 0,78, Mitte 2026). Mit der schweren Kipperklasse (43,6 l) läge der gewichtete Verbrauch bei rund 40,6 l und die Schicht bei rund 184.000 b/d, also rund 18.000 b/d oder gut 3 Prozent der Gesamtzahl höher.

> **Notiz für die Methodik (E):** Der Dieselverbrauch der ersetzten schweren Lkw beruht auf simulierten Werten der ICCT-Studie ID-637 (Liu u. a., Nov. 2026, Tabelle A1, CHTC-Zyklus), gewichtet nach dem Fahrzeugmix der 2026 verkauften schweren E-Lkw (rund 73 Prozent Sattelzüge, 16 Prozent Kipper, 10 Prozent Betonmischer). Betonmischer werden wie in ID-637 den Kippern zugeordnet. Für Kipper und Mischer wird vorsichtig der Wert der leichteren Klasse (16 bis 20 t, 28,7 l) angesetzt, da ihre Gewichtsverteilung nicht bekannt ist. Mit dem Wert der schweren Klasse (25 bis 31 t, 43,6 l) läge der gewichtete Verbrauch bei rund 40,6 l und das Ergebnis um gut 3 Prozent höher. Bekannte Unsicherheit: Die ID-637-Werte sind Simulationen bei festgelegter Beladung, keine Messwerte aus dem Flottenbetrieb. Die Energiebilanz verwendet für jede Fahrzeugklasse den Stromwert derselben Klasse (ID-637 Tabelle B2).

**F: Mittellkw.** Option 2: ICCT ID-637, Solo-Lkw 3,5 bis 4,5 t. Diesel 11,0 l/100 km (Tabelle A1, simulierter CHTC-Wert), Fahrleistung 42.000 km/Jahr (Tabelle C1), Strom 28,7 kWh/100 km (Tabelle B2), δ = 1.
Begründung: vorsichtige Annahme, wie bei E. Die E-Lkw der ICCT-Kategorie „Medium trucks“ (3,5 bis 12 t) sind überwiegend Stadtlieferwagen. ICCT meldet für Utility Vehicles (überwiegend Lieferwagen) einen ZE-Anteil von 25 Prozent (H1 2025), für Solo-Lkw nur 5 Prozent und für mittlere Kipper 2 bis 3 Prozent (Market Spotlight H1 2025 und H1 2026). Stadtlogistikfahrzeuge mit 3,5 bis 4,5 t erreichten 2024 einen New-Energy-Anteil von 31 Prozent (ICCT ID-413). Die Klasse 3,5 bis 4,5 t trifft damit den Kern der E-Flotte im Segment. Eine Aufschlüsselung nach Tonnen gibt ICCT nicht.
Verworfen: Rhodium (20 l, 36.500 km). Die Werte sind die Mitte einer selbst gesetzten Annahmespanne (15 bis 25 l, 100 km an 365 Tagen), ohne Fahrzeugklasse, und passen nicht zum dominierenden Fahrzeugtyp. Keine Sensitivität.
Wirkung: Mittellkw rund 39.000 b/d (Mitte 2026, rund 488.000 Fahrzeuge).

> **Notiz für die Methodik (F):** Für mittlere Lkw (ICCT-Kategorie 3,5 bis 12 t) verwendet das Modell die Werte der ICCT-Studie ID-637 für Solo-Lkw mit 3,5 bis 4,5 t (11,0 l Diesel je 100 km, 42.000 km im Jahr, 28,7 kWh je 100 km). Die E-Lkw dieser Kategorie sind laut ICCT-Marktberichten überwiegend Stadtlieferwagen dieser Gewichtsklasse. Schwerere Fahrzeuge bis 12 t werden dadurch leicht unterbewertet. Geschätzte Wirkung: etwa 1 Prozent der Gesamtzahl (Annahme zur Veranschaulichung: 20 Prozent schwerere Fahrzeuge mit rund 20 l). Gas spielt in diesem Segment kaum eine Rolle, deshalb δ = 1.

## Noch in Diskussion

Keine. Alle Entscheidungen A bis H sind getroffen (B vertagt bis nach dem Test-Repository).

## Rhodium-Quelle (H-06-Flag 3)

Datum geklärt: 1. Juli 2025, Autor Rogan Quinn. Die Werte sind Annahmespannen (Verbrauch je km und Tagesstrecken je Klasse, Ergebnis ±20 Prozent), keine gemessenen Flottenwerte. Rhodiums eigenes Ergebnis (über 1 Mio. b/d) beschreibt den Bestand von Mitte 2025, und die Einheit ist unklar. Es ist deshalb kein Vergleichswert.

## Vorläufige Größenordnung

Mit C = 0,78, E = 36,6 l und F = ID-637, Stand Mitte 2026, in Kraftstoffbarrel pro Tag (Überschlag, das Modell selbst rechnet mit Weibull-Bestand je Quartal):
Pkw rund 370.000, schwere Lkw rund 166.000, mittlere Lkw rund 39.000, zusammen rund 575.000.
