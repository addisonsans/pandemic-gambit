# Google Trends export metadata
queries:
  - chess (worldwide) -> chess_worldwide_2015_2026.csv
  - queen's gambit (worldwide, alone) -> queens_gambit_worldwide_2015_2026.csv
geo: '' (worldwide)
timeframe: 2015-01-01 2026-12-01
scale: 0-100 relative interest (not absolute search volume)
granularity: monthly (pytrends returned month starts for this multi-year range)
exported: 2026-12-11
tool: pytrends
notes: |
  Values are relative to the peak within that CSV's query+geo+timeframe.
  Do not compare absolute levels across different CSV files.
  Dec 2026 in the chess series equals 100 and may be incomplete (partial month);
  treat late-2026 points with care. The Queen's Gambit series peaks at 100 in Nov 2020.
US chess series: rate-limited (HTTP 429) on 2026-12-11; not exported this run.
related multi-term (queen's gambit + chess.com + lichess): also 429; not exported.
