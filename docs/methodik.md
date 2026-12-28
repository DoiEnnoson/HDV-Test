# HDV-Ölverdrängungsmodell — Methodik

Stand: 28.12.2026 · V1.4 · PKW Konzept v8 + P6/P7 · HDV Konzept v7 + I

> **Hinweis:** Dieses Dokument ist eine technische Referenz für das Modell, kein Methodentext für die Website.

Konsolidierte Referenz für Modellarchitektur, Entscheidungen, Parameter und Formeln. Ersetzt das gleichzeitige Nachschlagen in `docs/konzept_v7.md`, `docs/entscheidungen.md` und `config/parameters.yaml`.

---

## Dateistruktur

```
HDV-Test/
├── config/
│   └── parameters.yaml          ← alle Parameter, Netzfaktor, Dateinamen, annual_estimate
├── data/
│   ├── raw/                     ← ICCT-CSV, PKW-CSV (mit Abrufdatum im Dateinamen)
│   ├── clean/
│   │   └── icct_sales_quarterly.csv
│   └── output/
│       ├── fuel_savings_pkw.csv            ← PKW: monatlich, historisch + projiziert
│       ├── hdv_fleet_quarterly.csv         ← HDV-Flotte: quartalsweise, historisch + projiziert
│       ├── hdv_fuel_savings.csv            ← HDV-Verdrängung: quartalsweise, historisch + projiziert
│       ├── transport_combined_quarterly.csv ← PKW + HDV, nur historische Perioden
│       └── transport_annual_estimate.csv   ← Jahreskachel (eine Zeile pro Kacheljahr)
├── docs/
│   ├── index.html               ← Testseite (GitHub Pages)
│   ├── methodik.md              ← dieses Dokument
│   ├── entscheidungen.md        ← ausführliche Entscheidungsprotokolle A–H
│   ├── pkw_entscheidungen.md    ← PKW-Entscheidungen P1–P9 (27.12.2026)
│   └── konzept_v7.md            ← vollständiger Recherchebericht
└── scripts/
    ├── 00_pkw_fuel_savings.py   ← PKW Konzept v8: Flottenmodell, Projektion bis Kachel-Dez
    ├── 01_load_icct.py          ← Laden + Validierung ICCT-CSV
    ├── 02_hdv_fleet.py          ← Weibull-Flottenmodell, Projektion bis Kachel-Q4
    ├── 03_hdv_displacement.py   ← Verdrängung + Energiebilanz, type-Spalte durchreichen
    ├── 04_combine.py            ← PKW + HDV quartalsweise, nur type == historical
    ├── 05_checks.py             ← Pipeline orchestrieren + Prüfläufer
    └── 06_annual_estimate.py    ← Jahreskachel-Summe (historisch + projiziert)
```

Pipeline ausführen: `python3 scripts/05_checks.py`

---

## Modellarchitektur

Das Modell umfasst ein eigenes PKW-Flottenmodell (`00_pkw_fuel_savings.py`, Konzept v8) und ein HDV-Flottenmodell für den Lkw-Sektor. Es ist als Test-Repository angelegt und noch nicht in das CEM-Hauptrepository integriert. Externe Datenbasen: PKW-Verkäufe (CPCA, monatlich, `data/raw/china_car_sales_retail.csv`) und ICCT-ZE-Verkäufe nach Segment (quartalsweise ab Q1 2020, Dateiname mit Abrufdatum).

**Datenpfad:**
```
PKW-CSV  → 00_pkw_fuel_savings → fuel_savings_pkw (historisch + projiziert)
                                        ↓
ICCT-CSV → 01_load_icct → icct_sales_quarterly
                               ↓
                         02_hdv_fleet → hdv_fleet_quarterly (historisch + projiziert)
                               ↓
                         03_hdv_displacement → hdv_fuel_savings (historisch + projiziert)
                               ↓
           04_combine (nur historical) → transport_combined_quarterly
           06_annual_estimate (alle)   → transport_annual_estimate
                               ↓
                         05_checks → Prüfbericht
```

**Segmente V1:**
- Schwerlkw (Heavy trucks, GVW > 12 t nach ICCT)
- Mittellkw (Medium trucks, GVW 3,5–12 t nach ICCT)
- Busse: ausgeschlossen in V1 (Entscheidung D)
- FCEV: werden als BEV behandelt (< 2% Anteil, innerhalb Modellungenauigkeit)

---

## Rechenregeln

| Regel | Beschreibung |
|---|---|
| **F1** Vollquartal-Zählung | Fahrzeuge, die in Quartal Q verkauft werden, zählen vollständig in Q (age = 0, Survival = 1,0). Keine anteilige Zählung nach Monat. |
| **F2** Kein Verfügbarkeitsfaktor | Für Lkw nicht angewendet: Die Lkw-Fahrleistungen (ID-637: Schwerlkw 95.900 km, Mittellkw 42.000 km) sind Jahreswerte für die ersten fünf Betriebsjahre; ein weiterer Abschlag würde doppelt kürzen. |
| **F3** Energiebilanz analog PKW | Gleiche Logik wie PKW-Skript: Diesel-WTT 1,26 für PE_saved; Netzfaktor für PE_added; keine gesonderten Ladeverluste. |

---

## Flottenmodell (Weibull)

```
S(age) = exp(-((age / lambda) ^ k))
```

- `age`: Alter des Fahrzeugjahrgangs in Jahren (Quartalsgranularität: age = Quartalsdifferenz / 4)
- `k`: Formparameter (Steilheit der Ausfallkurve)
- `lambda`: Skalenparameter (charakteristische Lebensdauer in Jahren)

Flotte in Quartal T:

```
fleet_T = Σ_{x ≤ T} sales_x × S((T - x) / 4)
```

---

## Verdrängungsformel

```
diesel_b_d = fleet × km_year × f_ice/100 × delta / 158,99 / 365
```

Einheiten: Barrel/Tag.

Zusätzliche Kontrollvarianten für Schwerlkw:
- `heavy_delta1_b_d`: δ = 1,0 (Vergleich mit Kpler-Schätzung)
- `heavy_sens_b_d`: f_ice = 40,6 L/100km (obere Sensitivität, Entscheidung E)

---

## Energiebilanz

Quartalsweise TWh:

```
PE_saved = fleet × (km_year / 4) × f_ice/100 × delta × lhv_diesel × wtt_diesel / 1e9

PE_added = fleet × (km_year / 4) × kwh_100km/100 × grid_factor / 1e9

PE_net   = PE_saved − PE_added
```

Hinweis: `delta` wird **nicht** auf den Stromanteil angewendet. Jedes E-Fahrzeug verbraucht Strom, unabhängig davon, ob es einen Diesel- oder Gas-Lkw ersetzt.

---

## Netzfaktor

Stützwerte identisch mit `compute_fuel_savings.py` im CEM-Repro. Zwischenjahre werden linear interpoliert.

| Jahr | Netzfaktor |
|---|---|
| 2020 | 2,10 |
| 2025 | 1,80 |
| 2030 | 1,50 |
| 2035 | 1,30 |
| 2040 | 1,15 |
| 2060 | 1,03 |

Für 2026: lineare Interpolation zwischen 2025 (1,80) und 2030 (1,50) → **1,74**.

---

## Parameter

Alle Werte aus `config/parameters.yaml`. Quellen und Entscheidungsbuchstaben in Klammern.

### Schwerlkw (Heavy trucks, GVW > 12 t)

| Parameter | Wert | Quelle / Entscheidung |
|---|---|---|
| f_ice_l_100km | 36,6 L/100km | ICCT ID-637 Tab. A1, CHTC-Zyklus; Flottenmix 73% Sattelzug + 27% Kipper 16–20t (E) |
| f_ice_sensitivity | 40,6 L/100km | Obere Grenze: Kipper 25–31t statt 16–20t (E) |
| km_year | 95.900 km/Jahr | I, 27.12.2026: ID-637 Tab. C1, 0,73 × 119.000 (Sattelzug 46–49 t) + 0,27 × 33.500 (Kipper 16–20 t) |
| km_year_low | 65.000 km/Jahr | Untere Sensitivität; CATARC via ICCT ID-455, S. 8 (Zhao & Ren 2022) |
| delta | 0,78 | Gas-Lkw-Anteil ~22% im Jahr 2024 (C) |
| kwh_100km | 145,0 kWh/100km | Gewichtet: (0,73 × 169,0) + (0,27 × 81,3); ICCT ID-637 Tab. B2 (H) |
| weibull_k | 2,5 | Analogie PKW-Modell |
| weibull_lambda | 9,8 Jahre | 50%-Überlebensalter ~8,5 Jahre (Peng et al. 2024); → lambda = 9,8 bei k = 2,5 |

### Mittellkw (Medium trucks, GVW 3,5–12 t)

| Parameter | Wert | Quelle / Entscheidung |
|---|---|---|
| f_ice_l_100km | 11,0 L/100km | ICCT ID-637 Tab. A1, Solo-Lkw 3,5–4,5t (F) |
| km_year | 42.000 km/Jahr | ICCT ID-637 Tab. C1, Solo-Lkw 3,5–4,5t (F) |
| delta | 1,0 | Kein nennenswerter Gas-Anteil (F) |
| kwh_100km | 28,7 kWh/100km | ICCT ID-637 Tab. B2, Solo-Lkw 3,5–4,5t (H) |
| weibull_k | 2,5 | Analogie PKW-Modell |
| weibull_lambda | 11,0 Jahre | 50%-Überlebensalter ~9,5 Jahre Cargo-Truck (Peng et al. 2024) |

### PKW (Konzept v8, P1–P7)

| Parameter | Wert | Quelle / Entscheidung |
|---|---|---|
| km_year | 12.300 km/Jahr | Ou et al. 2019 (169.296 Pkw, 82 Städte) / Ember (P1) |
| uf | 0,55 | Elektrischer Fahranteil PHEV + EREV; Ember / NEV Big Data 2024 (P3) |
| delta | 1,0 | P6, 27.12.2026: kein Abschlag, wie IEA, Banca d'Italia, Ember |
| f_ice_l_100km | 6,2 L/100km | Schätzung; zwischen IEA-Flottenwert (5,3) und IEA-Prüfstand (7,8) (P7) |
| e_bev_kwh_100km | 16,0 kWh/100km | Elektro |
| lhv_petrol_kwh_l | 8,92 kWh/L | Heizwert Benzin |
| wtt_petrol | 1,24 | JEC WTW v5, COG1-Pfad |
| weibull_k | 2,5 | |
| weibull_lambda | 14,9 Jahre | Median Verschrottung ~12,9 Jahre |

**Methodiknotiz P6 (Verdrängungsfaktor):** Das Modell nimmt an, dass jedes Elektroauto einen Verbrenner ersetzt, wie die IEA, die Banca d'Italia und Ember. Ein Teil der Elektroautos könnte als Zweitwagen oder von Erstkäufern angeschafft worden sein und keinen Verbrenner ersetzen. Belastbare Daten dazu gibt es für China nicht. Ein Abschlag von 10 Prozent für diesen Effekt würde die Pkw-Verdrängung um rund 0,05 mb/d senken.

**Methodiknotiz P7 (Benzinverbrauch):** Für den verdrängten Benzin-Pkw rechnet das Modell mit 6,2 l/100 km. Der Wert ist eine Schätzung zwischen dem realen Flottenverbrauch, den die IEA für China nennt (5,3 Lge/100 km, Annex E), und dem Prüfstandswert für Neuwagen (7,8 Lge/100 km, Annex A). Gestützt wird er durch den tatsächlichen Benzinabsatz: Fahrleistung mal Verbrauch ergibt 763 Liter je Auto und Jahr; aus Benzinabsatz und Fahrzeugbestand errechnet die Banca d'Italia (QEF 1080, Nov. 2026) höchstens rund 725 Liter. Sensitivitätsspanne: 5,3 bis 7,8 l/100 km.

Formel (P4): `fuel_bpd = f_disp × (km_year / 365) × f_ice/100 / litres_per_barrel`

Die Monats-Kraftstoffmenge berechnet sich als `fuel_b_month = fuel_bpd × Tage / 1e6`. Damit bleibt der Tageswert innerhalb eines Monats konstant; Februar-Spitzen und 30/31-Tage-Sägezahn entfallen.

### Konstanten

| Parameter | Wert | Quelle |
|---|---|---|
| litres_per_barrel | 158,99 | Identisch PKW-Modell |
| lhv_diesel_kwh_l | 9,80 kWh/L | Physikalische Konstante |
| wtt_diesel | 1,26 | JEC WTW v5, DOF1-Pfad (H) |
| crude_per_fuel_bbl | 0,961 | Verarbeitungsgewinn 4,1%; IEA Asia (Mittelwert) |
| crude_per_fuel_bbl_low | 0,941 | Verarbeitungsgewinn 6,3%; EIA USA (untere Schranke) |
| crude_per_fuel_bbl_high | 0,980 | Verarbeitungsgewinn 2,0%; konservativ (obere Schranke) |

---

## Entscheidungen A–I

Vollständige Protokolle: `docs/entscheidungen.md`.

| Ent. | Sachverhalt | Entscheidung |
|---|---|---|
| **A** | PKW-Modell | V1.2 (Konzept v8 + P6/P7): km_year 12.300, uf 0,55, η entfällt, delta = 1,0. f_ice = 6,2 l/100km als Schätzung. Lücke zur IEA offen ausgewiesen. Vollständig: `docs/pkw_entscheidungen.md`. |
| **B** | Kachel auf der Startseite | Vertagt bis nach dem Test-Repository |
| **C** | Delta Schwerlkw | δ = 0,78; Gas-Lkw-Anteil ~22% im Bestand 2024 |
| **D** | Busse | V1 ausgeschlossen; MoT-Bestand als Erweiterungsoption (~161.000 b/d, Schätzspanne 83.000–280.000) |
| **E** | Diesel-Verbrauch Schwerlkw | 36,6 L/100km; ICCT ID-637, Flottenmix gewichtet; Sensitivität 40,6 L |
| **F** | Diesel-Verbrauch Mittellkw | 11,0 L/100km, 42.000 km/Jahr; ICCT ID-637 Solo-Lkw 3,5–4,5t |
| **G** | Zeitreihenende | `transport_combined_quarterly.csv` endet beim letzten vollständigen ICCT-Quartal (nur `type == historical`). Für die Jahreskachel (`06_annual_estimate`) füllt `00_pkw_fuel_savings.py` fehlende Monate bis Dezember des Kacheljahres mit den Verkäufen des letzten Ist-Monats auf; `02_hdv_fleet.py` füllt fehlende Quartale bis Q4 mit den Verkäufen des letzten Ist-Quartals. Projizierte Perioden sind in allen Ausgabe-CSVs mit `type = projected` gekennzeichnet. |
| **H** | Energiebilanz | V1 enthält Energiebilanz; WTT_D = 1,26 (JEC WTW v5); kWh aus ID-637 je Segment |
| **I** | Fahrleistung Schwerlkw | km_year heavy: 65.000 → 95.915 km/Jahr; gewichtet aus ID-637 Tab. C1: 0,73 × 119.000 (Sattelzug 46–49 t) + 0,27 × 33.500 (Kipper 16–20 t); untere Sensitivität 65.000 (CATARC via ID-455) |

---

## Prüfwerte Q2 2026

Toleranz ±3% (Barrel), ±5% (Energie). Prüfläufer: `05_checks.py`.

| Größe | Prüfwert | Skript |
|---|---|---|
| ICCT heavy Q2 2026 | 96.157 | 01 |
| ICCT medium Q2 2026 | 61.817 | 01 |
| fleet_heavy Q2 2026 | 518.630 | 02 |
| fleet_medium Q2 2026 | 489.237 | 02 |
| diesel_heavy_b_d | 244.713 | 03 |
| diesel_medium_b_d | 38.949 | 03 |
| heavy_delta1_b_d | 313.735 | 03 |
| pe_saved_twh | 50,816 TWh | 03 |
| pe_net_twh | 16,874 TWh | 03 |
| pkw_benzin_b_d | 518.162 | 04 |
| total_fuel_b_d | 801.825 | 04 |
| fuel_mb (Jahreskachel 2026) | 308,60 Mio. bbl | 06 |
| crude_mb (Jahreskachel 2026) | 296,56 Mio. bbl | 06 |

---

## Busse (nicht im Modell, nur Methodentext)

Busse sind im Modell, in den Grafiken und in der Jahreskachel nicht enthalten. Die Werte dieser statischen Schätzung fließen ausschließlich in den Methodentext der Website (Abschnitt 7).

### Parameter

| Parameter | Wert | Quelle |
|---|---|---|
| Flotte BEV (Durchschnitt 2025) | 494.530 Fahrzeuge | MoT 2024 (487.500 Ende 2024) + MoT 2025 (501.560 Ende 2025), Mittelwert |
| km_year | 51.079 km/Jahr | MoT 2019: Betriebsleistung 354,13 × 100 Mio. km ÷ 693.300 Busse (公共汽电车运营里程) |
| f_ice | 31,4 L/100 km | Yang et al. 2016: Realmessungen Nanjing, Diesel-Stadtbusse |
| delta | 0,44 | Diesel-Anteil Fossil-Stadtbusse; MoT 2025: Spanne 41–51% (2017–2025) |

**Ergebnis:** 494.530 × 51.079 × (31,4 / 100) × 0,44 ÷ 158,99 ÷ 365 = **60.139 bbl/d** Diesel

Rohölbasis (×0,961): **57.793 bbl/d**

Jahresmenge: 60.139 × 365 = **21,95 Mio. bbl** Diesel; Rohölbasis: **21,09 Mio. bbl**

ICCT-Sensitivität (km_year 61.904 laut ID-137): **72.884 bbl/d** ≈ 0,073 mb/d

Hochrechnung 2026 (statisch): fuel_mb 308,6 + 21,95 = ~331 Mio. bbl; crude_mb 296,6 + 21,09 = ~318 Mio. bbl

### Fahrleistung: Pandemie-Datenlage

Das MoT weist die Jahresfahrleistung pro Bus zuletzt im Bulletin 2019 aus. Betriebsleistung der Stadtbusse (公共汽电车运营里程):

| Jahr | Betriebsleistung | Veränderung | Quelle |
|---|---|---|---|
| 2019 | 354,13 × 100 Mio. km | Referenzjahr | MoT 2019 |
| 2020 | 302,79 × 100 Mio. km | −14,5% (COVID-19) | MoT 2020 |
| 2021 | 335,27 × 100 Mio. km | +10,7% (Erholung) | MoT 2021 |

Ab 2022 nicht mehr ausgewiesen.

### Quellen

- MoT (2019). 2019年交通运输行业发展统计公报. Ministry of Transport, Juni 2020. https://xxgk.mot.gov.cn/jigou/zhghs/202006/t20200630_3321335.html
- MoT (2020). 2020年交通运输行业发展统计公报. Ministry of Transport, Mai 2021. https://xxgk.mot.gov.cn/2020/jigou/zhghs/202105/t20210517_3593412.html
- MoT (2021). 2021年交通运输行业发展统计公报. Ministry of Transport, Mai 2022. https://xxgk.mot.gov.cn/jigou/zhghs/202205/t20220524_3656659.html
- MoT (2024). 2024年交通运输行业发展统计公报. Ministry of Transport, Juni 2025. https://xxgk.mot.gov.cn/jigou/zhghs/202506/t20250610_4170228.html
- MoT (2025). 2025年交通运输行业发展统计公报. Ministry of Transport, Juni 2026. https://xxgk.mot.gov.cn/jigou/zhghs/202606/t20260618_4207752.html
- Yang, L., Zhang, S., Wu, Y., Hao, J. et al. (2016). Evaluating real-world CO₂ and NOₓ emissions for public transit buses using a remote wireless on-board diagnostic (OBD) approach. Environmental Pollution 218, 453–462. https://doi.org/10.1016/j.envpol.2016.07.025
- Mao, S., Rodríguez, F. (2024). ICCT ID-137: Electrifying public transit: Zero-emission bus operations, charging, and maintenance in Chinese cities. ICCT, Oktober 2024. https://theicct.org/publication/rw-use-cases-for-zero-emission-buses-operations-charging-and-maintenance-in-chinese-cities-oct24/

---

## Versionslog

| Version | Datum | Änderungen |
|---|---|---|
| V1 | 24.12.2026 | Erstfassung: Barrel-Output, Energiebilanz, Testseite (GitHub Pages) |
| V1.1 | 25.12.2026 | PKW Konzept v8 (P1–P4): km_year 12.300, uf 0,55, η entfällt, fuel_bpd direkt |
| V1.1 | 25.12.2026 | Jahreskachel 2026: Projektion fehlender Monate/Quartale, 06_annual_estimate.py, Kachel in index.html |
| V1.1 | 25.12.2026 | PKW-Formel fuel_bpd = KM/365 (statt KM/12/d); Februar-Peak und 30/31-Sägezahn behoben |
| V1.2 | 27.12.2026 | P6: delta PKW 0,90 → 1,0 (kein Additivitätsabschlag, kein externer Beleg); P7: f_ice = 6,2 als Schätzung dokumentiert mit BdI-Gegenprobe; Prüfwerte aktualisiert (PKW Q2 518.162, gesamt 722.950, Kachel 277,15/266,34 Mio. bbl) |
| V1.3 | 27.12.2026 | I: km_year heavy 65.000 → 95.915 km/Jahr (ID-637 Tab. C1, gewichtet); km_year_low 65.000 als untere Sensitivität; Prüfwerte aktualisiert (heavy 244.713, delta1 313.735, gesamt 801.825, Kachel 308,60/296,56 Mio. bbl) |
| V1.4 | 28.12.2026 | Busse: statische Schätzung dokumentiert (60.139 bbl/d, 21,95 Mio. bbl/Jahr); Methodentext Website Section 7 + Quellenverzeichnis Section 10 ergänzt; methodik_website.md und index.html text-identisch |
