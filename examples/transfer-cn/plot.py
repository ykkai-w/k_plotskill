"""CPI performance and mechanism weights from the supplied paper-table data.

Run previews first; inspect them, then pass --highres to export 1200 dpi copies.
Only source data, the requested skill, and the two permitted diagnostics are used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors, font_manager
from matplotlib.patches import Rectangle
from matplotlib.text import Text
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from check_export_readability import check_export_readability
from font_guard import repair_cjk_fonts

SOURCE = HERE / "data.json"
CASE_IDS = ["TRANSFER-CN005-mechanism-combinations"]
METRICS = ["FinalObj", "MAE", "RMSE", "SMAPE", "TrendAcc", "Corr"]

CN_CAPTION_FIRST = (
    "图1　机制组合的CPI预测表现及约束权重。0为无机制约束的基线；"
    "1—4分别为货币数量论、成本推动型通胀、汇率传导型通胀和通胀惯性。"
    "综合目标、MAE（平均绝对误差）、RMSE（均方根误差）与SMAPE（对称平均绝对百分比误差）越低越好；"
    "趋势准确率为趋势一致性准确率，相关系数为皮尔逊相关系数。"
    "蓝色按各列的最小值和最大值归一化，综合目标和误差指标反向着色，趋势准确率与相关系数正向着色；"
    "不同列的颜色不代表原值的绝对大小。橙色表示机制约束权重λ（0—1），短横线表示该机制未纳入组合。"
    "来源：《多种通胀机制约束的时序卷积网络模型改进及其在CPI预测中的应用》（2026），表2。"
)
CN_CAPTION = (
    "图1　机制组合的CPI预测表现与约束权重。0为无机制约束，1—4分别对应货币数量论、"
    "成本推动型通胀、汇率传导机制与通胀惯性；λᵢ为相应约束的权重。"
    "蓝色按列归一化，颜色越深表示综合目标及误差越低、趋势准确率及相关系数越高；"
    "橙色表示权重，短横线表示未纳入该机制。"
    "MAE、RMSE、SMAPE依次为平均绝对误差、均方根误差及对称平均绝对百分比误差。"
    "来源：李佼瑞等，《统计研究》2026年第2期，表2。"
)


def select_serif_font():
    for family in ("Times New Roman", "Liberation Serif", "DejaVu Serif"):
        try:
            path = font_manager.findfont(family, fallback_to_default=False)
        except ValueError:
            continue
        return family, path
    raise RuntimeError("Install Times New Roman, Liberation Serif, or DejaVu Serif.")


def setup():
    family, _ = select_serif_font()
    plt.rcParams.update({
        "font.family": "serif", "font.serif": [family],
        "mathtext.fontset": "stix", "font.size": 8.5,
        "axes.labelsize": 9, "axes.titlesize": 9,
        "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.labelweight": "normal", "axes.linewidth": 0.7,
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.direction": "out", "ytick.direction": "out",
        "legend.frameon": False, "figure.dpi": 180,
        "savefig.facecolor": "white", "savefig.bbox": None,
        # Path glyphs preserve the selected font appearance in the SVG copy.
        "svg.fonttype": "path", "axes.unicode_minus": True,
    })


def contrasting_ink(rgba):
    rgb = np.asarray(rgba[:3])
    linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    luminance = float(linear @ [0.2126, 0.7152, 0.0722])
    return "white" if 1.05 / (luminance + .05) > (luminance + .05) / .05 else "#202020"


def matrix_axis(ax, labels, rows, show_rows):
    ax.set_xlim(-.5, len(labels) - .5)
    ax.set_ylim(len(rows) - .5, -.5)
    ax.set_xticks(np.arange(len(labels)), labels)
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", length=0, pad=8)
    ax.set_yticks(np.arange(len(rows)), [r["combo"] for r in rows] if show_rows else [])
    ax.tick_params(axis="y", length=0, pad=7)
    for spine in ax.spines.values():
        spine.set_visible(False)


def draw_cn(case, stage):
    rows = case["rows"]
    values = np.array([[r[k] for k in METRICS] for r in rows])
    scaled = (values - values.min(axis=0)) / np.ptp(values, axis=0)
    scaled[:, :4] = 1 - scaled[:, :4]
    weights = np.array([[r["lambda"].get(str(k), np.nan) for k in range(1, 5)] for r in rows])
    fig = plt.figure(figsize=(7, 4.55))
    fig.k_plotskill_serif_font_file = font_manager.findfont(
        font_manager.FontProperties(family="serif"), fallback_to_default=False)
    # Fixed layout keeps the final exported canvas exactly seven inches wide.
    ax = fig.add_axes([.102, .19, .55, .635])
    wt = fig.add_axes([.685, .19, .295, .635])
    cax = fig.add_axes([.18, .083, .385, .019])
    wcax = fig.add_axes([.727, .083, .21, .019])
    main_cmap = colors.LinearSegmentedColormap.from_list("column_performance", ["#f1f5f8", "#2171b5", "#08519c"])
    wt_cmap = colors.LinearSegmentedColormap.from_list("constraint_weight", ["#fff7f1", "#ef8a62", "#b24b23"])
    wt_cmap.set_bad("#f5f5f5")
    main_image = ax.imshow(scaled, aspect="auto", interpolation="none", cmap=main_cmap, vmin=0, vmax=1)
    weight_image = wt.imshow(np.ma.masked_invalid(weights), aspect="auto", interpolation="none", cmap=wt_cmap, vmin=0, vmax=1)
    matrix_axis(ax, ["综合目标", "MAE", "RMSE", "SMAPE\n(%)", "趋势\n准确率", "相关\n系数"], rows, True)
    weight_labels = ["λ₁\n货币\n数量论", "λ₂\n成本推动\n型通胀", "λ₃\n汇率传导\n型通胀", "λ₄\n通胀\n惯性"]
    if stage == "revised":
        weight_labels = ["$\\lambda_1$\n货币\n数量论", "$\\lambda_2$\n成本推动\n型通胀", "$\\lambda_3$\n汇率传导\n型通胀", "$\\lambda_4$\n通胀\n惯性"]
    matrix_axis(wt, weight_labels, rows, False)
    wt.tick_params(axis="x", labelsize=7.8)
    performance_text = []
    weight_text = []
    for i in range(len(rows)):
        for j in range(6):
            rgba = main_image.cmap(main_image.norm(scaled[i, j]))
            performance_text.append(ax.text(j, i, f"{values[i,j]:.4f}", ha="center", va="center", fontsize=8.25, color=contrasting_ink(rgba)))
        for j in range(4):
            finite = np.isfinite(weights[i, j])
            rgba = weight_image.cmap(weight_image.norm(weights[i, j])) if finite else (1,1,1,1)
            weight_text.append(wt.text(j, i, f"{weights[i,j]:.2f}" if finite else "—", ha="center", va="center", fontsize=8.25, color=contrasting_ink(rgba)))
    for a, ncols in [(ax, 6), (wt, 4)]:
        for y in np.arange(.5, len(rows), 1):
            a.axhline(y, color="white", linewidth=.8)
        for x in np.arange(.5, ncols, 1):
            a.axvline(x, color="white", linewidth=.8)
        a.axhline(.5, color="#555555", linewidth=.8)
    fig.text(.102, .968, "(a) 预测性能", fontsize=9, va="top")
    fig.text(.685, .968, "(b) 机制约束权重", fontsize=9, va="top")
    cb = fig.colorbar(main_image, cax=cax, orientation="horizontal", ticks=[0,1])
    cb.ax.set_xticklabels(["相对较弱", "相对较好"] if stage == "revised" else ["列内相对较低表现", "列内相对较高表现"])
    cb.ax.tick_params(labelsize=7.8, length=2, pad=4)
    cb.outline.set_visible(False)
    wb = fig.colorbar(weight_image, cax=wcax, orientation="horizontal", ticks=[0,.5,1])
    wb.ax.set_xticklabels(["0", "0.5", "1"])
    wb.ax.tick_params(labelsize=8, length=2, pad=4)
    wb.outline.set_visible(False)
    repair_cjk_fonts(fig)
    fig.canvas.draw()
    # Read plotted image arrays AND text objects; source and drawing are compared.
    np.testing.assert_allclose(np.asarray(main_image.get_array()), scaled, atol=0, rtol=0)
    np.testing.assert_allclose(weight_image.get_array().filled(np.nan), weights, equal_nan=True, atol=0, rtol=0)
    displayed = np.array([float(t.get_text()) for t in performance_text]).reshape(9,6)
    np.testing.assert_allclose(displayed, values, atol=0, rtol=0)
    for r, row in enumerate(rows):
        for col in range(4):
            txt = weight_text[4*r+col].get_text()
            expected = row["lambda"].get(str(col+1))
            assert txt == (f"{expected:.2f}" if expected is not None else "—")
    assert [t.get_text() for t in ax.get_yticklabels()] == [r["combo"] for r in rows]
    return fig, {"source_metric_values": values.tolist(), "drawn_metric_values": displayed.tolist(),
                 "metric_cells_checked": 54, "weight_cells_checked": 36,
                 "included_zero_weight": float(weights[6,1]), "unselected_mechanisms_are_missing_not_zero": True,
                 "matrix_cell_text_values_match_source": True, "matrix_image_arrays_match_expected_mapping": True}


def draw_compact(case):
    fig, validation = draw_cn(case, "revised")
    ax, wt, cax, wcax = fig.axes
    wt.set_xticklabels([rf"$\lambda_{i}$" for i in range(1, 5)], fontsize=9)
    ax.set_xticklabels(["综合目标", "MAE", "RMSE", "SMAPE (%)", "趋势准确率", "相关系数"], fontsize=8.5)
    fig.set_size_inches(7, 3.65)
    ax.set_position([.102, .17, .55, .66])
    wt.set_position([.685, .17, .295, .66])
    cax.set_position([.18, .065, .385, .018])
    wcax.set_position([.727, .065, .21, .018])
    repair_cjk_fonts(fig)
    fig.canvas.draw()
    shown = np.array([float(t.get_text()) for t in ax.texts]).reshape(9, 6)
    np.testing.assert_array_equal(shown, np.asarray(validation["source_metric_values"]))
    assert [t.get_text() for t in wt.get_xticklabels()] == [rf"$\lambda_{i}$" for i in range(1, 5)]
    validation["short_symbol_headers"] = True
    return fig, validation


def save(fig, out, tag, check, highres):
    fig.patch.set_facecolor("white")
    paths = [out / f"{tag}.preview.png", out / f"{tag}.svg"]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.savefig(paths[0], dpi=180, bbox_inches=None, facecolor="white")
        fig.savefig(paths[1], bbox_inches=None, facecolor="white")
        if highres:
            target = out / f"{tag}.1200dpi.png"
            fig.savefig(target, dpi=1200, bbox_inches=None, facecolor="white")
            paths.append(target)
    diagnostic = check_export_readability(fig, 7, export_dpi=180, min_print_fontsize_pt=7)
    text_sizes = [t.get_fontsize() for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
    # The helper measures its own tight-bbox probe; deliverables use fixed 7-inch canvas.
    report = {"source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              "actual_delivery_width_inches": float(fig.get_figwidth()),
              "actual_delivery_height_inches": float(fig.get_figheight()),
              "actual_minimum_print_fontsize_pt_at_7in": min(text_sizes),
              "actual_maximum_print_fontsize_pt_at_7in": max(text_sizes),
              "serif_font": fig.k_plotskill_serif_font_file,
              "render_warnings": list(dict.fromkeys(str(w.message) for w in caught)),
              "plotted_object_validation": check, "tight_bbox_diagnostic": diagnostic,
              "delivered_files": [str(p) for p in paths]}
    (out / f"{tag}.audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"figure": tag, "minimum_actual_font_pt": min(text_sizes),
                      "warnings": report["render_warnings"],
                      "helper_overlap_candidates": diagnostic["text_overlap_candidate_count"],
                      "helper_clipping_candidates": diagnostic["out_of_bounds_candidates"],
                      "paths": report["delivered_files"]}, ensure_ascii=False))
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--highres", action="store_true")
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=False)
    setup()
    all_cases = json.loads(SOURCE.read_text())["cases"]
    cases = {c["case_id"]: c for c in all_cases if c["case_id"] in CASE_IDS}
    (out / "source_cases.json").write_text(json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
    (out / "caption.md").write_text(CN_CAPTION + "\n")
    fig, validation = draw_compact(cases[CASE_IDS[0]])
    save(fig, out, "CN005-mechanism-combinations", validation, args.highres)


if __name__ == "__main__":
    main()
