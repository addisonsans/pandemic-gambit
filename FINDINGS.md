# Key findings: The Pandemic Gambit

The current state of the analysis, written so any agent or collaborator can build the story from it.
Last updated 2026-12-11.

**How to use this file**
- Each finding has its numbers, its supporting figure, the data file and script it comes from, and its caveats.
- **Status:** `SOLID` means checked and safe for the script. `USE WITH CARE` means it's true, but read the caveat. `OPEN` means not settled.
- Figures: video-ready charts are in `visuals/out/` (chart numbers 01–11). Analysis figures are in `findings/figures/`
  (named `F##_...`, and rebuilt by `findings/figures.py`). Both use the house style in `visuals/STYLE.md`.
- Don't add a number to the script unless it's here or in `CLAIMS_REGISTER.csv`. If you find something new, add it
  here with its source. Don't paraphrase a number from memory.
- Addison's preferences:
  - Online and in-person chess are equal halves of the story.
  - "Came back" means players active in 2018–19 who played again in 2021–25. Don't compare against 2015.
  - Charts are anchored at the x-axis start, with no floating lines.

**Definitions used throughout**
- **FIDE active:** played at least one rated standard game in the year. For the 2005–2025 series it means the rating changed
  that year, or the player got a first rating, because FIDE's own flag changed meaning in 2009 and was frozen in 2020.
- **First-year player:** first appearance on any January FIDE list.
- **Lockdown days:** days in 2020–22 when the Oxford tracker records public events cancelled (C3 = 2) or gatherings capped
  at 100 or fewer (C4 ≥ 3).

---

## The one-paragraph story so far
The internet was already opening chess up before COVID. Lichess grew 5x from 2016 to 2019, and in-person rated
chess was growing too. The pandemic blew up online play and shut in-person play for nearly two years. How many in-person
players came back depended heavily on how long their country stayed closed. After reopening, a wave of young first-time
players arrived everywhere, and in 2024–25 they pushed in-person chess back to roughly where its old trend pointed,
but with a much younger player base. Online, Lichess levelled off while Chess.com kept growing, and its second boom in
January 2023 happened with no lockdown and no TV show.

---

## Online

> **Coverage gap:** the online half leans on Lichess because it's the only site that publishes every game. Chess.com
> is several times bigger, and all we have from it is homepage counters (F02). Don't present Lichess as "online chess".
> Name it as one site, or pair it with Chess.com. Wider sources still to collect (open questions 8–11): Google Trends,
> Chess.com's own published figures, Twitch and YouTube viewing (see F14), and app store rankings.

### F01 Lichess exploded, then levelled off · `SOLID`
- Monthly rated games: 6.5M (2016) → 36M (2019). +66% from Feb to Apr 2020. Doubled from 40.4M (Nov 2019) to 78.3M
  (Nov 2020). About 90M a month since 2021.
- Figure: `visuals/out/01_lichess_games.png` · Data: `data/processed/lichess_monthly_games.csv` · Script: `src/lichess_counts.py`

### F02 Chess.com didn't level off · `USE WITH CARE`
- Games per day roughly tripled from 2019 to 2021.
- **January 2023 boom:** 10M active members in one day and 31.7M games on Jan 20, 2023. Source: Chess.com's own blog, article A022 (checked).
- +35% from Nov 2023 to late 2025, while Lichess stayed flat.
- 200M members by Apr 2025, with 1.5M paying. About 85% of new sign-ups were from outside the US. Source: TechCrunch, article A046 (checked).
- **Caveats:**
  - These are homepage counters from Wayback snapshots, taken at the day-so-far point.
  - Chess.com changed how it counts on 2023-11-01, so don't compare numbers across that date.
  - Members are accounts, not players.
- Figure: `visuals/out/09_chesscom_games.png` · Data: `data/processed/chesscom_counters.csv` · Scripts: `src/chesscom_wayback.py`, `src/chesscom_series.py`

### F03 Variants and time controls · `SOLID`
- Chess960 is the only Lichess variant still growing after 2021 (328k → 390k games a month).
- The time-control mix is stable: blitz about 47%, bullet 36–38%, rapid about 13%. Classical fell from about 3% to 0.5%.
- Figures: `visuals/out/07_lichess_variants.png`, `08_lichess_time_controls.png`

---

## In person (FIDE)

### F04 Collapse and return to trend, not above it · `SOLID`
- Active players, counted as rating changed or first rating:
  - 167k (2019) → 105k (2020) → 101k (2021) → 146k (2022) → 209k (2025)
  - On FIDE's own flags: 173.5k (2019) → 212k (2025).
- The 2016–19 pace (+4.4% a year) projects about 216k for 2025, and the actual figure is about 209k. **In-person chess is back on its old trend, not above it.**
- Don't use FIDE's flag count for 2020. FIDE froze the flags, so it reads 188k when real activity was about 105k.
- Figures: `visuals/out/02_fide_active.png`, `10_fide_age_groups.png` · Data: `data/processed/fide_active_age_long.csv`, `fide_summary.csv` · Scripts: `src/fide_baseline.py`, `src/fide_lists.py`

### F05 The board got young · `SOLID`
- Median age of active players: 36 (2005) → 32 (2019) → 26 (2025).
- Change in active players, 2019 → 2025:
  - 14–17: +60%
  - 18–24: +55%
  - 35–49: −1%
  - 50–64: 0%
- 84% of the net growth since 2019 came from players under 30. Players aged 14–17 are now the largest age group.
- Figures: `visuals/out/10_fide_age_groups.png`, `05_fide_ages.png`

### F06 First-time players: a record wave, partly catch-up · `SOLID`
- First-year players per year:

  | Age | 2018–19 | 2021–22 | 2024–25 |
  |---|---|---|---|
  | Under 18 | 15.4k | 11k | 27.5k |
  | 18–29 | 4.4k | 4.4k | 7.8k |
  | 30+ | 9.9k | 6k | 12k |

- **Totals for 2020–25 against six years at the 2018–19 pace:**
  - Under 18: +10%
  - 18–29: +22%
  - 30+: −18%
  - All ages: +2%
- So the 2024–25 records mostly fill the gap left by 2020–21. The real gain is modest and entirely among younger players.
- FIDE's 2024 rule change (no first rating below 1400) didn't inflate the count: only 1.7% of 2024 newcomers sit at the new floor.
- Figure: `visuals/out/11_fide_first_year.png` · Data: `data/processed/fide_first_year.csv`

### F07 Who came back depended on where you lived · `SOLID`
- Of the 213,703 players active in 2018–19, **70.5% played rated chess again by 2025** (63.2% by 2022).
- **Lowest:** Myanmar 38%, China 46%, Indonesia 49%, Malaysia 49%, India 51%, Bolivia 52%, Russia 54%, Iran 54%.
- **Highest:** Netherlands 89%, Slovakia 89%, Czechia 87%, Austria 86%.
- **Big federations:** USA 71%, Germany 75%, France 78%, Spain 84%.
- It isn't explained by young player pools. Each country's expected rate from its age mix only ranges 64–75%, while the actual rates run 38–89%.
- Figure: `findings/figures/F07_return_by_country.png` · Data: `data/processed/fide_return_by_fed.csv`, `fide_return_checks.csv` · Script: `src/return_checks.py`

### F08 Longer shutdowns, fewer players back · `USE WITH CARE`
- Lockdown days against the return rate: r = −0.44 across 61 federations (Russia excluded).
  - Under 600 days: 77.8% came back.
  - 600 days or more: 65.7% came back.
- **Caveats:**
  - Spain (896 days, 84% back) is a big exception. Club density, wealth and region probably matter too, and haven't been tested yet.
  - This is a correlation, not proof that the lockdowns caused it.
- **Russia is a war story:** active players went 11.1k (2019) → 7.6k (2022) → 7.0k (2025), and only 491 players moved federation. Keep it out of pandemic comparisons.
- Figure: `findings/figures/F08_lockdown_vs_return.png` · Data: `data/raw/oxcgrt/` (not committed; download URL is in `src/return_checks.py`)

### F09 The Queen's Gambit didn't change who enters rated tournaments · `SOLID` for rated play; `OPEN` for interest overall
- Girls and women as a share of first-year players: 11.6% (2019) → 11.3% (2022) → 12.4% (2025), within the 2015–19 range of 11.2–11.9%.
- **Teenagers went the other way:** the share among 14–17 year-olds fell from 15.3% (2019) to 13.5% (2025).
- **US (the show's home market):** 8.5% in both 2018–19 and 2024–25.
- The number of girls doubled, but only in line with boys. Girls stay as well as boys or better: 60–65% are still active two years on, against 57–63% of boys.
- Share of women among active players: 8.8%, unchanged since 2019. The BBC's 16.5% claim (article A049) is not supported by FIDE's lists.
- **What this does NOT show:** that female interest didn't rise. FIDE-rated play is the most competitive slice of
  chess, and most new players (Addison included) never enter it. Interest most likely went online or into casual play,
  where FIDE can't see it. A possible story point: *the show sparked interest, but very little of it turned into tournament play.*
- **Next:** measure female interest outside rated play (open question 12).
- Figure: `findings/figures/F09_girls_share_new.png` · Data: `data/processed/fide_girls_share_new.csv`, `fide_girls_new_by_fed.csv`

### F10 Reopening timing: pent-up demand, then a shared wave · `USE WITH CARE`
- First-year players, with 2019 set to 100:

  | Lockdown length | 2022 | 2023 | 2024–25 |
  |---|---|---|---|
  | Under 600 days | 114 | 131 | about 150 |
  | 600+ days | 84 | 109 | about 160 |

- New players arrived as soon as events reopened. Both groups then rose to the same level, which suggests a common global driver (possibly the January 2023 online boom) as well as reopening.

### F11 Where the new players come from · `USE WITH CARE`
- Of the increase in first-year players (2018–19 → 2024–25): India 19%, Spain 13%, France 8%, USA 3%. Russia, Iran and Turkey fell.
- Spain and France doubling could be federation policy, such as FIDE-rating school events, rather than more interest. That needs a source.

### F12 FIDE's 2024 rating change · `SOLID` (method note)
- Between the Jan 2024 and Jan 2025 lists, every rating below 2000 rose by 0.4 × (2000 − R), and the floor went from 1000 to 1400. This shows exactly in the lists.
- Any rating-based number that crosses 2024 must be converted back to the old scale first.
- The jump in new players' median first rating (about 1290 → 1570) is the rule change, not stronger newcomers. Don't use it.

---


### F13 Google Trends: “chess” interest rose through the decade · `SOLID` (relative index)
- Worldwide monthly Google Trends interest for the query **chess** (0–100 within this window), exported 2026-12-11:
  - 2019 average: **21**
  - Nov 2020 (Queen’s Gambit month): **38**
  - Feb 2023 (Chess.com boom month): **58** — higher than the Queen’s Gambit month on this index
  - Yearly averages: 2019 21 → 2020 25 → 2021 27 → 2022 31 → 2023 **45** → 2024 41 → 2025 44
- Separate export for **“queen's gambit”** (own 0–100 scale): peaks at **100 in Nov 2020**, then 56 (Dec), 33 (Jan 2021), and falls toward single digits by mid-2021.
- Netflix’s own claim (article A051): Google search queries for chess “have doubled” and “how to play chess” hit a nine-year peak after the show launched.
- **Caveats:**
  - Trends is a **relative** index, not search volume. Don’t treat 58 as “58% of people.”
  - Dec 2026 equals 100 in the chess series and may be an incomplete/partial month — don’t use it as the story climax.
  - US-only and multi-term comparisons were rate-limited this run; Claude is pulling daily Oct 2020–Jun 2021 separately — don’t duplicate that work.
- Figure: `findings/figures/F13_google_trends_chess.png` · Data: `data/raw/google_trends/chess_worldwide_2015_2026.csv`, `queens_gambit_worldwide_2015_2026.csv`

### F14 Twitch was the flash; search, YouTube and play kept growing · `USE WITH CARE`
- **Twitch Chess category (concurrent viewing, not unique people) — TwitchTracker export 2026-12-11 (A066):**
  - Daily series: `data/raw/twitch/twitchtracker_chess_by_day.csv` (3,676 days). Monthly: `twitchtracker_chess_by_month.csv` + month table JSON.
  - **All-time peak viewers: 370,111 on 2021-02-15** (PogChamps 3 window — celebrities, not elite classical). Window CSV: `chess_daily_2021_jan_mar.csv`.
  - **Feb 2021 month:** avg viewers **32,733**; peak **370,111**; hours watched **21,973,161**.
  - **Jan 2021:** hours **18,303,746**; **Mar 2021:** hours **16,801,464**.
  - **Oct 2022 comparison month:** avg **7,040**; peak **50,317**; hours **4,800,864** (−**78%** hours vs Feb 2021). Daily window: `chess_daily_2022_oct.csv`.
  - Recent months (2025–26 table) often ~**1.5–3.2M** hours — about **85–93%** below the Feb 2021 hours peak, i.e. Addison’s “~90% down” ballpark.
  - StreamElements press figures still useful as independent corroboration: ~1M hours Feb 2020 → ~21M Feb 2021 (A054–A055).
- **Everything else did not flash and die:**
  - Google Trends “chess” yearly average kept climbing into 2023–25 (F13).
  - Chess.com kept setting records into Jan–Feb 2023 with **no lockdown and no TV show** (F02; A022–A026; A060 app-store #1; A061 third-wave membership numbers).
  - YouTube teaching scale: GothamChess **4.29M** subscribers and **>1B** views by Oct 2023, with Rozman claiming **300M** views in Jan 2023 alone (A059); ~**400k** new subs in Jan 2023 (A060).
  - Streamer followings that stuck from 2020: BotezLive **61k → 581k** Twitch followers across 2020 (A058); Hikaru **>10×** Twitch followers by Mar 2021 vs a year earlier (A062).
  - In-person: young first-time players and return-to-trend boards are F04–F06 — the durable half.
- **Story line:** Twitch watching was a **celebrity/PogChamps spike** that collapsed; discovery and play (search, YouTube, Chess.com, juniors OTB) kept growing.
- **Caveats:**
  - Hours watched and average viewers are **concurrency**, not unique spectators.
  - Chess **category** only — misses chess streamed under Just Chatting or other games.
  - 370k peak ≠ “370k chess fans forever”; it was a PogChamps 3 moment.
  - TwitchTracker daily/monthly series now archived (A066). Streams Charts / SullyGnome live still Cloudflare-blocked in headless. Average viewers = concurrency, not uniques.
- Sources: A014–A021, A054–A056, A058–A062, A065–A066; media M0071–M0078 · Open questions 5/10 largely closed for peaks/comparison; Streams Charts still open.

## Dropped (don't put these in the script)
- *"In-person chess came back bigger than ever, thanks to the pandemic."* It's back on its old trend (F04).
- *"New young players stick around better since the pandemic."* The +4–8 points is within the 20-year range.
- *"The Queen's Gambit brought a wave of girls into **rated tournament** chess."* It didn't (F09). Whether it raised
  female interest overall is still open, so don't claim either way yet.
- *"Women went from 10% to 16.5% of FIDE players"* (BBC). Not supported by the lists, and the definition is unknown.
- *The US 2016–17 return dip.* It was a bug in our own code (names were stuck to FIDE IDs). Fixed on 2026-12-11.

## Open questions (good tasks for an agent)
1. **Is the link between online and in-person play real?** Find first-hand accounts of people who started online in 2020–21 and later joined a club or played a rated event (Reddit, X), and get US Chess membership by year. This is the story's ending and is still a gap.
2. Spain and France: did their federations start FIDE-rating school or junior events after 2021? Find a source.
3. What explains the return rate beyond lockdowns? Test club density, GDP per capita and region against F07.
4. Recompute the return rate by rating bracket on the 2018–19 definition. The earlier result (masters 90–95%, under 1400 63%) used 2015 comparisons.
5. Twitch and YouTube chess viewing since 2015: **partially answered in F14** (peak + collapse vs durable YouTube). Full monthly Twitch hours series still needed (Cloudflare).
6. How has chess teaching changed? (From Addison's script outline. No data yet.)
7. Check the North American Open attendance figures (article A041) and the Seattle club article (A039). Grok's directive covers these.
8. **Google Trends** for "chess": **monthly worldwide done (F13)**. Daily Oct 2020–Jun 2021 and weekday cycle owned by Claude — do not duplicate. US/country exports still useful.
9. **Chess.com's own numbers over time:** members, daily active users, games per day and records, from their blog,
   press releases and press coverage. One row per figure in `sources/news_articles.csv`, with the verbatim quote.
10. **TwitchTracker daily/monthly archived (F14 / A066).** Streams Charts still Cloudflare-blocked; optional corroboration only.
11. **App store rankings** for Chess.com and Lichess (the January 2023 #1 free app claim).
12. **Female interest outside rated play:**
    - US Chess membership by gender over time
    - Chess.com statements on women and girls signing up after The Queen's Gambit
    - surveys of who plays chess, broken down by gender (YouGov etc.)
    - female chess streamers' follower growth (e.g. the Botez sisters, 61K → 450K Twitch followers in 2020)
