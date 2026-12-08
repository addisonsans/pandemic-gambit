# 2026-12-08 grok: news headline screenshots (q1, q2, q4, q7-q10, q12)

50 real news articles from 2020-2026, each with one screenshot in `media/screenshots/` (M0001-M0050) and one row in `sources/news_articles.csv` (A001-A050). Article IDs match media IDs by number (A007 = M0007).

How the screenshots were made
- Headless Chrome via Playwright, 1600x1000 viewport (a few taller or script-disabled; see each row's `notes`).
- 7 screenshots plus the Fox News one use the Wayback copy because the live page was paywalled (WSJ, NYT x4), blocked (Bloomberg) or blank (Fox, Protocol is defunct). Rows say so in `notes`.
- WaPo x2, CNN and Seattle Times were rendered with JavaScript disabled to avoid paywall and newsletter overlays.
- `rights` is `unknown` throughout. Credit the outlet on screen.

Limits
- Chess.com figures (members, signups) are registered accounts, not active players, and mostly company-supplied.
- Chess.com page dates are "Updated" stamps and may be later than first publication (PogChamps x2, Play Magnus, EWC).
- No independent mainstream article about Ben Finegold as a meme was found; coverage is Sporting News and TheGamer on his 2020 Twitch clash and ban.
- Author blank where not captured (NPR 2022, CNN 2023, Sporting News 2020, WIRED 2023, BBC video).
- AP News has no Wayback copy (Save Page Now returned HTTP 520).
- `local_file` uses the repo-root path (`media/screenshots/...`) because `src/check_registers.py` resolves it from the root, although `media/README.md` says "under media/".
