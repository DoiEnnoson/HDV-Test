"""
05_checks.py
Runs the full pipeline (01→04) and validates all output files.
Exit code 0 = all checks passed. Exit code 1 = at least one failure.

Usage: python3 scripts/05_checks.py
"""

import subprocess
import pandas as pd
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = [
    "scripts/01_load_icct.py",
    "scripts/02_hdv_fleet.py",
    "scripts/03_hdv_displacement.py",
    "scripts/04_combine.py",
]


def run_script(script: str) -> bool:
    name = Path(script).name
    result = subprocess.run(
        [sys.executable, ROOT / script],
        capture_output=True, text=True
    )
    for line in result.stdout.strip().splitlines():
        print(f"  {line}")
    if result.returncode != 0:
        for line in result.stderr.strip().splitlines():
            print(f"  STDERR: {line}")
        print(f"  ✗ {name} FEHLGESCHLAGEN")
        return False
    return True


def check_outputs() -> bool:
    ok = True
    files = {
        "data/clean/icct_sales_quarterly.csv":      ["quarter", "heavy", "medium"],
        "data/output/hdv_fleet_quarterly.csv":       ["quarter", "fleet_heavy", "fleet_medium"],
        "data/output/hdv_fuel_savings.csv":          ["quarter", "diesel_heavy_b_d", "diesel_medium_b_d"],
        "data/output/transport_combined_quarterly.csv": ["quarter", "pkw_benzin_b_d", "total_fuel_b_d"],
    }
    for rel_path, required_cols in files.items():
        path = ROOT / rel_path
        if not path.exists():
            print(f"  ✗ Datei fehlt: {rel_path}")
            ok = False
            continue
        df = pd.read_csv(path)
        if df.empty:
            print(f"  ✗ Datei leer: {rel_path}")
            ok = False
            continue
        missing_cols = [c for c in required_cols if c not in df.columns]
        if missing_cols:
            print(f"  ✗ Spalten fehlen in {rel_path}: {missing_cols}")
            ok = False
            continue
        for col in [c for c in df.columns if c != "quarter"]:
            if df[col].isnull().any():
                print(f"  ✗ Fehlende Werte in {rel_path}: {col}")
                ok = False
            if pd.api.types.is_numeric_dtype(df[col]) and (df[col] < 0).any():
                print(f"  ✗ Negative Werte in {rel_path}: {col}")
                ok = False
        if ok:
            print(f"  ✓ {rel_path}  ({len(df)} Zeilen)")
    return ok


def main() -> None:
    print("=" * 60)
    print("HDV-Test Pipeline — Vollständige Prüfung")
    print("=" * 60)

    all_ok = True
    for script in SCRIPTS:
        name = Path(script).name
        print(f"\n[{name}]")
        if not run_script(script):
            all_ok = False

    print(f"\n[Output-Dateien]")
    if not check_outputs():
        all_ok = False

    print("\n" + "=" * 60)
    if all_ok:
        print("ERGEBNIS: Alle Prüfungen bestanden ✓")
    else:
        print("ERGEBNIS: Mindestens eine Prüfung fehlgeschlagen ✗")
    print("=" * 60)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
