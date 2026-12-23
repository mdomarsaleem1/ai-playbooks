"""AI Playbooks exhibit helpers.

Every exhibit gets a full-sentence action title, a one-line subtitle with units,
a source line bottom left, one accent color for the point and grey for the rest.
See STYLE.md section 4.
"""
from __future__ import annotations
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, INK, SUB, GREY, RED = "#1F5FBF", "#1A1A1A", "#5F6368", "#B9B9AE", "#D9534F"
RULE, HEADER = "#DDDDDD", "#F2F2F2"
GRADES = {"A": "#CAECC8", "B": "#CCE3FD", "C": "#F9DCA4", "D": "#F9BEBE"}

for f in fm.findSystemFonts():
    if "Inter" in os.path.basename(f):
        fm.fontManager.addfont(f)
plt.style.use(os.path.join(HERE, "aiplaybooks.mplstyle"))


def frame(fig, title: str, subtitle: str, source: str) -> None:
    """Add the action title, subtitle and source line that every exhibit carries."""
    fig.text(0.02, 0.97, title, fontsize=17, fontweight="semibold", color=INK, va="top")
    fig.text(0.02, 0.905, subtitle, fontsize=11, color=SUB, va="top")
    fig.text(0.02, 0.02, source, fontsize=9, color=SUB, va="bottom")


def bar(labels: list[str], values: list[float], highlight: int, title: str, subtitle: str,
        source: str, fmt=lambda v: f"{v:,.0f}", path: str = "exhibit.png") -> str:
    """Horizontal bar comparison with one highlighted bar."""
    fig = plt.figure(figsize=(10, 0.55 * len(labels) + 2.2))
    ax = fig.add_axes([0.25, 0.14, 0.65, 0.68])
    y = range(len(labels))[::-1]
    colors = [BLUE if i == highlight else GREY for i in range(len(labels))]
    ax.barh(list(y), values, color=colors, height=0.6)
    ax.set_yticks(list(y), labels); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    for yi, v in zip(y, values):
        ax.text(v + max(values) * 0.01, yi, fmt(v), va="center", fontsize=11, fontweight="semibold")
    frame(fig, title, subtitle, source)
    fig.savefig(path); plt.close(fig); return path


def waterfall(steps: list[tuple[str, float]], title: str, subtitle: str, source: str,
              fmt=lambda v: f"{v:+,.0f}", path: str = "exhibit.png") -> str:
    """Waterfall from a start value through changes to an end total.

    steps: first item is the start, last item is the total (its value is ignored and recomputed).
    """
    fig = plt.figure(figsize=(10, 4.6))
    ax = fig.add_axes([0.06, 0.18, 0.9, 0.62])
    running = 0.0
    for i, (lab, v) in enumerate(steps):
        if i == 0:
            ax.bar(i, v, color=GREY, width=0.6); running = v; txt = f"{v:,.0f}"; top = v
        elif i == len(steps) - 1:
            ax.bar(i, running, color=BLUE, width=0.6); txt = f"{running:,.0f}"; top = running
        else:
            base = running if v >= 0 else running + v
            ax.bar(i, abs(v), bottom=base, color=GREY if v >= 0 else RED, alpha=1 if v >= 0 else 0.6, width=0.6)
            running += v; txt = fmt(v); top = base + abs(v)
        ax.text(i, top, txt, ha="center", va="bottom", fontsize=10.5, fontweight="semibold")
    ax.set_xticks(range(len(steps)), [s[0] for s in steps]); ax.set_yticks([])
    frame(fig, title, subtitle, source)
    fig.savefig(path); plt.close(fig); return path


def table(headers: list[str], rows: list[list[str]], title: str, subtitle: str, source: str,
          grade_col: int | None = None, path: str = "exhibit.png") -> str:
    """Plain table with a grey header and hairline rules; optional grade fills in one column."""
    n = len(rows)
    fig = plt.figure(figsize=(10, 0.45 * n + 2.4))
    ax = fig.add_axes([0.02, 0.12, 0.96, 0.72]); ax.axis("off")
    ax.set_xlim(0, 1); ax.set_ylim(0, n + 1)
    widths = [max(len(str(r[c])) for r in rows + [headers]) for c in range(len(headers))]
    xs = [0]; tot = sum(widths)
    for w in widths[:-1]: xs.append(xs[-1] + w / tot)
    ax.add_patch(plt.Rectangle((0, n), 1, 1, color=HEADER))
    for c, h in enumerate(headers):
        ax.text(xs[c] + 0.01, n + 0.5, h, va="center", fontsize=10.5, fontweight="semibold")
    for r, row in enumerate(rows):
        yy = n - r - 1
        ax.plot([0, 1], [yy, yy], color=RULE, lw=0.8)
        for c, cell in enumerate(row):
            if c == grade_col and cell in GRADES:
                ax.add_patch(plt.Rectangle((xs[c] + 0.005, yy + 0.15), 0.05, 0.7, color=GRADES[cell]))
                ax.text(xs[c] + 0.03, yy + 0.5, cell, ha="center", va="center", fontsize=10.5, fontweight="semibold")
            else:
                ax.text(xs[c] + 0.01, yy + 0.5, cell, va="center", fontsize=10.5)
    frame(fig, title, subtitle, source)
    fig.savefig(path); plt.close(fig); return path
