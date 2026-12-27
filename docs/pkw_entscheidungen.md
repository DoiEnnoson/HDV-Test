# Pkw-Ölverdrängung: Überarbeitete Entscheidungen

Stand 27.12.2026. Ersetzt die Entscheidungsnotiz vom 25.12.2026 (P1 bis P5) und ergänzt P6 bis P9. Bezug: Konzept „260917_GIT_CEM-Kraftstoffeinsparung-Konzept_v8“ (Abschnitt 14, Methodenprüfung P1 bis P4), Bericht „261226_RECH_PKW-Modell-Gegenprüfung-IEA-BancaItalia“ (v1.6) und Testmodell im Repository `DoiEnnoson/HDV-Test`.

Ausgangswert der Wirkungsangaben zu P1 bis P4: Pkw-Schicht nach dem Modellstand vor der Überarbeitung rund 0,371 mb/d Kraftstoff (Benzin) im August 2026, rund 0,358 mb/d in Q2 2026. Alle Werte in Kraftstoffbarrel pro Tag.

## Bereits geklärt (Konzept v4, Abschnitte 8 und 13)

1. Die IEA rechnet die Verdrängung in Kraftstoff (Liter Benzinäquivalent) mit der Fahrleistung der Elektrofahrzeuge (GEO 2026, Annex A). Eine Umrechnung über die Raffinerieausbeute findet nicht statt.
2. Die IEA-Gesamtzahl für China (rund 1,0 mb/d, 2025) gilt für alle Elektrofahrzeuge einschließlich Lkw, Busse und Zweiräder. Sie ist kein Maßstab für Pkw.
3. Einziger direkter Pkw-Vergleichswert ist Kpler mit 640 bis 650 kbd Benzin (Jahresmittel 2026, Methodik nicht veröffentlicht). Aus den IEA-Parametern ergibt sich überschlägig 0,25 bis 0,30 mb/d. Die Vergleichswerte liegen um den Faktor 2 bis 3 auseinander und taugen nicht zur Kalibrierung.
4. Die frühere Übereinstimmung mit der IEA (0,95 mb/d) entstand durch die Division durch 0,43, nicht durch die Annahmen.

## Entscheidungen vom 25.12.2026

**P1: Fahrleistung für die Verdrängung.** Eine Fahrleistung für Kraftstoff und Strom: **12.300 km pro Jahr**.

Problem: Das Skript rechnete die Kraftstoffeinsparung mit 10.000 km (Verbrenner), den Stromverbrauch mit 14.000 km (Elektroautos). Dasselbe Fahrzeug erhielt Strom für 14.000 km angerechnet, aber Benzinverzicht nur für 10.000 km. Dafür gibt es keine methodische Grundlage. IEA und Ember verwenden jeweils eine Fahrleistung für beide Seiten. Mehrverkehr durch Zweitwagen und Erstkäufer deckt bereits δ = 0,90 ab.

Quelle: Ou et al. 2019, Mitigation and Adaptation Strategies for Global Change (ORNL, CATARC, Aramco): 12.376,85 km, Erhebung bei 169.296 privaten Pkw in 82 Städten und 27 Provinzen, April bis August 2018. Ember übernimmt den Wert gerundet als 12.300 km für China (EV-Fahrleistungsverhältnis 1,0).

H-06-Freigabe (Hado, 25.12.2026): Datenstand 2018, Publikation 2019. Freigegeben, weil kein neuerer landesweiter Wert existiert (Verkehrsministerium und CPCA veröffentlichen keine landesweite Fahrleistung für Elektroautos; Vault-Bericht 260925_RECH_China-BEV-Laufleistung-vs-ICE) und weil der Fehler für Elektroautos in eine bekannte, vorsichtige Richtung geht.

Verworfen:
- A (10.000 / 14.000 km): Konstruktionsfehler, zwei Fahrleistungen für dasselbe Fahrzeug.
- B (14.000 km für beide): nur für Shanghai und Megastädte belegt, landesweit eher zu hoch. Bleibt als obere Sensitivität.
- D (8.000 km, IEA): liegt unter den gemessenen landesweiten Pkw-Durchschnitten (10.300 bzw. 12.377 km) und unterstellt damit, dass Elektroautos weniger fahren als Verbrenner. Widerspricht allen Messungen.

Wirkung: Kraftstoffverdrängung Faktor 1,23 (August 2026 rund 0,46 mb/d, Q2 2026 rund 0,44 mb/d). Strombedarf rund −12 Prozent (12.300 statt 14.000 km).

> **Notiz für die Methodik (P1):** Das Modell rechnet Kraftstoffeinsparung und Stromverbrauch mit derselben Jahresfahrleistung von 12.300 km. Der Wert ist der landesweite Durchschnitt privater Pkw aus einer Erhebung von 2018 (Ou et al. 2019, rund 169.000 Fahrzeuge in 82 Städten) und wird auch von Ember für China verwendet. Er unterscheidet nicht nach Antrieb. Daten des Verkehrsministeriums und des Pkw-Verbands CPCA sowie Auswertungen von Ladedaten (OIES 2026: über 12.840 km allein aus öffentlicher Ladung), eine Studie zu vier Megastädten (MDPI 2025: 15.000 bis 20.000 km) und Werte für Shanghai (Ge et al. 2026: über 14.000 km, Herkunft in der Studie nicht dokumentiert) zeigen, dass Elektroautos inzwischen mehr fahren als Verbrenner. Für Elektroautos ist der Wert deshalb eher vorsichtig. Obere Sensitivität: 14.000 km. Zum Vergleich: Die frühere Modellfassung rechnete die Verdrängung mit 10.000 km.

Bemerkenswerter Nebenbefund: Für fast denselben Zeitraum liegen zwei landesweite Pkw-Durchschnitte vor, die um rund 20 Prozent auseinanderliegen: Ma et al. 2022 mit 10.300 km (Daten 2019, Kilometerstände bei Hauptuntersuchungen) und Ou et al. 2019 mit 12.377 km (Daten 2018, Halterbefragung). Die Differenz geht vermutlich auf die Messmethode zurück.

Korrektur zu Ge et al. 2026 (25.12.2026): Die Fahrleistungswerte der Studie stammen laut Originaltext nicht aus Versicherungsdaten, sondern aus nicht dokumentierten Vorgängerstudien. Die frühere Beschreibung war eine Interpretation von NotebookLM ohne Grundlage im Originaltext. Die obere Sensitivität von 14.000 km bleibt, weil auch MDPI 2025 und OIES 2026 in diese Richtung zeigen, Ge et al. ist als Beleg aber schwach.

**P2: Verfügbarkeitsfaktor η.** Option B: **η wird gestrichen** (bisher 0,95). Vorbehalt: Ou et al. 2019 gibt eine Jahresfahrleistung an.

Problem: Das Skript multiplizierte jede Fahrleistung mit 0,95 (Reparatur, Saisonalität). Empirische Jahresfahrleistungen messen aber die tatsächlich gefahrene Strecke über ein Jahr. Standtage sind darin enthalten. Der Faktor zog sie ein zweites Mal ab.

Belege:
- Ma et al. 2022: Die Jahresfahrleistung wird mit der Kalenderzeit als Divisor berechnet, Standtage sind rechnerisch enthalten (im Originaltext geprüft).
- IEA und Ember setzen keinen Verfügbarkeitsabschlag auf die Jahresfahrleistung an.
- Gleiche Regel wie F2 im Lkw-Modell.
- Ge et al. 2026 fällt als Beleg aus (siehe Korrektur oben).

Vorbehalt: Seit P1 ist Ou et al. 2019 die maßgebliche Quelle für die Fahrleistung. Dort ist noch zu prüfen, ob die Halterbefragung eine Jahresfahrleistung erhebt (dann gilt B uneingeschränkt) oder einen kürzeren Zeitraum hochrechnet (dann erneut prüfen). Prüfung durch Claude Code, Vermerk folgt in der Methodik.

Wirkung: +5,3 Prozent auf Kraftstoffverdrängung und Strombedarf gleichermaßen. Die Netto-Energieeinsparung steigt dadurch weniger stark.

> **Notiz für die Methodik (P2):** Das Modell rechnet ohne zusätzlichen Verfügbarkeitsabschlag. Empirische Jahresfahrleistungen enthalten Standzeiten durch Reparatur, Urlaub und Saisonalität bereits, ein weiterer Abschlag würde sie doppelt abziehen. IEA und Ember verfahren ebenso. [Vermerk zur Erhebungsmethode von Ou et al. 2019 nach Prüfung ergänzen.]

**P3: Utility Factor PHEV und EREV.** Option B: **0,55 für PHEV und EREV** (bisher 0,50 / 0,65).

Problem: Die bisherigen Werte waren Schätzungen ohne Quelle. Für ganz China liegen nur Werte vor, die PHEV und EREV gemeinsam erfassen.

Quelle: Ember, gestützt auf den „Annual Report on the Big Data of New Energy Vehicles in China 2024“ (landesweite Telematikdaten). Einziger landesweiter Wert aus Telematik.

Begründung: Range Extender spielten vor 2025 keine nennenswerte Rolle und sind auch heute eine uneinheitlich abgegrenzte Kategorie (Einschätzung Hado). CPCA weist sie erst ab Januar 2025 getrennt aus. Ein gemeinsamer Wert für beide Spalten ist deshalb stimmiger als eine Trennung, die die Daten nicht tragen. Der chinesische Regulierungsentwurf zu den Utility-Factor-Kurven (GB/T 19753, April 2025) setzt den elektrischen Fahranteil eher niedriger an, was ebenfalls gegen höhere Werte spricht.

Verworfen:
- A (0,50 / 0,65): Schätzungen ohne Quelle.
- C (0,64, CREA): höher, Herkunft weniger direkt. Bleibt als Sensitivität.
- D (0,55 / 0,88, Ge et al.): EREV-Wert nur für Shanghai und Herkunft der Werte in der Studie nicht dokumentiert. Bleibt als Sensitivität.

Wirkung: +0,9 Prozent auf die Kraftstoffverdrängung (August 2026 von 0,371 auf 0,375 mb/d bei sonst unveränderten Parametern).

> **Notiz für die Methodik (P3):** Plug-in-Hybride und Range Extender werden mit einem gemeinsamen elektrischen Fahranteil von 55 Prozent gerechnet. Der Wert stammt aus landesweiten Telematikdaten (Annual Report on the Big Data of New Energy Vehicles in China 2024) und wird auch von Ember verwendet. Range Extender werden von CPCA erst seit Januar 2025 getrennt ausgewiesen und nicht einheitlich abgegrenzt, deshalb gilt ein gemeinsamer Wert. Sensitivitäten: 64 Prozent (CREA/Carbon Brief) und 88 Prozent für Range Extender (Ge et al. 2026, nur Shanghai).

**P4: Einheit der Pkw-Grafik.** Option B: **Kraftstoffbarrel** (Benzin), keine Umrechnung auf Rohöl mehr.

Problem: Die bisherige Grafik rechnete Benzin durch die Raffinerieausbeute (0,43) in Rohöl um. Damit wurde dem Benzin das ganze Rohölbarrel zugeschrieben, obwohl daraus auch Diesel, Kerosin und andere Produkte entstehen. Keine Vergleichsquelle rechnet so (IEA, Kpler, CREA in Kraftstoff, Ember in Energieäquivalent). Die Zahl war weder mit veröffentlichten Werten noch mit der eigenen Gesamtgrafik vergleichbar.

Begründung: Die Umstellung war das Ziel der Überarbeitung und als nächster Arbeitsschritt geplant (Hado). Pkw-Grafik, Lkw-Grafik und Gesamtgrafik rechnen damit in derselben Einheit.

Verworfen:
- A (Benzin / 0,43): methodisch nicht haltbar, Doppelzählung.
- C (Rohöl über Gesamtausbeute): fast derselbe Wert wie B mit zusätzlicher Annahme, kein Mehrwert.
- D (beide Werte): hält die nicht haltbare Rohölzahl sichtbar.

Wirkung: Keine Änderung der Rechnung, nur der Darstellung. Die angezeigte Zahl sinkt gegenüber der bisherigen Rohölzahl (0,86 mb/d) auf rund 0,49 mb/d Kraftstoff (mit P1 bis P3). Der Sprung muss auf der Website erklärt werden.

> **Notiz für die Methodik (P4):** Die Verdrängung wird in Kraftstoffbarrel ausgewiesen, also in Barrel Benzin und Diesel, die nicht verbraucht werden. Eine Umrechnung auf Rohöl findet nicht statt. Aus einem Barrel Rohöl entstehen gleichzeitig Benzin, Diesel und weitere Produkte. Wer eingespartes Benzin über die Benzinausbeute einer Raffinerie auf Rohöl hochrechnet, rechnet dem Benzin das ganze Barrel zu und zählt doppelt. Zudem reagieren chinesische Raffinerien auf sinkende Kraftstoffnachfrage eher mit mehr petrochemischen Produkten als mit geringerer Rohölverarbeitung. Frühere Fassungen dieser Grafik wiesen eine Rohölzahl nach dieser Hochrechnung aus, die deshalb deutlich höher lag.

## Entscheidungen vom 27.12.2026

Grundlage: Rechercheauftrag „Gegenprüfung des Pkw-Modells und der Lücke zur IEA“, Bericht 261226_RECH_PKW-Modell-Gegenprüfung-IEA-BancaItalia (v1.6). Zentrale Befunde:
- Die 1,5 mb/d der IEA sind ein Jahreswert 2026 für alle Fahrzeuggruppen, 75 Prozent Benzin und 25 Prozent Diesel (WEO 2026, Box 1.3).
- Die Banca d'Italia (QEF 1080, „Electric vehicle adoption and shrinking China's oil footprint“, November 2026) kommt von oben, aus dem beobachteten Benzinverbrauch, für 2025 auf 0,46 mb/d Verdrängung durch Pkw. Unser Modell ergibt mit denselben Annahmen (Plug-ins voll, kein δ) 0,48 mb/d.

**P6: Abschlag δ beim Pkw.** Option B: **δ wird gestrichen** (bisher 0,90).

Begründung: Keine der geprüften Quellen verwendet einen solchen Abschlag (IEA, Banca d'Italia, Ember, CREA), und es gibt keine Studie, die den Wert stützt. Die IEA setzt ausdrücklich voraus, dass ein Elektrofahrzeug ein Fahrzeug derselben Klasse ersetzt und dieselbe Strecke fährt. Ein Parameter ohne Quelle gehört nicht in die Basisrechnung, wie zuvor bei η (P2).

Wirkung: Pkw-Schicht +11 Prozent. Q2 2026 von 466.000 auf rund 518.000 b/d, Jahreskachel 2026 von 257,6 auf rund 277 Mio. Barrel Kraftstoff (Rohöläquivalent rund 266 Mio. Barrel).

> **Notiz für die Methodik (P6):** Das Modell nimmt an, dass jedes Elektroauto einen Verbrenner ersetzt, wie die IEA, die Banca d'Italia und Ember. Ein Teil der Elektroautos könnte als Zweitwagen oder von Erstkäufern angeschafft worden sein und keinen Verbrenner ersetzen. Belastbare Daten dazu gibt es für China nicht. Ein Abschlag von 10 Prozent für diesen Effekt würde die Pkw-Verdrängung um rund 0,05 mb/d senken.

**P7: Verbrauch des verdrängten Benzin-Pkw.** Option A: **6,2 l/100 km bleiben**, gekennzeichnet als Schätzung.

Begründung: Ein direkter Beleg fehlt. Der Wert liegt zwischen dem IEA-Flottenwert für China (5,3 Lge/100 km, Annex E) und dem IEA-Prüfstandswert für Neuwagen (7,8 Lge/100 km, Annex A). Entscheidend ist die Gegenprobe: Fahrleistung mal Verbrauch ergibt 763 Liter je Auto und Jahr. Aus dem beobachteten Benzinabsatz und dem Verbrennerbestand (Banca d'Italia) ergeben sich höchstens rund 725 Liter, wobei in diesem Wert auch Motorräder und leichte Nutzfahrzeuge stecken. Der Unterschied von 5 Prozent liegt in der Unschärfe. Ein aus den Daten der Bank abgeleiteter Wert (höchstens 5,9 l/100 km) brächte keinen Gewinn an Belastbarkeit.

> **Notiz für die Methodik (P7):** Für den verdrängten Benzin-Pkw rechnet das Modell mit 6,2 l/100 km. Der Wert ist eine Schätzung zwischen dem realen Flottenverbrauch, den die IEA für China nennt (5,3), und dem Prüfstandswert für Neuwagen (7,8). Gestützt wird er durch den tatsächlichen Benzinabsatz: Fahrleistung mal Verbrauch ergibt 763 Liter je Auto und Jahr, aus Benzinabsatz und Fahrzeugbestand errechnet die Banca d'Italia höchstens rund 725 Liter. Spanne der Sensitivität: 5,3 bis 7,8 l/100 km.

**P8: Busse.** **Daten belegen, aber nicht in die Rechnung aufnehmen.**

Vorgehen: Bestand der New-Energy-Busse (nach BEV und Plug-in), Fahrleistung und Anteil der Gasbusse werden aus dem Statistischen Bulletin des Verkehrsministeriums belegt. Die Busse bleiben außerhalb des Modells. Im Begleittext auf der Website steht, um wie viel sich die Kraftstoff- und die Rohöleinsparung durch die Busse erhöhen würde, mit den belegten Werten. Bis dahin gilt unser Überschlag von 0,12 bis 0,16 mb/d Diesel nur als Größenordnung.

**P9: Darstellung des Unterschieds zur IEA.** Option A: **Auf der Website nur unsere Zahl, ohne direkten Vergleich.** Der Unterschied zur IEA wird im Methodentext und im begleitenden Substack-Text erklärt.

> **Notiz für Methodik und Substack (P9):** Die IEA nennt für 2026 rund 1,5 mb/d Ölverdrängung durch Elektrofahrzeuge in China, für alle Fahrzeuggruppen, zu drei Vierteln Benzin. Unser Modell erfasst Pkw und Lkw ab 3,5 t. Die Differenz liegt fast ganz beim Benzin. Sie geht auf zwei Ursachen zurück: Die IEA zählt Elektrozweiräder mit, und sie setzt je Pkw einen Verbrauch an (7,8 l/100 km, Prüfstand), der über dem liegt, was der tatsächliche Benzinabsatz ergibt. Beim Diesel ist die Differenz klein und entspricht etwa dem Beitrag der Busse. Unsere Pkw-Zahl stimmt mit der unabhängigen Rechnung der Banca d'Italia überein.

## Noch offen

**P5: Umsetzung.** Vorschlag Claude: zuerst im Test-Repository HDV-Test als eigener Pipeline-Schritt, Live-Skript bleibt unberührt bis zur Übernahme. Übernahme ins CEM zusammen mit der Kachel-Entscheidung (B) aus dem Lkw-Konzept, mit Hinweis auf die rückwirkende Neuberechnung.

## Vorläufige Größenordnung

Stand Testmodell HDV-Test mit P1 bis P4 (Pkw-Formel km/365): Pkw Q2 2026 466.347 b/d, gesamt 671.134 b/d, Jahreskachel 2026 257,6 Mio. Barrel Kraftstoff.

Mit P6 (δ = 1,0), Überschlag: Pkw Q2 2026 rund 518.000 b/d, gesamt rund 723.000 b/d. Jahreskachel 2026 rund 277 Mio. Barrel Kraftstoff (0,76 mb/d), Rohöläquivalent rund 266 Mio. Barrel (0,73 mb/d). Maßgeblich ist der Lauf des geänderten Skripts.
