# HDV-Ölverdrängungsmodell — Methodik

Stand: 24.12.2026 · V1 · Konzept v6

Dieses Dokument ist die konsolidierte Referenz für Modellarchitektur, Entscheidungen, Parameter und Formeln. Es ersetzt das gleichzeitige Nachschlagen in `docs/konzept_v6.md`, `docs/entscheidungen.md` und `config/parameters.yaml`.

---

## Dateistruktur

```
HDV-Test/
├── config/
│   └── parameters.yaml          ← alle Parameter, Netzfaktor, Dateinamen
├── data/
│   ├── raw/                     ← ICCT-CSV, PKW-CSV (mit Abrufdatum im Dateinamen)
│   ├── clean/
│   │   └── icct_sales_quarterly.csv
│   └── output/
│       ├── hdv_fleet_quarterly.csv
│       ├── hdv_fuel_savings.csv
│       └── transport_combined_quarterly.csv
├── docs/
│   ├── index.html               ← Testseite (GitHub Pages)
│   ├── methodik.md              ← dieses Dokument
│   ├── entscheidungen.md        ← ausführliche Entscheidungsprotokolle A–H
│   └── konzept_v6.md            ← vollständiger Recherchebericht
├── scripts/
│   ├── 01_load_icct.py          ← Laden + Validierung ICCT-CSV
│   ├── 02_hdv_fleet.py          ← Weibull-Flottenmodell
│   ├── 03_hdv_displacement.py   ← Verdrängung + Energiebilanz
│   ├── 04_combine.py            ← PKW + HDV quartalsweise zusammenführen
│   └── 05_checks.py             ← Pipeline orchestrieren + Prüfläufer
└── web/
    └── test.html                ← Entwicklungsstand (kann von docs/index.html abweichen)
```

Pipeline ausführen: `python3 scripts/05_checks.py`

---

## Modellarchitektur

Das Modell erweitert das bestehende PKW-Flottenmodell (`compute_fuel_savings.py` im CEM-Repro) um den HDV-Sektor (Heavy-Duty Vehicles). Die einzige externe Datenbasis sind ICCT-ZE-Verkäufe nach Segment, quartalsweise ab Q1 2020.

**Datenpfad:**
```
ICCT-CSV → 01_load_icct → icct_sales_quarterly
                               ↓
                         02_hdv_fleet → hdv_fleet_quarterly
                               ↓
                         03_hdv_displacement → hdv_fuel_savings
                               ↓
PKW-CSV → 04_combine → transport_combined_quarterly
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
| **F2** Kein Verfügbarkeitsfaktor | PKW-Modell verwendet η = 0,95 (Standzeiten). Für Lkw nicht angewendet: Die Lkw-Fahrleistungen (CATARC 65.000 km, ID-637 42.000 km) sind bereits tatsächlich gefahrene Jahresdurchschnitte — ein weiterer Abschlag würde doppelt kürzen. |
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
| km_year | 65.000 km/Jahr | CATARC via ICCT ID-455 (Zhao & Ren 2022) |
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

### Konstanten

| Parameter | Wert | Quelle |
|---|---|---|
| litres_per_barrel | 158,99 | Identisch PKW-Modell |
| lhv_diesel_kwh_l | 9,80 kWh/L | Physikalische Konstante |
| wtt_diesel | 1,26 | JEC WTW v5, DOF1-Pfad (H) |
| benzin_yield | 0,43 | Rohöl → Benzin; nur für PKW-Rückrechnung in 04_combine.py |

---

## Entscheidungen A–H

Vollständige Protokolle: `docs/entscheidungen.md`.

| Ent. | Sachverhalt | Entscheidung |
|---|---|---|
| **A** | PKW-Modell | Bleibt vorerst unverändert; Lücke zu IEA und Goldman Sachs wird offen ausgewiesen; eigener Rechercheauftrag läuft |
| **B** | Kachel auf der Startseite | Vertagt bis nach dem Test-Repository |
| **C** | Delta Schwerlkw | δ = 0,78; Gas-Lkw-Anteil ~22% im Bestand 2024 |
| **D** | Busse | V1 ausgeschlossen; MoT-Bestand als Erweiterungsoption (~161.000 b/d, Schätzspanne 83.000–280.000) |
| **E** | Diesel-Verbrauch Schwerlkw | 36,6 L/100km; ICCT ID-637, Flottenmix gewichtet; Sensitivität 40,6 L |
| **F** | Diesel-Verbrauch Mittellkw | 11,0 L/100km, 42.000 km/Jahr; ICCT ID-637 Solo-Lkw 3,5–4,5t |
| **G** | Zeitreihenende | Letztes vollständiges ICCT-Quartal; PKW-Monatswerte werden bis dorthin nachgezogen; keine Projektion |
| **H** | Energiebilanz | V1 enthält Energiebilanz; WTT_D = 1,26 (JEC WTW v5); kWh aus ID-637 je Segment |

---

## Prüfwerte Q2 2026

Toleranz ±3% (Barrel), ±5% (Energie). Prüfläufer: `05_checks.py`.

| Größe | Prüfwert | Skript |
|---|---|---|
| ICCT heavy Q2 2026 | 96.157 | 01 |
| ICCT medium Q2 2026 | 61.817 | 01 |
| fleet_heavy Q2 2026 | 518.630 | 02 |
| fleet_medium Q2 2026 | 489.237 | 02 |
| diesel_heavy_b_d | 165.838 | 03 |
| diesel_medium_b_d | 38.949 | 03 |
| heavy_delta1_b_d | 212.613 | 03 |
| pe_saved_twh | 36,686 TWh | 03 |
| pe_net_twh | 12,858 TWh | 03 |
| pkw_benzin_b_d | 357.746 | 04 |
| total_fuel_b_d | 562.533 | 04 |

---

## Versionslog

| Version | Datum | Änderungen |
|---|---|---|
| V1 | 24.12.2026 | Erstfassung: Barrel-Output, Energiebilanz, Testseite (GitHub Pages) |
