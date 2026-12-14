"""FIDE monthly rating lists, Jan 2019 - Dec 2023 activity: who played rated over-the-board chess each month.

Source: https://ratings.fide.com/download/{kind}_{mon}{yy}frl.zip, kind = standard | rapid | blitz.
Monthly lists live in data/raw/fide/monthly/; the January lists are the yearly ones in data/raw/fide/.

Definition (from FIDE's own column, nothing modelled):
- The "Gms" column on the list published for month m+1 is the number of rated games added for that
  player in rating period m. So the Apr 2020 list tells us what was rated in March 2020.
- "played" = Gms > 0. A quarter's players = unique IDs with Gms > 0 in any of its three months
  (union, not a sum, so nobody is counted twice).
- Caveat: Gms counts games by the period they were RATED, not played. Late-reported tournaments land
  a month or two later. That smears spikes slightly; it does not invent or remove games.

Writes data/processed/fide_monthly.csv (one row per list kind x activity month) and
fide_quarterly_by_age.csv, fide_quarterly_by_fed.csv (standard list, players who played).
"""
from __future__ import annotations

import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/fide"
OUT = ROOT / "data/processed"
MONS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
AGE_BINS = [0, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 200]
AGE_LABELS = ["under 10"] + [f"{a}-{b - 1}" for a, b in zip(AGE_BINS[1:-2], AGE_BINS[2:-1])] + ["65+"]


def list_path(kind: str, y: int, m: int) -> Path:
    name = f"{kind}_{MONS[m - 1]}{y % 100:02d}frl.zip"
    return RAW / name if m == 1 else RAW / "monthly" / name


def read(kind: str, y: int, m: int) -> pd.DataFrame:
    with zipfile.ZipFile(list_path(kind, y, m)) as z:
        lines = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    header = lines[0]
    cols = {"id": "ID Number", "fed": "Fed", "games": "Gms", "bday": "B-day", "flag": "Flag"}
    # Slice each field from its header to the start of the NEXT header in the file (any column, e.g. the
    # K column after Gms), so neighbouring values never run together. Fields are left-aligned (checked).
    import re
    all_starts = [m.start() for m in re.finditer(r"\S+", header) if m.group() != "Number"]
    starts = {k: header.index(v) for k, v in cols.items()}
    nxt = {k: next((x for x in all_starts if x > a), None) for k, a in starts.items()}
    rows = [{k: line[starts[k]:nxt[k]].strip() for k in cols} for line in lines[1:] if line.strip()]
    df = pd.DataFrame(rows)
    df["id"] = df["id"].str.split().str[0]
    df["games"] = pd.to_numeric(df["games"], errors="coerce").fillna(0).astype(int)
    df["bday"] = pd.to_numeric(df["bday"], errors="coerce").where(lambda s: s > 1900)
    return df


def activity_month(y: int, m: int) -> tuple[int, int]:
    """The list for (y, m) reports games rated in the month before."""
    return (y - 1, 12) if m == 1 else (y, m - 1)


def main() -> None:
    monthly, by_age, by_fed = [], {}, {}
    quarter_parts: dict[str, list[pd.DataFrame]] = {}
    for y in range(2019, 2025):
        for m in range(1, 13):
            if (y, m) < (2019, 2) or (y, m) > (2024, 1):
                continue
            ay, am = activity_month(y, m)
            q = f"{ay} Q{(am - 1) // 3 + 1}"
            for kind in ("standard", "rapid", "blitz"):
                p = list_path(kind, y, m)
                if not p.exists():
                    print("missing", p.name)
                    continue
                d = read(kind, y, m)
                played = d[d["games"] > 0]
                monthly.append({"list": kind, "month": f"{ay}-{am:02d}", "quarter": q, "rated": len(d),
                                "players_who_played": len(played), "games_rated": int(played["games"].sum())})
                if kind == "standard":
                    quarter_parts.setdefault(q, []).append(played[["id", "fed", "bday"]].assign(year=ay))
            print(f"{ay}-{am:02d} done")
    out = pd.DataFrame(monthly)
    OUT.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT / "fide_monthly.csv", index=False)

    age_rows, fed_rows = [], []
    for q, parts in quarter_parts.items():
        qd = pd.concat(parts).drop_duplicates("id", keep="last")
        qd["age"] = qd["year"] - qd["bday"]
        band = pd.cut(qd["age"], AGE_BINS, right=False, labels=AGE_LABELS)
        for lab, n in band.value_counts().items():
            age_rows.append({"quarter": q, "age_band": lab, "players": int(n)})
        age_rows.append({"quarter": q, "age_band": "unknown", "players": int(band.isna().sum())})
        for fed, n in qd["fed"].value_counts().items():
            fed_rows.append({"quarter": q, "fed": fed, "players": int(n)})
    pd.DataFrame(age_rows).sort_values(["quarter", "age_band"]).to_csv(OUT / "fide_quarterly_by_age.csv", index=False)
    pd.DataFrame(fed_rows).sort_values(["quarter", "players"], ascending=[True, False]).to_csv(
        OUT / "fide_quarterly_by_fed.csv", index=False)


if __name__ == "__main__":
    main()
