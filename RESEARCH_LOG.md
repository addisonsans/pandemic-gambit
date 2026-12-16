# Research log

## 2026-12-08 — First dataset: Lichess monthly games
`src/lichess_counts.py` → `data/processed/lichess_monthly_games.csv` (2013-01 to 2026-11).

Average rated standard games per month:

| Year | Games/month |
|---|---|
| 2016 | 6.5M |
| 2017 | 12.3M |
| 2018 | 22.1M |
| 2019 | 36.4M |
| 2020 | 67.8M |
| 2021 | 93.6M |
| 2022 | 91.1M |
| 2023 | 98.4M |
| 2024 | 92.8M |
| 2025 | 92.9M |

- **H01 (accelerated existing trend): supported for Lichess.** Already doubling roughly yearly before COVID.
- **H02 (two shocks): looks supported.** Feb→Apr 2020 +66%; Oct 2020→Jan 2021 +36%. The second needs a seasonal control (Dec/Jan are high every year).
- **H03 (persisted): supported, with a twist.** Didn't fall back, but growth stopped dead in 2021. The pre-pandemic doubling trend never resumed. Possible framing: the pandemic pulled years of growth forward into twelve months, then hit a ceiling. Needs Chess.com and player counts (not games) before believing it.

Open: games ≠ players. Unique players per month needs the PGN dumps or another source.

## 2026-12-08 — Reframe
Focus: the pandemic's lasting effect on the chess world. Online and in-person are equal halves; the link between them is the core question. Hypotheses renumbered in PROJECT_BRIEF.md; old H01-H03 Lichess findings map to new H06/H07. Next data: FIDE rating lists (rated in-person players over time).

## 2026-12-08 — FIDE rating lists (Q3, Q5, Q6)
`src/fide_lists.py --download` → `data/processed/fide_summary.csv`, `fide_active_by_age.csv`, `fide_active_by_fed.csv`. January lists 2015-2026; "active" = played a rated standard game in the prior 12 months, so each list describes the year before.

Active rated over-the-board players, by year of play:

| Year played | Active | New rated players |
|---|---|---|
| 2018 | 167,608 | 31,547 |
| 2019 | 173,542 | 31,446 |
| 2020 | (frozen, see below) | 9,682 |
| 2021 | 149,377 | 16,624 |
| 2022 | 151,718 | 30,377 |
| 2023 | 174,450 | 36,907 |
| 2024 | 194,644 | 50,358 |
| 2025 | 211,925 | 48,979 |

- **Jan 2021 "active" count (188,388) is not real.** 99.5% of players active in Jan 2020 were still flagged active in Jan 2021 vs 75.6% in a normal year: FIDE evidently froze inactivity flags during 2020. Exclude 2020 from active counts. (Find the FIDE decision to cite.)
- **In-person collapsed, then came back bigger.** New rated players fell 69% in 2020. Active players were back to 2019 level by 2023 and 22% above it by 2025. Pre-pandemic growth was already slowing (+3.5% 2019 vs 2018).
- **Younger.** Median age of active players 33 (2019) → 27 (2025). Change 2019→2025 by age: under 12 +24%, 12-17 +44%, 18-29 +46%, 30-49 +3%, 50-64 0%, 65+ +29%. Young adults growing as fast as juniors is notable: the age group most exposed to the online/streaming boom.
- **Countries diverge.** 2019→2025 active: USA +74%, India +52%, Netherlands +49%, Italy +38%, Poland +36%, France +26%, Spain +18%, Germany +14%; Russia -37% (FIDE sanctions after 2022, a non-pandemic confounder), Iran -21%.

Caveats to check: FIDE rating regulation changes (2024: floor raised to 1400 and ratings below 2000 compressed; initial-rating rules changed) could affect "new" counts and median ratings (new-player median rating jumps 1284 → 1571 in 2024). Need per-capita for country comparisons.

## 2026-12-08 — Variants (Lichess) and in-person time controls (FIDE)
**Lichess variants** (`data/processed/lichess_variants_monthly.csv`, from database.lichess.org/<variant>/counts.txt). Avg rated games/month, thousands:

| Year | Standard | Chess960 | Crazyhouse | Atomic | Antichess |
|---|---|---|---|---|---|
| 2019 | 36,403 | 109 | 155 | 104 | 157 |
| 2021 | 93,581 | 315 | 325 | 414 | 418 |
| 2025 | 92,853 | 390 | 280 | 280 | 369 |

- Variants jumped with everything else in 2020-21 and are a small, steady share (~1.6-2% of games since 2019).
- **Chess960 (Fischer Random) is the only one still growing after 2021**: 328K (2022) → 390K (2025), while standard is flat and other variants fell back. Lead to check: Freestyle Chess events (from 2024) and Chess.com/Lichess promotion. Timing only.

**FIDE rapid and blitz lists** (`data/processed/fide_time_controls.csv`). Active players:

| Year played | Standard | Rapid | Blitz |
|---|---|---|---|
| 2019 | 173,542 | 99,684 | 65,293 |
| 2021 | 149,377 | 85,804 | 51,957 |
| 2025 | 211,925 | 183,358 | 112,717 |
| 2019→2025 | +22% | +84% | +73% |

- In person, faster formats grew much more than classical. New rated rapid players (68,797 in 2025) now outnumber new standard players (48,979).
- **But** rapid and blitz lists were already growing faster before COVID (rapid ~+23%/yr 2015-19, as FIDE rated more rapid events). Post-pandemic rapid growth (~+11%/yr 2019-25) is actually slower than its pre-pandemic pace. Don't present the shift to fast formats as a pandemic effect without this.
- 2020 has the same inactivity freeze on all three lists (excluded).

## 2026-12-08 — Lichess time controls (sampled)
`src/lichess_time_controls.py` → `data/processed/lichess_time_controls.csv`. First 40 MB of each January and July file (~130K games each, i.e. the first ~2 hours of the 1st of the month UTC; Jan 1 is New Year's). Same classification rule every year.

Share of rated games, %:

| Sample | Blitz | Bullet | Rapid | Classical | Correspondence |
|---|---|---|---|---|---|
| 2019 (avg Jan/Jul) | 47.7 | 35.9 | 12.1 | 3.4 | 0.2 |
| 2021 | 49.1 | 34.4 | 14.2 | 0.9 | 0.2 |
| 2025 | 46.9 | 38.2 | 13.5 | 0.5 | 0.1 |

- **The online mix barely moved.** Blitz ~47%, bullet ~36%, rapid ~13% before and after. The boom added players, not a different kind of play.
- **Online classical shrank** from ~3% to ~0.5% of games after 2019. Correspondence is a rounding error (0.1-0.3%).
- Contrast with in person, where rapid and blitz grew far faster than classical. Online was always fast; in person is moving toward it.
- Sample is a few hours at the start of each month: fine for shares and trend, not for absolute counts. Check one month with a full-day or random-offset sample before quoting precise shares.

## 2026-12-08 — Chess.com (homepage counters via Internet Archive)
`src/chesscom_wayback.py` (one Wayback snapshot per month, raw pages cached) → `src/chesscom_series.py` → `data/processed/chesscom_counters.csv`. Chess.com publishes no historical game counts; its homepage shows live counters.

- **Three definition segments, never join them.** A: 2017-02 to 2019-12 ("Games Today", "Players Online", old layout). B: 2020-10 to 2023-10. C: from 2023-11. Between 2023-10-29 and 2023-11-01 "games today" jumped ~25% and "playing now" halved overnight, then held (checked with 19 snapshots across Oct-Nov 2023): a counting change. Jan-Sep 2020 the homepage showed only members. Also a step in Jun 2017 (1.36M → 1.99M) to check.
- Snapshots are mostly ~00:00-02:00 UTC, so "games today" is a partial-day count. Consistent capture time makes months comparable within a segment, not absolute daily totals.
- **Games today (snapshot):** ~3.1M (2019) → ~10-11M (2021): roughly 3x, similar to Lichess. Spike to 17M in Mar 2023 (the early-2023 boom; Feb 2023 snapshot returned zeros, likely the server-overload period).
- **Unlike Lichess, Chess.com kept growing after the boom:** within segment C, ~14M (Nov 2023) → ~19M (late 2025), +35%. Lichess was flat over the same period. The "online plateau" may be a Lichess story, not an online story. Need Chess.com's own statements (members, DAU) to confirm.
- **Members** (counter until Sep 2020): 11.1M (Jan 2015) → 32.1M (Dec 2019) → 42.1M (Sep 2020). Lockdown added ~8M in six months (Mar-Sep 2020) vs ~6.6M in all of 2019. Registered accounts, not players.

## 2026-12-11: Who came back, by country, and checks

**Bug fixed.** `fide_lists.read_list` kept the name inside the ID field, so a player whose name FIDE reformatted
(e.g. middle initial dropped, as happened to ~575 US players in the Jan 2018 list) looked like a dropout plus a
newcomer. Active counts were unaffected; "new" counts were 3–6% too high (2024: 48,554, not 50,358). C006 corrected.
`fide_baseline.py` (charts 10–11) parsed IDs correctly and is unaffected.

**Return measure (Addison's definition).** Players active in 2018 or 2019 (213,703); share active again at any time in
2021–2025: **70.5%** (63.2% by 2022). By federation: `data/processed/fide_return_by_fed.csv`. Lowest: Myanmar 38%,
China 46%, Indonesia 49%, Malaysia 49%, India 51%, Bolivia 52%, Russia 54%, Iran 54%. Highest: Netherlands 89%,
Slovakia 89%, Czechia 87%, Austria 86%. USA 71%, Germany 75%, France 78%, Spain 84%.

**Checks (`src/return_checks.py`, `data/processed/fide_return_checks.csv`):**
1. *Young pools?* Expected return from each federation's age mix (world age-specific rates) only ranges 64–75%.
   Actual ranges 38–89%, so age explains little. India is 16 points below its age-expected rate, China 20.
2. *Lockdown length* (OxCGRT days in 2020–22 with public events cancelled or gatherings ≤100): correlation with
   return −0.45 across 62 federations. Under 600 days: 77.8% returned; 600+ days: 65.7%. Exceptions: Spain (896
   days, 84%), so it's not the whole story; region/club density likely matter too (not yet tested).
3. *Russia* is a war/sanctions story, not a pandemic one: active players 11.1k (2019) → 7.6k (2022) → 7.0k (2025);
   only 491 of 14,819 moved federation (309 to the FIDE flag). Keep Russia out of the pandemic comparison.
4. *Reopening timing.* First-year players, index 2019 = 100. Shorter-lockdown federations: 114 in 2022, 131 in 2023.
   Longer-lockdown: 84 in 2022, 109 in 2023. Both ≈150–160 by 2024–25. Intake jumped as soon as events reopened
   (pent-up demand), and then both groups kept rising to the same level, which points to a common later driver as well.

## 2026-12-11 — Who led YouTube chess (Grok, branch grok/youtube-chess-leaders)
F20 (was F18; renumbered on merge, F18 is Twitch events). Subscriber series for ~20 chess channels from Wayback (2017-2026) plus live reads. Leaders: thechesswebsite/ChessNetwork to 2018, agadmator Dec 2018 to Sep 2021, GothamChess since (9.4M now). Also checked the PogChamps 3 peak: the Feb 15 2021 peak match was xQc vs Rubius; no xQc vs MrBeast game exists in any source. Notes: `research/2026-12-11_grok_youtube-chess-leaders.md`. Data: `data/raw/youtube_chess/`.

## 2026-12-12 — Free Commons B-roll stills (Grok, branch grok/broll-free-media)
41 Wikimedia Commons stills in `media/images/` (M0201-M0243; M0231 and M0236 intentionally unused). Every new row is rights `cc` or `public-domain`, use `b-roll`, status `candidate`, added by grok. License text is in each row's `rights_notes`. Notes: `research/2026-12-12_grok_broll-free-media.md`.
