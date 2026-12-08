"""Long baseline (2005-2025) for "do new players stick?", using FIDE January standard lists 2005-2026.

Why a separate method: before 2015 FIDE changed the list floor (1800 in 2004, 1600 in 2005, 1400 in 2006-09,
1200 in 2010-12, 1000 from 2013) and the meaning of the inactive flag (flag counts double in 2009). So here:
- "active in year Y"  = rating on the Jan Y+1 list differs from the Jan Y list (you only move by playing
  rated games). Same rule every year, no flags. Misses players whose games netted exactly 0.
  The 2024 one-off adjustment (R + 0.4*(2000-R) for R < 2000) is undone before comparing 2024 to 2025.
- "new in year Y"     = on the Jan Y+1 list, not on any earlier list, first rating >= 1400 (above every floor
  since 2006, so entry is comparable). Pre-2024 ratings only, so the 2024 adjustment doesn't touch entry.
- "stuck"             = active in year Y+2.

Old lists (2005-2012) aren't reliably aligned with their headers, so lines are parsed with a regex.
Writes data/processed/fide_new_player_retention.csv.
"""
from __future__ import annotations

import re
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/fide"
OLD = re.compile(r"^\s*(\d+)\s+.*?\s([A-Z]{3})\s+(\d{3,4})\s+(\d{1,4})(.*)$")


def _year(tail: str, list_year: int) -> float:
    m = re.search(r"\b(19\d\d|20\d\d)\b", tail)
    if m:
        return float(m.group(1))
    m = re.search(r"\d\d\.\d\d\.(\d\d)\b", tail)
    if m:
        yy = int(m.group(1))
        return float(2000 + yy if yy <= list_year % 100 else 1900 + yy)
    return float("nan")


def load(year: int) -> pd.DataFrame:
    """id, rating, born for the Jan <year> standard list."""
    with zipfile.ZipFile(RAW / f"standard_jan{year % 100:02d}frl.zip") as z:
        lines = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    h = lines[0]
    if "ID Number" in h:  # 2013+: fixed width, aligned with header
        lo = h.lower()
        starts = {"id": 0, "rating": lo.index(f"jan{year % 100:02d}"), "gms": lo.index("gms"),
                  "born": lo.index("b-day"), "flag": lo.index("flag")}
        rows = [(l[:starts["rating"]].split()[0], l[starts["rating"]:starts["gms"]].strip(),
                 l[starts["born"]:starts["flag"]].strip()) for l in lines[1:] if l.strip()]
        df = pd.DataFrame(rows, columns=["id", "rating", "born"])
    else:
        rows = []
        for l in lines:
            m = OLD.match(l)
            if m:
                rows.append((m.group(1), m.group(3), _year(m.group(5), year)))
        df = pd.DataFrame(rows, columns=["id", "rating", "born"])
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df["born"] = pd.to_numeric(df["born"], errors="coerce").where(lambda s: s > 1900)
    return df.dropna(subset=["rating"]).drop_duplicates("id").set_index("id")


def main() -> None:
    lists = {y: load(y) for y in range(2005, 2027)}
    for y, d in lists.items():
        print(y, f"{len(d):,} rows, min {d.rating.min():.0f}, born known {d.born.notna().mean():.0%}")

    def rating_before(y: int) -> pd.Series:  # Jan y ratings on the scale of Jan y+1
        r = lists[y]["rating"]
        return r.where(r >= 2000, r + 0.4 * (2000 - r)).round() if y == 2024 else r

    active = {}
    for y in range(2005, 2026):  # activity during year y = change between Jan y and Jan y+1
        a, b = rating_before(y), lists[y + 1]["rating"]
        both = a.index.intersection(b.index)
        active[y] = set(both[(a[both] - b[both]).abs() > 1])

    seen: set[str] = set()
    rows = []
    for y in range(2005, 2026):
        seen |= set(lists[y].index)
        if y < 2006 or y + 2 > 2025:
            continue
        nxt = lists[y + 1]
        new = nxt[~nxt.index.isin(seen) & (nxt["rating"] >= 1400)]
        age = y - new["born"]
        band = pd.cut(age, [0, 18, 30, 200], labels=["under 18", "18-29", "30+"], right=False)
        stuck = new.index.isin(active[y + 2])
        for name, mask in [("all", pd.Series(True, index=new.index))] + [(b, band == b) for b in band.cat.categories]:
            n = int(mask.sum())
            rows.append({"cohort": y, "age": name, "new_players": n,
                         "active_2y_later": round(100 * stuck[mask.values].mean(), 1) if n else None})
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "data/processed/fide_new_player_retention.csv", index=False)
    print(out.pivot(index="cohort", columns="age", values="active_2y_later").to_string())
    print(out.pivot(index="cohort", columns="age", values="new_players").to_string())



def age_table() -> None:
    """Players active each year (rating changed, or first rating appeared) by single year of age, 2005-2025 -> fide_active_age_long.csv.
    Also flags which players were rated >= 1400, so the floor changes can be checked."""
    lists = {y: load(y) for y in range(2005, 2027)}
    rows = []
    for y in range(2005, 2026):
        a, b = lists[y]["rating"], lists[y + 1]["rating"]
        if y == 2024:
            a = a.where(a >= 2000, a + 0.4 * (2000 - a)).round()
        both = a.index.intersection(b.index)
        ids = both[(a[both] - b[both]).abs() > 1].union(b.index.difference(a.index))  # changed, or first rating
        d = lists[y + 1].loc[ids]
        age = (y - d["born"]).clip(upper=90)
        floor = 1640 if y >= 2024 else 1400  # old 1400 on the post-2024 scale
        g = pd.DataFrame({"age": age, "r1400": d["rating"] >= floor}).dropna()
        for (ag, hi), n in g.groupby(["age", "r1400"]).size().items():
            rows.append({"year": y, "age": int(ag), "rated_1400_plus": hi, "players": n})
        rows.append({"year": y, "age": -1, "rated_1400_plus": None, "players": int(age.isna().sum())})
    pd.DataFrame(rows).to_csv(ROOT / "data/processed/fide_active_age_long.csv", index=False)


if __name__ == "__main__":
    main()
    age_table()


def first_year() -> None:
    """First-year players per year (first ever appearance on a Jan list) by age band, plus how many sit
    at the list floor (on the post-2024 scale that's 1400, which old-rule sub-1000 players now land on).
    Writes data/processed/fide_first_year.csv."""
    lists = {y: load(y) for y in range(2005, 2027)}
    seen: set[str] = set()
    rows = []
    for y in range(2005, 2026):
        seen |= set(lists[y].index)
        nxt = lists[y + 1]
        new = nxt[~nxt.index.isin(seen)]
        age = y - new["born"]
        floor = nxt["rating"].min()
        for band, m in (("under 18", age < 18), ("18-29", (age >= 18) & (age < 30)), ("30+", age >= 30),
                        ("unknown", age.isna())):
            rows.append({"year": y, "age": band, "players": int(m.sum()),
                         "at_floor": int((m & (new["rating"] <= floor + 5)).sum())})
    pd.DataFrame(rows).to_csv(ROOT / "data/processed/fide_first_year.csv", index=False)
