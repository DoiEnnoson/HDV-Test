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

Runs all five scripts in order and validates output against target values.

| Script | Function |
|---|---|
| `01_load_icct.py` | Load + validate ICCT CSV, drop buses |
| `02_hdv_fleet.py` | Weibull fleet survival model |
| `03_hdv_displacement.py` | Barrel displacement + energy balance |
| `04_combine.py` | Merge PKW (monthly) + HDV (quarterly) |
| `05_checks.py` | Full pipeline + validation |

All parameters in `config/parameters.yaml`.

## Q2 2026 results

| Metric | Value |
|---|---|
| Total fuel displacement | 562,533 b/d |
| Heavy trucks (δ = 0.78) | 165,838 b/d |
| Medium trucks (δ = 1.0) | 38,949 b/d |
| PE saved (gross, HDV) | 36.7 TWh/quarter |
| PE net (HDV) | 12.9 TWh/quarter |

## Documentation

**[docs/methodik.md](docs/methodik.md)** — consolidated reference: model architecture, all decisions (A–H), parameter table, formulas, check values.

For full decision protocols and source assessments: [docs/entscheidungen.md](docs/entscheidungen.md) and [docs/konzept_v6.md](docs/konzept_v6.md).
