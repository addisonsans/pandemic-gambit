"""Check MEDIA_REGISTER.csv and news_articles.csv for duplicate IDs, missing required fields,
bad dates and files that don't exist. Run after any agent adds rows: python3 src/check_registers.py
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CHECKS = {
    "media/MEDIA_REGISTER.csv": ("media_id", ["type", "what_it_shows", "source_url", "rights", "status", "added_by"],
                                 {"type": {"video_clip", "image", "screenshot", "audio", "gif"},
                                  "rights": {"unknown", "fair-use-candidate", "cc", "public-domain",
                                             "permission-requested", "permission-granted", "own"},
                                  "use": {"", "evidence", "b-roll", "quote"},
                                  "status": {"candidate", "shortlist", "rejected", "in-cut"}}),
    "sources/news_articles.csv": ("article_id", ["headline", "outlet", "url", "published_date"], {}),
}


def main() -> int:
    problems = []
    for rel, (key, required, allowed) in CHECKS.items():
        with open(ROOT / rel, newline="") as f:
            rows = list(csv.DictReader(f))
        seen, urls = set(), {}
        for n, r in enumerate(rows, start=2):
            where = f"{rel}:{n} ({r.get(key) or 'no id'})"
            if not r.get(key):
                problems.append(f"{where}: missing {key}")
            elif r[key] in seen:
                problems.append(f"{where}: duplicate {key}")
            seen.add(r.get(key))
            for col in required:
                if not (r.get(col) or "").strip():
                    problems.append(f"{where}: missing {col}")
            for col, ok in allowed.items():
                if (r.get(col) or "").strip() not in ok:
                    problems.append(f"{where}: {col}={r.get(col)!r} not one of {sorted(ok)}")
            for col in ("published_date", "added_date"):
                v = (r.get(col) or "").strip()
                if v and not DATE.match(v):
                    problems.append(f"{where}: {col} should be YYYY-MM-DD, got {v!r}")
            if (lf := (r.get("local_file") or "").strip()) and not (ROOT / lf).exists():
                problems.append(f"{where}: local_file {lf} not found")
            u = (r.get("source_url") or r.get("url") or "").strip()
            if u and u in urls and not r.get("timestamp_in"):
                problems.append(f"{where}: same URL as row {urls[u]} (duplicate?)")
            urls.setdefault(u, n)
        print(f"{rel}: {len(rows)} rows")
    for p in problems:
        print("  " + p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
