# Is the Twitch/chess audience young, and do young OTB players say streams/YouTube got them in? (Grok, 2026-12-11)

Branch `grok/twitch-age-otb-bridge` (from origin/main 5f4aa30). Not pushed. Finding: F19. Claims C026-C042. Articles A085-A099. Media M0100-M0115. Sources S25-S34.
Open question touched: 1 (online-to-club bridge). Brief questions 5, 8, 9, 10.

## ID numbering
Numbers continue after `grok/news-youtube-trends` (M0051-M0078, A051-A066) and `grok/youtube-chess-leaders` (M0079-M0099, A067-A084, C015-C025, S20-S24, F17). Main itself only goes to M0050/A050/C014/S19, so until those branches merge there is a gap in numbering, not a clash. **F-number clash:** main already has an F17 (Twitch Tuesday), and the youtube-chess-leaders branch also used F17; that branch has been renumbered to F18 (see its CLAUDE_PROMPT). This work uses F19.

## Method
- Web search plus page fetches, screenshots with headless Chrome (1600x1000), PDFs rendered with pdftoppm at 110 dpi.
- Every key_quote in news_articles.csv was checked as a substring of the saved page/PDF text, except A089 (Streams Charts, search-tool text only; the page gave a Cloudflare 403).
- Pages that blocked scripted access were not routed around: uschess.org/datapage (Cloudflare), Streams Charts, NYT (paywall).

## (a) Is the audience young?
| Source | Number | Notes |
|---|---|---|
| Twitch internal data via Amazon Ads (C026) | 70% of viewers 18-34 | global, 2022, not chess |
| Pew teens 2022 (C027) | 20% of US teens use Twitch; boys 26%, girls 13% | any use |
| Morning Consult via Statista (C028) | 21% of US gamers 18-34 often use Twitch for gaming/esports; 45-64 6%; 65+ 0% | Oct 2021 |
| Chess.com Twitch+YouTube viewers 2021 (C029) | under 18 5%; 18-24 34%; 25-34 31%; 35-44 15%; 45-54 8%; 55+ 7% | Chess.com blog |
| PogChamps QF on YouTube, 22 Jun 2020 (C030) | 18-24 47%; 25-34 38% | VOD views |
| Streams Charts, Twitch Chess channel (C031) | most common age 20-24 | 2026 estimate, pending |
| YouGov Jun 2024 (C033) | under-45s 7% very + 12% somewhat closely follow competitive chess; 45+ 2% | US adults |

## (b) Did young OTB players say streams/YouTube got them in?
- Direct evidence is thin. Chess.com's director of news says the Jan-Feb 2023 registration wave (8.9M a month) was led by 15-21 year olds and attributes it to Rozman's YouTube Shorts/TikTok (C034, C035). Chess.com's CEO says similar (C036). Both are about online sign-ups.
- US Chess says its membership recovery was helped by "The Queen's Gambit and the streaming boom" but lists reopening first (C039). Its timeline says membership spiked "as more OTB opportunities arise". Membership went 94,948 (Feb 2020) → 51,777 (Apr 2021) → 117,716 (Feb 2024) (C037); 58% of members were 17 or younger on 1 Apr 2023 (C038).
- Star Tribune: students "found the game online during the pandemic and now are eager to play in person"; Minnesota event numbers doubled since 2021 (C041).
- No survey of OTB or rated players asking how they found chess (C042).

## Contradicting or complicating evidence
- Twitch peaked Feb 2021 and fell about 90% (F14); the youth wave on Chess.com was Jan 2023 (C034) and FIDE first-year under-18 records were 2024-25 (F06). Timing does not support Twitch as the main route; YouTube (95% of US teens, Pew 2022) and short-form video look likelier, but that is the sources' opinion.
- Only 5% of Chess.com broadcast viewers in 2021 were under 18 (C029), while the largest rated growth is teens (F05). Under-13s are invisible in platform analytics.
- US Chess's own timeline credits reopening of OTB events (C037/C039 note). Youth memberships in US Chess are often school vouchers.
- Other explanations for young FIDE growth (F10, F11) are not excluded.

## Gaps
- No pre-pandemic US Chess youth share, no age breakdown of FIDE players by country of origin of interest.
- Twitch chess viewer age for 2020-22 comes only from Chess.com's own blog; Twitch/Streams Charts did not publish chess-specific 2020-22 age data we could find.
- First-hand accounts (Reddit/X) not collected; NYT article (24 Apr 2023) not read; ECF membership analysis (Jun 2025) read but not registered (it shows age profiles for 2023/24 and Jun 2025 and says nothing on cause; the ECF changed its junior membership rules in 2022-23, so year-on-year comparisons are confounded).
- Pew adults: the 2021 Pew adult survey did not include Twitch, so no adult Pew age figure.

## Files
`FINDINGS.md` (F19, open question 1), `CLAIMS_REGISTER.csv`, `sources/news_articles.csv`, `sources/source_registry.csv`, `media/MEDIA_REGISTER.csv`, `media/screenshots/M0100_...M0115_*.png`.
