"""Share of Lichess rated games by time control (bullet / blitz / rapid / classical / correspondence).

The monthly game files are 30+ GB, so this streams only the first SAMPLE_MB of each sampled month
(games are in time order, so that's roughly the first day or so) and reads the TimeControl header.
Classified with Lichess's own rule: estimated duration = base + 40 * increment (seconds).
Applied the same way to every year, even before Lichess had a "rapid" category (added 2018),
so years are comparable.

Writes data/processed/lichess_time_controls.csv.
"""
from __future__ import annotations

import io
import re
import urllib.request
from collections import Counter
from pathlib import Path

import pandas as pd
import zstandard

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_MB = 40
MONTHS = [f"{y}-{m}" for y in range(2015, 2027) for m in ("01", "07") if f"{y}-{m}" <= "2026-11"]
TC = re.compile(rb'\[TimeControl "([^"]+)"\]')


def category(tc: bytes) -> str:
    if tc == b"-":
        return "correspondence"
    try:
        base, inc = (int(x) for x in tc.split(b"+"))
    except ValueError:
        return "unknown"
    t = base + 40 * inc
    if t < 30:
        return "ultrabullet"
    if t < 180:
        return "bullet"
    if t < 480:
        return "blitz"
    if t < 1500:
        return "rapid"
    return "classical"


def sample(month: str) -> Counter:
    url = f"https://database.lichess.org/standard/lichess_db_standard_rated_{month}.pgn.zst"
    req = urllib.request.Request(url, headers={"Range": f"bytes=0-{SAMPLE_MB * 2**20 - 1}"})
    data = urllib.request.urlopen(req, timeout=300).read()
    reader = zstandard.ZstdDecompressor().stream_reader(io.BytesIO(data), read_across_frames=True)
    text = bytearray()
    try:
        while chunk := reader.read(2**24):
            text += chunk
    except zstandard.ZstdError:
        pass  # the sample cuts off mid-frame; keep what decoded
    return Counter(category(m) for m in TC.findall(bytes(text)))


def main() -> None:
    rows = []
    for month in MONTHS:
        c = sample(month)
        n = sum(c.values())
        rows += [{"month": month, "time_control": k, "games_in_sample": v, "share": v / n} for k, v in c.items()]
        print(month, n, {k: round(v / n, 3) for k, v in sorted(c.items())}, flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "data/processed/lichess_time_controls.csv", index=False)


if __name__ == "__main__":
    main()
