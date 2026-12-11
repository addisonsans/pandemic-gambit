"""Supporting figures for FINDINGS.md (analysis figures, same house style as the video charts).
Run: .venv/bin/python findings/figures.py   -> findings/figures/*.png|svg"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "visuals"))
import style  # noqa: E402
from style import (axis_labels, CONTEXT, IN_PERSON, LABEL, PX, TEXT, TEXT_2, TICK, event, frame, hbars, line,  # noqa: E402
                   pandemic_band, save)

style.OUT = HERE / "figures"
DATA = HERE.parent / "data/processed"


def girls_share():
    t = pd.read_csv(DATA / "fide_girls_share_new.csv", index_col=0)
    x = pd.to_datetime(t.index.astype(str) + "-01-01")
    fig, ax = frame("The Queen's Gambit didn't bring girls to the board",
                    "Girls' and women's share of players earning a first FIDE standard rating",
                    "FIDE standard rating lists 2016–2026 (sex as recorded by FIDE)")
    pandemic_band(ax)
    event(ax, style.EVENTS["queens_gambit"], "The Queen's Gambit", align="left")
    style.years_axis(ax, start="2015-01-01", end="2025-06-30")
    ax.set_ylim(0, 25)
    ax.yaxis.set_major_formatter(style.mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    line(ax, x, t["10-13"], CONTEXT, "Age 10–13", lambda v: f"{v:.0f}%")
    line(ax, x, t["14-17"], CONTEXT, "Age 14–17", lambda v: f"{v:.0f}%")
    line(ax, x, t["all"], IN_PERSON, "All ages", lambda v: f"{v:.0f}%")
    axis_labels(ax, "Year", "Female share of new players")
    return save(fig, "F09_girls_share_new")


def return_by_country():
    t = pd.read_csv(DATA / "fide_return_checks.csv", index_col=0)
    pick = ["MYA", "CHN", "INA", "MAS", "IND", "RUS", "IRI", "TUR", "USA", "GER", "FRA", "ESP", "CZE", "NED"]
    names = {"MYA": "Myanmar", "CHN": "China", "INA": "Indonesia", "MAS": "Malaysia", "IND": "India",
             "RUS": "Russia", "IRI": "Iran", "TUR": "Turkey", "USA": "United States", "GER": "Germany",
             "FRA": "France", "ESP": "Spain", "CZE": "Czechia", "NED": "Netherlands"}
    t = t.loc[pick]
    fig, ax = frame("Who came back depended on where you lived",
                    "Players active in 2018–19 who played rated in-person chess again by 2025",
                    "FIDE standard rating lists 2019–2026. World average 70.5%.")
    hbars(ax, [names[f] for f in t.index], t["back"].tolist(), IN_PERSON, fmt=lambda v: f"{v:.0f}%",
          highlight={names[f] for f in ("MYA", "CHN", "INA", "MAS", "IND", "IRI")})
    ax.set_xlim(0, 100)
    ax.xaxis.set_major_formatter(style.mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.axvline(70.5, color=TEXT_2, linewidth=2 * PX, linestyle=(0, (4, 4)), zorder=5)
    axis_labels(ax, "Players back by 2025", "Federation")
    return save(fig, "F07_return_by_country")


def lockdown_vs_return():
    t = pd.read_csv(DATA / "fide_return_checks.csv", index_col=0).dropna(subset=["lockdown_days"])
    t = t.drop(index=["RUS"])  # war/sanctions, see F08
    r = t.lockdown_days.corr(t.back)
    fig, ax = frame("Longer shutdowns, fewer players back",
                    "Days events were banned or capped (2020–22, x) vs share of 2018–19 players back by 2025 (y)",
                    f"FIDE rating lists; Oxford COVID-19 Government Response Tracker (C3, C4). Russia excluded. "
                    f"r = {r:.2f}. Dot size = players.".replace("-", "−"))
    ax.grid(axis="x", visible=True)
    ax.scatter(t.lockdown_days, t.back, s=(t.players ** 0.5) * 6, color=IN_PERSON, alpha=0.75,
               edgecolor=style.SURFACE, linewidth=RING_W, zorder=3) if (RING_W := 2 * PX) else None
    for f, lab in {"CHN": "China", "MYA": "Myanmar", "IND": "India", "IRI": "Iran", "ESP": "Spain",
                   "NED": "Netherlands", "USA": "USA", "GER": "Germany", "MAS": "Malaysia"}.items():
        if f in t.index:
            ax.annotate(lab, (t.loc[f, "lockdown_days"], t.loc[f, "back"]), xytext=(12, 0),
                        textcoords="offset points", va="center", fontsize=(TICK - 4) * PX, color=TEXT)
    ax.set_xlim(200, 1150)
    ax.set_ylim(30, 100)
    ax.yaxis.set_major_formatter(style.mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    axis_labels(ax, "Days events were banned or capped, 2020–22", "Players back by 2025")
    return save(fig, "F08_lockdown_vs_return")


if __name__ == "__main__":
    for f in (girls_share, return_by_country, lockdown_vs_return):
        print(f())
