"""Turn data/raw/chesscom_wayback.csv into clean monthly series with definition segments.

Chess.com's homepage counters changed meaning over time, so each value gets a `segment`:
  A  2017-02 .. 2019-12  "Games Today" / "Players Online" (old homepage layout)
  B  2020-10 .. 2023-10  "Games Today" / "Playing Now"
  C  2023-11 ..          same labels, but both counters stepped overnight between 2023-10-29 and
                         2023-11-01 (games +25%, playing now -50%), checked with daily snapshots:
                         a counting change, not real activity. Never join B and C.
Jan-Sep 2020 the homepage showed only the member count. Zero values (site errors) are dropped.
Values are snapshots, mostly captured ~00:00-02:00 UTC, so "games today" is a partial-day count.

Writes data/processed/chesscom_counters.csv.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def segment(month: str) -> str:
    if month < "2020-01":
        return "A"
    if month < "2023-11":
        return "B"
    return "C"


def main() -> None:
    d = pd.read_csv(ROOT / "data/raw/chesscom_wayback.csv", dtype={"timestamp": str})
    d = d[d["value"] > 0]
    d["month"] = d["timestamp"].str[:4] + "-" + d["timestamp"].str[4:6]
    d["label"] = d["label"].replace({"players online": "playing now"})
    w = d.pivot_table(index=["month", "timestamp"], columns="label", values="value", aggfunc="max").reset_index()
    w["segment"] = w["month"].map(segment)
    w.loc[w["segment"] == "A", "playing_now_note"] = "labelled 'Players Online'"
    w.to_csv(ROOT / "data/processed/chesscom_counters.csv", index=False)
    print(w.groupby("segment")[["games today", "members", "playing now"]].agg(["min", "max", "count"]))


if __name__ == "__main__":
    main()
