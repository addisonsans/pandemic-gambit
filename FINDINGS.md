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

**The thesis chart** (`visuals/out/16_flash_vs_growth.png`): four measures, each set to 2019 = 100, yearly averages.

| Measure | 2021 | Latest |
|---|---|---|
| Twitch viewers | **677** (peak) | 142 (2026) |
| Chess.com games per day | 321 | **601** (2025), still climbing |
| Google searches | 123 | 184 (2026) |
| In-person players (FIDE) | 60 (low point) | 124 (2025) |

Twitch went up fast and came down. Everything else kept rising. Chess.com overtook Twitch's peak growth by 2025.
- **What the Chess.com line counts: games, not players.** It's the "games today" counter on Chess.com's homepage, from
  archived copies of the page. The "players online now" counter is also archived, but it's a single moment that depends on
  the time of capture, and it looks like it changed definition in 2024 (221k average in 2023 → 98k in 2024). Don't use it. Real player
  counts (monthly active users) need Chess.com's own statements (open question 5).
- **Twitch's yearly numbers aren't driven by one-day outliers.** Dropping each year's 10 biggest days barely moves them
  (2021: 15.9k → 15.1k; 2026: 3.5k → 3.2k).
- **Twitch is at its floor right now.** The median day in 2026 is 2.7k viewers, the lowest since 2019 (2.0k). Outside big events,
  Twitch chess is roughly back where it started, though events still spike it (Candidates 2026: 35k on 10 Apr).
Data: the same files as F02, F04, F13 and F14.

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
- **Cross-check (Grok, 2026-12-11): the search *term* "chess" instead of the topic.** Same story, steeper rise:
  yearly average 21 (2019) → 25 (2020) → 45 (2023) → 44 (2025), about 2.1x, versus about 1.7x for the topic. Its 100 is
  Dec 2026, a partial month (to the 11th), so don't use it. Data: `data/raw/google_trends/chess_worldwide_2015_2026.csv`.
- **The Queen's Gambit as its own search** (own 0–100 scale): 100 in Nov 2020, then 56 (Dec), 33 (Jan 2021), and close to
  zero by mid-2021. The show was a flash; searches for chess itself were not.
  Data: `queens_gambit_worldwide_2015_2026.csv`. Netflix's own claim (A051): chess searches "doubled" and "how to play chess" hit a nine-year high.
- Figure: `visuals/out/12_google_trends.png` · Data: `data/raw/google_trends/` · Script: `src/google_trends.py`

### F14 Twitch chess spiked in early 2021, fell back, but stayed above 2019 · `USE WITH CARE`
> **Weight:** streaming is one way to measure interest, not the story. Use Twitch to show the flash (how big and how short it was),
> not as a measure of chess's overall health. Search, play (Lichess, Chess.com) and in-person data carry more weight.
- Twitch Chess category, yearly averages of TwitchTracker's monthly table (2026 is Jan–Nov):

  | Year | Avg viewers | Avg live channels | Hours watched |
  |---|---|---|---|
  | 2018 | 1.6k | 16 | 13.6M |
  | 2019 | 2.4k | 22 | 20.6M |
  | 2020 | 8.4k | 59 | 73.7M |
  | **2021** | **16.0k** | **104** | **139.4M** |
  | 2022 | 7.9k | 60 | 68.0M |
  | 2023 | 8.0k | 75 | 69.8M |
  | 2024 | 5.1k | 58 | 44.5M |
  | 2025 | 3.9k | 55 | 34.2M |
  | 2026 | 3.4k | 55 | 26.9M |

- **Peak month: Feb 2021,** 32.7k average viewers, 156 average live channels, 22.0M hours watched.
- **Down about 90% from the peak month,** but **still above 2019:** viewers about 1.5x, live channels about 2.5x.
  This fits the thesis: the flash faded, but it didn't fall back to where it started.
- **Checks out a news figure:** 41.1M hours watched Mar–Aug 2020, 4.2x the six months before. This matches the NYT figure (article A016: 41.2M, 4x).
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
  - Sources: chess.com news; gameworldobserver.com, 2021-03-16. Not yet in the source registry.
  - So the biggest moment for watching chess was an online celebrity event, not elite chess.
- **What these numbers cover:** only the Twitch Chess category. They miss YouTube, Kick, chess.com's own site, and streamers who
  play chess under another category (e.g. Just Chatting). Viewer figures are concurrent viewers (people watching at the same moment), not unique viewers.
- **Twitch falling doesn't mean people stopped watching chess.** YouTube searches kept rising (F15), and Google searches too (F13).
  Watching likely moved toward YouTube, and big streamers may have moved platform. Not verified yet.
- **Data notes:**
  - The monthly table and daily chart were read from TwitchTracker in a normal browser on 2026-12-11.
  - The table's month labels came out one month early when read from the page. Corrected using two checks: the 370k peak
    (Feb 15) falls in the "Jan 2021" row, and the latest row covers 10 days (Dec 1–10).
- **Cross-checks (Grok, 2026-12-11; TwitchTracker archive A066, screenshots M0071–M0078):**
  - Grok's independent pull gives the same Feb 2021 month (32,733 avg viewers, 21,973,161 hours watched), which confirms our one-month label fix.
  - Oct 2022, for comparison: 7,040 avg viewers, 4.8M hours, 78% below Feb 2021. Recent months (2025–26): 1.5–3.2M hours, 85–93% below.
  - StreamElements press figures (A054–A055): about 1M hours in Feb 2020 → about 21M in Feb 2021.
  - Grok's copies of the same series: `twitchtracker_chess_by_day.csv`, `twitchtracker_chess_by_month.csv`, `chess_daily_2021_jan_mar.csv`, `chess_daily_2022_oct.csv`.
- **People whose audiences stayed** (the human side of "the flash faded but the game kept growing"):
  - BotezLive: 61k → 581k Twitch followers across 2020 (A058). (A017 gives 450k by early December 2020; that's a different date.)
  - Hikaru: more than 10x Twitch followers by Mar 2021 compared with a year earlier (A062).
  - GothamChess: 4.29M YouTube subscribers and more than 1B views by Oct 2023; Rozman says 300M views in Jan 2023 alone (A059). About 400k new subscribers in Jan 2023 (A060). The full YouTube ranking is F20.
- Figure: `visuals/out/13_twitch_chess.png` · Data: `data/raw/twitch/twitchtracker_chess_monthly.csv` and
  `twitchtracker_chess_daily.csv` (`twitchtracker_chess_7day.csv` holds the earlier archived snapshots)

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

### F17 On Twitch, Tuesday is chess night, and it got stronger after the boom · `USE WITH CARE`
- Daily Twitch Chess viewers. Each day is compared with its own Monday–Sunday week (100 = average day); the median day is shown per era. Days are in UTC.

  | Era | Mon | **Tue** | Wed | Thu | Fri | Sat | Sun |
  |---|---|---|---|---|---|---|---|
  | 2019 | 80 | **104** | 97 | 95 | 99 | 102 | 95 |
  | Boom (Oct 2020–Jun 2021) | 100 | **112** | 103 | 103 | 94 | 88 | 100 |
  | Jul 2021–2022 | 98 | **117** | 105 | 100 | 93 | 87 | 95 |
  | 2023–24 | 96 | **133** | 96 | 102 | 94 | 88 | 84 |
  | 2025–26 | 96 | **117** | 99 | 99 | 102 | 86 | 88 |

- **Tuesday is the biggest day in every era since the boom.** It's the most common weekday among the top 10% of spike days:
  - 2023–24: 27 Tuesdays among 74 spike days, vs about 11 expected by chance
  - Boom era: 8 of 28
  - 2019: 5 of 37, which is no Tuesday effect
  
  This fits Titled Tuesday, Chess.com's weekly online tournament for titled players. The tournament itself isn't verified
  in the data: no stream-level check yet.
- **Twitch's weekly cycle is the opposite of search's:** weekends are low on Twitch (Sat −12%, Sun −5 to −16%) but high
  in Google searches (F16). That fits a split: a hard core watches scheduled events midweek, and casual players search and play on weekends.
- **Event spikes in the boom era are midweek too.** Top days vs the surrounding month:

  | Days | Spike | Event |
  |---|---|---|
  | 14–15 Feb 2021 | up to 55.3k avg, x1.85 | PogChamps 3 opening |
  | 19–20 Apr 2021 | x1.7–1.8 | Not identified |
  | 16 Jan 2021 | x1.75 | Not identified (BlockChamps?) |

- **Second-biggest day ever: Fri 3 Dec 2021,** 53.3k average viewers. Likely World Championship Game 6, Carlsen vs Nepomniachtchi,
  the longest game in world championship history. That's to be verified.
- Figures: `visuals/out/15_twitch_weekday.png` (weekly cycle), `17_boom_daily.png` (Mar 2020–Dec 2021 day by day: the summer-2020 bump, the run-up after The Queen's Gambit, the PogChamps 3 peak and the World Championship spike) · Data: `data/processed/twitch_weekday.csv` · Script: `src/twitch_weekday.py`

### F18 Big events and Twitch: title fights now move it most · `USE WITH CARE`
- Event list with dates and sources: `data/raw/events/online_chess_events.csv` (16 events, 2020–2026).
- Twitch Chess viewers during each event, average day vs the median day of the 4 weeks before:

  | Event | Dates | Change |
  |---|---|---|
  | Candidates 2026 (Cyprus) | 28 Mar–16 Apr 2026 | **+220%** (10 Apr: 35k, 13x the usual day) |
  | World Championship Carlsen–Nepomniachtchi | 26 Nov–10 Dec 2021 | +178% (3 Dec: 53k) |
  | World Championship Ding–Gukesh | 25 Nov–12 Dec 2024 | +138% |
  | BlockChamps (Botez, Minecraft streamers) | 16 Jan 2021 | +121% (43k) |
  | Magnus Carlsen Invitational | 18 Apr–3 May 2020 | +108% |
  | PogChamps 1 | 5–19 Jun 2020 | +102% |
  | Candidates 2024 (Toronto) | 3–21 Apr 2024 | +93% (last round 21 Apr: 18k) |
  | PogChamps 6 | 29 Apr–2 May 2025 | +57% |
  | PogChamps 3 | 14–23 Feb 2021 | +53% (all-time peak 15 Feb: 55k daily avg, 370k concurrent) |
  | PogChamps 4 | 29 Aug–12 Sep 2021 | +38% |
  | PogChamps 5 | 26–30 Jul 2023 (year not verified) | +35% |
  | World Championship Ding–Nepomniachtchi | 9–30 Apr 2023 | +23% |
  | FIDE Online Olympiad | 25 Jul–30 Aug 2020 | +17% |
  | PogChamps 2 | 21 Aug–6 Sep 2020 | −2% |
  | The Queen's Gambit released | 23 Oct 2020 | −15% (no immediate Twitch effect: the climb came over the next 3 months) |
  | Ludwig's Mogul Chessboxing | 11 Dec 2022 | −30% (streamed on YouTube, so it doesn't show on Twitch) |

- **The story shifts over time.** In 2020–21, streamer and celebrity events (PogChamps, BlockChamps) drove the peaks.
  Since 2022 the biggest spikes are elite over-the-board title fights (World Championships, Candidates).
  The new audience stayed interested in top-level chess even after the celebrity events faded.
- **Caveats:**
  - These are Twitch-only, daily averages, not peak concurrent viewers.
  - The baseline is the 4 weeks before each event, so an event that follows another one looks smaller.
  - Unexplained spikes remain: 19–20 Apr 2021, 17 Jun 2022.
- Figures: `visuals/out/21_event_lift.png` (bars) and `22_event_timeline.png` (daily line 2020–2026 with events marked) ·
  Data: `data/processed/twitch_event_lift.csv`

---

### F20 Who led YouTube chess: thechesswebsite and ChessNetwork, then agadmator, then GothamChess · `USE WITH CARE`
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
- Figure: `findings/figures/F20_youtube_chess_leaders.png` · Data: `data/raw/youtube_chess/` · Script: `findings/figures.py` (`youtube_leaders`), scraping code in `src/youtube_wayback_subs/`

## In person (FIDE)

### F04 Collapse and return to trend, not above it · `SOLID`
- Active players, counted as rating changed or first rating:
  - 167k (2019) → 105k (2020) → 101k (2021) → 146k (2022) → 209k (2025)
  - On FIDE's own flags: 173.5k (2019) → 212k (2025).
- The 2016–19 pace (+4.4% a year) projects about 216k for 2025, and the actual figure is about 209k. **In-person chess is back on its old trend, not above it.**
- Don't use FIDE's flag count for 2020. FIDE froze the flags, so it reads 188k when real activity was about 105k.
- Figures: `visuals/out/19_fide_active_world.png` (single line, no 2020 gap; preferred over 02), `20_fide_age_histogram.png` (2019 vs 2025 by age group), `02_fide_active.png`, `10_fide_age_groups.png` · Data: `data/processed/fide_active_age_long.csv`, `fide_summary.csv` · Scripts: `src/fide_baseline.py`, `src/fide_lists.py`

### F05 The board got young · `SOLID`
- Median age of active players: 36 (2005) → 32 (2019) → 26 (2025).
- Change in active players, 2019 → 2025:
  - 14–17: +60%
  - 18–24: +55%
  - 35–49: −1%
  - 50–64: 0%
- 84% of the net growth since 2019 came from players under 30. Players aged 14–17 are now the largest age group.
- Figures: `visuals/out/10_fide_age_groups.png`, `05_fide_ages.png`
- Who the online audience is, and whether the two link: see F19 (correlation only).

- **By age group, 2019 → 2025** (chart 20, active players):

  | Age | Change |
  |---|---|
  | Under 10 | +29% |
  | 10–14 | +33% |
  | **15–19** | **+65%** |
  | **20–24** | **+51%** |
  | 25–34 | +29% |
  | 35–44 | +4% |
  | 45–54 | −9% |
  | 55–64 | +5% |
  | 65+ | +28% |

  Teens and young adults grew most, and the middle-aged are flat. The 65+ rise is likely existing players ageing into the band rather than newcomers (not yet tested) (see F06: first-year players aged 30+ were down 18%).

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
- **Coming back and growing are different things.** Active players in 2019 → 2021 → 2025 (chart 23):
  - India: 11.9k → 5.4k → 18.0k. Only 51% of its old players came back, yet it is 52% bigger: newcomers more than replaced the ones who left.
  - Netherlands: 3.0k → 3.0k → 4.5k with 89% back, so mostly the same players plus new ones.
  - Spain hardly dipped (15.6k → 15.8k → 18.4k). Iran and Turkey are still below 2019. Russia (11.1k → 7.0k) is the sanctions story.
  - Figure: `visuals/out/23_before_after_countries.png`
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
- The full series, with 2019 = 100:
  - 2016 starts above 100 in both groups: first-year numbers were drifting down before the pandemic.
  - 2020: 37 vs 26
  - 2021: 66 vs 42
  - 2024: 154 vs 164. The long-lockdown group ends slightly higher, which is the catch-up.
- **Robustness check (2026-12-11): it holds.** Shorter-lockdown countries got new players back sooner, in every version tested:
  - **Threshold:** short vs long lockdown in 2022, pooled, at three cut-offs:

    | Cut-off | Short | Long |
    |---|---|---|
    | 500 days | 111 | 91 |
    | 600 days | 114 | 84 |
    | 700 days | 103 | 77 |

  - **Typical federation instead of pooled:** 105 vs 80 in 2022 (median federation, at least 30 first-year players in 2019).
  - **Without the five biggest federations** (India, Russia, Spain, Iran, France): 107 vs 82.
  - **Rank correlation** between lockdown days and a federation's 2022 index: −0.45. It fades to −0.33 in 2023 and −0.02 in 2024,
    so the gap was about timing and had closed by 2024.
- **Caveat:** Spain reached 304 in 2024 despite 896 lockdown days. This is probably a rating-policy change (open question 9), and it pulls the long group up in 2024–25.
- Figure: `visuals/out/18_reopening.png` · Data: `data/processed/fide_first_year_by_lockdown.csv` · Script: `src/reopening.py`
- Per-federation counts: `data/processed/fide_first_year_by_fed.csv`

### F11 Where the new players come from · `USE WITH CARE`
- Of the increase in first-year players (2018–19 → 2024–25): India 19%, Spain 13%, France 8%, USA 3%. Russia, Iran and Turkey fell.
- Spain and France doubling could be federation policy, such as FIDE-rating school events, rather than more interest. That needs a source.

### F12 FIDE's 2024 rating change · `SOLID` (method note)
- Between the Jan 2024 and Jan 2025 lists, every rating below 2000 rose by 0.4 × (2000 − R), and the floor went from 1000 to 1400. This shows exactly in the lists.
- Any rating-based number that crosses 2024 must be converted back to the old scale first.
- The jump in new players' median first rating (about 1290 → 1570) is the rule change, not stronger newcomers. Don't use it.

### F21 Over the board, fast chess grew while classical stalled; online, the mix didn't move · `USE WITH CARE` (2026-12-14)
**Source:** FIDE January lists, active players per list (`data/processed/fide_time_controls.csv`); Lichess time-control sample (`lichess_time_controls.csv`).
- **Active FIDE players, 2019 → 2025 activity year** (totals, then the change):
  - standard 173,542 → 211,925: +38,383, **+22%**
  - rapid 99,684 → 183,358: +83,674, **+84%**
  - blitz 65,293 → 112,717: +47,424, **+73%**
- So the fastest *percent* growth is rapid, then blitz. Rapid also added the most players. "The rise in blitz" is real, but it belongs to a wider shift toward faster rated OTB chess, not to blitz alone.
- **Ratio to standard:** for every 100 active standard players there were 38 blitz players in 2019 and 53 in 2025. For rapid the ratio went from 57 to 87.
- **The pandemic hit blitz harder:** 2021 active vs 2019 was blitz −20% (51,957), rapid −14% (85,804), standard −14% (149,377). Blitz also recovered later: it passed 2019 only in 2023.
- **Online, blitz's share stayed flat:** about 47% of Lichess games from 2015 to 2026 (F03). Online blitz grew with the whole boom but didn't gain share. The shift to faster time controls is an OTB story.
- **Online blitz grew in volume, but only with everything else, and it stopped in 2021.** Lichess rated games × the sampled blitz share (Jan and Jul samples; Lichess only, games not players):
  - 2019: 16–17M blitz games a month
  - 2021: about 46M a month (×2.7)
  - 2022–2026: flat to slightly down, 41–49M a month
  - Share stayed around 47–52% throughout.
  - So online, blitz boomed with the pandemic and then plateaued. Over the board, blitz keeps climbing every year (active players 65K in 2019, 81K in 2023, 113K in 2025) and is outgrowing classical. The ongoing rise is an OTB story.
- **Monthly lists confirm it, in rated *games* too** (`data/processed/fide_monthly.csv`, the Gms column of 60 monthly lists; games counted in the month they were rated):

  | rated OTB games | 2019 | 2023 | change |
  |---|---|---|---|
  | standard | 3,010,068 | 2,859,023 | **−5%** |
  | rapid | 1,684,577 | 2,288,490 | **+36%** |
  | blitz | 1,338,974 | 1,673,099 | **+25%** |

  - Share of all rated OTB games: rapid 27.9% → 33.6%, blitz 22.2% → 24.5%. By 2023 classical was still playing **fewer** rated games than in 2019, while both fast controls were well above.
  - Same month, Dec 2019 → Dec 2023 (removes the seasonal swing): blitz players 14,550 → 17,675 (+21%), rapid 21,353 → 27,976 (+31%), standard 54,563 → 52,676 (−3%).
- **The shutdown, month by month:** players with a rated standard game went from 54,070 (Feb 2020) to 2,843 (Apr) and 1,021 (May), a 98% drop. Rapid and blitz fell more than 99% (May 2020: 63 rapid and 37 blitz players worldwide).
- **FIDE-rated online play is too small to matter here:** all of Q2 2020 has 5,573 rapid and 8,496 blitz games, about 2% of a normal quarter. Whatever FIDE rated online in 2020–21 can't explain the growth.
- **When each was back at its 2019 level (same month a year earlier):** blitz from about Jul 2022 (12,157 vs 11,084 in Jul 2019), rapid from about May 2022, standard players from Jan 2023 (54,708 vs 52,047). Standard games are mixed month to month in 2023 and still 5% short for the year.
- **Still open:**
  - FIDE's rapid and blitz rating rules over 2019–2023. More events getting rated may account for part of the rise.
  - Which federations drive the fast-chess rise. Per-country counts by quarter are in `fide_quarterly_by_fed.csv`, but only for standard so far.

### F22 The board was getting younger long before the pandemic, and the kids play fast · `USE WITH CARE` (2026-12-14)
**Source:** FIDE January lists. `fide_first_year.csv` (first rating by age, 2005–2025); `fide_active_age_by_control.csv` (`src/fide_age_by_control.py`; active players by age, per list, 2014–2025).
- **Not a pandemic effect, a 20-year trend.** Under-18 share of first-time rated players (known age):
  - 26% (2005) → 41% (2011) → 47% (2015) → 53% (2019) → 54% (2023) → 60% (2025)
  - From 2014 to 2019 the share rose about 6 points, and from 2019 to 2025 about 7. The pandemic didn't bend the line.
- **What the pandemic did change is volume.** Under-18 newcomers were flat at 14.8–16.5K a year from 2015 to 2019, then 26.9K in 2024 and 28.2K in 2025, +78% on 2019. Same direction, bigger wave.
- **Kids drive the fast-chess rise more than anyone else, but adults sped up too.** Active players 2019 → 2025:

  | | under 18 | 18+ |
  |---|---|---|
  | standard | 51,290 → 71,204 (+39%) | 120,157 → 139,571 (+16%) |
  | rapid | 37,867 → 77,576 (+105%) | 60,589 → 104,711 (+73%) |
  | blitz | 24,651 → 47,614 (+93%) | 39,758 → 64,428 (+62%) |

  - Under-18s roughly doubled in rapid and blitz, against +39% in classical.
  - Each format's growth came about half from kids: rapid 47%, blitz 48%, standard 52% of the added players.
- **The crossover:** since 2023, more under-18s are active in rated **rapid** than in rated **classical**: 51,424 vs 50,486 in 2023, then 77,576 vs 71,204 in 2025. For adults, classical still leads (139,571 vs 104,711).
- Under-18 share of active blitz players: 30% (2014) → 38% (2019) → 43% (2025). A steady climb, like first ratings.
- **Caveats:**
  - Activity year 2020 looks inflated on every list, likely FIDE relaxing inactivity flags during COVID. Don't use 2020 as a level.
  - The rapid and blitz rating-rule question from F21 still applies.
  - Unknown birth year is about 1–2% of players.

## Between online and in person

### F19 The online audience is young, and so are the new rated players. A link between them is not shown. · `USE WITH CARE`
**The short version:** the Twitch audience skews young (solid), chess viewers skew young (one chess source), and the new Chess.com and rated
players are young too. They overlap in age. Nothing we found measures people moving from streams or YouTube to a board, so treat it as
correlation. The only direct accounts are press anecdotes and the federation's own opinion.

**(a) Is the audience young?**
- **Twitch overall, `SOLID`** (three independent sources, all pre-2023 or dated):
  - Twitch's own figure: 70% of viewers are 18-34 (internal data, global, 2022; C026).
  - Pew: 20% of US teens 13-17 ever use Twitch in 2022; 26% of boys, 13% of girls (C027).
  - US gamers, Oct 2021: 21% of 18-34 year olds often use Twitch for gaming/esports, vs 6% of 45-64 and 0% of 65+; 43% of 18-34 never use it (C028).
- **Chess viewers, `USE WITH CARE`** (one chess source for 2021, plus a 2026 estimate):

  | Chess.com Twitch + YouTube viewers, 2021 (C029) | Share |
  |---|---|
  | Under 18 | 5% |
  | 18-24 | 34% |
  | 25-34 | 31% |
  | 35-44 | 15% |
  | 45-54 | 8% |
  | 55+ | 7% |

  - By event on YouTube (C030): PogChamps quarter-final (22 Jun 2020) 18-24 was 47% and 25-34 was 38%. The Speed Chess Championship final and the World Championship final round (Dec 2021) skew a little older: 25-34 was 39% and 37%, and 18-24 was 33% and 32%. The blog's reading: 18-24 year olds prefer influencer events to elite chess.
  - Streams Charts (Dec 2026, C031, no screenshot): the Twitch "Chess" channel's most common viewer age is 20-24. GWI via a secondary site (C032): Twitch 16-24 41%, 25-34 32%.
  - YouGov, Jun 2024 (C033): 19% of US adults under 45 follow competitive chess at least somewhat closely (7% very, 12% somewhat), against 2% of those 45+.
- **Caveats:** young people are over-represented on nearly every platform (YouTube is used by 95% of US teens, Pew 2022), so "young" is not special to chess. Under-13s are not visible in platform analytics. Only 5% of Chess.com's broadcast viewers are under 18, while the biggest rated-play growth is among teens (F05), so **Twitch alone does not look like the teen entry route**. YouTube and short video look likelier, per the sources below.

**(b) Do young players say streams or YouTube got them into it?**
- **Chess.com's new members were young (online, not rated or OTB).** Per Chess.com's director of news (C034, C035): of 8.9M new registrations in each of Jan and Feb 2023, "The largest age group was 15- to 21-year-olds" and the second was 21-25. He ties it to Levy Rozman's Shorts breakthrough: "They’re the ones following YouTube Shorts and TikTok and getting hooked by these new methods." That is his opinion, not a test.
- **Executives and students (C036).** Chess.com's CEO: "People like Levy Rozman started to catch the interest of the junior high, high school, college-age dynamic... And once that happens, there’s more TikToks, more memes, and then kids are downloading the app." A 15-year-old in the Washington Post: "learning off YouTube and other social medias has been very entertaining." The same article says "It’s unclear what is driving the sudden adoration".
- **Online to over-the-board, from the federation (C037-C041):**
  - US Chess membership: 94,948 (end Feb 2020) → 51,777 (Apr 2021) → 100,179 (19 Feb 2023, first time above 100,000) → all-time high 117,716 (Feb 2024). On 1 Apr 2023, 61,420 of 104,645 members (58%) were 17 or younger.
  - US Chess's own explanation (Chess Life, May 2023): "Combine this with the tailwind from “The Queen’s Gambit” and the streaming boom, and our members came back in droves." It lists vaccines, kids back in school and a return to over-the-board play first, and its timeline says membership began to "spike sharply as more OTB opportunities arise". That is the federation's opinion; no data split the factors.
  - The annual report says growth was "fueled by a record-breaking number of new adults and youth". US Chess-rated OTB play was up (regular +63%, blitz +42%) while US Chess-rated online play was down (regular -53%) in the year to May 2023.
  - Minnesota (Star Tribune, Feb 2024; C041): a surge "among students who found the game online during the pandemic and now are eager to play in person"; the state association says event players have doubled since 2021 and nearly half its members are in K-12.

**Pairing with F05 (`SOLID` for the FIDE side):** the FIDE median age fell from 32 (2019) to 26 (2025), 84% of net growth was under 30, and active players aged 15-19 grew 65% and 20-24 grew 51%. Those are the same bands that dominated Chess.com's Jan-Feb 2023 registrations (15-21 and 21-25) and, at 18-34, its streaming audience. First-year players under 18 were 15.4k in 2018-19 and 27.5k in 2024-25 (F06). The ages line up. That is all it shows.

**What does not fit, or is missing:**
- **Timing.** Twitch chess peaked in Feb 2021 and fell about 90% (F14). The Chess.com youth wave came in Jan 2023 and rated first-year records in 2024-25. A Twitch-to-board route would need a long lag; press and Chess.com point to YouTube Shorts, TikTok and school word of mouth instead.
- **No survey** of over-the-board or rated players asks how they found chess (C042). No FIDE or ECF source gives a cause. The ECF's June 2025 membership analysis has age profiles but no cause and changed its junior membership rules in 2022-23. The US Chess data pages and Streams Charts blocked our browser. The NYT piece on Chess.com's push to children (24 Apr 2023) is paywalled and was not read.
- **Other explanations for young FIDE growth** are not ruled out: scholastic and federation programmes (F11: India, Spain, France), school vouchers inside US Chess's youth count, and reopening itself (F10). US Chess's youth share before 2020 was not found, so the 58% cannot show the board "got younger" on its own.
- **Not causal.** Say "overlap" or "the same generation", not "streamers brought kids to clubs".
- Figures/data: no chart yet. Sources are in `sources/news_articles.csv` (A085-A099) and screenshots M0100-M0115.

---


## Dropped (don't put these in the script)
- *"In-person chess came back bigger than ever, thanks to the pandemic."* It's back on its old trend (F04).
- *"New young players stick around better since the pandemic."* The +4–8 points is within the 20-year range.
- *"The Queen's Gambit brought a wave of girls into **rated tournament** chess."* It didn't (F09). Whether it raised
  female interest overall is still open, so don't claim either way yet.
- *"Women went from 10% to 16.5% of FIDE players"* (BBC). Not supported by the lists, and the definition is unknown.
- *The US 2016–17 return dip.* It was a bug in our own code (names were stuck to FIDE IDs). Fixed on 2026-12-11.

## Open questions (good tasks for an agent)
1. **Is the link between online and in-person play real?** (Partly done, F19: US Chess membership by year is in C037, ages overlap, and the federation and press say yes, but no survey measures it. Still open: first-hand accounts from Reddit/X and a survey of new rated players.) Find first-hand accounts of people who started online in 2020–21 and later joined a club or played a rated event (Reddit, X), and get US Chess membership by year. This is the story's ending and is still a gap.
2. Spain and France: did their federations start FIDE-rating school or junior events after 2021? Find a source.
3. What explains the return rate beyond lockdowns? Test club density, GDP per capita and region against F07.
4. Recompute the return rate by rating bracket on the 2018–19 definition. The earlier result (masters 90–95%, under 1400 63%) used 2015 comparisons.
5. Twitch and YouTube chess viewing since 2015: **partially answered in F14** (peak + collapse vs durable YouTube). Full monthly Twitch hours series still needed (Cloudflare).
6. How has chess teaching changed? (From Addison's script outline. No data yet.)
7. Check the North American Open attendance figures (article A041) and the Seattle club article (A039). Grok's directive covers these.
8. ~~Google Trends~~: done (F13). Still to do: identify what drove the Nov 2026 peak.
   - Lead only, not a finding: the FIDE World Championship ran 24 Nov-10 Dec 2026, and Chess Watch's most-watched list (A073) puts it first at a 1,111,722 peak. Check it against the Nov 2026 search peak (F13, F15).
9. **Chess.com's own numbers over time:** members, daily active users, games per day and records, from their blog,
   press releases and press coverage. One row per figure in `sources/news_articles.csv`, with the verbatim quote.
10. Twitch: mostly done. Monthly and daily data since Nov 2016 are in the repo (F14, F17). Still needed:
    - the events behind the spikes on 16 Jan 2021, 19–20 Apr 2021 and 3 Dec 2021
    - which streams make up Tuesday's audience (Titled Tuesday vs other shows)
    - whether big chess streamers moved to YouTube or Kick, and when
    - ~~YouTube chess channel subscribers over time~~: done (F20, from Wayback). Still needed: channel *views* over time (Social Blade blocked scripted access), and Magnus Carlsen and non-English channels
11. **App store rankings** for Chess.com and Lichess (the January 2023 #1 free app claim).
12. **Female interest outside rated play:**
    - US Chess membership by gender over time
    - Chess.com statements on women and girls signing up after The Queen's Gambit
    - surveys of who plays chess, broken down by gender (YouGov etc.)
    - female chess streamers' follower growth (e.g. the Botez sisters, 61K → 450K Twitch followers in 2020)
