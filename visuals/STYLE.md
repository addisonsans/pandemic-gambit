# Chart style

Every chart goes through `style.py`. Add new charts as functions in `charts.py`; run `.venv/bin/python visuals/charts.py`.

## Colors (fixed meaning, every chart)
| Role | Hex | Use |
|---|---|---|
| Online play | `#338ced` blue | Lichess, Chess.com games/players |
| In person | `#e76624` orange | FIDE, federations, clubs, tournaments |
| Watching | `#00a888` aqua | Twitch, YouTube viewership |
| Context | `#6b6b6b` gray | reference lines, comparison series, "everything else" |

Max three colored series per chart (the palette is colorblind-validated for three). Anything more is gray or a separate chart.

Surface `#191919`; main text `#efefef`; secondary text `#9c9c9c`; gridlines `#303030`; pandemic band `#232323`.

## Type
Inter (bundled in `fonts/`; install it on your machine so After Effects titles match). Sizes at 1920x1080: title 54px semibold, subtitle 32px, end labels 28px, ticks 26px, source 20px.

## Rules
- **Title says the finding** ("In-person chess came back bigger"), subtitle says the measure ("Players who played at least one FIDE-rated game that year").
- **Lines are anchored:** the x axis starts at the first data point, never with empty space before the line (`save()` does this automatically). Yearly points sit on their year tick (Jan 1).
- **Y axis starts at zero.** Compact ticks: 0 / 50K / 100K.
- **Label line ends** with name + latest value; no legend box when end labels do the job; no numbers on every point.
- **Time window: 2015 to present** (`style.START`), unless a chart needs earlier data to make its point.
- **Pandemic band** (Mar 2020 to Dec 2021) on every time chart, so viewers always know where they are.
- **Event markers** (lockdowns, The Queen's Gambit) are thin gray lines labeled at the top, text on the side away from the data.
- **Missing data is a gap**, never a bridged line. Say why in the source line.
- **Source line on every chart**, bottom left.
- One axis only. Two measures with different scales -> two charts, or index both to 100.
- Lines 6px, end dots with a surface-colored ring. Horizontal gridlines only.

## Outputs (`out/`)
| File | Use |
|---|---|
| `NAME.png` | 1920x1080 on the dark background: drop straight into the edit |
| `NAME_alpha.png` | transparent background: composite over footage in AE |
| `NAME.svg` | vector with live text: animate parts separately in AE/Illustrator |

- **Label both axes on every chart** (`axis_labels(ax, x, y)`; small multiples use `fig_axis_labels(fig, x, y)`). Small and gray, so the data stays the focus.
