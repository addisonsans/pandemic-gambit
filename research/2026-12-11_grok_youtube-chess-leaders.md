# Who led the YouTube chess category over time (Grok, 2026-12-11)

Branch `grok/youtube-chess-leaders` (from main 1cc0396). Not pushed. Finding: F20 (renumbered from F18 on merge). Claims: C015-C025. Articles: A067-A084. Media: M0079-M0099. Sources: S20-S24.
Open questions touched: 5, 10 (YouTube subscribers, done in part), 8 (a lead for the Nov 2026 peak).

## Method
1. No official YouTube chess leaderboard exists, so the ranking is rebuilt from subscriber counts of a hand-picked set of ~20 chess channels.
2. Wayback Machine CDX lookups, then raw `id_` fetches of archived channel pages (`curl --compressed`), parsed with three layouts: pre-2020 HTML, 2020-22 c4TabbedHeader, 2022+ page header. Monthly sampling 2020-22, quarterly elsewhere, denser 2017-19 for the top channels. Result: `data/raw/youtube_chess/wayback_channel_subs.csv` (kept/unparsed/dropped, each row has its archive URL).
3. Live YouTube channel pages read on 2026-12-11 (`youtube_live_2026-12-11.csv`, screenshots M0085-M0089, M0098). Social Blade loaded for GothamChess only; every other page returned a Cloudflare check, which I did not pursue.
4. Pre-2018: Chess.com Head of Community Sam Copeland's bar-chart-race video (A067); I read the top 3 off frames at 1/2016, 9/2016, 9/2017 (M0080-M0082). Playback failed after 9/2017.
5. Cross-checks: Chess.com News May 2024 top-12 table (A068) and Sam's 18 Sep 2021 "1,170,000" (A067). Six channels match the table; GothamChess matches to within 10K.

## Timeline (top 3 by subscribers, nearest snapshot; see F20 for the table)
- 2010-2011 vorotjsov then jrobichess; thechesswebsite #1 from 2012 to 2017 (C019, pending, from video frames).
- Dec 2018: near three-way tie (ChessNetwork 327,857, agadmator 327,587, thechesswebsite 308,266 on 13 Dec). agadmator ahead by 29 Dec (342,620 vs ChessNetwork ~329.6K on 21 Dec) (C025).
- 2019 to Aug 2021: agadmator #1 (520K Dec 2019, 674K Jun 2020, 895K Dec 2020, 1M first on 7 Feb 2021, 1.13M Jun 2021).
- Sep 2021: GothamChess passes agadmator (1.16M each in our data; Chess.com says #1 on 18 Sep at 1,170,000). Since then GothamChess leads and has pulled away (9.4M vs GMHikaru 3.43M on 2026-12-11).
- The boom winners (Dec 2020 to Jun 2021): GothamChess 3.8x, GMHikaru 2.1x, BotezLive 1.8x. agadmator 1.3x, ChessNetwork 1.05x.

## Queen's Gambit / lockdown read
The lockdown (Jun 2020) and Queen's Gambit (Oct 2020) period did not change who was #1 (agadmator throughout). It changed who was #2-#3 and who grew fastest. The leader change came ten months after the show.

## xQc vs MrBeast verification (added scope)
- No source shows an xQc vs MrBeast game (C022). In PogChamps 3 (14 Feb-1 Mar 2021) xQc was in Group B and MrBeast in Group D, and xQc went into the championship bracket (lost 0-2 to Sardoche on 23 Feb) while MrBeast went to the consolation bracket (Liquipedia A081, text from search only). xQc did not play PogChamps 4 (Aug-Sep 2021), where MrBeast did. 
- The match that set the PogChamps 3 peak was xQc vs Rubius, group stage, Mon 15 Feb 2021 (A070, quote: "The peak of the competition was reached during the game between xQc and Rubius in the group stage: 375.1K viewers simultaneously watched the match."). So it does line up with the repo's 2021-02-15 date. Chess.com's schedule (A071, M0091) lists it at 12:20-1:35 Pacific Time, consistent with the repo's Streams Charts ~21:30 peak if UTC and p.m. (C023, pending).
- The numbers: 375,110 (Esports Charts / Chess Watch, all channels, A070/A084, C021 pending) vs 370,111 (Twitch Chess category, F14). Different measures of the same moment. No source ties a viewer number to xQc vs MrBeast, so none is given.
- Other viewership figures: PogChamps 1 peak 166,150; PC2 127,976; PC3 375,110 peak and 6,981,229 hours; PC4 78,125; PC5 182,042 (`pogchamps_viewership.csv`, Esports Charts text via search, not seen on the page). Chess.com says xQc vs Pokimane (20 Feb) topped 100,000 live (A072).
- xQc's famous game is a different one: xQc vs MoistCr1tikal, 10 Jun 2020, PogChamps 1, a six-move loss, "the most-watched chess clip ever captured on Twitch" (Chess.com, A082, C024).

## Articles on online chess breaking chess's elitist image
- WIRED, 2021-09-05 (A074, M0095): "Chess is being reinvented by Twitch streamers and celebrities, who prefer new formats to stuffy tradition".
- i-D, 2023-05-11 (A075, M0096): "...which also aid in combatting the stuffy elitism often associated with the game." (a cookie banner covers part of the screenshot).
- Also: Michigan Daily (A076, Chess.com's Brancato: "Chess kind of pigeonholed itself into this corner into being for old people..."), Le Point (A083, "image élitiste"), Chess.com's PogChamps history (A077, M0097: "changing the public perception of chess from a deadly serious game to one that could be fun").
- A076, A078, A081, A084 and A080-A083 quotes come from search-tool text, with no saved page (Michigan Daily gave a 403 browser-check, Esports Charts a Cloudflare page, Wikipedia agadmator a 429). They are flagged in the summaries; re-verify in a browser before using them on screen.

## Lead for open question 8 (not a finding)
FIDE World Championship 2026 (24 Nov-10 Dec 2026) is first in Chess Watch's most-watched list at a 1,111,722 peak (A073, M0093). The Nov 2026 YouTube-search peak (F15) and the Twitch uptick (F14) may be related. Unchecked.

## Gaps
- 2018: crossover bracketed to 13-29 Dec 2018, not a specific day. Pre-2018 ranks come from one video and end at 9/2017; no agadmator snapshot between mid-2016 and Nov 2018.
- 2026 Wayback pages mostly unparseable (new layout); the 2026 values are live reads.
- Magnus Carlsen, Alencuatro and non-English channels not sampled over time. Chess Talk's Jun 2020 point is 5 weeks off target.
- Samay Raina (12.5M, comedian) is outside the set by judgement.
- ID gap: main lacks the `news-youtube-trends` branch's M0051-M0078 and A051-A066, so I started at M0079 and A067. If that branch is merged first, there is no clash (IDs skip, not repeat). If not, the numbering has a gap.
- Subscribers are not views; Social Blade view history not collected.
