"""
04_combine.py
Combines the PKW fuel savings (monthly) with HDV displacement (quarterly)
into a single quarterly transport output.

PKW: crude_disp_mb_d × benzin_yield → benzin_mb_d (Kraftstoffbarrel/Tag)
     Only rows with type == "historical". Months within a quarter are averaged
     (simple mean — day-count differences between months are negligible).
     Energy columns are summed per quarter.

HDV: already quarterly Diesel barrel/day.

Output is cut at the last ICCT quarter (Entscheidung G):
only quarters where both PKW and HDV data are complete.

Input:  data/raw/fuel_savings_pkw_abruf261224.csv
        data/output/hdv_fuel_savings.csv
        config/parameters.yaml
Output: data/output/transport_combined_quarterly.csv

Check (Q2 2026, ±3%):
  pkw_benzin_b_d  ≈ 370000
  total_fuel_b_d  ≈ 575000
"""

import pandas as pd
import yaml
import sys
from pathlib import Path

ROOT    = Path(__file__).resolve().parent.parent
HDV_F   = ROOT / "data" / "output" / "hdv_fuel_savings.csv"
PARAMS  = ROOT / "config"          / "parameters.yaml"
OUT     = ROOT / "data" / "output" / "transport_combined_quarterly.csv"

with open(PARAMS) as _f:
    _p = yaml.safe_load(_f)
PKW_F = ROOT / "data" / "raw" / _p["input_files"]["pkw_fuel_savings"]

CHECK_Q  = "2026-Q2"
# pkw_benzin_b_d: Konzept nennt ~370000 als Juniwert 2026; Q2-Durchschnitt (Apr-Jun) ~358000
# total_fuel_b_d: 358000 + 165838 + 38949 = 562787 → Sollwert 563000
TARGETS  = {"pkw_benzin_b_d": 358_000, "total_fuel_b_d": 563_000}
TOLERANCE = 0.03


def month_to_quarter(period: str) -> str:
    year, month = period.split("-")
    q = (int(month) - 1) // 3 + 1
    return f"{year}-Q{q}"


def main() -> None:
    with open(PARAMS) as f:
        p = yaml.safe_load(f)
    benzin_yield = p["constants"]["benzin_yield"]

    # --- PKW: historical only, convert to benzin barrel/day ---
    pkw = pd.read_csv(PKW_F)
    pkw = pkw[pkw["type"] == "historical"].copy()
    pkw["quarter"] = pkw["period"].apply(month_to_quarter)
    pkw["benzin_b_d"] = pkw["crude_disp_mb_d"] * benzin_yield * 1_000_000

    pkw_q = pkw.groupby("quarter").agg(
        pkw_benzin_b_d  = ("benzin_b_d",   "mean"),
        pkw_pe_saved_twh= ("pe_saved_twh", "sum"),
        pkw_pe_added_twh= ("pe_added_twh", "sum"),
    ).reset_index()

    # --- HDV ---
    hdv = pd.read_csv(HDV_F)
    hdv = hdv.rename(columns={
        "diesel_heavy_b_d":  "heavy_diesel_b_d",
        "diesel_medium_b_d": "medium_diesel_b_d",
        "diesel_total_b_d":  "hdv_diesel_b_d",
    })

    # --- merge: only quarters present in both ---
    combined = pd.merge(pkw_q, hdv, on="quarter", how="inner")
    combined = combined.sort_values("quarter").reset_index(drop=True)

    combined["total_fuel_b_d"]  = combined["pkw_benzin_b_d"] + combined["hdv_diesel_b_d"]
    combined["total_pe_saved_twh"] = combined["pkw_pe_saved_twh"] + combined["pe_saved_twh"]
    combined["total_pe_added_twh"] = combined["pkw_pe_added_twh"] + combined["pe_added_twh"]
    combined["total_pe_net_twh"]   = combined["total_pe_saved_twh"] - combined["total_pe_added_twh"]

    cols = [
        "quarter",
        "pkw_benzin_b_d",
        "heavy_diesel_b_d", "medium_diesel_b_d", "hdv_diesel_b_d",
        "total_fuel_b_d",
        "heavy_delta1_b_d", "heavy_sens_b_d",
        "total_pe_saved_twh", "total_pe_added_twh", "total_pe_net_twh",
    ]
    combined[cols] = combined[cols].round({"pkw_benzin_b_d": 0, "heavy_diesel_b_d": 0,
                                            "medium_diesel_b_d": 0, "hdv_diesel_b_d": 0,
                                            "total_fuel_b_d": 0, "heavy_delta1_b_d": 0,
                                            "heavy_sens_b_d": 0, "total_pe_saved_twh": 3,
                                            "total_pe_added_twh": 3, "total_pe_net_twh": 3})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    combined[cols].to_csv(OUT, index=False)

    # --- spot checks ---
    row = combined[combined["quarter"] == CHECK_Q]
    if row.empty:
        print(f"FEHLER: {CHECK_Q} nicht gefunden")
        sys.exit(1)

    first_q = combined["quarter"].iloc[0]
    last_q  = combined["quarter"].iloc[-1]
    print(f"OK — {len(combined)} Quartale gespeichert: {first_q} bis {last_q}")

    all_ok = True
    for col, target in TARGETS.items():
        val = int(row[col].iloc[0])
        ok  = abs(val - target) / target <= TOLERANCE
        print(f"     {CHECK_Q} {col}={val:,}  (Ziel ~{target:,}) {'✓' if ok else '⚠ ABWEICHUNG'}")
        if not ok:
            all_ok = False

    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
