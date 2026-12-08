"""Chess.com homepage counters over time, from Internet Archive snapshots (one per month).

The homepage has shown different counters over the years ("members", "Games Today",
"Players Online", "Playing Now"). Labels and definitions changed, so every value is stored with the
exact label it appeared under; don't splice series with different labels without checking.

Caveat: a snapshot's "today" counts depend on the time of day it was captured (UTC timestamp kept).

Writes data/raw/chesscom_wayback.csv (one row per snapshot x counter).
"""
from __future__ import annotations

import gzip
import html
import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/chesscom_wayback.csv"
CDX = ("https://web.archive.org/cdx/search/cdx?url=chess.com&from=2015&to=2026&output=json"
       "&filter=statuscode:200&collapse=timestamp:6&fl=timestamp")
LABELS = r"(members|games today|players online|playing now|titled online)"
NUM_FIRST = re.compile(r"([\d][\d,\.]*)\s*(K|M)?\s+" + LABELS, re.I)   # "10,066,513 Games Today" (2015-16, 2020+)
LABEL_FIRST = re.compile(LABELS + r"\s+([\d][\d,\.]*)\s*(K|M)?\b", re.I)  # "Members 28,987,339" (2017-19)
PAGES = ROOT / "data/raw/chesscom_pages"   # cached snapshots (not in Git)


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "pandemic-gambit-research", "Accept-Encoding": "gzip"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            if data[:2] == b"\x1f\x8b":
                data = gzip.decompress(data)
            return data.decode("utf-8", errors="replace")
        except Exception:
            time.sleep(5 * (attempt + 1))
    return ""


def _val(num: str, unit: str) -> float:
    return float(num.replace(",", "")) * {"K": 1e3, "M": 1e6}.get(unit.upper(), 1)


def parse(page: str) -> list[tuple[str, float]]:
    """The homepage layout flipped between 'Members 28,987,339' and '10,066,513 Games Today'.
    If the label-first form finds a member count, the page uses that layout."""
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)))
    label_first = [(lab.lower(), _val(n, u)) for lab, n, u in LABEL_FIRST.findall(text)]
    if any(lab == "members" and v > 1e6 for lab, v in label_first):
        return label_first
    return [(lab.lower(), _val(n, u)) for n, u, lab in NUM_FIRST.findall(text)]


def main() -> None:
    stamps = [r[0] for r in json.loads(get(CDX))[1:]]
    rows = ["timestamp,label,value"]
    PAGES.mkdir(parents=True, exist_ok=True)
    for ts in stamps:
        cache = PAGES / f"{ts}.html"
        if not cache.exists():
            cache.write_text(get(f"https://web.archive.org/web/{ts}id_/https://www.chess.com/"))
            time.sleep(1.5)
        found = parse(cache.read_text())
        for label, v in found:
            rows.append(f"{ts},{label},{v:.0f}")
        print(ts, found, flush=True)
    OUT.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
