"""Weekly cycle of Twitch chess viewing.
Input: data/raw/twitch/twitchtracker_chess_daily.csv (TwitchTracker daily average viewers/channels, game 743,
read from the page's chart in the browser on 2026-12-11).
Each day is divided by the average of its own Mon-Sun week (only full weeks), then the median per weekday per era.
Writes data/processed/twitch_weekday.csv (index 100 = average day of that week).
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ERAS = {"2019": ("2019-01-01", "2019-12-31"), "Boom (Oct 2020-Jun 2021)": ("2020-10-01", "2021-06-30"),
        "Jul 2021-2022": ("2021-07-01", "2022-12-31"), "2023-24": ("2023-01-01", "2024-12-31"),
        "2025-26": ("2025-01-01", "2026-12-31")}
ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def main() -> pd.DataFrame:
    d = pd.read_csv(ROOT / "data/raw/twitch/twitchtracker_chess_daily.csv", parse_dates=["date"]).set_index("date")
    v = d["avg_viewers"]
    g = v.groupby(v.index.to_period("W-SUN"))
    idx = (v / g.transform("mean") * 100)[g.transform("size") == 7]
    out = pd.DataFrame({k: idx[a:b].groupby(idx[a:b].index.day_name()).median().reindex(ORDER)
                        for k, (a, b) in ERAS.items()}).T.round(1)
    out.index.name = "era"
    out.to_csv(ROOT / "data/processed/twitch_weekday.csv")
    return out


if __name__ == "__main__":
    print(main())
