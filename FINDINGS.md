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

## Working thesis (Addison, 2026-12-11)
**There was a flash in the pan, and the game kept growing anyway.** The pandemic and The Queen's Gambit created a
massive, short-lived spike: Twitch chess viewing peaked in January–February 2021 and then fell about 90% (F14). But that
spike wasn't the story's peak. Search interest (F13, F15), Chess.com activity (F02) and young in-person players (F05, F06)
all kept rising and are at or near records in 2025–26. The boom era (late 2020 to early 2021) is the part to dig into.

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
> Chess.com's own published figures, Twitch and YouTube viewing, and app store rankings.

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

### F13 Searches for chess kept climbing after the pandemic · `USE WITH CARE`
- Google searches for the Chess topic (all languages; peak month = 100), yearly average:

  | 2015–19 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) |
  |---|---|---|---|---|---|---|---|
  | 39–42 | 49 | 52 | 54 | 70 | 66 | 69 | 78 |

- **Spikes, in order of size:**
  - Lockdowns: 44 → 52 (Feb → Apr 2020), the smallest.
  - The Queen's Gambit: 43 → 74 (Oct → Dec 2020).
  - Jan–Apr 2023 Chess.com boom: 82.
  - Gukesh–Ding World Championship (Nov–Dec 2024): 93.
  - Nov 2026: 100, the highest on record. Cause not yet identified.
- **Every spike after 2020 settles at a higher level than the one before it.** The pandemic wasn't the peak. Interest in 2025–26 is about 70% above 2015–19.
- **World Championship months spike every time** (Nov 2016, Nov 2018, Nov–Dec 2024).
- **By country** (ranking of search interest; values are relative to the top country each year):

  | Country | 2019 rank | 2025 rank |
  |---|---|---|
  | India | 68th | 26th |
  | Belgium | 63rd | 31st |
  | France | 52nd | 28th |
  | Vietnam | 41st | 14th |
  | Uzbekistan | 25th | 7th |

  The Balkans and the Caucasus lead in both years (Armenia, Bosnia, Serbia).
- **Site searches** (chess.com vs lichess vs chess24, one shared scale) are navigational and don't measure usage.
  - Lichess searches went flat after 2023, matching its game counts.
  - chess.com searches keep rising (33 → 48 from 2024 to 2026).
  - chess24 fell to about zero after Chess.com bought it.
- **Caveats:** these are relative values, not search counts, and are shares of all Google searches. Internet growth in India
  and elsewhere affects country comparisons.
- Figure: `visuals/out/12_google_trends.png` · Data: `data/raw/google_trends/` · Script: `src/google_trends.py`

### F14 Twitch chess peaked in January 2021, then fell about 90% · `USE WITH CARE`
> **Weight:** streaming is one way to measure interest, not the story. Use Twitch to show the flash (how big and how short it was),
> not as a measure of chess's overall health. Search, play (Lichess, Chess.com) and in-person data carry more weight.
- Twitch Chess category, averaged over the 7 days before each snapshot:

  | Date | Avg viewers | Avg live channels | Hours watched (7 days) |
  |---|---|---|---|
  | Dec 2020 | 14.1k | 101 | 2.4M |
  | **Jan 2021** | **36.7k** | **164** | **6.2M** |
  | Aug 2021 | 11.5k | 84 | 1.9M |
  | Jun 2022 | 5.2k | 52 | 0.87M |
  | May 2023 | 7.5k | 87 | 1.25M |
  | Oct 2024 | 3.0k | 51 | 0.49M |
  | Sep 2026 | 3.6k | 52 | 0.61M |
  | Dec 2026 (live) | 8.2k | 88 | 1.37M |

- All-time peak: 370,111 concurrent viewers on 2021-02-15 (Streams Charts: 21:30). Peak live channels: 337 on 2021-01-29.
  - **The peak was PogChamps 3,** Chess.com's amateur tournament for streamers and celebrities (xQc, MrBeast, Pokimane,
    Ludwig and others). It started on Feb 14, 2021 and ran through Feb 23.
  - **Which match:** there is no xQc vs MrBeast game in any source we found (C022). The peak match was **xQc vs Rubius** in the
    group stage on Mon 2021-02-15: Chess Watch says "The peak of the competition was reached during the game between xQc and
    Rubius in the group stage: 375.1K viewers simultaneously watched the match" (A070, C021). Chess.com's schedule has it at
    12:20-1:35 Pacific Time (A071, C023), which is about 20:20-21:35 UTC if p.m., consistent with the 21:30 reading above (a.m./p.m. and Streams Charts' time zone are inferred, not stated).
  - 375,110 (Esports Charts / Chess Watch, all channels) and 370,111 (Twitch Chess category) are different measures of the same peak. Don't mix them.
  - xQc's best-known chess game is a different one: his 6-move loss to MoistCr1tikal on 2020-06-10 (PogChamps 1, C024).
  - Before that, the single-stream record belonged to BlockChamps (Jan 2021, 150k+ peak).
  - Feb 2021 was a monthly record for the category: 21M hours watched. Sources: chess.com news; gameworldobserver.com, 2021-03-16. Not yet in the source registry.
  - So the biggest moment for watching chess was an online celebrity event, not elite chess.
- **What these numbers cover:** only the Twitch Chess category. They miss YouTube, Kick, chess.com's own site, and streamers who
  play chess under another category (e.g. Just Chatting). Viewer figures are concurrent viewers (people watching at the same moment), not unique viewers.
- **Viewers are down about 90% from the January 2021 peak** (to 3–4k in 2024–26), and streamers are down about two-thirds
  (164 → about 50). The December 2026 reading is higher, but it's one week and may reflect the November 2026 event.
- **This doesn't mean people stopped watching chess.** YouTube searches kept rising (F15), and Google searches too (F13).
  Watching likely moved from Twitch live streams to YouTube, and big streamers may have moved platform. Not verified yet.
- **Caveats:**
  - These are sparse snapshots (one dot per archived copy), not monthly data.
  - There's no pre-pandemic point: the first archived copy is Dec 2020. One news figure (NYT, article A016, not yet checked)
    says 41.2M hours were watched Mar–Aug 2020, 4x the previous six months.
- Figure: `visuals/out/13_twitch_chess.png` · Data: `data/raw/twitch/twitchtracker_chess_7day.csv` · Script: `src/twitch_wayback.py`

### F15 On YouTube, chess interest kept rising · `USE WITH CARE`
- YouTube searches for the Chess topic (peak month = 100), yearly average:

  | 2016 | 2018 | 2019 | 2020 | 2021 | 2023 | 2025 | 2026 |
  |---|---|---|---|---|---|---|---|
  | 37 | 32 | 43 | 51 | 56 | 74 | 69 | 72 |

- That's 2.3x from 2018 to 2026. It tracks Google web search closely, and YouTube is slightly stronger in 2020–21 and 2023.
- **Peaks:** April 2023 (92), December 2024 and February 2025 (91), and November 2026 (100).
- **Caveat:** Google's YouTube data is missing Jan–Jul 2017 (zeros in the source, shown as a gap).
- Figure: `visuals/out/14_youtube_search.png` · Data: `data/raw/google_trends/chess_topic_youtube_world.csv`

### F16 Boom-era daily search pattern: weekends and holidays, not Tuesdays · `USE WITH CARE`
- Daily Google searches for chess, in 90-day windows. Each day is compared with its own week's average (100 = average day):

  | Era | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
  |---|---|---|---|---|---|---|---|
  | Before (Sep 2019–Feb 2020) | 96 | 96 | 97 | 98 | 101 | 105 | 107 |
  | Boom (Oct 2020–Jun 2021) | 98 | 97 | 95 | 96 | 100 | 107 | 109 |
  | Now (Jun–Nov 2026) | 99 | 99 | 98 | 98 | 100 | 103 | 103 |

  The weekend effect is strongest in the boom era. **There's no Tuesday bump in searches.** That doesn't rule out Titled Tuesday
  spikes in viewing, because viewers go straight to streams without searching. Testing that needs daily Twitch data (open question 10).
  YouTube searches are nearly flat across the week (±2%).
- **Biggest spike days in the boom era** (each compared with its surrounding month):

  | Days | Spike | Likely cause |
  |---|---|---|
  | Christmas to New Year 2020–21 | +23–31% | Holidays; the show came out two months earlier |
  | Sun 1 Nov 2020 | +26% | Not identified |
  | Sun 14 Feb 2021 | +19% | PogChamps 3 opening day |

- **Biggest recent spike:** 19–21 Sep 2026, up to +79%. The cause isn't identified yet. Check this before using it.
- **Caveat:** daily values are scaled within each 90-day window, so use them for patterns within a window, not to compare levels across windows.
- Data: `data/raw/google_trends/daily_*.csv` · Script: `src/google_trends_daily.py`

---

### F18 Who led YouTube chess: thechesswebsite and ChessNetwork, then agadmator, then GothamChess · `USE WITH CARE`
- **There is no official YouTube chess leaderboard.** This is a reconstruction: subscribers of a hand-picked set of about 20 large
  chess channels, read from Wayback Machine copies of each channel page (nearest snapshot to each date, within 60 days unless
  noted) and from live YouTube pages on 2026-12-11. Subscribers are not views and not viewing time.
- **The lead changed hands three times in the period we can see:**

  | Moment | #1 | #2 | #3 |
  |---|---|---|---|
  | Sep 2017 (read off a video frame, C019) | thechesswebsite 228,890 | ChessNetwork 175,226 | Chess.com 126,890 |
  | 13 Dec 2018 (near three-way tie, C025) | ChessNetwork 327,857 | agadmator 327,587 | thechesswebsite 308,266 |
  | 29 Dec 2018 (C025) | agadmator 342,620 | ChessNetwork about 329.6K (21 Dec) | thechesswebsite not sampled |
  | Dec 2019 | agadmator 520K | Chess Talk 440K | ChessNetwork 386K |
  | Jun 2020 (lockdown) | agadmator 674K | Chess Talk 640K (21 Jul) | thechesswebsite 435K |
  | Dec 2020 (after The Queen's Gambit, 23 Oct) | agadmator 895K | Chess Talk 719K | Samay Raina 549K* (ChessBase India 533K; GMHikaru 477K; GothamChess 273K) |
  | 7 Feb 2021 | agadmator, first chess channel to 1M (C016) | GMHikaru 806K (15 Feb) | GothamChess 592K |
  | Jun 2021 | agadmator 1.13M | GothamChess 1.03M | GMHikaru 1.02M |
  | Sep 2021 | GothamChess 1.17M, #1 on 18 Sep (C015) | agadmator 1.16M | GMHikaru 1.11M |
  | Dec 2022 | GothamChess 1.86M | GMHikaru 1.46M | Chess Talk 1.33M |
  | Nov 2023 | GothamChess 4.35M | GMHikaru 2.16M | Rey Enigma 1.62M |
  | May 2024 (Chess.com News table, C018) | GothamChess 4.93M | GMHikaru 2.35M | Rey Enigma 1.81M |
  | 11 Dec 2026 (live) | GothamChess 9.4M | GMHikaru 3.43M | ChessBase India 3.16M (Chess.com 3.09M) |

  \* Samay Raina is mostly a comedian: 12.5M now, but he is not a chess channel, so he is left out of the figure and the ranks above (except where noted).
- **The pandemic boom did not reward the old leaders.** Growth multiples from mid-Dec 2020 (the Queen's Gambit weeks) to mid-Jun 2021:
  GothamChess 273K → 1.03M (3.8x), GMHikaru 477K → 1.02M (2.1x), BotezLive 196K → 345K (1.8x), Chess.com 466K → 698K (1.5x),
  agadmator 895K → 1.13M (1.3x), ChessNetwork 434K → 454K (1.05x). The winners were the streamer-style and personality channels.
  GothamChess's first YouTube video was in April 2020 (Wikipedia, A079), so it went from a new channel to #1 in about 17 months.
- **After 2021 the old leaders flattened.** agadmator: 1.13M (Jun 2021) → 1.35M (2026), about +19%. GothamChess: 1.03M → 9.4M.
  GothamChess also jumped in Dec 2022–Feb 2023 (1.86M → 2.94M), the same window as Chess.com's January 2023 boom (F02).
  The timing matches; we have no evidence of cause.
- **Cross-checks:** Chess.com's May 2024 top-12 table matches our parse for six channels (GothamChess 4.93M, GMHikaru 2.35M,
  Rey Enigma 1.81M, Chess.com 1.77M, Chess Talk 1.66M, ChessBase India 1.62M vs our 1.61M). Sam Copeland's 2021-09-18 "1,170,000"
  for GothamChess vs our 1.16M for the same week.
- **Link to F14:** Twitch chess fell about 90% after Feb 2021 while the same channels' YouTube subscriber counts kept rising
  (GothamChess, GMHikaru). This supports "watching moved to YouTube", but subscribers are not viewing, so keep it as support, not proof.
- **Caveats:**
  - The channel set is hand-picked. Magnus Carlsen, Alencuatro and many non-English channels were not sampled over time.
  - Wayback copies are sparse before 2018 and in 2026 (new page layout we can't parse). Counts before Nov 2018 for agadmator
    are missing between mid-2016 and Nov 2018. The Dec 2018 crossover is bracketed (13–29 Dec), not pinned to a day.
  - Pre-2018 ranks come from one video (Sam Copeland's bar-chart race, A067), hand-read from frames and seen only up to Sep 2017.
  - Chess Talk's Jun 2020 point is a 21 Jul snapshot.
  - Subscriber counts above 1,000 are rounded by YouTube; the exact figures are only shown on pages from before 2019.
  - The Wayback values rely on our parsing; the cross-checks above are the main validation.
- Figure: `findings/figures/F18_youtube_chess_leaders.png` · Data: `data/raw/youtube_chess/` · Script: `findings/figures.py` (`youtube_leaders`), scraping code in `src/youtube_wayback_subs/`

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
5. Twitch and YouTube chess viewing since 2015: the spectator side, which has no chart yet.
6. How has chess teaching changed? (From Addison's script outline. No data yet.)
7. Check the North American Open attendance figures (article A041) and the Seattle club article (A039). Grok's directive covers these.
8. ~~Google Trends~~: done (F13). Still to do: identify what drove the Nov 2026 peak.
   - Lead only, not a finding: the FIDE World Championship ran 24 Nov-10 Dec 2026, and Chess Watch's most-watched list (A073) puts it first at a 1,111,722 peak. Check it against the Nov 2026 search peak (F13, F15).
9. **Chess.com's own numbers over time:** members, daily active users, games per day and records, from their blog,
   press releases and press coverage. One row per figure in `sources/news_articles.csv`, with the verbatim quote.
10. Twitch: partly done (F14, sparse snapshots). Still needed:
    - monthly hours watched and streamers since 2016 (TwitchTracker's monthly table, visible in a normal browser; a screenshot or CSV works)
    - a pre-pandemic baseline
    - **daily data for Jan–Mar 2021 and a normal later month,** to test the weekly cycle (e.g. Titled Tuesday spikes) and event spikes. TwitchTracker's Daily chart or Streams Charts would have it.
    - whether big chess streamers moved to YouTube or Kick, and when
    - ~~YouTube chess channel subscribers over time~~: done (F18, from Wayback). Still needed: channel *views* over time (Social Blade blocked scripted access), and Magnus Carlsen and non-English channels
11. **App store rankings** for Chess.com and Lichess (the January 2023 #1 free app claim).
12. **Female interest outside rated play:**
    - US Chess membership by gender over time
    - Chess.com statements on women and girls signing up after The Queen's Gambit
    - surveys of who plays chess, broken down by gender (YouGov etc.)
    - female chess streamers' follower growth (e.g. the Botez sisters, 61K → 450K Twitch followers in 2020)
