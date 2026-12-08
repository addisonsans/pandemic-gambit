"""Monthly rated standard games on Lichess, from the official database index.

Source: https://database.lichess.org/standard/counts.txt (one line per monthly PGN dump).
Counts are rated standard-variant games only: not players, not casual games, not variants.
Writes data/raw/lichess_counts.txt (as downloaded) and data/processed/lichess_monthly_games.csv.
"""
from __future__ import annotations

import csv
import re
import urllib.request
from pathlib import Path

URL = "https://database.lichess.org/standard/counts.txt"
ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    raw = urllib.request.urlopen(URL, timeout=60).read().decode()
    (ROOT / "data/raw/lichess_counts.txt").write_text(raw)
    rows = []
    for line in raw.splitlines():
        m = re.search(r"(\d{4}-\d{2})\.pgn\.zst\s+(\d+)", line)
        if m:
            rows.append((m.group(1), int(m.group(2))))
    rows.sort()
    with open(ROOT / "data/processed/lichess_monthly_games.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "rated_standard_games"])
        w.writerows(rows)
    print(f"{len(rows)} months, {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
