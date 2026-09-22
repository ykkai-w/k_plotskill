#!/usr/bin/env python3
"""Plot the adjacent data.json using only Matplotlib, NumPy and the stdlib.

python plot.py --output preview
python plot.py --output final --highres

The output directory must be new. Install a Chinese font such as
Noto Sans CJK SC if the computer has no font covering the five row labels.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.ft2font import FT2Font
from matplotlib.font_manager import FontProperties
import numpy as np


VARIABLE_LABELS = {
    "X2": "贷款利率",
    "X5=2": "女性",
    "X12=2": "职务级别高",
    "X14": "客户等级",
    "X1*X2 (X1=2)": "行业×利率",
}


def choose_font(families, required=""):
    """Resolve an installed face and verify its glyph coverage."""
    needed = {ord(char) for char in required}
    paths = []
    for family in families:
        try:
            paths.append(font_manager.findfont(family, fallback_to_default=False))
        except ValueError:
            continue
    if needed:
        paths.extend(entry.fname for entry in font_manager.fontManager.ttflist)
    for path in dict.fromkeys(paths):
        if needed.issubset(FT2Font(path).get_charmap()):
            return path
    raise RuntimeError("No installed font covers the Chinese labels; install Noto Sans CJK SC.")


def build_figure(data):
    variables = list(data["variable_definitions"])
    columns = [(dataset, method) for dataset in data["datasets"] for method in data["methods"]]
    indexed = {(row["variable"], row["dataset"], row["method"]): row for row in data["rows"]}
    if len(indexed) != len(data["rows"]) or len(indexed) != len(variables) * len(columns):
        raise ValueError("Expected one explicit row, including nulls, per variable and group.")
    beta = np.full((len(variables), len(columns)), np.nan)
    for i, variable in enumerate(variables):
        for j, (dataset, method) in enumerate(columns):
            row = indexed[(variable, dataset, method)]
            if (row["beta"] is None) != (row["relative_risk"] is None):
                raise ValueError("Coefficient and relative risk must be present or absent together.")
            if row["beta"] is not None:
                beta[i, j] = row["beta"]

    serif = choose_font(["Times New Roman", "Liberation Serif", "DejaVu Serif"])
    cjk = choose_font(["STHeiti", "SimHei", "Noto Sans CJK SC", "Microsoft YaHei", "Arial Unicode MS"],
                      "".join(VARIABLE_LABELS.values()))
    plt.rcParams.update({
        "font.family": font_manager.FontProperties(fname=serif).get_name(),
        "font.size": 8.5,
        "mathtext.fontset": "stix",
        "axes.linewidth": 0.6,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8.5,
        "svg.fonttype": "path",
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
    })
    fig = plt.figure(figsize=(3.5, 2.65), dpi=180)
    ax = fig.add_axes([0.285, 0.205, 0.69, 0.77])
    cmap = LinearSegmentedColormap.from_list("coefficient", ["#efa27e", "#fbfbfb", "#6ba1c7"])
    cmap.set_bad("#f1f1f1")
    norm = Normalize(-1, 1)
    im = ax.imshow(np.ma.masked_invalid(beta), cmap=cmap, norm=norm, aspect="auto")
    im.set_gid("coefficient_matrix")
    ax.set_xlim(-0.5, len(columns) - 0.5)
    ax.set_ylim(len(variables) - 0.5, -1.22)
    ax.set_xticks([])
    ax.set_yticks(range(len(variables)), [VARIABLE_LABELS[v] for v in variables])
    ax.tick_params(axis="y", length=0, pad=5)
    for label in ax.get_yticklabels():
        label.set_fontproperties(FontProperties(fname=cjk, size=8.5))
    for spine in ax.spines.values():
        spine.set_visible(False)

    for k, dataset in enumerate(data["datasets"]):
        ax.text(2 * k + 0.5, -1.02, dataset, ha="center", va="center", fontsize=9)
    for j, (_, method) in enumerate(columns):
        suffix = method[-1]
        ax.text(j, -0.64, rf"$\mathrm{{Kf}}_{{{suffix}}}$", ha="center", va="center", fontsize=8.5)
    for y in np.arange(0.5, len(variables) - 0.5, 1):
        ax.axhline(y, color="white", linewidth=0.9, xmin=0, xmax=1)
    for x in np.arange(0.5, len(columns) - 0.5, 1):
        ax.plot([x, x], [-0.5, len(variables) - 0.5], color="white", linewidth=3 if x == 1.5 else 0.9)

    for i, variable in enumerate(variables):
        for j, (dataset, method) in enumerate(columns):
            row = indexed[(variable, dataset, method)]
            label = "—" if row["beta"] is None else f'{row["beta"]:.3f}\n({row["relative_risk"]:.3f})'
            txt = ax.text(j, i, label, ha="center", va="center", fontsize=8.1,
                          linespacing=1.2, color="#222222")
            txt.set_gid(f"cell:{variable}:{dataset}:{method}")

    cax = fig.add_axes([0.4, 0.109, 0.51, 0.045])
    bar = fig.colorbar(im, cax=cax, orientation="horizontal", ticks=[-1, 0, 1])
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=2.5, width=0.5, pad=1)
    bar.ax.text(-0.13, 0.5, r"$\beta$", transform=bar.ax.transAxes,
                ha="right", va="center", fontsize=9)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="A new output directory")
    parser.add_argument("--highres", action="store_true", help="Export 1200 dpi PNG plus vector SVG")
    args = parser.parse_args()
    data = json.loads(Path(__file__).with_name("data.json").read_text(encoding="utf-8"))
    with warnings.catch_warnings():
        warnings.filterwarnings("error", message="Glyph .* missing from font")
        fig = build_figure(data)
        fig.canvas.draw()
        args.output.mkdir(parents=True, exist_ok=False)
        stem = "figure" if args.highres else "preview"
        fig.savefig(args.output / f"{stem}.png", dpi=1200 if args.highres else 180)
        if args.highres:
            fig.savefig(args.output / "figure.svg")
        caption = Path(__file__).with_name("caption.md").read_text(encoding="utf-8")
        (args.output / "caption.md").write_text(caption, encoding="utf-8")
        plt.close(fig)
    print(f"Saved {stem}.png" + (" and figure.svg" if args.highres else ""))


if __name__ == "__main__":
    main()
