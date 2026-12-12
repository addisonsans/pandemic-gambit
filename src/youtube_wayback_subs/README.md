# youtube_wayback_subs

Scripts that rebuilt the YouTube chess-channel subscriber series for F18 (research/2026-12-11_grok_youtube-chess-leaders.md).
They are the working scripts from the session, copied unedited, so some paths still point at the original scratch folder
(`/workspace/yt-work`) and they need `curl`, Playwright with system Chrome (live.py, pw.py) and network access to web.archive.org.

- `channels.py`: the hand-picked channel list (channel id / user / handle).
- `ytparse.py`, `parse2.py`: parse the subscriber text out of an archived channel page (2020-22 layout, 2022+ layout, pre-2020 HTML).
- `sample.py`, `sample2.py`, `sample3.py`: Wayback CDX lookups and raw fetches (`id_` URLs, `curl --compressed`); outputs were samples*.csv.
- `sample_dec2018.py`: the daily Dec 2018 check that dates the agadmator/ChessNetwork crossover (C025).
- `analyze.py`: normalises localised strings ("1,74 Mio.", "580.000 Abonne"), rounds, and filters wrong-channel/junk points.
- `build.py`: nearest-snapshot lookup for the key dates.
- `live.py`, `pw.py`: live YouTube page reads and screenshots on 2026-12-11.

Cleaned output: `data/raw/youtube_chess/wayback_channel_subs.csv` (status kept/unparsed/dropped). Figure code: `findings/figures.py`.
