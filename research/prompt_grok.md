# Grok prompt: first-hand accounts (paste with PROJECT_BRIEF.md)

You are helping research an independent data-driven video essay, "The Pandemic Gambit": how COVID-19 affected the chess world in the years after it, online and in person. Online and in-person chess are equal halves of the story. The full brief, including the numbered question list, is in PROJECT_BRIEF.md.

Work on these questions: **12, plus first-hand material for 1, 2 and 10.** Search X, Reddit (r/chess, r/chessbeginners, city subreddits), chess forums and local news for posts from 2020 to now by clubs, organizers and players about: clubs closing, reopening, moving, running out of space or boards; tournament turnout vs before the pandemic; people who started online then joined a club or played their first tournament. Include post dates and links. Also look for any posted attendance or membership numbers from clubs or organizers.

Useful places to look (not exhaustive):
- In person: FIDE rating lists, national federation reports and membership numbers (US Chess, English Chess Federation, others), chess-results.com, attendance at major opens by year, club directories and their archived versions (Wayback Machine), local and national news.
- Online: Lichess database counts, Chess.com announcements, SullyGnome / TwitchTracker / Streams Charts for Twitch, Social Blade for YouTube channels.
- First-hand: news articles, club newsletters, Reddit and chess forum threads, interviews, 2020 to now.

For each finding give: claim; date or period; original source URL; publication date; supporting quote or number; primary or secondary; confidence (high/medium/low); limitations.

Prefer numbers over time (by year or month) over anecdotes, but do collect news and first-hand accounts for question 12. Report evidence that cuts against the "chess boom" story. Don't infer causes from timing alone. Note when a number counts registered accounts rather than active players.

Do not write a script or propose a thesis. Return a structured report plus a source table. Also list any existing videos, articles or studies covering similar ground.

## Where to put what you find
- **News articles:** one row each in `sources/news_articles.csv` (headline, outlet, URL, Wayback archive URL if you can make one, date, country, question numbers, 1-2 sentence summary, best quote, any numbers mentioned).
- **Clips, images, screenshots, posts worth showing on screen:** one row each in `media/MEDIA_REGISTER.csv`, following `media/README.md`. For video, give the timestamps of the useful part. Save images/screenshots under `media/images/` or `media/screenshots/` named `M####_short-description.ext`. Don't upload video files; the URL and timestamps are enough.
- Leave `rights` as `unknown` unless you actually know the license.
- Set `added_by` to `grok`.
