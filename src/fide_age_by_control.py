"""Active players by age, per time control (standard / rapid / blitz), from the FIDE January lists.

Question: are young players the ones driving the rise of rapid and blitz?
Active = no 'i' flag (rated game in the previous 12 months); age = activity year minus birth year.
Writes data/processed/fide_active_age_by_control.csv (list, activity_year, age_band, active).
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fide_lists import OUT, YEARS, read_list  # noqa: E402

BANDS = [0, 18, 30, 50, 200]
LABELS = ["under 18", "18-29", "30-49", "50+"]


def main() -> None:
    rows = []
    for kind in ("standard", "rapid", "blitz"):
        for y in YEARS:
            d = read_list(y, kind)
            a = d[d["active"]]
            band = pd.cut(a["age"], BANDS, right=False, labels=LABELS)
            for lab, n in band.value_counts().items():
                rows.append({"list": kind, "activity_year": y - 1, "age_band": lab, "active": int(n)})
            rows.append({"list": kind, "activity_year": y - 1, "age_band": "unknown", "active": int(band.isna().sum())})
            print(kind, y - 1)
    pd.DataFrame(rows).to_csv(OUT / "fide_active_age_by_control.csv", index=False)


if __name__ == "__main__":
    main()
