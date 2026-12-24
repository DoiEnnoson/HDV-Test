---
notebook: c51c90be-4126-4b72-ba31-79d8abce0680
datum: 2026-12-24
quellen: 7 READY
typ: konzept-recherche
lang: de
status: v7
---

## Versionslog

| Version | Datum | Änderungen |
|---|---|---|
| v1 | 20.12.2026 | Erstfassung |
| v2 | 24.12.2026 | Entscheidung E und F präzisiert; Rhodium-Quelldatum bestätigt (1. Juli 2025, Hado-Freigabe); ab jetzt bei jeder Aktualisierung Version hochsetzen |
| v3 | 24.12.2026 | Alle Entscheidungen A bis H festgeschrieben (aus 261224_HDV-Entscheidungen.md); Einzelbarrel-Tabelle aktualisiert |
| v4 | 24.12.2026 | Alle verbleibenden Abschnitte auf Entscheidungen nachgezogen; Falschzuschreibung E+F korrigiert; Rechenfehler Flottenmix behoben (36,7 → 36,6 L, keine Division durch 0,99); Parametertabellen aktualisiert; Modellprobe und Zielkorridor neu; Claudes Analyse neu geschrieben |
| v5 | 24.12.2026 | Claudes Analyse entfernt; Bewertungsblöcke in E+F entfernt; Strom-Gewichtung H korrigiert (146 → 145 kWh); Einzelbarrel-Tabelle 36,7 → 36,6 L; Executive Summary, Busse-Abschnitt, Plausibilitätsvergleich, ID-413-Eintrag nachgezogen |
| v6 | 24.12.2026 | Visualisierungskonzept: Energiebilanz-Grafik ergänzt (Entscheidung H); Zielkorridor auf Modelloutput aktualisiert (PKW ~358.000, Summe ~563.000); Methodik-Dokumentation im Repro angelegt (docs/methodik.md) |
| v7 | 24.12.2026 | Visualisierungskonzept korrigiert: Energiebilanz-Grafik zeigt PKW+HDV kombiniert (nicht HDV-only); Chart-Typ bar+line mixed (nicht gestapelte Fläche); Prüfwerte auf kombinierte Werte aktualisiert; HDV-Einzelgrafik ergänzt |

## Inhaltsverzeichnis

- [Executive Summary](#executive-summary)
- [Hintergrund und Forschungsfrage](#hintergrund-und-forschungsfrage)
- [Zentrale Befunde](#zentrale-befunde)
  - [FCEV: Einbeziehen oder ausschließen?](#fcev-einbeziehen-oder-ausschliessen)
  - [Busse: Einbeziehen oder ausschließen?](#busse-einbeziehen-oder-ausschliessen)
  - [Fahrzeugparameter je Segment](#fahrzeugparameter-je-segment)
  - [DELTA: Effektiver Verdrängungsfaktor](#delta-effektiver-verdrängungsfaktor)
  - [Plausibilitätsvergleich](#plausibilitatsvergleich)
- [Daten und Statistiken](#daten-und-statistiken)
- [Widersprüche und offene Fragen](#widersprüche-und-offene-fragen)
- [Datenlücken und H-06-Flags](#datenlücken-und-h-06-flags)
- [Entscheidungen](#entscheidungen)
- [Architektur: PKW und HDV quartalsweise kombinieren](#architektur-pkw-und-hdv-quartalsweise-kombinieren)
- [Visualisierungskonzept: Was auf dem Dashboard erscheint](#visualisierungskonzept-was-auf-dem-dashboard-erscheint)
- [Quellenübersicht](#quellenübersicht)
- [Notebook-Quellen](#notebook-quellen)

---

## Executive Summary

Das CEM-Ölverdrängungsmodell wird um den HDV-Sektor erweitert. Einzige Zahlenreihe für das Modell sind die ICCT-ZE-Verkäufe nach Segment (Heavy trucks, Medium trucks, Buses), quartalsweise ab Q1 2020. Dass Fahrzeuge vor 2020 im Modell fehlen, ist akzeptiert. Dieses Konzept fasst den Stand der Parameterrecherche zusammen, korrigiert Fehler der Vorfassung und dokumentiert die Entscheidungen mit ihren Auswirkungen auf das Ergebnis.

**Einheiten (entschieden):** Die bestehende PKW-Grafik auf der Website bleibt unverändert in Rohöläquivalent (Benzin dividiert durch Yield 0,43). Die neue Gesamtgrafik zeigt Kraftstoffbarrel pro Tag: Benzin plus Diesel, ohne Rückrechnung auf Rohöl. Benzin- und Dieselbarrel lassen sich addieren; Rohölbarrel aus verschiedenen Produktpfaden nicht (Doppelzählung). Die PKW-Schicht in der Gesamtgrafik beträgt damit rund 370.000 b/d (860.000 × 0,43), nicht 860.000. Beide Grafiken brauchen eindeutige Einheitenbeschriftungen.

**FCEV:** Alle ZE-Verkäufe aus der ICCT-CSV werden für die Ölverdrängungsrechnung als BEV behandelt. Der FCEV-Anteil liegt unter 2 Prozent bei Lkw und unter 5 Prozent bei Bussen; der Fehler liegt damit innerhalb der sonstigen Modellungenauigkeit. Eine separate FCEV-Behandlung entfällt.

**Busse:** Die Busschicht bleibt in V1 außen vor (Entscheidung D, 24.12.2026). Für eine spätere Erweiterung liegt die Methodik fest: MoT-Jahresbestand Ende 2025 (551.400 New-Energy-Busse) als Jahreskonstante, was grob 161.000 b/d ergäbe. Schätzspanne 83.000 bis 280.000 b/d. Details: Abschnitt D.

**Plausibilitätsvergleich:** [[Kpler]] meldet 230.000 b/d verdrängten Diesel durch die BEV-Lkw-Flotte für das Gesamtjahr 2026 (Jahreswert, nicht Q2). Diese Zahl ist kein Eingabewert des Modells, sondern ein externer Vergleichswert. Welcher Perimeter (nur Schwerlkw oder Schwerlkw plus Mittellkw) bei Kpler zugrunde liegt, ist noch ungeklärt.

---

## Hintergrund und Forschungsfrage

**Ausgangslage:** Das CEM verfügt über ein funktionierendes Flottenmodell für PKW (`compute_fuel_savings.py`), das monatliche BEV- und [[PHEV]]-Verkäufe in Rohöl-Verdrängung (Barrel/Tag) übersetzt. Als Datenbasis dienen Retail-Zulassungszahlen, als Modell ein Weibull-Flottenüberlebenssatz.

**Erweiterungsziel:** Analoges Modell für HDV (Heavy-Duty Vehicles): Busse, Mittellkw (3,5 bis 12 Tonnen GVW nach ICCT-Klassifikation), Schwerlkw (über 12 Tonnen GVW nach ICCT-Klassifikation). Datenbasis: zwei ICCT-CSV-Dateien, die quartalsweise ZE-Absolutverkäufe und ZE-Anteile nach Segment liefern. Ziel ist eine kombinierte PKW-plus-HDV-Quartalszahl für das CEM-Dashboard.

**Forschungsfragen:**
1. FCEV einbeziehen? Für die Ölverdrängungsrechnung: alle ZE als BEV behandeln.
2. Busse einbeziehen? V1: nein (Entscheidung D). Methode für V2 ist beschrieben, siehe D.
3. Welche Fahrzeugparameter (L/100km, km/Jahr, Weibull) sind belegt?
4. Welchen externen Vergleichswert kann das Modell nutzen? Kpler 230.000 b/d, Jahreswert 2026.
5. Wie werden PKW (monatlich) und HDV (quartalsweise) kombiniert? Dreiskript-Architektur.

---

## Zentrale Befunde

### FCEV: Einbeziehen oder ausschließen?

**Methodische Festlegung:** Alle ZE-Verkäufe werden für die Ölverdrängungsrechnung als BEV behandelt. FCEVs verdrängen Diesel mit identischer Wirkung wie BEVs: Ein FCEV-Schwerlkw ersetzt einen Diesel-Lkw und verbrennt dessen Diesel nicht. Der Marktanteil liegt unter 2 Prozent bei Lkw. Der Modellierungsaufwand für eine Trennung steht in keinem Verhältnis zur Ergebnisverbesserung.

**Datenquelle:** CSV2 (ZE-Absolutverkäufe) liefert die Inputgröße für das Öldisplacement. Keine weitere Unterscheidung nach Powertrain nötig.

---

### Busse: Einbeziehen oder ausschließen?

**Datenproblem:** ICCT fasst in der Kategorie "Buses" Stadtbusse und Reise- bzw. Fernbusse zusammen. Die Daten erlauben keine Trennung. Stadtbusse sind in Chinas Tier-1- und Tier-2-Städten bei Neuverkäufen praktisch bei 100 Prozent BEV. Neue BEV-Stadtbusse ersetzen überwiegend auslaufende BEV-Stadtbusse, nicht Diesel. Die relevante Verdrängungsleistung steckt im aufgebauten Bestand, nicht in den Neuverkäufen ab 2020.

**Status:** Ausgeklammert (Entscheidung D, 24.12.2026).

**Option für eine spätere Erweiterung:** MoT-Jahresbestand als Konstante. Das Verkehrsministerium (MoT) meldet für Ende 2025: 551.400 New-Energy-Busse (87,5 Prozent aller Busse). Dieser Bestand wäre über alle Quartale konstant anzusetzen. Das überzeichnet die frühen Jahre (2020 bis 2022) leicht, ist aber vertretbar: 2025 kamen netto nur 7.500 New-Energy-Busse hinzu. Ein entsprechender Methodenhinweis gehört in die Modell-Dokumentation. Weibull-Flottenmodell und ICCT-Verkaufsdaten werden für Busse nicht verwendet.

**Modellformel (Option, noch nicht umgesetzt):**

```
Bus-Displacement (b/d) = Bestand × KM_YEAR / 100 × F_ICE × DELTA / LITRES_PER_BARREL / 365
```

Beispielrechnung mit Schätzwerten:
551.400 × 65.000 / 100 × 40 × 0,65 / 158,99 / 365 ≈ **161.000 b/d Diesel**

Hinweis zur früheren Fassung: Die dort genannten 254.000 b/d resultierten aus einer Rechnung ohne den DELTA-Faktor 0,65.

Die 551.400 New-Energy-Busse enthalten auch Plug-in-Hybride; der Anteil ist aus dem MoT-Bulletin nicht separat ausgewiesen.

---

### Fahrzeugparameter je Segment

Alle Parameterwerte sind Quellenstand Dezember 2026. H-06-Flags und offene Entscheidungen: siehe die jeweiligen Abschnitte.

#### Schwerlkw (Heavy Trucks, GVW über 12 Tonnen nach ICCT)

| Parameter | Wert | Quelle | H-06-Status |
|---|---|---|---|
| F_ICE (Diesel, L/100km) — entschieden | 36,6 (gewichtet: 73 % Sattelzug + 27 % Kipper/Mischer als Klasse 16–20 t) | ICCT ID-637, Tab. A1 (Nov. 2026) | festgeschrieben (E) |
| Simuliert CHTC: Sattelzug (46–49 t) | 39,5 L/100km | ICCT ID-637, Tab. A1 (Nov. 2026) | OK |
| Simuliert CHTC: Kipper (16–20 t) — entschiedene Klasse | 28,7 L/100km | ICCT ID-637, Tab. A1 (Nov. 2026) | OK |
| Simuliert CHTC: Kipper (25–31 t) — obere Sensitivität | 43,6 L/100km | ICCT ID-637, Tab. A1 (Nov. 2026) | OK |
| KM_YEAR (km/Jahr) | 65.000 | CATARC-Jahresmittel für schwere Lkw im Fernverkehr; NLM-verifiziert via ICCT ID-455 (Zhao & Ren 2022) | OK |
| DELTA | 0,78 | Kilometeranteil Gas-Lkw 2024: rund 22 Prozent | festgeschrieben (C) |
| Weibull k | 2,5 | Analogie zu PKW-Modell | Provisorisch |
| Weibull λ | 9,8 Jahre | Kalibriert auf Median 8,5 Jahre (Peng et al. 2024, NLM-verifiziert); λ = Median / (ln 2)^(1/k) | NLM-verifiziert |
| Pflichtverschrottung | 15 Jahre | ICCT ID-315 (Mai 2025) | OK |

Rhodium Group: Quelldatum bestätigt (1. Juli 2025), Werte nicht verwendet (Entscheidungen E und F).

**KM_YEAR Schwerlkw: Stützende Hinweise.** Neben dem CATARC-Wert zeigen zwei weitere Rechenhinweise in dieselbe Richtung: (1) Der Anteil der E-Lkw an den gesamten Schwerlkw-Kilometern betrug 2025 rund 3,4 Prozent. Die Gesamtkilometerleistung aller schweren Lkw in China lag 2025 bei rund 356 Mrd. km (rund 3,33 Mio. aktive Fahrzeuge × 293 km/Tag × 365 Tage). Davon entfallen 3,4 Prozent auf E-Lkw, also rund 12,1 Mrd. km. Dividiert durch den durchschnittlichen E-Lkw-Bestand 2025 von rund 250.000 Fahrzeugen ergibt sich eine spezifische Fahrleistung von rund 48.000 km je E-Lkw. Wichtig: Kilometeranteil und Bestand stammen aus demselben Jahr 2025. (2) G7-Flottendaten weisen eine Tagesleistung von 220 bis 300 km aus; bei 250 bis 300 Einsatztagen entspricht das 55.000 bis 90.000 km je Jahr. Alle drei Hinweise umrahmen den CATARC-Mittelwert von 65.000 km; der Wert gilt als plausibel, nicht als abgesichert.

#### Mittellkw (Medium Trucks, GVW 3,5 bis 12 Tonnen nach ICCT)

| Parameter | Wert | Quelle | H-06-Status |
|---|---|---|---|
| F_ICE (Diesel, L/100km) — entschieden | 11,0 (Solo-Lkw 3,5–4,5 t) | ICCT ID-637, Tabelle A1 (NLM-verifiziert) | festgeschrieben (F) |
| F_ICE Rhodium — verworfen | 20,0 (Mitte des Annahmebands 0,15–0,25 L/km) | Rhodium Group, 1. Juli 2025 | verworfen (F) |
| KM_YEAR (km/Jahr) — entschieden | 42.000 (Solo-Lkw 3,5–4,5 t) | ICCT ID-637, Tabelle C1 (NLM-verifiziert) | festgeschrieben (F) |
| KM_YEAR Rhodium — verworfen | 36.500 (100 km/Tag × 365, kein Ruhetag) | Rhodium Group, 1. Juli 2025 | verworfen (F) |
| DELTA | 1,0 | Gas spielt bei Mittellkw kaum eine Rolle | festgeschrieben (F) |
| Weibull k | 2,5 | Analogie | Provisorisch |
| Weibull λ | 11,0 Jahre | Cargo-Truck Median 9,5 Jahre (Peng et al. 2024); λ = 9,5 / 0,8636 ≈ 11,0 | NLM-verifiziert |
| Pflichtverschrottung | 15 Jahre | ICCT ID-315 (Mai 2025) | OK |

Hinweis: ID-637-Werte (Solo-Lkw 3,5–4,5 t) sind festgeschrieben. Für die Klasse 4,5–12 t gibt es keine verifizierten Werte; schwerere Fahrzeuge werden damit leicht unterbewertet (geschätzte Wirkung: rund 1 Prozent der Gesamtzahl, Entscheidung F).

#### Busse (New-Energy-Bus-Flotte, MoT-Bestand)

| Parameter | Wert | Quelle | H-06-Status |
|---|---|---|---|
| Bestand | 551.400 NE-Busse | MoT Statistical Bulletin Jun 2026 | OK |
| F_ICE (Diesel, L/100km) | 40,0 | Schätzung; kein ID-637-Wert für Stadtbusse | H-06-Flag (offen, siehe D) |
| KM_YEAR (km/Jahr) | 65.000 | Schätzung; MoT-Bulletin nennt Gesamtbetriebsleistung; Weg zu Jahresleistung je Bus ungeprüft | H-06-Flag (offen, siehe D) |
| DELTA | 0,65 | Schätzung CNG/Diesel-Mix der Erstflotte 2015–2022 | Annahme (offen, siehe D) |

Weibull wird für Busse nicht verwendet; der Bestand ist als Jahreskonstante modelliert.

#### Diesel-spezifische Modellkonstanten (alle Segmente)

| Parameter | Wert | Quelle | H-06-Status |
|---|---|---|---|
| LHV_D (kWh/L) | 9,80 | physikalische Konstante | kein Gate nötig |
| Y_D (Raffinerie-Yield Diesel) | entfällt | Modell rechnet in Kraftstoffbarrel. Rohöl-Rückrechnung findet nicht statt. | kein Gate nötig |
| WTT_D (Well-to-Tank-Faktor Diesel) | 1,26 | JEC WTW v5, DOF1-Pfad | festgeschrieben (H) |
| LITRES_PER_BARREL | 158,99 | identisch zum PKW-Modell | kein Gate nötig |

---

### DELTA: Effektiver Verdrängungsfaktor

DELTA beschreibt, welcher Anteil eines BEV-Nutzfahrzeugs tatsächlich einen Diesel verdrängt (im Gegensatz zu: ersetzt einen LNG- oder CNG-Antrieb, der bereits keinen Diesel verbrannte).

| Segment | DELTA | Begründung |
|---|---|---|
| Schwerlkw | 0,78 | Kilometeranteil Gas-Lkw 2024: rund 22 Prozent; festgeschrieben (C) |
| Mittellkw | 1,0 | Gas kaum relevant; Diesel dominiert |
| Busse (MoT-Bestand) | 0,65 | CNG/Diesel-Mix der Erstausstattungsflotte 2015–2022 (Schätzung) |

**Hinweis LNG-Anteil Schwerlkw:** Der LNG-Marktanteil bei Schwerlkw-Neuverkäufen lag H1 2026 bei rund 26 Prozent. Nach dem Kilometeransatz (LNG-Lkw fuhren 2024 rund 22 Prozent der gesamten Schwerlkw-Kilometer) ergibt sich δ = 0,78. Dieser Wert ist festgeschrieben (Entscheidung C, 24.12.2026). Die Konsequenzen der verworfenen Alternativen sind unter Entscheidung C dokumentiert.

---

### Plausibilitätsvergleich

Die einzige extern verfügbare Vergleichsgröße für das HDV-Modell ist der **Kpler-Wert von 230.000 Barrel/Tag** für die elektrische Lkw-Flotte (NLM-verifiziert: Jahreswert 2026, nicht Q2 2026). Kpler ist kein Eingabewert für das Modell, sondern eine Gegenprobe. Welcher Perimeter dieser Zahl zugrunde liegt (nur Schwerlkw oder Schwerlkw plus Mittellkw), ist ungeklärt; die Zahl ist deshalb derzeit nur mit Vorbehalt nutzbar.

**Vergleichswerte im Überblick:**

| Quelle | Schätzung | Perimeter | Periode | Einheit |
|---|---|---|---|---|
| Kpler (BEV-Lkw) | 230.000 b/d | BEV-Lkw (Perimeter offen) | Jahreswert 2026 | Diesel (Produktbarrel) |
| ICCT/Rodriguez | 86.000–276.000 b/d | BEV-Schwerlkw | 2026 | Produktbarrel |
| Kpler gesamt Lkw (inkl. LNG) | 680.000 b/d | BEV + LNG-Lkw | 2026 | Diesel |
| IEA Q2 2026 (alle EVs) | 1,5 Mio. b/d | alle EV-Typen inkl. PKW | Q2 2026 | Rohöl (NLM-Befund; ob Produkt- oder Rohölbarrel ist strittig, siehe A) |

**LNG-Abgrenzung:** Der LNG-Lkw-Bestand verdrängt schätzungsweise weitere 450.000 b/d Diesel; LNG-Lkw sind in den ICCT-ZE-CSV-Daten nicht enthalten. Das Modell bildet nur ZE (BEV + FCEV) ab.

**Modellprobe (Gegenprobe mit Kpler, δ = 1):** 518.000 schwere E-Lkw (ICCT-Summe Mitte 2026) × 65.000 km × 36,6 L/100km / 158,99 / 365 ≈ 212.000 b/d. Kpler: 230.000 b/d. Die Differenz von rund 8 Prozent kann den ungeklärten Perimeter widerspiegeln (falls Kpler Mittellkw einschließt) oder ein leicht unterschätztes KM_YEAR. Solange Kplers Perimeter unklar ist, bleibt der Vergleich mit Vorbehalt.

---

## Daten und Statistiken

### ICCT-CSV-Daten: Verfügbarkeit und Nutzungslogik

**CSV2: ZE-Absolutverkäufe (Inputgröße Öldisplacement)**
Datei: `ICCT-regional-sales_China_2020-2026.csv`
- Felder: Year, Quarter, Total ZE sales, Buses, Medium trucks, Heavy trucks
- Letzter Datenpunkt: Q2 2026
- Verwendung: direkte Inputgröße für Öldisplacement aller drei Segmente (BEV + FCEV zusammen, da FCEV als BEV behandelt)

**CSV1: ZE-Marktanteil nach Powertrain** (wird nicht benötigt)
Datei: `ICCT-ze-hdv-share-by-powertrain_China_2020-2026.csv`
- Powertrain: BEV und FCEV
- Letzter Datenpunkt: Q2 2026
- Verwendung: entfällt. Da alle ZE-Fahrzeuge als BEV behandelt werden, wird CSV1 weder für die Barrel-Rechnung noch für eine Strombilanz benötigt.

**Neueste Verkaufszahlen (Q2 2026, aus CSV2):**

| Segment | ZE-Verkäufe Q2 2026 | Trend |
|---|---|---|
| Schwerlkw | 96.157 | +37,8 % gegenüber Q2 2025 |
| Mittellkw | 61.817 | +36,5 % gegenüber Q2 2025 |
| Busse | 9.094 | stagnierend |
| Gesamt | 167.068 | +66,5 % gegenüber Q2 2025 |

Busse werden im Flottenmodell nicht aus diesen Verkaufsdaten gebaut; die CSV-Kategorie dient nur als Orientierung.

### Flottenzusammensetzung Schwerlkw: Verkaufsanteile

| Fahrzeugtyp | Anteil (Zeitraum) |
|---|---|
| Sattelzüge | ~73 % (Jan.–Okt. 2026) |
| Kipper | ~16 % (Jahreswert 2024) |
| Mischer | ~10 % (Jahreswert 2024) |
| Sattelzüge | ~64 % (Q1 2026) |
| Kipper | ~15 % (Q1 2026) |
| Mischer | ~11 % (Q1 2026) |

Hinweis zur Datengrundlage: Sattelzug-Anteil (73 Prozent) aus Jan. bis Okt. 2026; Kipper- und Mischeranteile aus 2024. Da ID-637 Mischer den Kippern zuordnet, wird der Rest von 27 Prozent einheitlich als Kipperklasse angesetzt. Annahme: Diese 27 Prozent bestehen vollständig aus Kippern und Mischern (nicht weiter aufschlüsselbar). Verwendet für die Gewichtung in Entscheidung E.

---

## Widersprüche und offene Fragen

**Widerspruch 1 (gelöst): Rhodium km/Tag vs. CATARC.**
Rhodium rechnet mit 350 km/Tag (127.750 km/Jahr, 365 Tage ohne Ruhetag). CATARC nennt 65.000 km/Jahr als Mittelwert im Fernverkehr (Zhao & Ren 2022, NLM-verifiziert via ID-455). Das Modell übernimmt 65.000 km. Rhodiums Wert ist damit verworfen. Konsequenz: Der frühere Grund für δ < 1 als Kurzstreckenkorrektur entfällt.

**Widerspruch 2 (gelöst): Bus-Berechnung.**
Die frühere Fassung nannte 254.000 b/d. Der Fehler: DELTA (0,65) fehlte in der Rechnung. Korrekter Wert: 161.000 b/d.

**Widerspruch 3 (offen): IEA-Einheit.**
NLM ordnet die IEA-Zahl von 1,5 Mio. b/d (Q2 2026, alle EVs) als Rohölbarrel ein. Die externe Bewertung geht davon aus, dass es sich um Produktbarrel handelt. Auswirkung auf das Modell: Falls Rohöl, ist die IEA-Zahl nicht direkt mit dem Kraftstoffbarrel-Output des Modells vergleichbar. Falls Produktbarrel, wäre sie direkt vergleichbar und läge dann über dem zu erwartenden Modellergebnis. Entscheidung: Zahl mit Einheitsvorbehalt verwenden; Originalquelle prüfen.

**Widerspruch 4 (offen): Bestandsabgleich Schwerlkw.**
Aus den ICCT-Verkäufen ergeben sich Mitte 2026 rechnerisch rund 518.000 schwere E-Lkw. Ein Branchen-Weißbuch nennt 523.000 Ende Q3 2026. Die Differenz ist klein und liegt innerhalb der Modelltoleranz. Mögliche Ursachen: unterschiedliche Stichtage, engere Zählung im Weißbuch, oder ein höheres tatsächliches Ausscheidungsverhalten als im Weibull-Modell. Als Hinweis in der Modell-Dokumentation ausweisen.

---

## Datenlücken und H-06-Flags

**H-06-Flag 1: WTT_D (Well-to-Tank Diesel) — aufgelöst (24.12.2026):**
WTT_D = 1,26 festgeschrieben (JEC WTW v5, DOF1-Pfad, Entscheidung H). Diesel liegt damit leicht über Benzin (1,24). Die Quelle ist 6 Jahre alt; eine neuere umfassende Quelle existiert nach aktuellem Recherchestand nicht.

**H-06-Flag 2: Weibull-Parameter HDV China:**
Keine expliziten k/λ-Zahlenwerte aus einer einzelnen Primärquelle verfügbar. Stattdessen NLM-verifizierte Medianwerte aus zwei Quellen:

Peng, Liu & Huang, Transport Research, 2024 (NLM-verifiziert via tr-cats.cn), 50-%-Überlebensalter auf Basis chinesischer Zulassungsregisterdaten 2021:

| Sub-Segment | 50-%-Überlebensalter 2021 |
|---|---|
| Sattelzüge | 8,5 Jahre |
| Kipper | 8,5 Jahre |
| Cargo-Trucks (Solo-Lkw) | 9,5 Jahre |
| Reisebusse | 11,0 Jahre |
| Stadtbusse | 8,5 Jahre |

ICMSSE-24, Atlantis Press, 2024 (NLM-verifiziert): Schwerlkw gesamt 8,5 Jahre (Registerdaten 2022).

Abgeleitete λ-Werte bei k = 2,5 (λ = Median / (ln 2)^(1/k)):
- Schwerlkw (Median 8,5): λ = 9,8 Jahre
- Mittellkw/Cargo (Median 9,5): λ = 11,0 Jahre
- Stadtbus (Median 8,5): λ = 9,8 Jahre (nur relevant falls Bus-Weibull je benötigt)

Hinweis zur Nature 2025-Quelle (Xu et al., s43247-025-02832-x, PDF im Notebook): Konkrete Weibull-Parameter (β und η) stehen ausschließlich in Supplementary Table 4, die nicht im Haupt-PDF enthalten ist. Die Autoren verweisen auf Zenodo (zenodo.org/uploads/17122049) für alle Rohdaten.

**H-06-Flag 3: Rhodium Group Quelldatum — aufgelöst (24.12.2026):**
Quelldatum bestätigt: "Electric Trucks and the Future of Chinese Oil Demand", Rogan Quinn, 1. Juli 2025 (Hado-Freigabe 24.12.2026). Datenreihen gehen bis April/Mai 2025. Werte nicht verwendet: In Entscheidung E (Schwerlkw) und F (Mittellkw) wurde Rhodium verworfen. Die Quelle dient nur noch als Kontext.

**H-06-Flag 4: Busverbrauch L/100km und KM_YEAR:**
Weder 40 L/100km noch 65.000 km/Jahr für Busse sind NLM-verifiziert aus einer Primärquelle. Der MoT-Bulletin nennt die Gesamtbetriebsleistung aller Stadtbusse in Kilometern; dividiert durch den Bestand ergibt sich die Jahresleistung je Bus. Dieser Rechenweg ist ungeprüft. Beide Werte sind Schätzungen (offen, siehe D).

---

## Entscheidungen

Dieser Abschnitt dokumentiert alle Entscheidungen vor der Implementierung (Stand 24.12.2026). Alle Entscheidungen A bis H sind getroffen; lediglich B (Kachel) ist vertagt. Die Optionen und ihre Wirkungen bleiben als Nachvollziehbarkeit erhalten.

### A: PKW-Modell und Vergleich mit Fremdschätzungen

**Sachverhalt:** In Kraftstoffbarrel liegt das PKW-Modell bei rund 370.000 b/d Benzin (860.000 × 0,43; Juniwert 2026). Die IEA-Größenordnung für PKW allein liegt bei rund 800.000 b/d. Dieser Wert stammt aus einer früheren Konzeptfassung (54 Prozent von 1,5 Mio. b/d als PKW-Anteil) und ist nicht extern belegt. Die frühere gute Übereinstimmung des Modells mit der IEA entstand durch die Division durch den Yield-Faktor, also den Wechsel in eine andere Einheit. In Kraftstoffbarrel besteht eine erhebliche Lücke. Vermutliche Ursache: Die Jahreslaufleistung von 11.000 km im PKW-Modell ist zu niedrig; Taxis und Fahrdienste fahren ein Vielfaches.

Zusätzlich: Goldman Sachs schätzt die EV-Ölverdrängung im gesamten chinesischen Verkehrssektor für 2026 auf 1,2 bis 1,4 Mio. b/d. Einheit und Perimeter dieser Zahl (Rohöl oder Produkt? Zweiräder enthalten?) sind noch nicht geklärt.

**Optionen:**
- Option 1: PKW-Modell unverändert übernehmen; Lücke zu IEA/Goldman in der Modell-Dokumentation transparent ausweisen.
- Option 2: Jahresfahrleistung im PKW-Modell überprüfen und korrigieren (separates Arbeitspaket, außerhalb dieses Konzepts).

**Entscheidung (24.12.2026):** Option 1. PKW-Modell bleibt vorerst unverändert, die Lücke zu IEA und Goldman Sachs wird offen ausgewiesen. Ein eigener Rechercheauftrag zu anderen Studien läuft; nach dem Modellbau wird abgeglichen und gegebenenfalls justiert.

**Wirkung auf Ergebnis:** Eine Korrektur der PKW-Fahrleistung nach oben würde die Gesamtzahl des Modells wesentlich erhöhen. Dies ist der Parameter mit dem größten Einfluss auf den Gesamtoutput.

### B: Inhalt der Kachel "EV Oil Displacement YTD"

**Sachverhalt:** Die bestehende Dashboard-Kachel zeigt den PKW-Rohölwert. Nach Einführung der HDV-Schicht stellt sich die Frage, ob die Kachel auf den Gesamtwert in Kraftstoffbarrel umgestellt werden soll.

**Optionen:**
- Option 1: Kachel zeigt weiterhin PKW-Rohölbarrel (Kontinuität; keine Verwirrung durch Sprung in der Zeitreihe).
- Option 2: Kachel zeigt Gesamtflotte in Kraftstoffbarrel (vollständigere Aussage; erfordert Hinweis auf Methodik-Wechsel).

**Entscheidung (24.12.2026):** Vertagt. Das Modell entsteht zunächst in einem eigenen Test-Repository. Erst nach dem Test wird es in das CEM-Repository übernommen. Die Kachel wird dann entschieden.

**Wirkung auf Ergebnis:** Kein Einfluss auf das Modell selbst; nur auf die Dashboard-Darstellung.

### C: DELTA für Lkw

**Sachverhalt:** Vorgeschlagen ist δ = 1,0 für alle Lkw-Segmente. Das ist eine Obergrenze: Das Modell geht davon aus, dass jeder BEV-Lkw einen Diesel-Lkw ersetzt. In der Realität hat ein Teil der BEV-Lkw LNG-Lkw verdrängt, die selbst keinen Diesel verbrennen.

**Datenlage (NLM-verifiziert):** LNG-Marktanteil Schwerlkw H1 2026: rund 26 Prozent der Neuverkäufe. Dieselanteil H1 2026: rund 40 Prozent der Neuverkäufe. LNG-Anteil an Schwerlkw-Kilometern 2024: rund 22 Prozent.

**Optionen:**
- Option 1: δ = 1,0 für alle Lkw. Ergibt Obergrenze. LNG-Anteil im Methodentext dokumentieren. Entspricht der Methodik von ICCT/Rodriguez und Kpler.
- Option 2: δ ≈ 0,61 (auf Basis Neuwagenanteil: Diesel 40 % von 66 % Verbrennern = 40 ÷ 66). Ergibt konservative Schätzung.
- Option 3: δ = 0,78 (auf Basis Kilometeranteil: 100 % − 22 % LNG). Schwankt weniger mit dem Gaspreis; methodisch stabiler.

**Entscheidung (24.12.2026):** Option 3 (in 261224_HDV-Entscheidungen.md als Option 2 bezeichnet). Schwere Lkw δ = 0,78 (Gas-Lkw fahren rund 22 Prozent der Schwerlkw-Kilometer, Stand 2024). Mittellkw δ = 1, weil Gas dort kaum eine Rolle spielt. Bekannte Schwäche: Ein neuer E-Lkw ersetzt einen Neukauf, nicht einen Durchschnitts-Lkw aus dem Bestand; ein δ je Verkaufsjahrgang läge geschätzt bei 0,65 bis 0,70 und würde die Schwerlkw-Schicht um rund 26.000 b/d senken (etwa 4 bis 5 Prozent der Gesamtzahl). Das ist zu klein gegenüber den übrigen Unsicherheiten. Jahrgangs-δ als spätere Verfeinerung im Methodentext vermerken. Gegenprobe mit Kpler läuft mit δ = 1.

**Wirkung auf Ergebnis:** Bei Schwerlkw: δ = 0,61 senkt das Ergebnis gegenüber δ = 1,0 um 39 Prozent; δ = 0,78 senkt es um 22 Prozent. Bei Mittellkw spielt Gas kaum eine Rolle; δ = 1,0 ist dort unabhängig von der Schwerlkw-Entscheidung vertretbar.

### D: Busse: drei offene Datenpunkte

**D1: Fahrleistung (KM_YEAR).** Der angesetzte Wert von 65.000 km/Jahr ist unbelegt. Der MoT-Bulletin weist die Gesamtbetriebsleistung aller Stadtbusse aus; dividiert durch den Bestand ergibt sich die Jahresleistung je Bus. Dieser Weg ist noch nicht beschritten.

**D2: Verbrauch (F_ICE).** 40 L/100km ist eine Schätzung ohne Primärquelle. ID-637 schließt Stadtbusse aus seinem Scope aus (ZE-Anteil bei Neuverkäufen 2024: rund 99 Prozent). Eine alternative Quelle für den ICE-Verbrauch eines Diesel-Stadtbusses wurde nicht gefunden.

**D3: DELTA (0,65).** Schätzung für den CNG-Anteil der früheren Busflotte (2015–2022). Die 551.400 New-Energy-Busse enthalten auch Plug-in-Hybride; deren Öldisplacement liegt zwischen 0 (Verbrenner-Modus) und 100 Prozent (EV-Modus) je nach Nutzungsprofil.

**Wirkung der Busschicht auf Ergebnis:** Mit den aktuellen Schätzwerten ergibt sich 161.000 b/d. Bei KM_YEAR ±20 Prozent (52.000 bis 78.000 km) schwankt die Busschicht zwischen 129.000 und 193.000 b/d. Wenn alle drei Parameter gleichzeitig um 20 Prozent in die ungünstige Richtung abweichen, sinkt die Busschicht auf rund 83.000 b/d; im günstigsten Fall steigt sie auf rund 280.000 b/d. Die Busschicht ist fast so groß wie die zu erwartende Schwerlkw-Schicht, beruht aber fast ausschließlich auf Schätzwerten.

**Entscheidung (24.12.2026):** Busse bleiben in V1 außen vor. Website und Methodik erhalten eine Anmerkung: Möglich wäre, den MoT-Bestand (551.400 New-Energy-Busse Ende 2025) als feste Größe einzusetzen, was grob 161.000 b/d ergäbe. Wegen geschätzter Verbrauchs-, Fahrleistungs- und DELTA-Werte liegt die Spanne bei 83.000 bis 280.000 b/d. Hinweis: Die Spanne entsteht aus ±20 Prozent auf drei geschätzte Werte, nicht aus belegten Quellen. Die 551.400 enthalten zudem Plug-in-Hybride.

### E: Verbrauch Schwerlkw (F_ICE)

**Sachverhalt:** Drei Quellen, drei Werte:
- Rhodium (Juli 2025, Hado-Freigabe 24.12.2026): 25–40 L/100km, Mitte 32,5 L
- Fachpresse/ICCT-Schätzungen: 30–35 L/100km
- ICCT ID-637 (NLM-verifiziert, Nov. 2026): Sattelzug 46–49 t: 39,5 L; Kipper 25–31 t: 43,6 L (simuliert, CHTC-Zyklus)

**Zur Datenlage Rhodium:** Die 32,5 L/100km sind kein gemessener Flottenwert. Rhodium setzt für Schwerlkw ein Annahmeband von 0,25–0,40 L/km an und verwendet den Mittelpunkt (0,325 L/km). Auf das Modellergebnis wird pauschal ±20 Prozent aufgeschlagen, um Strecken- und Effizienzstreuung abzudecken. Es handelt sich damit um eine grobe Annahme, nicht um eine Datenmessung.

**Flottenmix-Konsequenz:** Der Sattelzug-Anteil von 73 Prozent stammt aus Jan. bis Okt. 2026; die separaten Kipper- und Mischeranteile (16 und 10 Prozent) stammen aus 2024. Da ID-637 (Fußnote 2) Betonmischer den Kippern zuordnet, wird der verbleibende Anteil von 27 Prozent einheitlich als Kipperklasse behandelt. Annahme: Der Rest von 27 Prozent besteht vollständig aus Kippern und Mischern; ob weitere Fahrzeugarten dazugehören, lässt sich aus den Daten nicht klären. Vorsichtige Lesart (Klasse 16–20 t, 28,7 L): (0,73 × 39,5) + (0,27 × 28,7) ≈ **36,6 L/100km**. Obere Lesart (Klasse 25–31 t, 43,6 L): (0,73 × 39,5) + (0,27 × 43,6) ≈ **40,6 L/100km**.

**Wirkung auf Ergebnis:** ±20 Prozent beim Verbrauch bedeutet ±20 Prozent im Displacement. Dieser Parameter hat den größten Einzeleinfluss nach KM_YEAR. Solange Kplers Perimeter unklar ist, kann die Modellprobe den flottengewichteten ID-637-Wert nicht bestätigen oder widerlegen.

**Entscheidung (24.12.2026):** Vorsichtige Lesart: 36,6 L/100km (ID-637 Tabelle A1, CHTC-Zyklus, gewichtet: 73 Prozent Sattelzug + 27 Prozent Kipper/Mischer als Klasse 16 bis 20 t; keine Division durch 0,99 weil die Summe direkt 100 Prozent ergibt). Mit dem Wert der schweren Kipperklasse (43,6 L) läge das Ergebnis um gut 3 Prozent höher. Rhodium 32,5 L verworfen (Mitte einer selbst gesetzten Annahmespanne, keine Fahrzeugklasse, keine Messung). Wirkung: schwere Lkw rund 166.000 b/d (δ = 0,78, Mitte 2026).

> **Notiz für die Methodik (E):** Der Dieselverbrauch der ersetzten schweren Lkw beruht auf simulierten Werten der ICCT-Studie ID-637 (Liu u. a., Nov. 2026, Tabelle A1, CHTC-Zyklus), gewichtet nach dem Fahrzeugmix der 2026 verkauften schweren E-Lkw. Sattelzug-Anteil (73 Prozent) aus Jan. bis Okt. 2026; Kipper- und Mischeranteile (16 und 10 Prozent) aus 2024. Da ID-637 (Fußnote 2) Betonmischer den Kippern zuordnet, wird der verbleibende Anteil von 27 Prozent einheitlich als Kipperklasse behandelt. Annahme: Dieser Rest besteht vollständig aus Kippern und Mischern. Für diese Klasse wird vorsichtig der Wert der leichteren Kategorie (16 bis 20 t, 28,7 L) angesetzt, da die Gewichtsverteilung der E-Kipper nicht bekannt ist. Mit dem Wert der schweren Klasse (25 bis 31 t, 43,6 L) läge der gewichtete Verbrauch bei rund 40,6 L und das Ergebnis um gut 3 Prozent höher. Bekannte Unsicherheit: Die ID-637-Werte sind Simulationen bei festgelegter Beladung, keine Messwerte aus dem Flottenbetrieb. Die Energiebilanz verwendet für jede Fahrzeugklasse den Stromwert derselben Klasse (ID-637 Tabelle B2).

### F: Mittellkw: Datenlage

**Sachverhalt:** Rhodium gibt 36.500 km/Jahr und 20,0 L/100km für das gesamte Mittellkw-Segment an (Juli 2025, Hado-Freigabe 24.12.2026). Beide Werte sind keine gemessenen Flottenwerte, sondern selbst gesetzte Annahmen: Die 36.500 km entstehen aus 100 km/Tag × 365 Tagen, ohne einen einzigen Ruhetag; die Jahresfahrleistung ist damit wahrscheinlich zu hoch. Die 20,0 L/100km sind der Mittelpunkt des Annahmebands 0,15–0,25 L/km. ID-637 liefert Werte für die Klasse 3,5–4,5 t (Solo-Lkw: 42.000 km, 11,0 L/100km); diese Klasse trifft den Kern der E-Lkw-Flotte im Segment, da Stadtlieferwagen mit 3,5 bis 4,5 t den ZE-Anteil dominieren (ICCT ID-413: 31 Prozent New-Energy-Anteil 2024). Für die Klassen 4,5–12 t gibt es keine NLM-verifizierten Werte; schwerere Fahrzeuge werden damit leicht unterbewertet.

**Optionen:**
- Option 1: Rhodium-Werte als Größenordnung übernehmen; Einschränkungen (keine Ruhetage, Annahmeband) im Methodentext dokumentieren.
- Option 2: Ausschließlich ID-637-Werte (3,5–4,5 t) verwenden; Rhodium verwerfen. Begründung: Stadtlieferwagen dieser Klasse dominieren den ZE-Anteil im Mittellkw-Segment; schwerere Klassen werden damit leicht unterbewertet, weil ihre spezifischen Parameter nicht vorliegen.

**Entscheidung (24.12.2026):** Option 2: ICCT ID-637, Solo-Lkw 3,5 bis 4,5 t. Diesel 11,0 L/100km (Tabelle A1, CHTC-Zyklus), Fahrleistung 42.000 km/Jahr (Tabelle C1), Strom 28,7 kWh/100km (Tabelle B2), δ = 1. Begründung: Die E-Lkw in der ICCT-Kategorie "Medium trucks" (3,5 bis 12 t) sind überwiegend Stadtlieferwagen dieser Gewichtsklasse (ZE-Anteil Utility Vehicles 25 Prozent H1 2025, Solo-Lkw 5 Prozent, mittlere Kipper 2 bis 3 Prozent). Rhodium (20 L, 36.500 km) verworfen; die Werte sind die Mitte einer selbst gesetzten Annahmespanne, passen nicht zum dominierenden Fahrzeugtyp. Wirkung: rund 39.000 b/d (Mitte 2026, rund 488.000 Fahrzeuge).

> **Notiz für die Methodik (F):** Für mittlere Lkw (ICCT-Kategorie 3,5 bis 12 t) verwendet das Modell die Werte der ICCT-Studie ID-637 für Solo-Lkw mit 3,5 bis 4,5 t (11,0 L Diesel je 100 km, 42.000 km im Jahr, 28,7 kWh je 100 km). Die E-Lkw dieser Kategorie sind laut ICCT-Marktberichten überwiegend Stadtlieferwagen dieser Gewichtsklasse. Schwerere Fahrzeuge bis 12 t werden dadurch leicht unterbewertet; geschätzte Wirkung: etwa 1 Prozent der Gesamtzahl. Gas spielt in diesem Segment kaum eine Rolle, deshalb δ = 1.

**Wirkung auf Ergebnis:** Die Mittellkw-Schicht ist bei allen plausiblen Parameterkombinationen deutlich kleiner als die Schwerlkw-Schicht; der Einfluss auf den Gesamtoutput ist begrenzt.

### G: Zeitraum nach Q2 2026

**Sachverhalt:** Die ICCT-CSV endet mit Q2 2026. Das PKW-Modell läuft bis November 2026. Die Kombinations-Grafik würde damit ab Q3 2026 nur die PKW-Schicht zeigen, die HDV-Schicht fehlt.

**Optionen:**
- Option 1: Gesamtgrafik endet bei Q2 2026; PKW-Einzelgrafik läuft bis aktuell.
- Option 2: HDV-Verkäufe ab Q3 2026 aus externen Quellen (CAAM-Monatsdaten, Fachpresse) fortschreiben; Methodik transparent dokumentieren.
- Option 3: HDV-Schicht für Q3/Q4 2026 auf Basis von Q2-Trend extrapolieren; als Projektion kennzeichnen.

**Entscheidung (24.12.2026):** Option 1. ICCT bleibt der Standard. Die Gesamtzahl (PKW plus Lkw) endet mit dem letzten ICCT-Quartal, derzeit Q2 2026. Keine Fortschreibung aus Fremdquellen, keine Projektion. Veröffentlicht ICCT neue Daten, werden die PKW-Werte bis zu diesem Quartal nachgezogen. Folge: Der Vergleich mit Kpler (Jahreswert 2026) ist erst nach Veröffentlichung von Q4 2026 sauber möglich.

**Wirkung auf Ergebnis:** Keine Auswirkung auf historische Werte; relevant nur für die Aktualität der Gesamtgrafik.

### H: Energiebilanz (kWh/100km)

**Sachverhalt:** V1 kann auf Barrel-Output beschränkt werden; dann entfallen kWh/100km und WTT_D vollständig. Falls V1 Energiebilanz enthält: ID-637 liefert kWh-Werte je Sub-Segment (Sattelzug 169 kWh, Kipper 135 kWh, Solo-Lkw 16–20 t 76 kWh). Für Stadtbusse gibt ID-637 keinen Wert.

**Optionen:**
- Option 1: V1 nur Barrel; Energiebilanz für V2 zurückstellen.
- Option 2: Energiebilanz in V1 mit ID-637-Werten für Lkw; Busse ohne Strombilanz.

**Entscheidung (24.12.2026):** Option 2. Energiebilanz kommt in V1.
- WTT Diesel: 1,26 (JEC WTW v5), freigegeben.
- Betonmischer: kein eigener Wert nötig; erhalten wie in ID-637 die Kipperwerte (Diesel und Strom).
- Kipper (16 bis 20 t): Strom 81,3 kWh/100km (ID-637 Tabelle B2, 2024).
- Schwere Lkw gewichtet: (0,73 × 169,0) + (0,27 × 81,3) ≈ 145 kWh/100km.
- Mittellkw: 28,7 kWh/100km (ID-637, 3,5 bis 4,5 t).
- Netzfaktor und Ladeverluste: aus dem PKW-Modell übernehmen.

**Wirkung auf Ergebnis:** Die Barrel-Ausgabe ist von dieser Entscheidung unberührt. Die Energiebilanz ist ein zusätzlicher Output, kein Korrektur-Faktor für die Barrel-Zahl.

---

## Architektur: PKW und HDV quartalsweise kombinieren

### Dreiskript-Architektur

```
compute_fuel_savings.py          → PKW (unverändert), monatlich
                                   → data/transport/fuel_savings.csv
                                   (Dateiname bleibt unverändert, keine Breaking Change)

compute_hdv_fuel_savings.py      → HDV (Mittellkw + Schwerlkw, Weibull-Flottenmodell)
                                   → data/transport/fuel_savings_hdv.csv

compute_transport_combined.py    → PKW monatlich aggregiert auf Quartal (Benzinbarrel)
                                   + HDV quartalsweise addiert (Dieselbarrel)
                                   → data/transport/fuel_savings_transport.csv (quartalsweise)
```

### Kombinationsskript: Einheiten-Anforderung

Das PKW-Modell schreibt `crude_disp_mb_d` (Rohöläquivalent). Für die Gesamtgrafik in Kraftstoffbarrel muss die PKW-Schicht in Benzinbarrel umgerechnet werden:

```python
# PKW: monthly crude -> quarterly fuel (Benzin)
pkw = pd.read_csv('fuel_savings.csv')   # Dateiname unverändert
pkw['benzin_mb_d'] = pkw['crude_disp_mb_d'] * 0.43  # Yield Benzin
pkw['quarter'] = pkw['period'].apply(month_to_quarter)
pkw_q = pkw.groupby('quarter')['benzin_mb_d'].mean().reset_index()

# HDV: already quarterly, Diesel product barrels
hdv = pd.read_csv('fuel_savings_hdv.csv')
hdv_q = hdv[['period', 'diesel_mb_d']].rename(columns={'period': 'quarter'})

# Merge und summieren (addierbar: beide Kraftstoffbarrel)
combined = pkw_q.merge(hdv_q, on='quarter', how='outer')
combined['fuel_disp_mb_d'] = combined['benzin_mb_d'].fillna(0) + combined['diesel_mb_d'].fillna(0)
```

Wichtig: Die bestehende PKW-Einzelgrafik liest weiterhin `crude_disp_mb_d` aus `fuel_savings.csv`; diese Grafik bleibt unverändert in Rohöläquivalent.

### HDV-Flottenmodell intern

Das HDV-Modell akkumuliert Quartalskohorten mit Weibull-Survival (nur für Lkw):

```python
for quarter_t in output_quarters:
    for x in range(first_quarter, quarter_t + 1):
        age_quarters = quarter_t - x
        survival = weibull_survival(age_quarters / 4.0)  # Alter in Jahren
        fleet_med   += sales_med[x]   * survival
        fleet_heavy += sales_heavy[x] * survival
```

Busschicht (V1 ausgeschlossen, Entscheidung D): Code entfällt. Implementierung für V2 bei Bedarf separat.

---

## Visualisierungskonzept: Was auf dem Dashboard erscheint

### Die eine Hauptgrafik

Ein gestapeltes Flächendiagramm, Quartalsbasis, Y-Achse in Kraftstoffbarrel/Tag. V1 zeigt PKW und Lkw ab 3,5 t (Schwerlkw + Mittellkw), ohne Busse. Die Busschicht ist eine spätere Erweiterungsoption (siehe Abschnitt D).

```
Kraftstoffbarrel/Tag
     ▲
     │  ████ Schwerlkw (Diesel)
     │  ████ Mittellkw (Diesel)
     │  ████ PKW (Benzin)
     └────────────────────► Quartal
      2020-Q1        2026-Q2
```

### Einzelbarrel pro Fahrzeug und Jahr

| Typ | km/Jahr | L/100km | DELTA | Barrel Kraftstoff/Jahr | Status |
|---|---|---|---|---|---|
| PKW | 11.000 | 6,2 | 0,90 | ~4 | unverändert (A) |
| Mittellkw | 42.000 | 11,0 | 1,0 | ~29 | festgeschrieben (F) |
| Schwerlkw (vorsichtig) | 65.000 | 36,6 | 0,78 | ~117 | festgeschrieben (C, E) |
| Schwerlkw (obere Grenze) | 65.000 | 40,6 | 0,78 | ~130 | Sensitivität (E) |
| Stadtbus | 65.000 | 40,0 | 0,65 | ~107 | V1 ausgeschlossen (D) |

Barrel-Berechnung: km × (L/100km) / 100 / 158,99 × δ ergibt Barrel/Jahr. Stadtbus-Zeile bleibt als Referenz für spätere Erweiterung.

Die PKW-Schicht in der Gesamtgrafik zeigt Benzinbarrel (rund 358.000 b/d, Q2-Durchschnitt 2026). Die bestehende PKW-Einzelgrafik zeigt weiterhin Rohöläquivalent. Beide Grafiken benötigen eindeutige Einheitenbeschriftungen.

### Zielkorridor V1 (Modelloutput Q2 2026, Kraftstoffbarrel, ohne Busse)

| Komponente | b/d | Einheit |
|---|---|---|
| PKW (Benzin, in Gesamtgrafik) | ~358.000 | Benzinbarrel (Q2-Durchschnitt 2026) |
| Schwerlkw (Diesel) | ~166.000 | Dieselbarrel (δ = 0,78; Modellprobe mit δ = 1: ~212.000; vgl. Kpler 230.000) |
| Mittellkw (Diesel) | ~39.000 | Dieselbarrel (kein externer Vergleichswert) |
| **Summe V1 Kraftstoffbarrel** | **~563.000** | Kraftstoffbarrel gesamt |
| Busschicht (V1 ausgeschlossen, D) | ~161.000 | Dieselbarrel (Schätzwerte; ggf. V2) |
| IEA Q2 2026 (alle EVs) | 1.500.000 | Rohöl (Einheit strittig, siehe A) |

Hinweis: PKW-Rohöl-Einzelgrafik bleibt bei ~860.000 b/d. Schwerlkw-Modellprobe mit δ = 1 (Kpler-Vergleich): rund 212.000 b/d, Differenz zu Kpler (230.000 b/d) liegt im Rahmen des ungeklärten Perimeters.

### HDV-Einzelgrafik

Ein zweites gestapeltes Flächendiagramm, Quartalsbasis, Y-Achse in Diesel-b/d. Zeigt ausschließlich Mittellkw und Schwerlkw, ohne PKW-Schicht. Dient als Isolierungsansicht für das HDV-Modell.

### Energiebilanz-Grafik (Entscheidung H)

Ein gemischtes Balken-Linien-Diagramm (Chart.js mixed bar+line), Quartalsbasis, Y-Achse in TWh. Es zeigt **PKW + HDV kombiniert** (Datenquelle: `transport_combined_quarterly.csv`, Spalten `total_pe_saved_twh`, `total_pe_added_twh`, `total_pe_net_twh`). Drei Datenreihen:

```
TWh / Quartal
     ▲
     │  ▓▓▓ PE fuel savings (teal, positive Balken)
     │  ▒▒▒ PE grid cost (orange, negative Balken)
     │  ─── Net PE savings (gelbe Linie)
     └────────────────────► Quartal
      2020-Q1        2026-Q2
```

Die Nettolinie entspricht PE_saved − PE_added. Die Gridkosten-Balken sind als negative Werte dargestellt (spiegeln nach unten). Prüfwerte Q2 2026 (kombiniert PKW+HDV): PE_saved = 93,9 TWh, PE_added = 60,0 TWh, PE_net = 34,0 TWh.

---

## Quellenübersicht

| Quelle | Typ | Datum | Verwendung | H-06-Status |
|---|---|---|---|---|
| Rhodium Group: Electric Trucks and the Future of Chinese Oil Demand (Rogan Quinn) | Web | 1. Juli 2025 | Nur Kontext; Werte verworfen (E+F) | H-06-Flag 3, aufgelöst |
| ICCT ID-637 (Liu et al.) | PDF | Nov. 2026 | F_ICE, kWh, KM_YEAR je Sub-Segment; Flottenmix | OK |
| ICCT ID-455 (Zhao & Ren 2022, zitiert via ID-455) | PDF | Jan. 2026 | KM_YEAR 65.000 km CATARC-Quelle, NLM-verifiziert | OK |
| ICCT ID-413: Leading cities for new energy commercial vehicles in China: 2024 | PDF | Juli 2025 | New-Energy-Anteil Stadtlogistik 3,5–4,5 t: 31 Prozent; Begründung Entscheidung F | OK |
| ICCT ID-463: China ZE-MHDVs H1 2025 Market Spotlight | PDF | Sep. 2025 | ZE-Anteile nach Fahrzeugart (Utility Vehicles, Solo-Lkw, mittlere Kipper); Begründung F | OK |
| ICCT ID-315: China scrappage policy update | PDF | Mai 2025 | Pflichtverschrottung 15 Jahre | OK |
| ICCT ID-262: Driving with cleaner engines, HDV engines | PDF | Feb. 2025 | Marktkontext Schwerlkw-Verbrauch; Verbrauchswerte kommen aus ID-637, nicht ID-262 | Prüfen |
| Peng, Liu & Huang: 我国重型商用车分类及其存活率研究方法 | Web (tr-cats.cn) | 2024 | 50-%-Überlebensalter je Sub-Segment, NLM-verifiziert | OK |
| ICMSSE-24, Atlantis Press: Research on Vehicle Survival Rule | PDF | 2024 | Schwerlkw-Median 8,5 Jahre (Registerdaten 2022) | OK |
| Nature/Xu et al. s43247-025-02832-x | PDF | Okt. 2025 | Weibull-Methodik; Parameterwerte nur in Supplementary Table 4 (nicht im PDF) | OK (Daten auf Zenodo) |
| Electrek / Kpler: Electric trucks displaced 230.000 b/d | Web | 2026 | Plausibilitätsvergleich Jahreswert 2026, NLM-verifiziert | OK |
| Main Street Independent: China's EVs displaced 1.5 Mio. b/d | Web | Sep. 2026 | IEA Q2 2026-Vergleichswert; Einheit strittig | OK |
| MoT Statistical Bulletin Juni 2026 | Via RECH | Jun. 2026 | 551.400 NE-Busse Ende 2025 | OK |

---

## Notebook-Quellen

Notebook-ID: c51c90be-4126-4b72-ba31-79d8abce0680 | Zuletzt überarbeitet: 261224

Parameter-Notebook-ID: 5c2638ca-bb21-4d8c-a281-47e87351e920

Quellen im Parameter-Notebook 5c2638ca (Stand Dezember 2026):

| Titel | Typ | Verwendung |
|---|---|---|
| ICCT ID-637 (Liu et al., Nov. 2026) | PDF | F_ICE, kWh, KM_YEAR je Sub-Segment (Hauptquelle) |
| ICCT ID-722 (Market Spotlight H1 2026) | PDF | ZE-Verkäufe, Penetrationsraten |
| ICCT ID-546 (Meta-Analyse, Aug. 2026) | PDF | Einsatzprofile, Haltedauer, TCO |
| ICCT ID-600 (Market Spotlight, Jun. 2026) | PDF | Marktdaten 2025 |
| ICCT ID-455 (Yangtze freight, Jan. 2026) | PDF | CATARC 65.000 km/Jahr, NLM-verifiziert |
| IEA GEO 2026 "Other EV modes" | Web | IEA-Vergleichswert 1,5 Mio. b/d |
| Kpler (Electrek, 2026) | Web | 230.000 b/d, Jahreswert 2026 |
| Main Street Independent (IEA Q2 2026) | Web | Kontext Gesamtflotte |
| Peng et al. 2024 (tr-cats.cn) | Web | 50-%-Überlebensalter je Sub-Segment |
| ICMSSE-24, Atlantis Press (2024) | PDF | Schwerlkw-Median 8,5 Jahre |
| Nature/Xu et al. 2025 (s43247-025-02832-x) | PDF | Weibull-Methodik; konkrete Werte auf Zenodo |
| Vault RECH 260801, 261214 | Markdown | Marktkontext |
