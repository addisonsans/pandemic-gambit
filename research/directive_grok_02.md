# Directive for Grok #2 (2026-12-08): verify, then fill the storyboard gaps

Read first: PROJECT_BRIEF.md, research/prompt_grok.md, research/storyboard_v1.md.
Deliver the same way as last time: rows in sources/news_articles.csv / media/MEDIA_REGISTER.csv,
files in media/, and notes in research/2026-12-XX_grok_<topic>.md. Run `python src/check_registers.py`
before you push. Push to branch `grok/directive-02`, or send a bundle.

Claude can't open these sites (BBC, NYT, Bloomberg, Lichess blog, Seattle Times, Review-Journal,
Sportico, Wayback Machine). You can, so part 1 is yours.

## Part 1: Verify (quote the page; don't paraphrase)
For each article, paste the **exact sentence or sentences** that contain each figure, and say **who the
article credits** for it. Put this in the notes file as a table with columns `article_id | figure | verbatim quote | attributed to`.

| ID | What to quote |
|----|---------------|
| A049 BBC | The 10% → 16.5% female share. **Exactly what base:** all FIDE-registered, rated, active or new? Who supplied it (FIDE, the reporter)? Our rating lists show 8.8% of active players, flat. |
| A048 BBC | 605M adults (a UN figure?); most-watched game on Twitch in 2021; App Store #1 in 2023. Plus every other statistic in the piece. |
| A050 BBC | $3.45bn / $7.66bn: who is the market-research firm? Also any figures on school, club or child participation. |
| A041 LVRJ | North American Open attendance: 664 (2014), 891 (2021), 985 (2022), 531 online (2020). Who said it? Get the full yearly series from the organizer (Continental Chess Association) if it's published. |
| A039 Seattle Times | Any membership or attendance numbers, the reopening date, and who the new players are (age, how they found chess). |
| A009 Sportico | "~10M games/day at start of 2020 → 17M after lockdown". Who is that credited to? |
| A013 NYT | Chess.com monthly active users: ~8M (Oct 2020) → ~17M (Apr 2022). Exact wording, and is the source Chess.com? |
| A018 Protocol | 18.3M hours watched (Jan 2021); 57M members vs 20M in 2017; "65–70% of online players on Chess.com". |
| A005 Lichess blog | "Player base doubled" and the 110k peak. Also any other numbers. |
| A004 Bloomberg | ~1M new Chess.com members a month; 2.8M in Nov 2020. (The Lichess 78M already matches our data.) |

## Part 2: Fill the gaps (one at a time, in this order)
1. **Q12, first-hand accounts that link online play to in-person play (the thesis, beat 6).** Reddit (r/chess, r/chessbeginners) and X posts from people who started online in 2020–21 and later joined a club or played their first rated OTB tournament. Wanted: 15–30 posts, each with URL, date, a quote, and whether the poster says they started online. Also the opposite: people who quit OTB and never came back.
2. **Club and organizer numbers after reopening (beat 3).** Other clubs or tournaments that published membership or attendance before and after 2020, like Arlington's (A040): the Marshall, Mechanics', Charlotte, London clubs, the World Open and the Chicago Open. Get the numbers with the quote.
3. **Federation membership (beat 6).** US Chess membership by year 2015–2025, from annual reports or board minutes; English Chess Federation; All India Chess Federation registrations. These are the best tie between online sign-ups and OTB play.
4. **FIDE rule changes we need to cite:**
   - the 2020 decision to freeze inactivity flags, which inflates the Jan 2021 active count
   - the 2024 rating-regulation changes. The median first rating of new players jumped from 1284 to 1571, and we think the rating floor was raised. We need FIDE's own page.
5. **Footage leads (beats 0 and 3):** the Candidates halt in March 2020 (FIDE or Chess24 YouTube); empty halls; packed OTB events in 2022–25. For each, the URL, timestamps and the channel. Don't download video into Git (media/video/ is gitignored); log it in MEDIA_REGISTER with `rights` filled in where you can.

Return evidence, not essays. If a figure isn't on the page, say so. Don't fill it from memory.
