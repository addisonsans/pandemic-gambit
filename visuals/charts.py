"""Build every chart for the video. Run: .venv/bin/python visuals/charts.py"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from style import (CONTEXT, EVENTS, IN_PERSON, ONLINE, compact, event, frame, line, pandemic_band, save,
                   y_compact, years_axis)

DATA = Path(__file__).resolve().parents[1] / "data/processed"


def lichess_games():
    d = pd.read_csv(DATA / "lichess_monthly_games.csv", parse_dates=["month"])
    d = d[d["month"] >= "2016-01-01"]
    fig, ax = frame("Online chess exploded, then stopped growing",
                    "Rated games played on Lichess each month",
                    "Lichess open database (database.lichess.org)")
    pandemic_band(ax)
    event(ax, EVENTS["lockdowns"], "Lockdowns")
    event(ax, EVENTS["queens_gambit"], "The Queen's Gambit", align="left")
    years_axis(ax, "2016-01-01", "2026-12-31")
    y_compact(ax, 120e6)
    line(ax, d["month"], d["rated_standard_games"], ONLINE, "Online", compact)
    return save(fig, "01_lichess_games")


def fide_active():
    s = pd.read_csv(DATA / "fide_summary.csv")
    s = s[s["activity_year"] != 2020]  # FIDE froze inactivity flags in 2020; that year's count isn't real
    x = pd.to_datetime(s["activity_year"].astype(str) + "-07-01")
    fig, ax = frame("In-person chess came back bigger",
                    "Players who played at least one FIDE-rated game that year",
                    "FIDE standard rating lists, January 2015-2026. 2020 omitted: FIDE paused inactivity tracking")
    pandemic_band(ax)
    years_axis(ax, "2014-01-01", "2026-06-30")
    y_compact(ax, 250e3)
    pre = s["activity_year"] <= 2019
    line(ax, x[pre], s.loc[pre, "active"], IN_PERSON, end=False)
    line(ax, x[~pre], s.loc[~pre, "active"], IN_PERSON, "In person", compact)
    ax.axhline(s.loc[s["activity_year"] == 2019, "active"].iloc[0], color=CONTEXT, linewidth=2 * 0.72, zorder=2)
    ax.annotate("2019 level", (pd.Timestamp("2014-03-01"), s.loc[s["activity_year"] == 2019, "active"].iloc[0]),
                xytext=(0, 10), textcoords="offset points", fontsize=24 * 0.72, color="#9c9c9c")
    return save(fig, "02_fide_active")


if __name__ == "__main__":
    for f in (lichess_games, fide_active):
        print(f())
