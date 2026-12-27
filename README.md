# HDV-Test — EV Oil Displacement: Heavy-Duty Vehicles

Test repository for extending the [China Energy Monitor](https://china-energy-monitor.com) oil displacement model to heavy-duty vehicles (HDV). Not yet merged into the main CEM pipeline.

**Live preview:** https://doiennoson.github.io/HDV-Test/

## What this does

The existing CEM model tracks passenger car (PKW) EV fleet growth and converts it to crude oil displacement (barrels/day). This repo adds the truck segment:

- **Heavy trucks** (GVW > 12 t) — Weibull fleet model, δ = 0.78
- **Medium trucks** (GVW 3.5–12 t) — Weibull fleet model, δ = 1.0
- **Buses** — excluded in V1

Data source: ICCT zero-emission HDV sales by segment, quarterly from Q1 2020.

## Pipeline

```
python3 scripts/05_checks.py
```

Runs all scripts in order and validates output against target values.

| Script | Function |
|---|---|
| `00_pkw_fuel_savings.py` | PKW fleet model v8 (P1–P7); projects missing months to Dec of kachel year |
| `01_load_icct.py` | Load + validate ICCT CSV, drop buses |
| `02_hdv_fleet.py` | Weibull fleet survival model; projects missing quarters to Q4 of kachel year |
| `03_hdv_displacement.py` | Barrel displacement + energy balance |
| `04_combine.py` | Merge PKW (monthly, historical only) + HDV (quarterly, historical only) |
| `05_checks.py` | Full pipeline + validation |
| `06_annual_estimate.py` | Full-year kachel estimate (historical + projected); writes annual CSV |

All parameters in `config/parameters.yaml`.

## Q2 2026 results

| Metric | Value |
|---|---|
| Total fuel displacement | 722,950 b/d |
| Passenger cars (gasoline) | 518,162 b/d |
| Heavy trucks (δ = 0.78) | 165,838 b/d |
| Medium trucks (δ = 1.0) | 38,949 b/d |
| PE saved (gross, cars + trucks) | 111.3 TWh/quarter |
| PE net (cars + trucks) | 53.8 TWh/quarter |

## Full-year estimate 2026

| Metric | Value |
|---|---|
| Fuel displaced | 277.2 Mio. bbl (0.760 Mio. bbl/d) |
| Crude equivalent (IEA Asia 4.1%) | 266.3 Mio. bbl (0.730 Mio. bbl/d) |
| Cars actual through | Nov 2026 |
| Trucks actual through | Q2 2026 |

## Documentation

**[docs/methodik.md](docs/methodik.md)** — consolidated reference: model architecture, all decisions (A–H), parameter table, formulas, check values.

For full decision protocols and source assessments: [docs/entscheidungen.md](docs/entscheidungen.md) and [docs/konzept_v7.md](docs/konzept_v7.md).

PKW decisions P1–P9 (27.12.2026): [docs/pkw_entscheidungen.md](docs/pkw_entscheidungen.md).
