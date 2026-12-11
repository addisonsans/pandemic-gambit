"""FIDE standard rating lists, January of each year: how many people play rated in-person chess.

Source: https://ratings.fide.com/download/standard_janYYfrl.zip (fixed-width text, one row per
rated player). Download them into data/raw/fide/ first (see README in that folder or run with --download).

Definitions (FIDE's, not ours):
- "rated"  = on the list at all (has ever earned a standard rating and isn't removed).
- "active" = no 'i' in the Flag column, i.e. played at least one rated standard game in the
             previous 12 months. So the Jan 2021 list reflects play during 2020.
- "new"    = FIDE ID not on the previous January list: earned a first standard rating that year.

Writes data/processed/fide_summary.csv, fide_active_by_fed.csv, fide_active_by_age.csv,
fide_time_controls.csv (standard vs rapid vs blitz).
"""
from __future__ import annotations

import sys
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/fide"
OUT = ROOT / "data/processed"
YEARS = range(2015, 2027)
AGE_BANDS = [(0, 11, "under 12"), (12, 17, "12-17"), (18, 29, "18-29"), (30, 49, "30-49"), (50, 64, "50-64"),
             (65, 200, "65+")]


def download() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for kind in ("standard", "rapid", "blitz"):
        for y in YEARS:
            name = f"{kind}_jan{y % 100:02d}frl.zip"
            if not (RAW / name).exists():
                urllib.request.urlretrieve(f"https://ratings.fide.com/download/{name}", RAW / name)


def time_controls() -> None:
    """Active players per year on the standard, rapid and blitz lists -> fide_time_controls.csv."""
    rows = []
    for kind in ("standard", "rapid", "blitz"):
        prev = None
        for y in YEARS:
            d = read_list(y, kind)
            new = len(d[~d["id"].isin(prev)]) if prev is not None else None
            rows.append({"list": kind, "activity_year": y - 1, "rated": len(d), "active": int(d["active"].sum()),
                         "new": new})
            prev = set(d["id"])
    pd.DataFrame(rows).to_csv(OUT / "fide_time_controls.csv", index=False)


def read_list(year: int, kind: str = "standard") -> pd.DataFrame:
    with zipfile.ZipFile(RAW / f"{kind}_jan{year % 100:02d}frl.zip") as z:
        lines = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    header = lines[0]
    cols = {"id": "ID Number", "fed": "Fed", "sex": "Sex", "rating": f"JAN{year % 100:02d}", "games": "Gms",
            "bday": "B-day", "flag": "Flag"}
    starts = {k: header.index(v) for k, v in cols.items()}
    order = sorted(starts, key=starts.get)
    bounds = {k: (starts[k], starts[order[i + 1]] if i + 1 < len(order) else None) for i, k in enumerate(order)}
    rows = [{k: line[a:b].strip() for k, (a, b) in bounds.items()} for line in lines[1:] if line.strip()]
    df = pd.DataFrame(rows)
    df["id"] = df["id"].str.split().str[0]  # the ID column runs into Name; keep only the number
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df["bday"] = pd.to_numeric(df["bday"], errors="coerce").where(lambda s: s > 1900)
    df["active"] = ~df["flag"].str.contains("i", na=False)
    df["age"] = (year - 1) - df["bday"]  # age during the year the activity reflects
    df["year"] = year
    return df


def main() -> None:
    if "--download" in sys.argv:
        download()
    summary, by_fed, by_age = [], [], []
    prev_ids: set[str] | None = None
    for y in YEARS:
        d = read_list(y)
        ids = set(d["id"])
        new = d[~d["id"].isin(prev_ids)] if prev_ids is not None else d.iloc[0:0]
        a = d[d["active"]]
        summary.append({
            "list": f"{y}-01", "activity_year": y - 1, "rated": len(d), "active": len(a),
            "new": len(new) if prev_ids is not None else None,
            "new_median_age": new["age"].median() if prev_ids is not None else None,
            "new_median_rating": new["rating"].median() if prev_ids is not None else None,
            "active_median_age": a["age"].median(), "active_female_share": round((a["sex"] == "F").mean(), 3),
        })
        by_fed.append(a.groupby("fed").size().rename(y))
        band = pd.cut(a["age"], [lo - 0.5 for lo, _, _ in AGE_BANDS] + [200.5], labels=[n for *_, n in AGE_BANDS])
        by_age.append(band.value_counts().rename(y))
        prev_ids = ids
        print(f"{y}: {len(d):,} rated, {len(a):,} active")
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(summary).to_csv(OUT / "fide_summary.csv", index=False)
    pd.concat(by_fed, axis=1).fillna(0).astype(int).to_csv(OUT / "fide_active_by_fed.csv", index_label="fed")
    pd.concat(by_age, axis=1).fillna(0).astype(int).to_csv(OUT / "fide_active_by_age.csv", index_label="age_band")
    time_controls()


if __name__ == "__main__":
    main()
