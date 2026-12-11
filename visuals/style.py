"""House style for every Pandemic Gambit chart. Import this; don't style charts by hand.

    from style import frame, line, pandemic_band, event, save, ONLINE, IN_PERSON

Built for 1080p video: dark surface, large type, thick lines. Each chart is saved three ways:
  out/<name>.png              1920x1080 on the dark surface (drop straight into the edit)
  out/<name>_alpha.png        same, transparent background (composite in After Effects)
  out/<name>.svg              vector, for animating parts separately

Colors are checked for colorblind safety (dataviz validator, dark mode, all pairs: PASS).
Online is ALWAYS blue and in-person ALWAYS orange, in every chart, so viewers learn them once.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mticker  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib import font_manager  # noqa: E402

OUT = Path(__file__).with_name("out")
for _f in Path(__file__).with_name("fonts").glob("*.ttf"):  # Inter, bundled so every machine matches
    font_manager.fontManager.addfont(str(_f))

# --- color roles -------------------------------------------------------------------------
SURFACE = "#191919"
TEXT = "#efefef"        # titles, end labels
TEXT_2 = "#9c9c9c"      # subtitles, ticks, source line, annotations
GRID = "#303030"
BASELINE = "#474747"
BAND = "#232323"        # pandemic shading

ONLINE = "#338ced"      # blue: online play
IN_PERSON = "#e76624"   # orange: over-the-board
WATCHING = "#00a888"    # aqua: streaming / video viewership
CONTEXT = "#6b6b6b"     # gray: comparison lines, "everything else"
# Max three colored series per chart (palette validated for 3). More -> gray the rest or split charts.

# --- sizes (pixels at 1920x1080) ---------------------------------------------------------
W, H, DPI = 1920, 1080, 100
PX = 72 / DPI           # matplotlib sizes are points; 1px = 0.72pt at this DPI
FONT = "Inter"          # install visuals/fonts/*.ttf on your machine for AE titles too
TITLE, SUBTITLE, TICK, LABEL, SOURCE = 54, 32, 26, 28, 20
LINE_W = 6              # data lines
END_DOT = 11            # radius-ish of the end marker
RING = 4                # surface-colored ring around dots

# Title-safe area: everything inside 6% horizontal / 8% vertical margins.
LEFT, RIGHT, TOP, BOTTOM = 0.09, 0.87, 0.76, 0.14

# Study window: every time chart runs from here to the latest data unless there's a reason not to.
START = pd.Timestamp("2015-01-01")
END = pd.Timestamp("2026-12-31")

PANDEMIC = (pd.Timestamp("2020-03-01"), pd.Timestamp("2021-12-31"))
EVENTS = {
    "lockdowns": pd.Timestamp("2020-03-15"),
    "queens_gambit": pd.Timestamp("2020-10-23"),
}

plt.rcParams.update({
    "font.family": FONT,
    "text.color": TEXT,
    "axes.facecolor": SURFACE,
    "figure.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
    "axes.edgecolor": BASELINE,
    "axes.labelcolor": TEXT_2,
    "xtick.color": TEXT_2,
    "ytick.color": TEXT_2,
    "xtick.labelsize": TICK * PX,
    "ytick.labelsize": TICK * PX,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": GRID,
    "grid.linewidth": 1.5 * PX,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "xtick.major.pad": 14,
    "ytick.major.pad": 14,
    "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round",
    "svg.fonttype": "none",     # keep text as text in SVGs, editable in AE/Illustrator
})


def frame(title: str, subtitle: str = "", source: str = ""):
    """Blank 1920x1080 chart with title, subtitle and source line. Returns (fig, ax)."""
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    ax = fig.add_axes([LEFT, BOTTOM, RIGHT - LEFT, TOP - BOTTOM])
    fig.text(LEFT, 0.915, title, fontsize=TITLE * PX, fontweight="semibold", color=TEXT, va="baseline")
    if subtitle:
        fig.text(LEFT, 0.855, subtitle, fontsize=SUBTITLE * PX, color=TEXT_2, va="baseline")
    if source:
        fig.text(LEFT, 0.045, f"Source: {source}", fontsize=SOURCE * PX, color=TEXT_2, va="baseline")
    ax.spines["bottom"].set_linewidth(2 * PX)
    ax.set_axisbelow(True)
    return fig, ax


def line(ax, x, y, color: str, label: str | None = None, value_fmt=None, z: int = 3, end: bool = True):
    """Data line with a ringed end dot and an end label ('Online  95M'). Label text stays white."""
    x, y = list(x), list(y)
    ax._first_x = min(getattr(ax, "_first_x", x[0]), x[0])  # save() starts the x axis here
    ax.plot(x, y, color=color, linewidth=LINE_W * PX, zorder=z)
    if not end:
        return
    ax.scatter([x[-1]], [y[-1]], s=(END_DOT * 2 * PX) ** 2, color=color, edgecolor=SURFACE,
               linewidth=RING * PX, zorder=z + 1)
    text = label or ""
    if value_fmt:
        text = f"{text}  {value_fmt(y[-1])}".strip()
    if text:
        ax.annotate(text, (x[-1], y[-1]), xytext=(18, 0), textcoords="offset points",
                    fontsize=LABEL * PX, color=TEXT, va="center", fontweight="medium",
                    annotation_clip=False)


def pandemic_band(ax, label: str = "Pandemic"):
    """Shade March 2020 to end of 2021, labeled at the top."""
    a, b = PANDEMIC
    ax.axvspan(a, b, color=BAND, zorder=0, linewidth=0)
    ax.text(a + (b - a) / 2, 1.02, label, transform=ax.get_xaxis_transform(), ha="center", va="bottom",
            fontsize=TICK * PX, color=TEXT_2)


def event(ax, when, text: str, y: float = 0.97, align: str = "right"):
    """Thin vertical marker for a dated event, labeled near the top of the plot.
    Put the label on the side away from the data (align='right' = text left of the line)."""
    when = pd.Timestamp(when)
    ax.axvline(when, color=BASELINE, linewidth=2 * PX, zorder=1)
    dx = -10 if align == "right" else 10
    ax.annotate(text, (when, y), xycoords=("data", "axes fraction"), xytext=(dx, 0), textcoords="offset points",
                ha=align, va="top", fontsize=(TICK - 2) * PX, color=TEXT_2)


def years_axis(ax, start=START, end=END):
    """Year ticks over the study window (2015 to now) by default."""
    ax.set_xlim(pd.Timestamp(start), pd.Timestamp(end))
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def compact(v: float) -> str:
    """12,345,678 -> 12M; 45,300 -> 45K; 950 -> 950."""
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= div:
            n = v / div
            return f"{n:.0f}{suf}" if n >= 10 else f"{n:.1f}{suf}".replace(".0", "")
    return f"{v:,.0f}"


def y_compact(ax, top: float | None = None):
    """Y axis from zero with compact tick labels (0, 25M, 50M...)."""
    ax.set_ylim(0, top)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: compact(v)))
    ax.yaxis.set_major_locator(mticker.MaxNLocator(5, steps=[1, 2, 2.5, 5, 10]))


def save(fig, name: str):
    """Write <name>.png, <name>_alpha.png and <name>.svg into visuals/out/.
    Line charts are anchored: the x axis starts exactly at the first data point, so no line floats."""
    OUT.mkdir(exist_ok=True)
    for ax in fig.axes:
        if hasattr(ax, "_first_x"):
            ax.set_xlim(left=ax._first_x)
    fig.savefig(OUT / f"{name}.png", dpi=DPI)
    fig.savefig(OUT / f"{name}.svg")
    for obj in [fig, *fig.axes]:
        obj.patch.set_alpha(0)
    fig.savefig(OUT / f"{name}_alpha.png", dpi=DPI, transparent=True)
    plt.close(fig)
    return OUT / f"{name}.png"


def hbars(ax, labels, values, color: str, fmt=lambda v: f"{v:+.0f}%", highlight=None):
    """Horizontal bars, largest at top, value at each bar end. `highlight` = labels to keep colored;
    the rest go gray. Zero line drawn; works with negatives."""
    pos = ax.get_position()
    ax.set_position([0.20, pos.y0, RIGHT - 0.20, pos.height])  # room for category names
    pairs = sorted(zip(labels, values), key=lambda p: p[1])
    ys = range(len(pairs))
    cols = [color if highlight is None or lab in highlight else CONTEXT for lab, _ in pairs]
    ax.barh(list(ys), [v for _, v in pairs], height=0.62, color=cols, zorder=3)
    ax.set_yticks(list(ys), [lab for lab, _ in pairs], fontsize=TICK * PX, color=TEXT)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True, color=GRID, linewidth=1.5 * PX)
    ax.axvline(0, color=BASELINE, linewidth=2 * PX, zorder=4)
    ax.spines["bottom"].set_visible(False)
    span = max(abs(v) for _, v in pairs)
    for y, (_, v) in zip(ys, pairs):
        ax.annotate(fmt(v), (v, y), xytext=(12 if v >= 0 else -12, 0), textcoords="offset points",
                    ha="left" if v >= 0 else "right", va="center", fontsize=LABEL * PX, color=TEXT)
    lo = min(0, min(v for _, v in pairs))
    ax.set_xlim(lo - span * (0.18 if lo < 0 else 0), max(v for _, v in pairs) + span * 0.18)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:+.0f}%" if v else "0"))


def columns(ax, x, values, color: str, labels: dict | None = None):
    """Vertical bars over time. `labels` = {x: text} for the few bars worth labeling."""
    ax.bar(x, values, width=pd.Timedelta(days=240), color=color, zorder=3)
    ax.set_xticks(list(x), [f"{d:%Y}" for d in x])  # year label under its own bar
    for k, text in (labels or {}).items():
        v = dict(zip(x, values))[k]
        ax.annotate(text, (k, v), xytext=(0, 10), textcoords="offset points", ha="center", va="bottom",
                    fontsize=LABEL * PX, color=TEXT)


AXIS = TICK - 4  # axis title size (px)


def axis_labels(ax, x: str | None = None, y: str | None = None):
    """Axis titles: small, gray, never competing with the data. Every chart gets them."""
    if x:
        ax.set_xlabel(x, fontsize=AXIS * PX, color=TEXT_2, labelpad=10)
    if y:
        ax.set_ylabel(y, fontsize=AXIS * PX, color=TEXT_2, labelpad=14)


def fig_axis_labels(fig, x: str | None = None, y: str | None = None, left: float = LEFT):
    """One shared pair of axis titles for small multiples."""
    if x:
        fig.text((left + RIGHT) / 2, 0.085, x, ha="center", va="top", fontsize=AXIS * PX, color=TEXT_2)
    if y:
        fig.text(left - 0.055, (TOP + BOTTOM) / 2, y, rotation=90, ha="center", va="center",
                 fontsize=AXIS * PX, color=TEXT_2)
