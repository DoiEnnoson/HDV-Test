#!/usr/bin/env python3
"""
Build two PKW-only article charts (Konzept v8, P1–P4):

  Chart 1 — Fuel Displaced by China's EV Fleet (Passenger Cars)
             Monthly bar chart, fuel_bpd (b/d), 2020–present

  Chart 2 — Primary Energy Balance: Fuel Savings vs. Grid Cost (Passenger Cars)
             Monthly bar + line, TWh/month, 2020–present

Output: docs/pkw_fuel_displaced.png
        docs/pkw_energy_balance.png

FMW color scheme (profil_visualisierung.md):
  DARK_BLUE  #0E2841   bars / primary series / all text
  LIGHT_GREEN #AAD228  grid cost (negative bars)
  LIGHT_BLUE  #5496B8  net PE line
  BG          #F7F6F1  background
"""

import calendar
from pathlib import Path
import yaml
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

matplotlib.rcParams['font.family'] = 'sans-serif'
matplotlib.rcParams['font.sans-serif'] = ['Helvetica Neue', 'Arial', 'DejaVu Sans']

# ── Colors (FMW) ─────────────────────────────────────────────────────────────
BG          = '#F7F6F1'
DARK_BLUE   = '#0E2841'
LIGHT_GREEN = '#AAD228'
LIGHT_BLUE  = '#5496B8'
TEXT        = '#0E2841'

ROOT    = Path(__file__).resolve().parent.parent
_params = yaml.safe_load((ROOT / 'config' / 'parameters.yaml').read_text())
PKW_CSV = ROOT / 'data' / 'output' / _params['output_files']['pkw_fuel_savings']
OUT_DIR = ROOT / 'docs'

START = '2020-01'


def load() -> pd.DataFrame:
    df = pd.read_csv(PKW_CSV)
    df = df[(df['type'] == 'historical') & (df['period'] >= START)].copy()
    df['date'] = pd.to_datetime(df['period'] + '-01')
    return df.sort_values('date').reset_index(drop=True)


def source_line(ax, text: str):
    ax.annotate(
        text,
        xy=(1, -0.08), xycoords='axes fraction',
        ha='right', va='top',
        fontsize=7, color=TEXT,
    )


def x_ticks_annual(ax, dates):
    """Show only year labels at Jan tick."""
    jan_idx = [i for i, d in enumerate(dates) if d.month == 1]
    ax.set_xticks(jan_idx)
    ax.set_xticklabels([dates[i].year for i in jan_idx], fontsize=8, color=TEXT)


# ── Chart 1: Fuel Displaced ───────────────────────────────────────────────────

def chart_displaced(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    x    = range(len(df))
    bpd  = df['fuel_bpd'].values / 1_000   # → kbd

    ax.bar(x, bpd, color=DARK_BLUE, width=0.75, zorder=3)

    # Endpoint label — anchored left of bar top to avoid right-edge clipping
    last_val = bpd[-1]
    bbox_style = dict(boxstyle='round,pad=0.25', facecolor=BG, edgecolor='none', alpha=1.0)
    ax.annotate(
        f'{last_val:,.0f} kbd',
        xy=(len(df) - 1, last_val),
        xytext=(-4, 6), textcoords='offset points',
        ha='right', va='bottom',
        fontsize=8, color=TEXT, zorder=10, bbox=bbox_style
    )

    x_ticks_annual(ax, df['date'].tolist())
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    ax.set_ylabel('Thousand barrels per day', fontsize=8, color=TEXT, labelpad=6)
    ax.tick_params(axis='y', labelsize=8, labelcolor=TEXT)
    ax.tick_params(axis='x', labelsize=8, labelcolor=TEXT)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.spines['bottom'].set_color('#cccccc')
    ax.yaxis.grid(True, color='#e0ddd6', linewidth=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.set_xlim(-0.6, len(df) - 0.4)
    ax.set_ylim(0, bpd.max() * 1.18)

    # Title block
    fig.text(0.03, 0.97, 'Fuel Displaced by China\'s EV Fleet — Passenger Cars',
             ha='left', va='top', fontsize=11, fontweight='bold', color=TEXT)
    fig.text(0.03, 0.91, 'Thousand barrels/day · gasoline · monthly · Konzept v8 (P1–P4)',
             ha='left', va='top', fontsize=8, color=TEXT)

    source_line(ax, 'Source: China Energy Monitor · CPCA · Ou et al. 2019 · Ember / NEV Big Data 2024')

    plt.tight_layout(rect=[0, 0.03, 1, 0.88])
    out = OUT_DIR / 'pkw_fuel_displaced.png'
    fig.savefig(out, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f'  Saved: {out}')


# ── Chart 2: Primary Energy Balance ──────────────────────────────────────────

def chart_energy_balance(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    x        = range(len(df))
    pe_saved = df['pe_saved_twh'].values
    pe_added = df['pe_added_twh'].values
    pe_net   = df['pe_net_twh'].values

    ax.bar(x,  pe_saved,  color=DARK_BLUE,   width=0.75, label='PE fuel savings', zorder=3)
    ax.bar(x, -pe_added,  color=LIGHT_GREEN,  width=0.75, label='PE grid cost',    zorder=3)
    ax.plot(x,  pe_net,   color=LIGHT_BLUE,   linewidth=1.8, label='Net PE savings', zorder=4)

    # Endpoint label — net PE line, anchored left to avoid right-edge clipping
    last_net = pe_net[-1]
    bbox_style = dict(boxstyle='round,pad=0.25', facecolor=BG, edgecolor='none', alpha=1.0)
    ax.annotate(
        f'{last_net:.1f} TWh',
        xy=(len(df) - 1, last_net),
        xytext=(-4, 8), textcoords='offset points',
        ha='right', va='bottom',
        fontsize=8, color=TEXT, zorder=10, bbox=bbox_style
    )

    x_ticks_annual(ax, df['date'].tolist())
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'{v:.0f}'))
    ax.set_ylabel('TWh / month', fontsize=8, color=TEXT, labelpad=6)
    ax.tick_params(axis='y', labelsize=8, labelcolor=TEXT)
    ax.tick_params(axis='x', labelsize=8, labelcolor=TEXT)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.spines['bottom'].set_color('#cccccc')
    ax.yaxis.grid(True, color='#e0ddd6', linewidth=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.set_xlim(-0.6, len(df) - 0.4)
    ax.axhline(0, color='#aaaaaa', linewidth=0.7, zorder=2)

    ymax = pe_saved.max() * 1.2
    ymin = -pe_added.max() * 1.3
    ax.set_ylim(ymin, ymax)

    bbox_lbl = dict(boxstyle='round,pad=0.2', facecolor=BG, edgecolor='none', alpha=0.9)

    # "Fuel savings" — top right, above last bar
    ax.annotate('Fuel savings',
                xy=(len(df) - 1, pe_saved[-1]), xytext=(-4, 20),
                textcoords='offset points', ha='right', va='bottom',
                fontsize=8, color=DARK_BLUE, fontweight='bold', bbox=bbox_lbl)

    # "Grid cost" — below zero line, next to last negative bar
    ax.annotate('Grid cost',
                xy=(len(df) - 1, -pe_added[-1]), xytext=(-4, -6),
                textcoords='offset points', ha='right', va='top',
                fontsize=8, color='#7F9D1E', fontweight='bold', bbox=bbox_lbl)

    # "Net" — left of endpoint annotation to avoid overlap
    ax.annotate('Net',
                xy=(len(df) - 8, pe_net[-8]), xytext=(0, 8),
                textcoords='offset points', ha='center', va='bottom',
                fontsize=8, color=LIGHT_BLUE, fontweight='bold', bbox=bbox_lbl)

    # Title block
    fig.text(0.03, 0.97, 'Primary Energy Balance: Fuel Savings vs. Grid Cost — Passenger Cars',
             ha='left', va='top', fontsize=11, fontweight='bold', color=TEXT)
    fig.text(0.03, 0.91,
             'TWh/month · fuel savings (dark blue) · grid cost (green, inverted) · net PE savings (blue line)',
             ha='left', va='top', fontsize=8, color=TEXT)

    source_line(ax, 'Source: China Energy Monitor · JEC WTW v5 COG1')

    plt.tight_layout(rect=[0, 0.03, 1, 0.88])
    out = OUT_DIR / 'pkw_energy_balance.png'
    fig.savefig(out, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f'  Saved: {out}')


def main():
    df = load()
    print(f'PKW charts — {len(df)} months ({df["period"].iloc[0]} – {df["period"].iloc[-1]})')
    chart_displaced(df)
    chart_energy_balance(df)
    print('Done.')


if __name__ == '__main__':
    main()
