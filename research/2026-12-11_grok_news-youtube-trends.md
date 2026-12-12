# Research notes — news / YouTube / Trends (2026-12-11, Grok)

Branch: `grok/news-youtube-trends`  
Scope: open questions **5/10** (Twitch/YouTube), **8** (Google Trends monthly), digital media for QG/boom headlines, plus **chess moments timeline**.

## What was collected

### Google Trends (monthly) — hand off; do not extend to daily
- `data/raw/google_trends/chess_worldwide_2015_2026.csv` — query `chess`, geo worldwide, 2015-01 → 2026-12, 0–100 relative.
- `data/raw/google_trends/queens_gambit_worldwide_2015_2026.csv` — query `queen's gambit`, own scale; peak 100 in Nov 2020.
- Processed copies under `data/processed/google_trends_*_monthly.csv`.
- **Not done here (by design / rate limits):** US monthly (HTTP 429); multi-term chess.com/lichess compare (429). **Daily Oct 2020–Jun 2021 and weekday/Titled Tuesday cycle = Claude’s lane — do not duplicate.**

### Twitch / YouTube (spectator)
- Published StreamElements figures via A054–A056: Feb 2020 ~1M hours → Feb 2021 ~21M hours (Chess category).
- SullyGnome page maxima (A065): 22,069,662 hours / 370,111 peak viewers / 32,890 avg viewers in Feb 2021.
- Streams Charts (search index): all-time peak 370.1K on **2021-02-15** (PogChamps 3 window).
- YouTube: GothamChess 4.29M subs, >1B views, 300M views claimed Jan 2023 (A059); ~400k subs in Jan 2023 (A060).
- Botez 61k→581k Twitch (A058); Hikaru >10× Twitch followers by Mar 2021 (A062).
- **Gap:** Cloudflare blocked headless capture of live SullyGnome / full monthly CSV. Needs a real browser pass.

### Digital media
- Added **A051–A065** (15 articles) with verbatim quotes.
- Added **M0051–M0070** (20 media rows): **13 with screenshots** (M0051–M0063), **7 VISUAL NEEDED** (M0064–M0070) where Cloudflare/Wayback headless failed.
- Themes: QG Netflix record + retail boom; Twitch 21M hours; Botez growth; Chess.com App Store #1 / third wave; lasting-culture Guardian pieces (text only until visuals landed).

### Findings
- **F13** SOLID — Google Trends monthly chess (+ QG companion series).
- **F14** USE WITH CARE — two-track spectator finding: Twitch flash (PogChamps 3 peak) vs durable search/YouTube/Chess.com/OTB youth.

### Timeline
- `research/chess_moments_timeline.md` + `.csv` — through-line *flash on Twitch, lasting growth elsewhere*; Feb 2021 PogChamps 3 marked as viewing peak.

## Contradictions / care vs existing findings
- F14’s “~90% Twitch drop” is an order-of-magnitude reading from peak vs recent tracker snapshots, not a checked monthly series — keep the caveat on screen.
- Do **not** let QG interest headlines overwrite **F09** (no change in rated female entrant share).
- Jan 2023 Trends (58) > Nov 2020 (38) on the worldwide chess index — supports F02’s “second boom without lockdown/TV,” not a QG-only story.
- BBC 16.5% women claim remains Dropped.

## Checker
Run `python3 src/check_registers.py` after commit prep.


## Update — TwitchTracker browser capture (same day)

Playwright against live `https://twitchtracker.com/games/743` succeeded (Streams Charts still Cloudflare 403).

Exported:
- `data/raw/twitch/twitchtracker_chess_by_day.csv` (avg_viewers, avg_channels, peak_viewers, peak_channels)
- `data/raw/twitch/twitchtracker_chess_by_month.csv` (+ hours_watched)
- `data/raw/twitch/chess_daily_2021_jan_mar.csv`, `chess_daily_2022_oct.csv`
- `data/raw/twitch/twitchtracker_chess_month_table.json`

Screenshots M0071–M0078. Peak **370,111 on 2021-02-15**. Feb 2021 hours **21.97M** → Oct 2022 **4.80M** (−78%). Recent months ~1.5–3.2M hours ≈ 85–93% below peak (supports “~90% down” as ballpark).

No further pytrends work (Claude owns daily Trends).
