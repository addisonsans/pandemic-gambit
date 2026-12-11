"""Daily Google Trends for chess (topic /m/01lb5) in 90-day windows, web and YouTube, to compare the boom era
with before and after: Sep 2019-Feb 2020, Oct 2020-Jun 2021, Jun-Nov 2026.
Daily values are 0-100 within each 90-day window (not comparable across windows); use them for shape and weekday cycles.
Writes data/raw/google_trends/daily_<window>_<web|youtube>.csv
"""
from __future__ import annotations

import time
from pathlib import Path

from pytrends.request import TrendReq

OUT = Path(__file__).resolve().parents[1] / "data/raw/google_trends"
WINDOWS = {  # <= 90 days each, so Google returns daily values
    "pre_2019q4": "2019-09-02 2019-11-30", "pre_2020q1": "2019-12-02 2020-02-29",
    "boom_2020q4": "2020-10-01 2020-12-29", "boom_2021q1": "2021-01-01 2021-03-31", "boom_2021q2": "2021-04-01 2021-06-29",
    "now_2026q3": "2026-06-01 2026-08-29", "now_2026q4": "2026-09-01 2026-11-29"}


def main() -> None:
    p = TrendReq(hl="en-US", tz=0, timeout=(10, 30))
    for name, tf in WINDOWS.items():
        for prop in ("", "youtube"):
            f = OUT / f"daily_{name}_{prop or 'web'}.csv"
            if f.exists():
                continue
            for wait in (0, 60, 180, 300):  # Google rate-limits (429); back off and retry
                time.sleep(wait)
                try:
                    p.build_payload(["/m/01lb5"], timeframe=tf, gprop=prop)
                    d = p.interest_over_time()
                    break
                except Exception as e:  # noqa: BLE001
                    print("retry", name, prop, e)
            d.drop(columns="isPartial").rename(columns={"/m/01lb5": "chess"}).to_csv(f)
            print(name, prop or "web", len(d))
            time.sleep(6)


if __name__ == "__main__":
    main()
