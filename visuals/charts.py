"""Build every chart for the video. Run: .venv/bin/python visuals/charts.py"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from style import (START, CONTEXT, WATCHING, columns, hbars, EVENTS, IN_PERSON, ONLINE, compact, event, frame, line, pandemic_band, save,
                   y_compact, years_axis)

DATA = Path(__file__).resolve().parents[1] / "data/processed"


def lichess_games():
    d = pd.read_csv(DATA / "lichess_monthly_games.csv", parse_dates=["month"])
    d = d[d["month"] >= START]
    fig, ax = frame("Online chess exploded, then stopped growing",
                    "Rated games played on Lichess each month",
                    "Lichess open database (database.lichess.org)")
    pandemic_band(ax)
    event(ax, EVENTS["lockdowns"], "Lockdowns")
    event(ax, EVENTS["queens_gambit"], "The Queen's Gambit", align="left")
    years_axis(ax)
    y_compact(ax, 120e6)
    line(ax, d["month"], d["rated_standard_games"], ONLINE, "Online", compact)
    return save(fig, "01_lichess_games")


def fide_active():
    s = pd.read_csv(DATA / "fide_summary.csv")
    s = s[(s["activity_year"] != 2020) & (s["activity_year"] >= START.year)]  # FIDE froze inactivity flags in 2020; that year's count isn't real
    x = pd.to_datetime(s["activity_year"].astype(str) + "-01-01")
    fig, ax = frame("In-person chess came back bigger",
                    "Players who played at least one FIDE-rated game that year",
                    "FIDE standard rating lists, January 2016-2026 lists. 2020 omitted: FIDE paused inactivity tracking")
    pandemic_band(ax)
    years_axis(ax)
    y_compact(ax, 250e3)
    pre = s["activity_year"] <= 2019
    line(ax, x[pre], s.loc[pre, "active"], IN_PERSON, end=False)
    line(ax, x[~pre], s.loc[~pre, "active"], IN_PERSON, "In person", compact)
    ax.axhline(s.loc[s["activity_year"] == 2019, "active"].iloc[0], color=CONTEXT, linewidth=2 * 0.72, zorder=2)
    ax.annotate("2019 level", (START + pd.DateOffset(months=2), s.loc[s["activity_year"] == 2019, "active"].iloc[0]),
                xytext=(0, 10), textcoords="offset points", fontsize=24 * 0.72, color="#9c9c9c")
    return save(fig, "02_fide_active")


def fide_new_players():
    s = pd.read_csv(DATA / "fide_summary.csv").dropna(subset=["new"])
    s = s[s["activity_year"] >= START.year]
    x = list(pd.to_datetime(s["activity_year"].astype(str) + "-07-01"))
    v = list(s["new"])
    fig, ax = frame("New in-person players: wiped out, then a record",
                    "Players earning their first FIDE standard rating each year",
                    "FIDE standard rating lists, January 2016-2026")
    pandemic_band(ax)
    years_axis(ax)
    y_compact(ax, 60e3)
    pick = {x[i]: compact(v[i]) for i, yr in enumerate(s["activity_year"]) if yr in (2019, 2020, 2024)}
    columns(ax, x, v, IN_PERSON, pick)
    return save(fig, "03_fide_new_players")


def fide_formats():
    t = pd.read_csv(DATA / "fide_time_controls.csv")
    t = t[(t["activity_year"] != 2020) & (t["activity_year"] >= START.year)]
    fig, ax = frame("In person, faster chess grew fastest",
                    "Players with at least one FIDE-rated game that year, by format",
                    "FIDE standard, rapid and blitz rating lists. 2020 omitted: FIDE paused inactivity tracking")
    pandemic_band(ax)
    years_axis(ax)
    y_compact(ax, 250e3)
    for kind, color, name in (("standard", CONTEXT, "Classical"), ("blitz", CONTEXT, "Blitz"),
                              ("rapid", IN_PERSON, "Rapid")):
        k = t[t["list"] == kind]
        x = pd.to_datetime(k["activity_year"].astype(str) + "-01-01")
        pre = k["activity_year"] <= 2019
        line(ax, x[pre], k.loc[pre, "active"], color, end=False)
        line(ax, x[~pre], k.loc[~pre, "active"], color, name, compact)
    return save(fig, "04_fide_formats")


def fide_ages():
    a = pd.read_csv(DATA / "fide_active_by_age.csv", index_col=0)
    ch = (a["2026"] / a["2020"] - 1) * 100
    order = ["under 12", "12-17", "18-29", "30-49", "50-64", "65+"]
    fig, ax = frame("The new in-person players are young",
                    "Change in active FIDE-rated players by age, 2019 to 2025",
                    "FIDE standard rating lists, January 2020 and January 2026")
    hbars(ax, [f"Age {o}" if o[0].isdigit() else o.capitalize() for o in order], [ch[o] for o in order], IN_PERSON,
          highlight={"Age 12-17", "Age 18-29"})
    return save(fig, "05_fide_ages")


def fide_countries():
    f = pd.read_csv(DATA / "fide_active_by_fed.csv", index_col=0)
    top = f.sort_values("2026", ascending=False).head(12)
    ch = (top["2026"] / top["2020"] - 1) * 100
    names = {"ESP": "Spain", "IND": "India", "FRA": "France", "GER": "Germany", "RUS": "Russia*", "ITA": "Italy",
             "POL": "Poland", "CZE": "Czechia", "USA": "United States", "NED": "Netherlands", "IRI": "Iran",
             "TUR": "Turkey"}
    fig, ax = frame("The comeback wasn't equal everywhere",
                    "Change in active FIDE-rated players, 2019 to 2025 (12 largest federations)",
                    "FIDE standard rating lists. *Russia: FIDE sanctions from 2022, not the pandemic")
    hbars(ax, [names.get(c, c) for c in ch.index], list(ch), IN_PERSON)
    return save(fig, "06_fide_countries")


def lichess_variants():
    d = pd.read_csv(DATA / "lichess_variants_monthly.csv")
    d["year"] = d["month"].str[:4].astype(int)
    y = d[d["year"].between(START.year + 2, 2025)].groupby(["year", "variant"])["games"].mean().unstack()
    idx = y / y.loc[2019] * 100
    x = pd.to_datetime(idx.index.astype(str) + "-01-01")
    fig, ax = frame("Chess960 kept growing after everything else stopped",
                    "Lichess rated games per month, indexed to 2019 = 100",
                    "Lichess open database. Yearly averages, 2017-2025")
    pandemic_band(ax)
    years_axis(ax)
    ax.set_ylim(0, 420)
    for v, color, name in (("standard", CONTEXT, "Standard"), ("crazyhouse", CONTEXT, "Crazyhouse"),
                           ("chess960", ONLINE, "Chess960")):
        line(ax, x, idx[v], color, name, lambda n: f"{n:.0f}")
    return save(fig, "07_lichess_variants")


def lichess_time_controls():
    d = pd.read_csv(DATA / "lichess_time_controls.csv")
    d["year"] = d["month"].str[:4].astype(int)
    p = d.groupby(["year", "time_control"])["share"].mean().unstack().fillna(0) * 100
    p = p[p.index <= 2025]
    x = pd.to_datetime(p.index.astype(str) + "-01-01")
    fig, ax = frame("Online, the mix of formats barely moved",
                    "Share of Lichess rated games by time control",
                    "Lichess open database, sampled January and July each year")
    pandemic_band(ax)
    years_axis(ax)
    ax.set_ylim(0, 60)
    ax.yaxis.set_major_formatter(__import__("matplotlib").ticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    for tc, color in (("classical", CONTEXT), ("rapid", CONTEXT), ("bullet", CONTEXT), ("blitz", ONLINE)):
        line(ax, x, p[tc], color, tc.capitalize(), lambda n: f"{n:.0f}%" if n >= 1 else f"{n:.1f}%")
    return save(fig, "08_lichess_time_controls")


def chesscom_games():
    c = pd.read_csv(DATA / "chesscom_counters.csv").dropna(subset=["games today"])
    c["date"] = pd.to_datetime(c["month"] + "-01")
    c = c[c["date"] >= START]
    fig, ax = frame("Chess.com tripled, and kept growing",
                    "Games played on Chess.com so far that day, homepage counter, one snapshot a month",
                    "Chess.com homepage via Internet Archive. Gaps: counter not shown Jan-Sep 2020; "
                    "Chess.com changed how it counts in Nov 2023")
    pandemic_band(ax)
    event(ax, "2023-11-01", "Counting change", align="left")
    years_axis(ax)
    y_compact(ax, 20e6)
    segs = list(c.groupby("segment"))
    for i, (seg, g) in enumerate(segs):
        last = i == len(segs) - 1
        line(ax, g["date"], g["games today"], ONLINE, "Chess.com" if last else None,
             compact if last else None, end=last)
    return save(fig, "09_chesscom_games")


if __name__ == "__main__":
    for f in (lichess_games, fide_active, fide_new_players, fide_formats, fide_ages, fide_countries,
              lichess_variants, lichess_time_controls, chesscom_games):
        print(f())
