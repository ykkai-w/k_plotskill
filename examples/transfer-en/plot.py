"""Compact single-column revision of the EN016 published-table comparison."""
from __future__ import annotations

import hashlib
import json
import argparse
from pathlib import Path
import warnings

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager
import matplotlib.pyplot as plt
from matplotlib.text import Text
import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "data.json"
CASE = "TRANSFER-EN016-zero-error-intervals"
CAPTION = (
    "Empirical error on the NoA1 instance at budget T = 150 over 1,000 runs. "
    "Horizontal bars show the reported 95% Wilson confidence intervals. "
    "APGAI, the method proposed in the source paper, is shown in blue. "
    "Source: An Anytime Algorithm for Good Arm Identification (2026), Table 12."
)


def select_serif_font():
    for family in ("Times New Roman", "Liberation Serif", "DejaVu Serif"):
        try:
            path = font_manager.findfont(family, fallback_to_default=False)
        except ValueError:
            continue
        return family, path
    raise RuntimeError("Install Times New Roman, Liberation Serif, or DejaVu Serif.")


def draw(case):
    family, font_file = select_serif_font()
    plt.rcParams.update({
        "font.family": "serif", "font.serif": [family],
        "mathtext.fontset": "stix", "font.size": 9,
        "axes.labelsize": 10, "axes.labelweight": "bold",
        "xtick.labelsize": 9, "ytick.labelsize": 9,
        "axes.linewidth": .9, "axes.spines.top": False,
        "axes.spines.right": False, "axes.spines.left": False,
        "xtick.direction": "out", "ytick.direction": "out",
        "figure.dpi": 180, "savefig.bbox": None,
        "svg.fonttype": "path", "savefig.facecolor": "white",
    })
    fig, ax = plt.subplots(figsize=(3.5, 2.8))
    fig.subplots_adjust(left=.328, right=.977, bottom=.175, top=.958)
    rows = case["rows"]
    containers = []
    for i, row in enumerate(rows):
        color = "#08519c" if row["algorithm"] == "APGAI" else "#6e6e6e"
        cont = ax.errorbar(
            row["error"], i,
            xerr=np.array([[row["error"] - row["lower"]], [row["upper"] - row["error"]]]),
            fmt="o", color=color, ecolor=color, markersize=4.5,
            markeredgecolor="white", markeredgewidth=.65,
            capsize=2.5, capthick=1, elinewidth=1.45, zorder=3,
        )
        containers.append(cont)
    ax.set_yticks(range(len(rows)), [r["algorithm"] for r in rows])
    ax.set_ylim(7.55, -.55)
    ax.set_xlim(-.00065, .0107)
    ax.set_xticks(np.arange(0, .0101, .002))
    ax.set_xticklabels(["0", "0.002", "0.004", "0.006", "0.008", "0.01"])
    ax.set_xlabel("Empirical error", labelpad=5)
    ax.tick_params(axis="y", length=0, pad=4)
    ax.tick_params(axis="x", length=3, width=.8, pad=3)
    # The vertical grid supports interval-endpoint comparison in this orientation.
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#d9d9d9", linewidth=.45, linestyle="--", alpha=.65)
    ax.axvline(0, color="#9a9a9a", linewidth=.65, linestyle=(0, (3, 3)), zorder=1)
    fig.canvas.draw()

    observed = []
    for i, (row, cont) in enumerate(zip(rows, containers)):
        point = cont.lines[0]
        segment = cont.lines[2][0].get_segments()[0]
        actual = [float(point.get_xdata()[0]), float(segment[0, 0]), float(segment[1, 0])]
        np.testing.assert_allclose(actual, [row["error"], row["lower"], row["upper"]], rtol=0, atol=1e-18)
        np.testing.assert_allclose(segment[:, 1], [i, i], rtol=0, atol=0)
        assert point.get_ydata()[0] == i
        observed.append({"algorithm": row["algorithm"], "point_lower_upper": actual})
    assert [t.get_text() for t in ax.get_yticklabels()] == [r["algorithm"] for r in rows]
    assert sum(r["error"] == 0 for r in rows) == 5

    # Measure the actual fixed canvas, including tick labels and axis label.
    texts = [t for t in ax.get_yticklabels() + ax.get_xticklabels() + [ax.xaxis.label]
             if t.get_visible() and t.get_text()]
    renderer = fig.canvas.get_renderer()
    boxes = [t.get_window_extent(renderer) for t in texts]
    overlaps = []
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            if boxes[i].overlaps(boxes[j]):
                overlaps.append([texts[i].get_text(), texts[j].get_text()])
    outside = [t.get_text() for t, b in zip(texts, boxes)
               if b.x0 < 0 or b.y0 < 0 or b.x1 > fig.bbox.width or b.y1 > fig.bbox.height]
    assert not overlaps, overlaps
    assert not outside, outside
    return fig, {
        "font_file": font_file,
        "drawn_objects": observed, "point_count": 8, "interval_endpoint_count": 16,
        "zero_point_count": 5, "source_order_retained": True,
        "canvas_inches": [3.5, 2.8], "minimum_actual_font_pt_at_3_5in": 9,
        "maximum_actual_font_pt_at_3_5in": 10,
        "text_overlap_pairs": overlaps, "text_outside_fixed_canvas": outside,
        "xscale": ax.get_xscale(), "xlim": list(ax.get_xlim()),
        "focus": "APGAI is the proposed method in the JMLR abstract; blue denotes that role, not superiority on this instance.",
        "focus_source": "https://www.jmlr.org/papers/v27/24-0680.html",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--highres", action="store_true")
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=False)
    case = next(c for c in json.loads(SOURCE.read_text())["cases"] if c["case_id"] == CASE)
    fig, report = draw(case)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.savefig(out / "EN016-compact.preview.png", dpi=180, bbox_inches=None)
        fig.savefig(out / "EN016-compact.svg", bbox_inches=None)
        if args.highres:
            fig.savefig(out / "EN016-compact.1200dpi.png", dpi=1200, bbox_inches=None)
    report.update({"source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                   "render_warnings": [str(w.message) for w in caught]})
    (out / "audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (out / "caption.md").write_text(CAPTION + "\n")
    (out / "source_case.json").write_text(json.dumps(case, ensure_ascii=False, indent=2) + "\n")
    plt.close(fig)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
