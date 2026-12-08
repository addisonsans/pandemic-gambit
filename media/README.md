# Media

Every clip, image, screenshot or audio piece that might go in the video gets **one row in `MEDIA_REGISTER.csv`**, whether or not the file itself is saved here. The register is the source of truth; the folders just hold copies.

## Folders
| Folder | What goes in it | In Git? |
|---|---|---|
| `video/` | Downloaded clips | No (too big). Keep locally; the register's `source_url` + timestamps are enough to re-find it |
| `audio/` | Audio clips | No |
| `images/` | Photos, thumbnails, graphics | Yes if under 5 MB |
| `screenshots/` | Screenshots of articles, stats pages, posts | Yes if under 5 MB |

Our own charts and animations go in `/visuals`, not here. This folder is for material made by other people.

## File names
`M0001_short-description.ext`, using the row's `media_id`. Example: `M0007_lichess-servers-down-tweet.png`.

## Register columns
| Column | What to put |
|---|---|
| `media_id` | Next unused `M####` |
| `type` | `video_clip`, `image`, `screenshot`, `audio`, `gif` |
| `title` | Short name |
| `what_it_shows` | One sentence, concrete: "Packed hall at 2023 Chicago Open, round 1" |
| `source_url` | Original page, post or video (not a re-upload if the original exists) |
| `creator` | Person or outlet that made it |
| `platform` | YouTube, Twitch, X, Reddit, news site, etc. |
| `published_date` | YYYY-MM-DD |
| `timestamp_in` / `timestamp_out` | For video/audio: start and end of the useful part, `mm:ss` |
| `local_file` | Path under `media/` if a copy is saved, else blank |
| `questions` | Brief question numbers it supports, e.g. `1;12` |
| `claim_ids` | `CLAIMS_REGISTER.csv` IDs it illustrates, if any |
| `rights` | `unknown`, `fair-use-candidate`, `cc`, `public-domain`, `permission-requested`, `permission-granted`, `own` |
| `rights_notes` | License name, who to ask, what they said |
| `use` | `evidence` (shows a fact), `b-roll` (mood/visual), `quote` (someone saying something) |
| `status` | `candidate`, `shortlist`, `rejected`, `in-cut` |
| `added_by` | `grok`, `claude`, `addison` |
| `added_date` | YYYY-MM-DD |
| `notes` | Anything else |

Leave `rights` as `unknown` unless you actually know. Rights get sorted out before production, not now.

## News articles
Articles go in `sources/news_articles.csv` (text sources, not visuals). If an article has a usable photo or chart, add that as its own row here and mention the `article_id` in `notes`.
