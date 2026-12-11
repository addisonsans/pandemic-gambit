"""Twitch Chess category (game 743): 7-day summary stats from archived TwitchTracker pages.

TwitchTracker's monthly table loads from a Cloudflare-protected endpoint that isn't archived, so this reads the
page header instead: "Avg viewers", "Avg channels", "Hours watched" over the 7 days before each snapshot.
Sparse (one point per archived snapshot), but each point is TwitchTracker's own figure.
Also appends the live 7-day summary from https://twitchtracker.com/api/games/summary/743.
Writes data/raw/twitch/twitchtracker_chess_7day.csv.
"""
from __future__ import annotations

import gzip
import html
import json
import re
import time
import urllib.request
from datetime import date
from pathlib import Path

import zstandard

OUT = Path(__file__).resolve().parents[1] / "data/raw/twitch/twitchtracker_chess_7day.csv"
CDX = ("https://web.archive.org/cdx/search/cdx?url=twitchtracker.com/games/743&output=json"
       "&filter=statuscode:200&fl=timestamp&collapse=timestamp:8")
FIELDS = {"avg_viewers": r"Avg\.? viewers", "avg_channels": r"Avg\.? channels", "hours_watched": "Hours watched"}


def get(url: str) -> str:
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pandemic-gambit-research"}),
                                 timeout=90).read()
    if raw[:4] == b"\x28\xb5\x2f\xfd":
        raw = zstandard.ZstdDecompressor().stream_reader(raw).read()
    elif raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", "replace")


def parse(page: str) -> dict:
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)))
    out = {}
    for key, label in FIELDS.items():
        m = re.search(r"([\d][\d,\.]*)\s*([KM]?)\s+" + label, text)
        if m:
            out[key] = float(m.group(1).replace(",", "")) * {"K": 1e3, "M": 1e6}.get(m.group(2), 1)
    return out


def main() -> None:
    rows = ["date,avg_viewers,avg_channels,hours_watched,source"]
    for ts in [r[0] for r in json.loads(get(CDX))[1:]]:
        try:
            v = parse(get(f"https://web.archive.org/web/{ts}id_/https://twitchtracker.com/games/743"))
        except Exception as e:  # noqa: BLE001
            print(ts, "error", e)
            continue
        print(ts, v)
        if v and (len(rows) == 1 or not rows[-1].startswith(tuple()) and
                  rows[-1].split(",")[1:4] != [str(v.get(k, "")) for k in FIELDS]):  # skip exact repeats
            rows.append(f"{ts[:4]}-{ts[4:6]}-{ts[6:8]},{v.get('avg_viewers','')},{v.get('avg_channels','')},"
                        f"{v.get('hours_watched','')},wayback {ts}")
        time.sleep(1.5)
    live = json.loads(get("https://twitchtracker.com/api/games/summary/743"))
    rows.append(f"{date.today()},{live['avg_viewers']},{live['avg_channels']},{live['hours_watched']},api live")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
