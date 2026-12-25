#!/usr/bin/env python3
"""
PKW fuel displacement model — Konzept v8, Parameter P1–P4.

P1: KM = 12,300 km/year for both sides (Ou et al. 2019 / Ember)
P2: η removed — empirical VKT already includes idle time (Kalenderzeit-Divisor)
P3: UF = 0.55 for PHEV + EREV (Ember / NEV Big Data Report 2024)
P4: fuel_bpd — Kraftstoffbarrel/Tag, keine Rohöl-Rückrechnung (Y_B entfällt)

Input:  data/raw/china_car_sales_retail.csv
Output: data/raw/fuel_savings_pkw_v8_abruf261225.csv
"""

import math
import calendar
from pathlib import Path
import pandas as pd

# ── Parameters (P1–P3) ──────────────────────────────────────────────────────
KM         = 12_300   # km/year — P1: Ou et al. 2019 (169,296 cars, 82 cities); Ember reference
UF         = 0.55     # PHEV + EREV electric utility factor — P3: Ember / NEV Big Data 2024
F_ICE      = 6.2      # L/100 km, petrol consumption
E_BEV      = 16.0     # kWh/100 km, EV electricity consumption
DELTA      = 0.90     # displacement coefficient (share of electric km replacing an ICE)
LHV_B      = 8.92     # kWh/L, lower heating value petrol
WTT_B      = 1.24     # well-to-tank factor petrol (JEC WTW v5 COG1)
L_PER_BBL  = 158.99
WEIBULL_K  = 2.5
WEIBULL_L  = 14.9     # years (median scrappage ~12.9 yr)
START      = "2016-11"

# China grid primary energy factor — declining as coal share falls
GF = {2020: 2.10, 2025: 1.80, 2030: 1.50, 2035: 1.30, 2040: 1.15, 2060: 1.03}


def weibull_survival(age_yr: float) -> float:
    return math.exp(-((age_yr / WEIBULL_L) ** WEIBULL_K))


def grid_factor(year: int) -> float:
    keys = sorted(GF)
    if year <= keys[0]:  return GF[keys[0]]
    if year >= keys[-1]: return GF[keys[-1]]
    for i in range(len(keys) - 1):
        y0, y1 = keys[i], keys[i + 1]
        if y0 <= year <= y1:
            t = (year - y0) / (y1 - y0)
            return GF[y0] + t * (GF[y1] - GF[y0])
    return GF[keys[-1]]


def pidx(period: str) -> int:
    return int(period[:4]) * 12 + int(period[5:7])


def main():
    root = Path(__file__).resolve().parent.parent
    df   = pd.read_csv(root / "data" / "raw" / "china_car_sales_retail.csv", dtype=str)
    df   = (df[(df["time_interval"] == "monthly") & (df["period"] >= START)]
              .sort_values("period")
              .reset_index(drop=True))

    def to_num(col):
        return pd.to_numeric(df[col], errors="coerce").fillna(0.0).tolist()

    periods    = df["period"].tolist()
    bev_sales  = to_num("BEV")
    phev_sales = to_num("PHEV")
    erev_sales = to_num("EREV")

    s_idx      = pidx(START)
    sales_bev  = {pidx(p): v for p, v in zip(periods, bev_sales)}
    sales_phev = {pidx(p): v for p, v in zip(periods, phev_sales)}
    sales_erev = {pidx(p): v for p, v in zip(periods, erev_sales)}

    rows = []
    for period_t in periods:
        t  = pidx(period_t)
        yr = int(period_t[:4])
        mo = int(period_t[5:7])
        d  = calendar.monthrange(yr, mo)[1]

        fleet_bev = fleet_phev = fleet_erev = 0.0
        for x in range(s_idx, t + 1):
            age = (t - x) / 12.0
            s   = weibull_survival(age)
            fleet_bev  += sales_bev.get(x, 0.0)  * s
            fleet_phev += sales_phev.get(x, 0.0) * s
            fleet_erev += sales_erev.get(x, 0.0) * s

        # P3: same UF for PHEV and EREV
        f_elec   = fleet_bev + (fleet_phev + fleet_erev) * UF
        f_disp   = f_elec * DELTA

        # P1: single KM for both sides; P2: no η
        fuel_l   = f_disp * (KM / 12) * (F_ICE / 100)
        fuel_bpd = (fuel_l / L_PER_BBL) / d          # P4: fuel barrels/day, no crude conversion
        fuel_bm  = (fuel_l / L_PER_BBL) / 1e6        # million barrels/month

        pe_saved = fuel_l * LHV_B * WTT_B
        elec_kwh = f_elec * (KM / 12) * (E_BEV / 100)   # P1 + P2 (no η)
        pe_added = elec_kwh * grid_factor(yr)
        pe_net   = pe_saved - pe_added

        rows.append({
            "period":       period_t,
            "type":         "historical",
            "fuel_bpd":     round(fuel_bpd, 1),
            "fuel_b_month": round(fuel_bm, 3),
            "pe_saved_twh": round(pe_saved / 1e9, 2),
            "pe_added_twh": round(pe_added / 1e9, 2),
            "pe_net_twh":   round(pe_net   / 1e9, 2),
        })

    result = pd.DataFrame(rows)
    out    = root / "data" / "raw" / "fuel_savings_pkw_v8_abruf261225.csv"
    result.to_csv(out, index=False)

    aug26 = result[result["period"] == "2026-08"]
    q2_26 = result[result["period"].isin(["2026-04", "2026-05", "2026-06"])]
    print(f"PKW v8 — {len(result)} Monate gespeichert, letzter: {result['period'].iloc[-1]}")
    if not aug26.empty:
        print(f"  Aug 2026: {int(aug26['fuel_bpd'].iloc[0]):,} b/d  (Ziel ~486,000)")
    if not q2_26.empty:
        q2_avg = int(q2_26["fuel_bpd"].mean())
        print(f"  Q2 2026 Ø: {q2_avg:,} b/d  (Ziel ~468,000)")
    print(f"  Gespeichert: {out}")


if __name__ == "__main__":
    main()
