# findings/

Supporting graphs for `FINDINGS.md`.

- `figures/F##_name.png|svg|_alpha.png`: the number matches the finding in FINDINGS.md (F07 = finding F07).
- Build all of them with `.venv/bin/python findings/figures.py`. Each figure is a function there, uses
  `visuals/style.py`, and reads only from `data/processed/`.
- Adding a figure: write a function in `figures.py`, name the output after its finding, and link it from that
  finding in FINDINGS.md. Video-ready versions go in `visuals/charts.py` (numbered 01, 02, ...) once the story uses them.
