"""
02_hdv_fleet.py
Builds the quarterly HDV fleet (surviving vehicles) for heavy and medium trucks
using a Weibull survival function.

Rule F1: vehicles sold in a quarter count fully in that quarter (end-of-quarter stock).

Input:  data/clean/icct_sales_quarterly.csv
        config/parameters.yaml
Output: data/output/hdv_fleet_quarterly.csv
        columns: quarter, fleet_heavy, fleet_medium

Checks:
- Q2 2026: fleet_heavy ≈ 518000, fleet_medium ≈ 488000  (tolerance ±3%)
"""

import math
import pandas as pd
import yaml
import sys
from pathlib import Path

ROOT   = Path(__file__).resolve().parent.parent
SALES  = ROOT / "data" / "clean" / "icct_sales_quarterly.csv"
PARAMS = ROOT / "config" / "parameters.yaml"
OUT    = ROOT / "data" / "output" / "hdv_fleet_quarterly.csv"

CHECK_Q            = "2026-Q2"
CHECK_HEAVY_TARGET = 518_000
CHECK_MEDIUM_TARGET= 488_000
TOLERANCE          = 0.03


def weibull_survival(age_years: float, k: float, lam: float) -> float:
    if age_years <= 0:
        return 1.0
    return math.exp(-((age_years / lam) ** k))


def main() -> None:
    df = pd.read_csv(SALES)
    with open(PARAMS) as f:
        p = yaml.safe_load(f)

    quarters = df["quarter"].tolist()
    sales_heavy  = dict(zip(df["quarter"], df["heavy"]))
    sales_medium = dict(zip(df["quarter"], df["medium"]))

    k_h, lam_h = p["heavy"]["weibull_k"],  p["heavy"]["weibull_lambda"]
    k_m, lam_m = p["medium"]["weibull_k"], p["medium"]["weibull_lambda"]

    records = []
    for t_idx, q_t in enumerate(quarters):
        fleet_h = 0.0
        fleet_m = 0.0
        for x_idx in range(t_idx + 1):   # F1: include current quarter fully
            age_years = (t_idx - x_idx) / 4.0
            q_x = quarters[x_idx]
            fleet_h += sales_heavy[q_x]  * weibull_survival(age_years, k_h, lam_h)
            fleet_m += sales_medium[q_x] * weibull_survival(age_years, k_m, lam_m)
        records.append({"quarter": q_t, "fleet_heavy": round(fleet_h), "fleet_medium": round(fleet_m)})

    out = pd.DataFrame(records)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)

    # --- spot check ---
    row = out[out["quarter"] == CHECK_Q]
    if row.empty:
        print(f"FEHLER: {CHECK_Q} nicht gefunden")
        sys.exit(1)
    fh = int(row["fleet_heavy"].iloc[0])
    fm = int(row["fleet_medium"].iloc[0])

    def within(val, target):
        return abs(val - target) / target <= TOLERANCE

    ok_h = within(fh, CHECK_HEAVY_TARGET)
    ok_m = within(fm, CHECK_MEDIUM_TARGET)

    print(f"OK — {len(out)} Quartale gespeichert")
    print(f"     {CHECK_Q}: fleet_heavy={fh:,}  (Ziel ~{CHECK_HEAVY_TARGET:,}) {'✓' if ok_h else '⚠ ABWEICHUNG'}")
    print(f"     {CHECK_Q}: fleet_medium={fm:,} (Ziel ~{CHECK_MEDIUM_TARGET:,}) {'✓' if ok_m else '⚠ ABWEICHUNG'}")

    if not (ok_h and ok_m):
        sys.exit(1)


if __name__ == "__main__":
    main()
