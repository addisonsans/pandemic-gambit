"""Build every chart for the video. Run: .venv/bin/python visuals/charts.py"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from style import (BASELINE, SURFACE, axis_labels, fig_axis_labels, START, CONTEXT, WATCHING, columns, hbars, EVENTS, IN_PERSON, ONLINE, compact, event, frame, line, pandemic_band, save,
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
    axis_labels(ax, "Month", "Rated games per month")
    return save(fig, "01_lichess_games")


def fide_active():
    s = pd.read_csv(DATA / "fide_summary.csv")
    s = s[(s["activity_year"] != 2020) & (s["activity_year"] >= START.year)]  # FIDE froze inactivity flags in 2020; that year's count isn't real
    x = pd.to_datetime(s["activity_year"].astype(str) + "-01-01")
    fig, ax = frame("In-person chess fell, then got back on track",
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
    axis_labels(ax, "Year", "Active players")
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
    axis_labels(ax, "Year", "New players")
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
    axis_labels(ax, "Year", "Active players")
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
    axis_labels(ax, "Change in active players, 2019 to 2025", "Age group")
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
    axis_labels(ax, "Change in active players, 2019 to 2025", "Federation")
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
    axis_labels(ax, "Year", "Games per month (2019 = 100)")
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
    axis_labels(ax, "Year", "Share of rated games")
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
    axis_labels(ax, "Month", "Games played that day")
    return save(fig, "09_chesscom_games")


def fide_age_groups():
    """Small multiples, one panel per age group, shared y scale. Active = rating changed or first rating."""
    import matplotlib.dates as mdates
    from style import LEFT, RIGHT, TOP, BOTTOM, TICK, LABEL, PX, TEXT, TEXT_2

    k = pd.read_csv(DATA / "fide_active_age_long.csv")
    k = k[k["age"] >= 0]
    bins = [0, 10, 14, 18, 25, 35, 50, 65, 200]
    names = ["0–9", "10–13", "14–17", "18–24", "25–34", "35–49", "50–64", "65+"]
    k["g"] = pd.cut(k["age"], bins, labels=names, right=False)
    t = k.groupby(["year", "g"], observed=True)["players"].sum().unstack()
    t.index = pd.to_datetime(t.index.astype(str) + "-01-01")
    fig, ax0 = frame("The teenage board",
                     "Active FIDE-rated players by age group, 2005–2025 (same scale in every panel)",
                     "FIDE standard rating lists 2005–2026. Active = rating changed during the year, or first rating. "
                     "List floor lowered 1400→1200 (2009) and →1000 (2012).")
    ax0.remove()
    cols, rows, gx, gy = 4, 2, 0.025, 0.09
    w = (RIGHT - LEFT - gx * (cols - 1)) / cols
    h = (TOP - BOTTOM - gy * (rows - 1)) / rows
    top = t.max().max() * 1.15
    for i, g in enumerate(names):
        r, c = divmod(i, cols)
        ax = fig.add_axes([LEFT + c * (w + gx), TOP - (r + 1) * h - r * gy, w, h])
        pandemic_band(ax, "")
        s = t[g]
        ch = (s.iloc[-1] / s[pd.Timestamp("2019-01-01")] - 1) * 100
        color = IN_PERSON if g in ("14–17", "18–24") else CONTEXT
        line(ax, s.index, s.values, color, end=False)
        ax.scatter([s.index[-1]], [s.iloc[-1]], s=(18 * PX) ** 2, color=color, zorder=5, clip_on=False)
        ax.set_xlim(pd.Timestamp("2005-01-01"), pd.Timestamp("2025-09-01"))
        ax.xaxis.set_major_locator(mdates.YearLocator(10))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        y_compact(ax, top)
        ax.yaxis.set_major_locator(__import__("matplotlib.ticker").ticker.FixedLocator([0, 20e3, 40e3]))
        if c:
            ax.set_yticklabels([])
        ax.tick_params(labelsize=(TICK - 4) * PX)
        ax.text(0, 1.06, g, transform=ax.transAxes, fontsize=LABEL * PX, fontweight="semibold", color=TEXT)
        ax.text(1, 1.06, f"{compact(s.iloc[-1])} · {ch:+.0f}% vs 2019", transform=ax.transAxes, ha="right",
                fontsize=(TICK - 4) * PX, color=TEXT if color == IN_PERSON else TEXT_2)
    fig_axis_labels(fig, "Year", "Active players")
    return save(fig, "10_fide_age_groups")


def fide_first_year():
    """First-year FIDE players per year by age, three periods compared: just before, just after, last two."""
    from style import LEFT, RIGHT, TOP, BOTTOM, TICK, LABEL, PX, TEXT, TEXT_2, GRID

    d = pd.read_csv(DATA / "fide_first_year.csv")
    d = d[(d["year"] >= 2015) & (d["age"] != "unknown")]
    t = d.pivot(index="year", columns="age", values="players")
    periods = {"Before": (2018, 2019), "After": (2021, 2022), "Last two": (2024, 2025)}
    fig, ax0 = frame("A record wave of first-time players",
                     "First FIDE standard rating, by age. Orange: 2018–19 (before), 2021–22 (after), 2024–25 (last two)",
                     "FIDE standard rating lists 2015–2026. First-year = first appearance on any January list.")
    ax0.remove()
    groups = [("under 18", "Under 18"), ("18-29", "18–29"), ("30+", "30 and over")]
    gx = 0.04
    w = (RIGHT - LEFT - gx * 2) / 3
    top = t.max().max() * 1.18
    for i, (key, name) in enumerate(groups):
        ax = fig.add_axes([LEFT + i * (w + gx), BOTTOM, w, TOP - BOTTOM - 0.04])
        s = t[key]
        hl = {y for a, b in periods.values() for y in (a, b)}
        ax.bar(s.index, s.values, width=0.72, zorder=3,
               color=[IN_PERSON if y in hl else "#3a3a3a" for y in s.index])
        ax.set_ylim(0, top)
        y_compact(ax, top)
        if i:
            ax.set_yticklabels([])
        ax.set_xticks([2015, 2020, 2025])
        ax.tick_params(labelsize=(TICK - 4) * PX)
        ax.text(0, 1.03, name, transform=ax.transAxes, fontsize=LABEL * PX, fontweight="semibold", color=TEXT)
        base = s.loc[2018:2019].mean()
        for label, (a, b) in periods.items():
            avg = s.loc[a:b].mean()
            note = "" if label == "Before" else f"\n{(avg / base - 1) * 100:+.0f}%"
            ax.annotate(f"{compact(avg)}{note}", ((a + b) / 2, s.loc[a:b].max()), xytext=(0, 10),
                        textcoords="offset points", ha="center", va="bottom", fontsize=(TICK - 6) * PX,
                        color=TEXT, linespacing=1.1)
    fig_axis_labels(fig, "Year", "First-year players")
    return save(fig, "11_fide_first_year")


def google_trends():
    c = pd.read_csv(Path(__file__).resolve().parents[1] / "data/raw/google_trends/chess_topic_world.csv",
                    parse_dates=["date"])
    fig, ax = frame("Interest in chess never came back down",
                    "Worldwide Google searches for chess (all languages), peak month = 100",
                    "Google Trends, topic \"Chess\" (/m/01lb5), monthly, Jan 2015–Nov 2026. Relative values, not counts.")
    pandemic_band(ax)
    event(ax, EVENTS["lockdowns"], "Lockdowns", y=0.97)
    event(ax, EVENTS["queens_gambit"], "The Queen's Gambit", y=0.97, align="left")
    event(ax, "2023-01-01", "Chess.com boom", y=0.84)
    event(ax, "2024-11-25", "Gukesh–Ding\nWorld Championship", y=0.97)
    years_axis(ax)
    ax.set_ylim(0, 110)
    ax.yaxis.set_major_locator(__import__("matplotlib.ticker").ticker.FixedLocator([0, 25, 50, 75, 100]))
    line(ax, c["date"], c["chess_topic"], WATCHING, "Searches", lambda v: f"{v:.0f}")
    axis_labels(ax, "Month", "Search interest (peak month = 100)")
    return save(fig, "12_google_trends")


def twitch_chess():
    """Two panels on their own scales (different measures): monthly average viewers and average live channels."""
    import matplotlib.dates as mdates
    from style import LEFT, RIGHT, TOP, BOTTOM, TICK, LABEL, PX, TEXT
    t = pd.read_csv(Path(__file__).resolve().parents[1] / "data/raw/twitch/twitchtracker_chess_monthly.csv")
    t["date"] = pd.to_datetime(t["month"])
    t = t[t["date"] < "2026-12-01"]  # Dec 2026 is a partial month
    fig, ax0 = frame("Twitch chess was the flash in the pan",
                     "Twitch Chess category, monthly averages",
                     "TwitchTracker, game 743 (Chess), monthly table. Counts only the Twitch Chess category: "
                     "not YouTube, Kick, or chess played under other categories.")
    ax0.remove()
    gx = 0.07
    w = (RIGHT - LEFT - gx) / 2
    for i, (col, name, top) in enumerate((("avg_viewers", "Average viewers", 35e3),
                                          ("avg_streams", "Average live channels (streamers)", 160))):
        ax = fig.add_axes([LEFT + i * (w + gx), BOTTOM, w, TOP - BOTTOM - 0.04])
        pandemic_band(ax, "")
        line(ax, t["date"], t[col], WATCHING, value_fmt=compact)
        ax.xaxis.set_major_locator(mdates.YearLocator(2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        y_compact(ax, top)
        ax.tick_params(labelsize=(TICK - 4) * PX)
        ax.text(0, 1.04, name, transform=ax.transAxes, fontsize=LABEL * PX, fontweight="semibold", color=TEXT)
        peak = t.loc[t[col].idxmax()]
        ax.annotate(f"Peak {compact(peak[col])}, {peak['date']:%b %Y}", (peak["date"], peak[col]), xytext=(14, 0),
                    textcoords="offset points", va="center", fontsize=(TICK - 4) * PX, color=TEXT)
        axis_labels(ax, "Month", name.split(" (")[0])
    return save(fig, "13_twitch_chess")


def twitch_weekday():
    """Small multiples: each weekday vs its week's average, three eras. Tuesday highlighted (Titled Tuesday)."""
    from style import LEFT, RIGHT, TOP, BOTTOM, TICK, LABEL, PX, TEXT, GRID, BASELINE
    t = pd.read_csv(DATA / "twitch_weekday.csv", index_col="era")
    eras = [("2019", "2019"), ("Boom (Oct 2020-Jun 2021)", "Boom: Oct 2020–Jun 2021"), ("2023-24", "2023–24")]
    fig, ax0 = frame("On Twitch, Tuesday is chess night",
                     "Twitch Chess category: each day's viewers vs that week's average (median day, by era)",
                     "TwitchTracker daily averages, game 743 (Chess). Days in UTC. Full Monday–Sunday weeks only.")
    ax0.remove()
    gx = 0.04
    w = (RIGHT - LEFT - 2 * gx) / 3
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for i, (key, name) in enumerate(eras):
        vals = (t.loc[key] - 100).tolist()
        ax = fig.add_axes([LEFT + i * (w + gx), BOTTOM, w, TOP - BOTTOM - 0.04])
        ax.bar(range(7), vals, width=0.7, color=[WATCHING if d == "Tue" else CONTEXT for d in days], zorder=3)
        ax.axhline(0, color=BASELINE, linewidth=2 * PX, zorder=4)
        ax.set_xticks(range(7), days, fontsize=(TICK - 4) * PX)
        ax.set_ylim(-20, 40)
        ax.grid(axis="x", visible=False)
        ax.grid(axis="y", color=GRID, linewidth=1.5 * PX)
        ax.spines["bottom"].set_visible(False)
        ax.yaxis.set_major_formatter(__import__("matplotlib.ticker").ticker.FuncFormatter(
            lambda v, _: f"{v:+.0f}%" if v else "0"))
        ax.tick_params(axis="y", labelsize=(TICK - 4) * PX, labelleft=(i == 0))
        ax.text(0, 1.04, name, transform=ax.transAxes, fontsize=LABEL * PX, fontweight="semibold", color=TEXT)
        tue = vals[1]
        ax.annotate(f"{tue:+.0f}%", (1, tue), xytext=(0, 10 if tue >= 0 else -10), textcoords="offset points",
                    ha="center", va="bottom" if tue >= 0 else "top", fontsize=LABEL * PX * 0.9, color=TEXT)
        axis_labels(ax, "Day of week (UTC)", "Viewers vs week's average" if i == 0 else None)
    return save(fig, "15_twitch_weekday")


def youtube_search():
    from style import LABEL, PX, TEXT_2
    g = Path(__file__).resolve().parents[1] / "data/raw/google_trends"
    yt = pd.read_csv(g / "chess_topic_youtube_world.csv", parse_dates=["date"])
    web = pd.read_csv(g / "chess_topic_world.csv", parse_dates=["date"])
    yt.loc[yt["date"].between("2017-01-01", "2017-07-01"), "chess_topic_youtube"] = float("nan")  # Google data gap
    fig, ax = frame("On YouTube too, chess interest kept rising",
                    "Searches for chess on YouTube vs Google web search, each scaled to its own peak month = 100",
                    "Google Trends, topic \"Chess\", worldwide. YouTube series missing Jan–Jul 2017 (Google data gap).")
    pandemic_band(ax)
    event(ax, EVENTS["queens_gambit"], "The Queen's Gambit", align="left")
    years_axis(ax)
    ax.set_ylim(0, 110)
    ax.yaxis.set_major_locator(__import__("matplotlib.ticker").ticker.FixedLocator([0, 25, 50, 75, 100]))
    line(ax, web["date"], web["chess_topic"], CONTEXT, end=False)
    line(ax, yt["date"], yt["chess_topic_youtube"], WATCHING, "YouTube")
    ax.annotate("Google web search", (pd.Timestamp("2018-02-01"), 47), xytext=(0, 14), textcoords="offset points",
                ha="center", fontsize=LABEL * PX * 0.85, color=TEXT_2)
    axis_labels(ax, "Month", "Search interest (peak month = 100)")
    return save(fig, "14_youtube_search")


def flash_vs_growth():
    """The thesis, honestly scaled: four small panels, each in its own real units, with the 2019 level dashed.
    (An earlier version put all four on one 2019 = 100 index; that hid the very different sizes and units.)"""
    import matplotlib.ticker as mt
    from style import LEFT, RIGHT, TOP, BOTTOM, TICK, LABEL, PX, TEXT, TEXT_2
    root = Path(__file__).resolve().parents[1]
    c = pd.read_csv(DATA / "chesscom_counters.csv").dropna(subset=["games today"])
    cc = c.groupby(c["month"].str[:4].astype(int))["games today"].mean()
    g = pd.read_csv(root / "data/raw/google_trends/chess_topic_world.csv", parse_dates=["date"])
    gg = g.groupby(g["date"].dt.year)["chess_topic"].mean()
    t = pd.read_csv(root / "data/raw/twitch/twitchtracker_chess_monthly.csv")
    t = t[t["month"] < "2026-12"]  # partial month
    tt = t.groupby(t["month"].str[:4].astype(int))["avg_viewers"].mean()
    f = pd.read_csv(DATA / "fide_active_age_long.csv").groupby("year")["players"].sum()
    panels = [(tt, WATCHING, "Watching: Twitch chess", "Average viewers at any moment", 20e3),
              (cc, ONLINE, "Playing online: Chess.com", "Games played per day", 20e6),
              (f, IN_PERSON, "Playing in person: FIDE", "Players with a rated result", 250e3),
              (gg, CONTEXT, "Searching: Google", "Search score (peak month = 100)", 100)]
    fig, ax0 = frame("The flash faded. The game kept growing.",
                     "Four measures of chess, each in its own units. Dashed line = 2019 level. Yearly averages.",
                     "TwitchTracker (Chess category; 2026 = Jan–Nov); Chess.com games-today counter (archived snapshots); "
                     "FIDE rating lists; Google Trends (topic Chess, relative score).")
    ax0.remove()
    gx, gy = 0.12, 0.13
    w = (RIGHT - LEFT - gx) / 2
    h = (TOP - BOTTOM - gy) / 2
    for i, (s_, color, name, unit, top) in enumerate(panels):
        s_ = s_.loc[2017:]
        col, row = i % 2, i // 2
        ax = fig.add_axes([LEFT + col * (w + gx), BOTTOM + (1 - row) * (h + gy), w, h])
        pandemic_band(ax, "")
        x = [pd.Timestamp(f"{y}-01-01") for y in s_.index]
        fmt = (lambda v: f"{v:.0f}") if top == 100 else compact
        line(ax, x, s_.values, color, value_fmt=fmt)
        ax.axhline(s_.loc[2019], color=TEXT_2, linewidth=1.5 * PX, linestyle=(0, (4, 4)), zorder=1)
        ax.set_xlim(pd.Timestamp("2017-01-01"), pd.Timestamp("2026-06-01"))
        ax.xaxis.set_major_locator(__import__("matplotlib.dates").dates.YearLocator(3))
        ax.xaxis.set_major_formatter(__import__("matplotlib.dates").dates.DateFormatter("%Y"))
        y_compact(ax, top)
        ax.yaxis.set_major_locator(mt.MaxNLocator(4))
        ax.tick_params(labelsize=(TICK - 6) * PX)
        ax.text(0, 1.06, name, transform=ax.transAxes, fontsize=LABEL * PX * 0.9, fontweight="semibold", color=TEXT)
        if s_.idxmax() not in (s_.index[-1],):
            pk = s_.idxmax()
            ax.annotate(f"Peak {fmt(s_.max())}", (pd.Timestamp(f"{pk}-01-01"), s_.max()), xytext=(12, 0),
                        textcoords="offset points", va="center", fontsize=(TICK - 6) * PX, color=TEXT)
        axis_labels(ax, None, unit)
        ax.yaxis.label.set_size((TICK - 8) * PX)
    return save(fig, "16_flash_vs_growth")


def boom_daily():
    """The boom era day by day on Twitch: daily average viewers and its 7-day average, key events marked."""
    import matplotlib.dates as mdates
    from style import LABEL, PX, TEXT
    t = pd.read_csv(Path(__file__).resolve().parents[1] / "data/raw/twitch/twitchtracker_chess_daily.csv",
                    parse_dates=["date"]).set_index("date")["avg_viewers"]
    t = t["2020-03-01":"2021-12-31"]
    fig, ax = frame("Inside the boom: Twitch chess, day by day",
                    "Twitch Chess category, average viewers per day (thin) and 7-day average (thick)",
                    "TwitchTracker daily averages, game 743 (Chess). Counts only the Twitch Chess category.")
    ax.plot(t.index, t.values, color=CONTEXT, linewidth=2 * PX, zorder=2)
    line(ax, t.index, t.rolling(7, center=True, min_periods=4).mean().values, WATCHING, end=False)
    event(ax, EVENTS["queens_gambit"], "The Queen's Gambit", align="left")
    for when, text in (("2021-02-15", "PogChamps 3"), ("2021-12-03", "World Championship")):
        v = t[when]
        ax.annotate(f"{text}  {compact(v)}", (pd.Timestamp(when), v), xytext=(14 if text == "PogChamps 3" else -14, 0),
                    textcoords="offset points", ha="left" if text == "PogChamps 3" else "right", va="center", fontsize=LABEL * PX * 0.8, color=TEXT)
    ax.set_xlim(t.index[0], t.index[-1])
    ax.xaxis.set_major_locator(mdates.MonthLocator([1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    y_compact(ax, 60e3)
    axis_labels(ax, "Date", "Average viewers per day")
    return save(fig, "17_boom_daily")


def reopening():
    """F10: first-year FIDE players by lockdown length, 2019 = 100."""
    from style import PX
    import matplotlib.ticker as mt
    t = pd.read_csv(DATA / "fide_first_year_by_lockdown.csv")
    fig, ax = frame("Where events reopened first, new players came first",
                    "First-year FIDE rated players, by how long the country restricted public events (2019 = 100)",
                    "FIDE January rating lists (first appearance). Restriction days: OxCGRT 2020–22, public events "
                    "cancelled or gatherings limited. 62 federations.")
    pandemic_band(ax)
    ax.axhline(100, color=BASELINE, linewidth=2 * PX, zorder=1, linestyle=(0, (4, 4)))
    from style import LABEL, TEXT
    for g, color, dy in (("Under 600 days", IN_PERSON, -14), ("600+ days", CONTEXT, 14)):
        s = t[t["group"] == g].sort_values("year")
        x = [pd.Timestamp(f"{y}-01-01") for y in s["year"]]
        line(ax, x, s["index_2019"], color, end=False)
        ax.scatter([x[-1]], [s["index_2019"].iloc[-1]], s=(22 * PX) ** 2, color=color, edgecolor=SURFACE,
                   linewidth=4 * PX, zorder=5)
        ax.annotate(f"{g}  {s['index_2019'].iloc[-1]:.0f}", (x[-1], s["index_2019"].iloc[-1]), xytext=(18, dy),
                    textcoords="offset points", va="center", fontsize=LABEL * PX * 0.85, color=TEXT, annotation_clip=False)
    years_axis(ax, "2016-01-01", "2025-06-01")
    ax.set_ylim(0, 180)
    ax.yaxis.set_major_locator(mt.FixedLocator([0, 50, 100, 150]))
    axis_labels(ax, "Year", "First-year players (2019 = 100)")
    return save(fig, "18_reopening")


def fide_active_world():
    """One line: FIDE players worldwide who were active (a rated result that year), 2015-2025, no gaps."""
    from style import LABEL, PX, TEXT
    a = pd.read_csv(DATA / "fide_active_age_long.csv")
    s = a[a["year"] >= 2015].groupby("year")["players"].sum()
    x = [pd.Timestamp(f"{y}-01-01") for y in s.index]
    fig, ax = frame("Active FIDE players worldwide",
                    "Players with at least one rated standard result that year",
                    "FIDE January standard rating lists. Active = rating changed over the year, or first rating. "
                    "2024 rating reform converted back.")
    pandemic_band(ax)
    line(ax, x, s.values, IN_PERSON, value_fmt=compact)
    for y, dy in ((2019, 16), (2021, -16)):
        ax.annotate(f"{compact(s[y])}", (pd.Timestamp(f"{y}-01-01"), s[y]), xytext=(0, dy), textcoords="offset points",
                    ha="center", va="bottom" if dy > 0 else "top", fontsize=LABEL * PX * 0.85, color=TEXT)
    years_axis(ax, "2015-01-01", "2025-06-01")
    y_compact(ax, 250e3)
    axis_labels(ax, "Year", "Active players")
    return save(fig, "19_fide_active_world")


def fide_age_histogram():
    """Active FIDE players by age group: 2019 vs 2025, side by side."""
    from style import LABEL, PX, TEXT, GRID, TICK
    a = pd.read_csv(DATA / "fide_active_age_long.csv")
    a = a[a["age"] >= 0]
    bins = [0, 10, 15, 20, 25, 35, 45, 55, 65, 200]
    names = ["Under 10", "10–14", "15–19", "20–24", "25–34", "35–44", "45–54", "55–64", "65+"]
    a["band"] = pd.cut(a["age"], bins, right=False, labels=names)
    t = a[a["year"].isin([2019, 2025])].groupby(["band", "year"], observed=True)["players"].sum().unstack()
    fig, ax = frame("Active players got younger",
                    "Active FIDE players by age group, 2019 vs 2025",
                    "FIDE January standard rating lists. Active = rating changed over the year, or first rating. "
                    "Age = year minus birth year.")
    import numpy as np
    xs = np.arange(len(names)); w = 0.38
    for off, yr, color in ((-w / 2 - 0.01, 2019, CONTEXT), (w / 2 + 0.01, 2025, IN_PERSON)):
        ax.bar(xs + off, t[yr].values, width=w, color=color, zorder=3)
    for i, n in enumerate(names):
        ch = t.loc[n, 2025] / t.loc[n, 2019] - 1
        ax.annotate(f"{ch:+.0%}", (xs[i] + w / 2, t.loc[n, 2025]), xytext=(0, 8), textcoords="offset points",
                    ha="center", va="bottom", fontsize=(TICK - 6) * PX, color=TEXT)
    ax.set_xticks(xs, names, fontsize=(TICK - 4) * PX)
    ax.grid(axis="x", visible=False)
    y_compact(ax, t.values.max() * 1.15)
    for i, (yr, color) in enumerate(((2019, CONTEXT), (2025, IN_PERSON))):
        ax.scatter([0.80 + i * 0.08], [1.06], s=(14 * PX) ** 2 * 4, marker="s", color=color, transform=ax.transAxes, clip_on=False)
        ax.text(0.817 + i * 0.08, 1.06, str(yr), transform=ax.transAxes, va="center", fontsize=LABEL * PX * 0.85, color=TEXT)
    axis_labels(ax, "Age group", "Active players")
    return save(fig, "20_fide_age_histogram")


def event_lift():
    """Twitch Chess viewers during each big event vs the 4 weeks before (median day). Streamer events highlighted."""
    t = pd.read_csv(DATA / "twitch_event_lift.csv")
    e = pd.read_csv(Path(__file__).resolve().parents[1] / "data/raw/events/online_chess_events.csv")
    t = t.merge(e[["event", "type"]], on="event")
    short = {"World Championship Carlsen-Nepomniachtchi": "World Champ. Carlsen–Nepo", "World Championship Ding-Gukesh": "World Champ. Ding–Gukesh",
             "World Championship Ding-Nepomniachtchi": "World Champ. Ding–Nepo", "Mogul Chessboxing Championship (Ludwig)": "Ludwig's Chessboxing*",
             "Magnus Carlsen Invitational": "Carlsen Invitational", "The Queen's Gambit released": "Queen's Gambit release"}
    short.update({"Candidates Tournament 2024 (Toronto)": "Candidates 2024", "Candidates Tournament 2026 (Cyprus)": "Candidates 2026"})
    labels = [f"{short.get(n, n)}  ({pd.Timestamp(d):%b %Y})" for n, d in zip(t["event"], t["start"])]
    fig, ax = frame("Title fights and streamer events move Twitch most",
                    "Twitch Chess viewers during each event vs the 4 weeks before (average day vs median day)",
                    "TwitchTracker daily averages (Chess category); event dates from Chess.com, FIDE, Wikipedia. "
                    "*Streamed on YouTube, so it barely shows on Twitch.")
    hbars(ax, labels, ((t["lift_avg"] - 1) * 100).tolist(), WATCHING,
          highlight=[l for l, ty in zip(labels, t["type"]) if ty == "streamer/celebrity"])
    from style import RIGHT, LABEL, PX, TEXT
    pos = ax.get_position()
    ax.set_position([0.36, pos.y0, RIGHT - 0.36, pos.height])
    for i, (name, color) in enumerate((("Streamer / celebrity event", WATCHING), ("Elite chess or other", CONTEXT))):
        ax.scatter([0.30 + i * 0.42], [1.05], s=(28 * PX) ** 2, marker="s", color=color, transform=ax.transAxes, clip_on=False)
        ax.text(0.32 + i * 0.42, 1.05, name, transform=ax.transAxes, va="center", fontsize=LABEL * PX * 0.75, color=TEXT)
    axis_labels(ax, "Change in daily viewers vs the 4 weeks before", None)
    return save(fig, "21_event_lift")


def event_timeline():
    """Twitch Chess daily viewers 2020-2026 with the big online and elite events marked at their peak day."""
    import matplotlib.dates as mdates
    from style import LABEL, PX, TEXT, TEXT_2, BASELINE
    root = Path(__file__).resolve().parents[1]
    v = pd.read_csv(root / "data/raw/twitch/twitchtracker_chess_daily.csv", parse_dates=["date"]).set_index("date")["avg_viewers"]
    v = v["2020-01-01":]
    t = pd.read_csv(DATA / "twitch_event_lift.csv", parse_dates=["peak_day"])
    short = {"Magnus Carlsen Invitational": "Carlsen Invitational", "FIDE Online Olympiad": "Online Olympiad",
             "The Queen's Gambit released": "Queen's Gambit", "World Championship Carlsen-Nepomniachtchi": "World Ch. 2021",
             "Mogul Chessboxing Championship (Ludwig)": "Chessboxing (on YouTube)", "World Championship Ding-Nepomniachtchi": "World Ch. 2023",
             "World Championship Ding-Gukesh": "World Ch. 2024"}
    short.update({"Candidates Tournament 2024 (Toronto)": "Candidates 2024", "Candidates Tournament 2026 (Cyprus)": "Candidates 2026"})
    # label position (date, viewers, alignment), set by hand so labels and leader lines don't collide
    vert = {"Magnus Carlsen Invitational": 0, "PogChamps 1": 0, "FIDE Online Olympiad": -8, "PogChamps 2": 8,
            "The Queen's Gambit released": 0}  # x nudge in points
    # (label date, label height, alignment, elbow): elbow leaders run across, then straight down to the dot
    pos = {"Magnus Carlsen Invitational": ("2020-01-20", 32e3, "left", True), "PogChamps 1": ("2020-01-20", 38e3, "left", True),
           "FIDE Online Olympiad": ("2020-01-20", 44e3, "left", True), "PogChamps 2": ("2020-01-20", 50e3, "left", True),
           "The Queen's Gambit released": ("2020-01-20", 56e3, "left", True), "BlockChamps": ("2020-12-01", 64e3, "right", True),
           "PogChamps 3": ("2021-03-20", 64e3, "left", True), "PogChamps 4": ("2021-08-01", 30e3, "center", False),
           "World Championship Carlsen-Nepomniachtchi": ("2022-01-15", 58e3, "left", False),
           "Mogul Chessboxing Championship (Ludwig)": ("2022-09-01", 30e3, "center", False),
           "World Championship Ding-Nepomniachtchi": ("2023-04-20", 36e3, "center", False), "PogChamps 5": ("2023-10-15", 22e3, "center", False),
           "Candidates Tournament 2024 (Toronto)": ("2024-03-01", 30e3, "center", False), "World Championship Ding-Gukesh": ("2024-11-01", 25e3, "center", False),
           "PogChamps 6": ("2025-07-15", 19e3, "center", False), "Candidates Tournament 2026 (Cyprus)": ("2026-04-10", 44e3, "center", False)}
    fig, ax = frame("The big moments for chess on Twitch",
                    "Twitch Chess category, average viewers per day (thin) and 7-day average (thick), with major events",
                    "TwitchTracker daily averages (Chess category). Event dates: Chess.com, FIDE, Wikipedia. "
                    "Dots mark each event's biggest day.")
    ax.plot(v.index, v.values, color=CONTEXT, linewidth=1.5 * PX, zorder=2)
    line(ax, v.index, v.rolling(7, center=True, min_periods=4).mean().values, WATCHING, end=False)
    for _, r in t.iterrows():
        x, y = r["peak_day"], v.get(r["peak_day"])
        ax.scatter([x], [y], s=(16 * PX) ** 2, color=TEXT, edgecolor=SURFACE, linewidth=3 * PX, zorder=6)
        if r["event"] in vert:  # 2020 cluster: vertical label standing on the dot
            ax.annotate(short.get(r["event"], r["event"]), (x, y), xytext=(vert[r["event"]], 10), textcoords="offset points",
                        rotation=90, ha="center", va="bottom", fontsize=LABEL * PX * 0.62, color=TEXT)
            continue
        lx, ly, ha, elbow = pos[r["event"]]
        arrow = dict(arrowstyle="-", color=TEXT_2, linewidth=1.2 * PX, shrinkA=4, shrinkB=6)
        if elbow:
            arrow.update(connectionstyle="angle,angleA=0,angleB=90,rad=0", relpos=(1, 0.5) if ha == "left" else (0, 0.5))
        ax.annotate(short.get(r["event"], r["event"]), (x, y), xytext=(pd.Timestamp(lx), ly), textcoords="data",
                    ha="right" if (elbow and ha == "right") else ha, va="center", fontsize=LABEL * PX * 0.68, color=TEXT,
                    arrowprops=arrow)
    ax.set_xlim(v.index[0], v.index[-1])
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    y_compact(ax, 70e3)
    axis_labels(ax, "Date", "Average viewers per day")
    return save(fig, "22_event_timeline")



def before_after_countries():
    """Active FIDE players per federation: 2019, the 2021 low, 2025, in players. Return rate as a text note."""
    from style import LABEL, PX, TEXT, TICK, TEXT_2, SURFACE, BASELINE, RING
    f = pd.read_csv(DATA / "fide_active_by_fed.csv", index_col=0)
    r = pd.read_csv(DATA / "fide_return_by_fed.csv", index_col=0)
    # list year N holds activity in year N-1
    top = f.sort_values("2026", ascending=False).head(12).iloc[::-1]
    names = {"ESP": "Spain", "IND": "India", "FRA": "France", "GER": "Germany", "RUS": "Russia*", "ITA": "Italy",
             "POL": "Poland", "CZE": "Czechia", "USA": "United States", "NED": "Netherlands", "IRI": "Iran", "TUR": "Turkey"}
    fig, ax = frame("Before and after, country by country",
                    "Active FIDE-rated players in 2019, 2021 and 2025 (12 largest federations)",
                    "FIDE standard rating lists. Active = rated result that year. Came back = share of 2018–19 players "
                    "rated again by 2025. *Russia: sanctions from 2022.")
    ys = range(len(top))
    for y, (fed, row) in zip(ys, top.iterrows()):
        v19, v21, v25 = row["2020"], row["2022"], row["2026"]
        ax.plot([min(v19, v21, v25), max(v19, v21, v25)], [y, y], color=BASELINE, lw=3, zorder=2, solid_capstyle="round")
        ax.scatter([v19], [y], s=(16 * PX) ** 2 * 4, color=CONTEXT, zorder=3, edgecolor=SURFACE, linewidth=RING * PX * 2)
        ax.scatter([v21], [y], s=(22 * PX) ** 2 * 4, facecolor="none", edgecolor=TEXT_2, linewidth=2.2, zorder=6)
        ax.scatter([v25], [y], s=(16 * PX) ** 2 * 4, color=IN_PERSON, zorder=5, edgecolor=SURFACE, linewidth=RING * PX * 2)
        ax.text(1.02, y, f"{r.loc[fed, 'back_by_2025']:.0f}%", transform=ax.get_yaxis_transform(), va="center",
                fontsize=(TICK - 4) * PX, color=TEXT)
    ax.text(1.02, len(top) - 0.3, "Came back", transform=ax.get_yaxis_transform(), va="bottom",
            fontsize=(TICK - 8) * PX, color=TEXT_2)
    ax.set_yticks(list(ys), [names.get(c, c) for c in top.index], fontsize=(TICK - 4) * PX)
    ax.set_ylim(-0.6, len(top) - 0.4)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(0, 20000)
    ax.set_xticks([0, 5000, 10000, 15000, 20000])
    ax.xaxis.set_major_formatter(lambda v, _: compact(v))
    for i, (lab, kw) in enumerate((("2019", dict(color=CONTEXT)), ("2021", dict(facecolor=SURFACE, edgecolor=TEXT_2, linewidth=2.2)),
                                   ("2025", dict(color=IN_PERSON)))):
        x0 = 0.56 + i * 0.13
        ax.scatter([x0], [1.06], s=(14 * PX) ** 2 * 4, transform=ax.transAxes, clip_on=False, **kw)
        ax.text(x0 + 0.017, 1.06, lab, transform=ax.transAxes, va="center", fontsize=LABEL * PX * 0.85, color=TEXT)
    axis_labels(ax, "Active players", "Federation")
    return save(fig, "23_before_after_countries")

if __name__ == "__main__":
    for f in (lichess_games, fide_active, fide_new_players, fide_formats, fide_ages, fide_countries,
              lichess_variants, lichess_time_controls, chesscom_games, fide_age_groups, fide_first_year,
              google_trends, twitch_chess, youtube_search, twitch_weekday,
              flash_vs_growth, boom_daily, reopening, fide_active_world,
              fide_age_histogram, event_lift, event_timeline, before_after_countries):
        print(f())
