"""Checks on 'who came back' (players active in 2018-19, active again 2021-2025), by federation.

1. Age-adjusted: each federation's expected return given its age mix and the world's age-specific
   return rates; actual minus expected = how much is country, not just a young pool.
2. Lockdown length: days in 2020-2022 when public events had to be cancelled (OxCGRT C3M = 2) or
   gatherings were capped at 100 or fewer (C4M >= 3). OxCGRT: github.com/OxCGRT/covid-policy-dataset.
Writes data/processed/fide_return_checks.csv.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from fide_lists import read_list

ROOT = Path(__file__).resolve().parents[1]
IOC_TO_ISO = {"GER": "DEU", "NED": "NLD", "SUI": "CHE", "DEN": "DNK", "CRO": "HRV", "POR": "PRT", "GRE": "GRC",
              "BUL": "BGR", "SLO": "SVN", "MAS": "MYS", "INA": "IDN", "IRI": "IRN", "PHI": "PHL", "RSA": "ZAF",
              "CHI": "CHL", "URU": "URY", "PAR": "PRY", "LAT": "LVA", "MGL": "MNG", "VIE": "VNM", "SRI": "LKA",
              "BAN": "BGD", "NEP": "NPL", "MYA": "MMR", "ALG": "DZA", "ANG": "AGO", "ZIM": "ZWE", "ZAM": "ZMB",
              "NGR": "NGA", "UAE": "ARE", "KSA": "SAU", "KUW": "KWT", "LIB": "LBN", "ENG": "GBR", "SCO": "GBR",
              "WLS": "GBR", "CRC": "CRI", "GUA": "GTM", "ESA": "SLV", "HON": "HND", "PUR": "PRI", "TPE": "TWN",
              "BOT": "BWA", "MAD": "MDG", "TAN": "TZA", "HAI": "HTI", "LBA": "LBY", "SUD": "SDN", "BRU": "BRN"}
BANDS = [0, 12, 18, 30, 50, 65, 200]


def cohort() -> pd.DataFrame:
    lists = {y - 1: read_list(y) for y in (2019, 2020, 2022, 2023, 2024, 2025, 2026)}
    act = {y: set(d.id[d.active]) for y, d in lists.items()}
    pre = pd.concat([lists[2019][lists[2019].active], lists[2018][lists[2018].active]]).drop_duplicates("id")
    pre["back"] = pre.id.isin(set().union(*[act[y] for y in range(2021, 2026)]))
    pre["band"] = pd.cut(pre.age, BANDS, right=False).astype(str)
    return pre


def lockdown_days() -> pd.Series:
    o = pd.read_csv(ROOT / "data/raw/oxcgrt/oxcgrt_compact.csv",
                    usecols=["CountryCode", "Jurisdiction", "Date", "C3M_Cancel public events",
                             "C4M_Restrictions on gatherings"], low_memory=False)
    o = o[(o.Jurisdiction == "NAT_TOTAL") & (o.Date >= 20200101) & (o.Date <= 20221231)]
    shut = (o["C3M_Cancel public events"] >= 2) | (o["C4M_Restrictions on gatherings"] >= 3)
    return shut.groupby(o.CountryCode).sum().rename("lockdown_days")


def main() -> None:
    pre = cohort()
    world_by_band = pre.groupby("band").back.mean()
    pre["expected"] = pre.band.map(world_by_band)
    t = pre.groupby("fed").agg(players=("id", "size"), back=("back", "mean"), expected=("expected", "mean"),
                               median_age=("age", "median"))
    t["vs_expected"] = t.back - t.expected
    t[["back", "expected", "vs_expected"]] *= 100
    t["iso3"] = [IOC_TO_ISO.get(f, f) for f in t.index]
    t = t.join(lockdown_days(), on="iso3")
    t = t[t.players >= 500].round(1).sort_values("back")
    t.to_csv(ROOT / "data/processed/fide_return_checks.csv")
    print(t.to_string())
    m = t.dropna(subset=["lockdown_days"])
    w = m.players
    print(f"\n{len(m)} federations matched to OxCGRT")
    print("correlation, lockdown days vs return %:", round(m.lockdown_days.corr(m.back), 2))
    print("correlation, lockdown days vs return % above/below age-expected:", round(m.lockdown_days.corr(m.vs_expected), 2))
    for lo, hi in ((0, 400), (400, 600), (600, 1100)):
        g = m[(m.lockdown_days >= lo) & (m.lockdown_days < hi)]
        print(f"  {lo}-{hi} days: {len(g)} feds, return {(g.back * g.players).sum() / g.players.sum():.1f}%, "
              f"vs age-expected {(g.vs_expected * g.players).sum() / g.players.sum():+.1f}")


if __name__ == "__main__":
    main()
