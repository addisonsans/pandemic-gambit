"""F10: first-year FIDE players by year, split by how long a federation's country was locked down.
First-year = first appearance on a January standard list (ids seen since 2005). Federation read from the
2013+ fixed-width lists. Lockdown days from data/processed/fide_return_checks.csv (OxCGRT, 2020-22).
Writes data/processed/fide_first_year_by_lockdown.csv (players and index 2019 = 100 per group).
"""
import zipfile
from pathlib import Path

import pandas as pd

from fide_baseline import RAW, load

ROOT = Path(__file__).resolve().parents[1]


def feds(year: int) -> pd.Series:
    with zipfile.ZipFile(RAW / f"standard_jan{year % 100:02d}frl.zip") as z:
        lines = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    lo = lines[0].lower()
    f0 = lo.index("fed")
    return pd.Series({l.split()[0]: l[f0:f0 + 3] for l in lines[1:] if l.strip()})


def main() -> pd.DataFrame:
    lock = pd.read_csv(ROOT / "data/processed/fide_return_checks.csv").dropna(subset=["lockdown_days"])
    group = pd.Series(lock.lockdown_days.ge(600).map({False: "Under 600 days", True: "600+ days"}).values,
                      index=lock.fed)
    seen: set[str] = set()
    rows = []
    for y in range(2005, 2026):
        seen |= set(load(y).index)
        if y < 2016:
            continue
        nxt = load(y + 1)
        new = nxt.index[~nxt.index.isin(seen)]
        f = feds(y + 1).reindex(new).map(group).dropna()
        for g, n in f.value_counts().items():
            rows.append({"year": y, "group": g, "players": n})
    t = pd.DataFrame(rows)
    t["index_2019"] = t.players / t.group.map(t[t.year == 2019].set_index("group").players) * 100
    t.round(1).to_csv(ROOT / "data/processed/fide_first_year_by_lockdown.csv", index=False)
    return t


if __name__ == "__main__":
    print(main().pivot(index="year", columns="group", values="index_2019").round(0))
