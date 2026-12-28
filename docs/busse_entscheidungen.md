# Busse: Entscheidungen zur Abschätzung der Ölverdrängung

Stand 28.12.2026. Bezug: Pkw-Entscheidung P8 („261227_PKW-Überarbeitete-Entscheidungen“), Lkw-Entscheidungen („261227_HDV-Überarbeitete-Entscheidungen“), Rechercheberichte von CC „261227_RECH_Busse-Oelverdrängung“ (erste Runde, verworfen) und „261228_RECH_Busse-Oelverdrängung_v2“.

## Ausgangslage

Nach P8 bleiben die Busse außerhalb des Modells und der Grafiken. Der Methodentext nennt mit belegten Werten, um wie viel sich die Kraftstoff- und die Rohöleinsparung durch Elektrobusse erhöhen würde. Der bisherige Überschlag von 0,12 bis 0,16 mb/d Diesel war nicht belegt und wird durch die Rechnung unten ersetzt.

Belegt sind laut zweitem Recherchebericht:
- Bestand: Ende 2024 waren 487.500 rein elektrische Stadtbusse in Betrieb, Ende 2025 waren es 501.560. Den Wert für 2025 hat CC aus der Grafik „2025年年末公共汽电车构成（按燃料类型分）“ abgeleitet (79,6 Prozent von 630.100), beide Werte stammen aus dem Statistischen Bulletin des Verkehrsministeriums 2024 und 2025.
- Zusammensetzung der Stadtbusflotte nach Kraftstoff aus denselben Grafiken (2024, 2025), aus dem Fließtext des Bulletins 2019 und, über China Transport News, aus dem Bulletin 2017.
- Betriebsleistung der Stadtbusse 2019: 354,13 Mrd. km laut Bulletin 2019 („完成公共汽电车运营里程354.13亿公里“), bei 693.300 Bussen.
- Fahrleistung aus der ICCT-Befragung von zehn E-Bus-Flotten (ID-137, Oktober 2024): im Mittel 169,6 km pro Tag.
- Verbrauch konventioneller Diesel-Stadtbusse im realen Betrieb: 816 ± 83 g CO2/km (Yang et al. 2016, Nanjing, Abstract), umgerechnet mit 2.600 g CO2/L rund 31,4 L/100 km.

Der Bericht verzichtete auf eine Rechnung, weil kein direkter Beleg dafür existiert, welche Antriebsart ein Elektrobus jeweils ersetzt hat. Einen solchen Beleg wird es nicht geben, weil keine Statistik diese Zuordnung erfasst.

## Entscheidungen

**B1: Dieselanteil (δ).** Option A: **Dieselanteil der verbliebenen fossilen Stadtbusflotte laut Grafik des Verkehrsministeriums 2025, Diesel ÷ (Diesel + Erdgas) = 4,4 ÷ 10,0 = 0,44.**

Problem: Ein Elektrobus verdrängt nur dann Öl, wenn er sonst mit Diesel führe. Ein großer Teil der fossilen Stadtbusse fährt mit Erdgas.

Begründung: Dieselbe Logik gilt bei den schweren Lkw (δ 0,78 als Dieselanteil der Fahrleistung der fossilen Flotte). Der Anteil ist über die Jahre stabil: 0,51 (2017), 0,45 (2019), 0,41 (2024), 0,44 (2025). Die Wahl des Bezugsjahres verändert das Ergebnis deshalb kaum.

Verworfen: Option B (keine Rechnung bis zu einem direkten Beleg), weil der Methodentext dann dauerhaft ohne Zahl bliebe.

**B2: Fahrleistung.** Option A: **Flottendurchschnitt des Verkehrsministeriums 2019, 354,13 Mrd. km ÷ 693.300 Busse = 51.079 km pro Bus und Jahr.**

Begründung: Der Wert ist eine amtliche Statistik über alle Antriebe und Städte und schließt Reserve- und Werkstattbusse ein. Er passt damit zur Frage, was die gesamte Flotte ohne Elektrifizierung verbraucht hätte.

Der Wert der ICCT-Befragung (169,6 km pro Tag, hochgerechnet 61.904 km) wird in der Methodik zusätzlich genannt, geht aber nicht in die Rechnung ein. Er misst nur zehn aktiv eingesetzte E-Bus-Flotten und unterstellt 365 Einsatztage.

Das Bulletin 2019 ist älter als zwölf Monate und wird hiermit als Quelle freigegeben. CC prüft, ob die Bulletins 2020 bis 2023 ebenfalls eine Betriebsleistung der Stadtbusse nennen. Gibt es einen jüngeren Wert, ersetzt er den Wert von 2019.

**B3: Umfang.** Gerechnet werden nur rein elektrische Stadtbusse, im Jahresmittel 2025 (487.500 + 501.560) ÷ 2 = 494.530. Hybrid-, Brennstoffzellen- und Oberleitungsbusse sowie Überlandbusse (61.300 New-Energy-Fahrzeuge Ende 2025) bleiben unberücksichtigt, weil für sie Elektroanteil, Fahrleistung oder Verbrauch nicht belegt sind. Der Methodentext nennt sie als nicht erfasst. Das unterschätzt die Verdrängung eher.

## Ergebnis

494.530 × 51.079 km × 31,4 L/100 km ÷ 158,99 L/bbl × 0,44 = **rund 22 Mio. Barrel Diesel im Jahr 2025, rund 0,060 mb/d**, als Rohöläquivalent (× 0,961) rund 21 Mio. Barrel.

Sensitivität: Mit δ aus den anderen Jahren liegt der Wert zwischen 0,056 und 0,070 mb/d. Mit der ICCT-Fahrleistung ergeben sich rund 26,6 Mio. Barrel oder 0,073 mb/d.

Für die Jahreskachel 2026 wird der Wert für 2025 fortgeschrieben, wie die Kachel auch fehlende Perioden mit der letzten Ist-Periode fortschreibt. Mit Bussen läge die Kachel bei rund 331 Mio. Barrel Kraftstoff (statt 308,6) und rund 318 Mio. Barrel Rohöläquivalent (statt 296,6). Maßgeblich ist die Rechnung von CC.

Folge für den IEA-Vergleich: Lkw (rund 0,31 mb/d, 2026) und Busse (rund 0,06 mb/d) verdrängen zusammen rund 0,37 mb/d Diesel. Die IEA nennt für 2026 rund 0,375 mb/d (WEO 2026, Box 1.3). Die Notiz zu P9 („Beim Diesel ist die Differenz klein und entspricht etwa dem Beitrag der Busse“) gilt damit unverändert.

> **Notiz für die Methodik (B1 bis B3):** Elektrobusse sind nicht im Modell enthalten. Eine Abschätzung mit amtlichen Daten ergibt für 2025 rund 22 Mio. Barrel verdrängten Diesel, etwa 60.000 Barrel pro Tag. Gerechnet sind die rund 495.000 rein elektrischen Stadtbusse im Jahresmittel, mit der durchschnittlichen Fahrleistung aller Stadtbusse laut Verkehrsministerium (rund 51.000 km) und einem gemessenen Verbrauch von 31 Litern auf 100 km. Nur 44 Prozent davon zählen als Dieselersatz, weil die übrigen fossilen Stadtbusse überwiegend mit Erdgas fahren. Eine Befragung von E-Bus-Betreibern durch ICCT ergibt eine höhere Fahrleistung von rund 62.000 km; damit läge die Verdrängung bei rund 73.000 Barrel pro Tag. Hybridbusse und Überlandbusse sind nicht erfasst.
