# The Pandemic Gambit — Project Brief

*Shared instructions for any AI agent helping with research. Read this before doing anything.*

## Objective
Investigate how the COVID-19 pandemic affected the chess world in the years after it. **Online chess (playing, streaming, watching) and in-person chess (clubs, tournaments, rated players) are equal halves of one story**, and the relationship between them is the core question.

Final product: an independently researched, data-driven video essay, **10 minutes max**, that works for someone who doesn't care about chess *and* for someone who lived through it. The video is the product; the research repo is what makes it credible.

## Time window
**2015 to present.** Enough pre-pandemic years to show the trend before COVID, then everything since. Earlier data only when needed to explain something.

## Primary question
Years after the pandemic, how did it change the chess world, online and in person, and how did each side affect the other?

## Questions
**In person**
1. Did people go back to playing in person after the pandemic? When, and how fully?
2. How many chess clubs are there, worldwide and by country, and how did that count change from 2019 to now? Closures, openings, membership.
3. Did rated in-person players (FIDE, national federations) recover to 2019 levels, overshoot, or stay down?
4. What happened to tournaments: how many, how big, entry fees, prize funds?
5. Who plays in person now vs 2019: age, rating level, new vs returning?
6. Which countries recovered fastest or slowest?

**Online**
7. How big was the online boom in playing, and did it last?
8. How big was the boom in watching (Twitch, YouTube), and did it last?
9. What did streaming and *The Queen's Gambit* do to who discovers chess?

**Between them**
10. Did online players move into clubs and tournaments, or stay online?
11. Did online play replace in-person play for anyone, or add to it?

**News and first-hand accounts**
12. News articles, club newsletters, forum posts and interviews from 2020 to now on clubs closing, reopening, overflowing or struggling. These show what the numbers can't.

## Hypotheses (to test, not to prove)
| ID | Hypothesis |
|---|---|
| H01 | In-person chess collapsed in 2020-21 and has since recovered past 2019 levels. |
| H02 | The post-pandemic in-person growth is driven by new players who started online. |
| H03 | New in-person players skew younger and lower-rated than before 2020. |
| H04 | Recovery differed substantially across countries. |
| H05 | Clubs and tournaments grew in size more than in number (or the reverse). |
| H06 | Online play grew sharply in 2020-21, then plateaued. (Lichess: supported, see log) |
| H07 | Streaming and *The Queen's Gambit* produced distinguishable discovery spikes. |

## Normalization
- **Trends over time: raw counts.** World population grows ~1%/yr (~8% over 2019-26), small next to the swings being measured. State it once on screen; don't adjust every chart.
- **Country comparisons: per capita** (rated players per 100k people, World Bank population). Raw counts across countries just rank countries by size.
- **Age breakdowns: per age group** when claiming a group grew (e.g. juniors per 100k children), since age structures shift.
- Flag any claim where adjusting would change the conclusion.

## Rules
- **Return evidence, not essays.** No scripts, no thesis, no narrative.
- Every quantitative claim needs: claim, date/period, original source URL, publication date, quote or number, primary/secondary, confidence, limitations.
- Keep apart: correlation vs causation; registered accounts vs active players; spectators vs players; online vs physical.
- Report contradicting evidence. Don't infer causes from timing alone.
- New claims go in `CLAIMS_REGISTER.csv`; data sources in `sources/source_registry.csv`; news articles in `sources/news_articles.csv`; clips, images and screenshots in `media/MEDIA_REGISTER.csv` (see `media/README.md`).
- Run `python3 src/check_registers.py` after adding rows.

## Using this brief with an AI agent
Give the agent this brief and `research/prompt.md`, then name the question numbers you want it to work on. Any agent can take any question. Results go in `research/` as one file per run, e.g. `research/2026-12-08_grok_q2-q12.md`.

## Phases
Research comes before production. No production work until Phase 4 says there's a story.
1. **Discovery** — source inventory; is the question answerable?
2. **Data acquisition** — clean, documented, reproducible datasets
3. **Investigation** — trends, breaks, geography, competing explanations
4. **Editorial decision** — verify the strongest findings; pick the thesis or stop
5. **Script + storyboard** — ~1,200–1,400 words, scene by scene
6. **Production** — animation, narration, music, edit
7. **Review + publication** — fact-check, rights check, publish video and repo
