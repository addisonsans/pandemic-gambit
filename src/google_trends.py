"""Google Trends: search interest in chess, 2015-01 to 2026-11 (monthly, worldwide).

Google Trends values are relative (0-100, 100 = the peak month in the request), not search counts.
Series pulled in one request share a scale; series from different requests don't.

Writes data/raw/google_trends/:
  chess_topic_world.csv      Chess (topic /m/01lb5: all languages), worldwide
  sites_world.csv            chess.com vs lichess vs chess24 (search terms), one shared scale
  chess_topic_by_country_<year>.csv  interest by country for 2019 and 2025
"""
from __future__ import annotations

import time
from pathlib import Path

from pytrends.request import TrendReq

OUT = Path(__file__).resolve().parents[1] / "data/raw/google_trends"
TF = "2015-01-01 2026-11-30"
CHESS = "/m/01lb5"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    p = TrendReq(hl="en-US", tz=0, timeout=(10, 30))
    p.build_payload([CHESS], timeframe=TF)
    p.interest_over_time().drop(columns="isPartial").rename(columns={CHESS: "chess_topic"}).to_csv(OUT / "chess_topic_world.csv")
    time.sleep(5)
    p.build_payload(["chess.com", "lichess", "chess24"], timeframe=TF)
    p.interest_over_time().drop(columns="isPartial").to_csv(OUT / "sites_world.csv")
    for year in (2019, 2025):
        time.sleep(5)
        p.build_payload([CHESS], timeframe=f"{year}-01-01 {year}-12-31")
        r = p.interest_by_region(resolution="COUNTRY", inc_low_vol=False).rename(columns={CHESS: "chess_topic"})
        r[r.chess_topic > 0].sort_values("chess_topic", ascending=False).to_csv(OUT / f"chess_topic_by_country_{year}.csv")


if __name__ == "__main__":
    main()
