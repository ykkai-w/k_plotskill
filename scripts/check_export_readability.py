"""Deterministic Matplotlib export diagnostics; candidates are not quality scores.

Use ``check_export_readability(fig, target_width_inches=3.5)`` before discarding
the figure. The probe exports an in-memory Agg PNG with ``bbox_inches='tight'``
and uses its actual pixel width, including padding, to calculate print size.
It writes no image and does not rewrite labels, fonts, or figure dimensions.

Run ``python -B tools/check_export_readability.py --self-test`` for three small
synthetic checks. These test this helper, not a paper reproduction or a style.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import re
import struct
import warnings
from itertools import combinations
from typing import Any

import matplotlib
from matplotlib import font_manager
from matplotlib.axis import Axis
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.text import Annotation, Text
from matplotlib.transforms import Bbox


def _visible_texts(fig: Figure):
    """Walk visible ancestors, counting each Text once, including drawn ticks."""
    seen: set[int] = set()

    def visit(artist, role="text"):
        if id(artist) in seen:
            return
        seen.add(id(artist))
        if not artist.get_visible() or artist.get_alpha() == 0:
            return
        if isinstance(artist, Text):
            if artist.get_text().strip():
                yield artist, role
            return
        if isinstance(artist, Axis):
            if not artist.axes.axison:
                return
            axis_name = getattr(artist, "axis_name", "axis")
            yield from visit(artist.label, f"{axis_name}label")
            yield from visit(artist.offsetText, f"{axis_name}_offset")
            # Matplotlib's own drawing selector excludes cached/out-of-range
            # ticks and handles log, inverted, and non-linear axis transforms.
            # This private hook is deliberately isolated and version-tested.
            for tick in artist._update_ticks():
                if tick.get_visible():
                    yield from visit(tick.label1, f"{axis_name}_ticklabel")
                    yield from visit(tick.label2, f"{axis_name}_ticklabel")
            return
        for child in artist.get_children():
            child_role = role
            if isinstance(child, Text):
                if isinstance(child, Annotation):
                    child_role = "annotation"
                elif child is getattr(artist, "title", None):
                    child_role = "title"
                elif child in getattr(artist, "texts", []):
                    child_role = "figure_text" if artist is fig else "axes_text"
                elif artist.__class__.__name__ == "TextArea":
                    child_role = "legend_or_offsetbox_text"
            yield from visit(child, child_role)

    yield from visit(fig)


def _is_cjk(char: str) -> bool:
    code = ord(char)
    return any(lo <= code <= hi for lo, hi in (
        (0x1100, 0x11FF), (0x2E80, 0x30FF), (0x3130, 0x318F),
        (0x31A0, 0x31FF), (0x3400, 0x4DBF), (0x4E00, 0x9FFF),
        (0xAC00, 0xD7AF), (0xF900, 0xFAFF), (0x20000, 0x2FA1F),
        (0x30000, 0x323AF),
    ))


def _font_check(text: Text, font_cache: dict) -> dict | None:
    chars = sorted({char for char in text.get_text() if _is_cjk(char)}, key=ord)
    if not chars:
        return None
    result = {
        "characters": chars,
        "requested_families": list(text.get_fontfamily()),
        "resolved_font_files": [],
        "missing_cjk_characters": [],
    }
    if text.get_usetex():
        result["note"] = "TeX font coverage is not checked by the local font map."
        return result
    try:
        props = text.get_fontproperties()
        # Use the same ordered font-family resolution as RendererAgg, including
        # explicitly configured fallback families instead of just the first one.
        finder = getattr(font_manager.fontManager, "_find_fonts_by_props", None)
        paths = list(finder(props)) if finder else [font_manager.findfont(props)]
        result["resolved_font_files"] = paths
        available: set[int] = set()
        for path in paths:
            if path not in font_cache:
                font_cache[path] = set(font_manager.get_font(path).get_charmap())
            available.update(font_cache[path])
        result["missing_cjk_characters"] = [c for c in chars if ord(c) not in available]
        result["note"] = "Font-map preflight; actual export warnings are reported separately."
    except Exception as exc:
        result["note"] = f"Font-map check unavailable: {type(exc).__name__}: {exc}"
    return result


def _bbox_list(bbox: Bbox) -> list[float]:
    return [float(v) for v in bbox.extents]


def _outside(bbox: Bbox, boundary: Bbox, tolerance: float = 1.0) -> bool:
    return (bbox.x0 < boundary.x0 - tolerance or bbox.y0 < boundary.y0 - tolerance
            or bbox.x1 > boundary.x1 + tolerance or bbox.y1 > boundary.y1 + tolerance)


def check_export_readability(
    fig: Figure,
    target_width_inches: float,
    *,
    export_dpi: float | None = None,
    pad_inches: float = 0.1,
    min_print_fontsize_pt: float | None = None,
    overlap_area_fraction: float = 0.10,
    max_overlap_candidates: int = 100,
) -> dict[str, Any]:
    """Return JSON-serializable observations and review candidates for a figure.

    ``target_width_inches`` is the width occupied by the WHOLE exported image,
    including tight-bbox padding, when placed in the final document. Nominal
    text points are multiplied by target_width / actual_export_width. There is
    no default minimum-font rule; callers may supply their own threshold.

    Bounding-box intersections only generate candidates. Rotated text, sparse
    glyphs, intended overlays, and nonrectangular clipping need human review.
    This is an Agg PNG probe; a different output backend or padding can produce
    different extents. Export using the same settings, or inspect that artifact.
    Standard Matplotlib draw/layout callbacks run during the in-memory export.
    """
    dpi = float(fig.dpi if export_dpi is None else export_dpi)
    if not math.isfinite(target_width_inches) or target_width_inches <= 0:
        raise ValueError("target_width_inches must be a positive finite number")
    if not math.isfinite(dpi) or dpi <= 0:
        raise ValueError("export_dpi must be a positive finite number")
    if not math.isfinite(pad_inches) or pad_inches < 0:
        raise ValueError("pad_inches must be a nonnegative finite number")
    if min_print_fontsize_pt is not None and (
        not math.isfinite(min_print_fontsize_pt) or min_print_fontsize_pt <= 0
    ):
        raise ValueError("min_print_fontsize_pt must be positive, finite, or None")
    if not 0 <= overlap_area_fraction <= 1:
        raise ValueError("overlap_area_fraction must be between 0 and 1")
    if not isinstance(max_overlap_candidates, int) or max_overlap_candidates < 0:
        raise ValueError("max_overlap_candidates must be a nonnegative integer")

    original_canvas = fig.canvas
    original_size = [float(v) for v in fig.get_size_inches()]
    canvas = FigureCanvasAgg(fig)
    snapshot: dict[str, Any] = {}
    font_cache: dict = {}

    def capture_export(event):
        renderer = event.renderer
        items, measurement_issues = [], []
        for text, role in _visible_texts(fig):
            # Annotation.draw skips annotations whose anchor is clipped out.
            if isinstance(text, Annotation) and not text._check_xy(renderer):
                continue
            try:
                # Annotation.get_window_extent includes its arrow. Measure the
                # text itself so the arrow cannot cause false text intersections.
                bbox = Text.get_window_extent(text, renderer=renderer)
                if not all(math.isfinite(v) for v in bbox.extents):
                    continue
                if bbox.width <= 0 or bbox.height <= 0:
                    continue
                clip_boxes = []
                if text.get_clip_on():
                    clip_box = text.get_clip_box()
                    if clip_box is not None:
                        clip_boxes.append(("clip_box", clip_box))
                    clip_path = text.get_clip_path()
                    if clip_path is not None:
                        clip_boxes.append((
                            "clip_path_bounding_box",
                            clip_path.get_fully_transformed_path().get_extents(),
                        ))
                visible_bbox = bbox
                clipped_by = []
                for kind, clip_box in clip_boxes:
                    if _outside(bbox, clip_box):
                        clipped_by.append(kind)
                    visible_bbox = Bbox.intersection(visible_bbox, clip_box)
                    if visible_bbox is None:
                        break
                # A wholly clipped text cannot set the minimum visible size.
                if visible_bbox is None:
                    continue
                items.append({
                    "id": f"text-{len(items):04d}", "role": role,
                    "text": text.get_text(),
                    "nominal_fontsize_pt": float(text.get_fontsize()),
                    "bbox_pixels": _bbox_list(bbox),
                    "visible_bbox_pixels": _bbox_list(visible_bbox),
                    "clipped_by": clipped_by,
                    "rotation_degrees": float(text.get_rotation()),
                    "in_layout": bool(text.get_in_layout()),
                    "cjk_font_check": _font_check(text, font_cache),
                })
            except Exception as exc:
                measurement_issues.append({"text": text.get_text(), "error": str(exc)})
        snapshot.update({
            "items": items, "measurement_issues": measurement_issues,
            "renderer_width_pixels": float(renderer.width),
            "renderer_height_pixels": float(renderer.height),
        })

    callback = canvas.mpl_connect("draw_event", capture_export)
    buffer = io.BytesIO()
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fig.savefig(buffer, format="png", dpi=dpi, bbox_inches="tight", pad_inches=pad_inches)
    finally:
        canvas.mpl_disconnect(callback)
        fig.set_canvas(original_canvas)
    payload = buffer.getvalue()
    if payload[:8] != b"\x89PNG\r\n\x1a\n" or not snapshot:
        raise RuntimeError("The in-memory PNG export did not produce measurable output")
    width_px, height_px = struct.unpack("!II", payload[16:24])
    export_width = width_px / dpi
    scale = target_width_inches / export_width
    page = Bbox.from_bounds(0, 0, width_px, height_px)
    items = snapshot["items"]
    out_of_bounds, visible_items = [], []
    for item in items:
        item["print_fontsize_pt"] = item["nominal_fontsize_pt"] * scale
        bbox = Bbox.from_extents(*item["bbox_pixels"])
        visible_bbox = Bbox.from_extents(*item["visible_bbox_pixels"])
        rendered_bbox = Bbox.intersection(visible_bbox, page)
        reasons = list(item["clipped_by"])
        if _outside(bbox, page):
            reasons.append("export_canvas")
        if reasons:
            out_of_bounds.append({
                "id": item["id"], "text": item["text"], "role": item["role"],
                "reasons": reasons, "bbox_pixels": item["bbox_pixels"],
            })
        item["intersects_export_canvas"] = rendered_bbox is not None
        if rendered_bbox is not None and rendered_bbox.width > 0 and rendered_bbox.height > 0:
            item["visible_bbox_pixels"] = _bbox_list(rendered_bbox)
            visible_items.append(item)

    overlaps = []
    overlap_count = 0
    for left, right in combinations(visible_items, 2):
        left_box = Bbox.from_extents(*left["visible_bbox_pixels"])
        right_box = Bbox.from_extents(*right["visible_bbox_pixels"])
        intersection = Bbox.intersection(left_box, right_box)
        if intersection is None or intersection.width <= 0 or intersection.height <= 0:
            continue
        area = intersection.width * intersection.height
        fraction = area / min(left_box.width * left_box.height, right_box.width * right_box.height)
        if fraction < overlap_area_fraction:
            continue
        overlap_count += 1
        if len(overlaps) < max_overlap_candidates:
            overlaps.append({
                "left_id": left["id"], "right_id": right["id"],
                "left_text": left["text"], "right_text": right["text"],
                "overlap_fraction_of_smaller_bbox": float(fraction),
                "intersection_pixels": _bbox_list(intersection),
            })

    warning_messages = list(dict.fromkeys(str(w.message) for w in caught))
    glyph_warnings = [m for m in warning_messages if re.search(r"Glyph .*missing from font", m, re.I)]
    min_font = min((item["print_fontsize_pt"] for item in visible_items), default=None)
    return {
        "measurement_backend": "Matplotlib Agg in-memory PNG, bbox_inches='tight'",
        "matplotlib_version": matplotlib.__version__,
        "target_width_inches": float(target_width_inches),
        "nominal_figure_size_inches": original_size,
        "export_dpi": dpi, "pad_inches": float(pad_inches),
        "actual_export_width_pixels": width_px,
        "actual_export_height_pixels": height_px,
        "actual_export_width_inches": export_width,
        "tight_layout_width_inches_before_pixel_rounding": snapshot["renderer_width_pixels"] / dpi,
        "print_scale": scale,
        "minimum_visible_print_fontsize_pt": min_font,
        "requested_min_print_fontsize_pt": min_print_fontsize_pt,
        "small_text_candidates": [] if min_print_fontsize_pt is None else [
            {"id": item["id"], "text": item["text"], "role": item["role"],
             "print_fontsize_pt": item["print_fontsize_pt"]}
            for item in visible_items if item["print_fontsize_pt"] < min_print_fontsize_pt
        ],
        "missing_glyph_warnings": glyph_warnings,
        "other_render_warnings": [m for m in warning_messages if m not in glyph_warnings],
        "cjk_font_checks": [{"id": item["id"], "text": item["text"], **item["cjk_font_check"]}
                            for item in visible_items if item["cjk_font_check"]],
        "out_of_bounds_candidates": out_of_bounds,
        "text_overlap_candidates": overlaps,
        "text_overlap_candidate_count": overlap_count,
        "text_overlap_candidates_truncated": overlap_count > len(overlaps),
        "measurement_issues": snapshot["measurement_issues"],
        "text_items": items,
        "interpretation": "Candidate prompts only; no pass/fail or visual-quality score. "
                          "Text boxes do not prove glyph collisions. Math/TeX may contain "
                          "smaller internal glyphs than the Text artist's nominal size. "
                          "Nonrectangular clipping and other export backends need visual inspection.",
    }


def _self_test() -> dict:
    """Exactly three synthetic figures; no files or paper evidence are created."""
    reports = {}
    with matplotlib.rc_context({"font.size": 8, "font.family": "DejaVu Sans",
                                "axes.labelsize": 8, "axes.titlesize": 8,
                                "xtick.labelsize": 8, "ytick.labelsize": 8}):
        wide = Figure(figsize=(3.5, 2.2), dpi=150)
        ax = wide.subplots()
        ax.plot([0, 1, 2], [1, 2, 1])
        ax.set_xlabel("Observation")
        ax.text(2.5, 0.5, "Wide extension: 6 pt", transform=ax.transAxes, fontsize=6)
        result = check_export_readability(wide, 3.5, min_print_fontsize_pt=7)
        assert result["actual_export_width_inches"] > 5
        assert result["minimum_visible_print_fontsize_pt"] < 4
        assert any("Wide extension" in t["text"] for t in result["small_text_candidates"])
        reports["overwide_6pt"] = result

        normal = Figure(figsize=(3.5, 2.2), dpi=150)
        ax = normal.subplots()
        ax.plot([0, 1, 2], [1, 2, 1])
        ax.set_xlabel("Observation")
        ax.set_ylabel("Value")
        ax.set_title("Synthetic 8 pt example")
        ax.text(0.5, 0.5, "HIDDEN", fontsize=1, visible=False)
        ax.text(0.5, 0.5, "", fontsize=1)
        ax.set_xticks([-100, 0, 1, 2, 100])
        ax.set_xlim(-0.1, 2.1)
        original_canvas = normal.canvas
        result = check_export_readability(normal, 3.5, min_print_fontsize_pt=7)
        assert normal.canvas is original_canvas
        assert 7 < result["minimum_visible_print_fontsize_pt"] < 10
        assert not result["small_text_candidates"]
        assert not result["missing_glyph_warnings"]
        assert not result["out_of_bounds_candidates"]
        assert not result["text_overlap_candidates"]
        assert any(t["role"] == "x_ticklabel" for t in result["text_items"])
        assert all(t["text"] not in ("HIDDEN", "", "−100", "100") for t in result["text_items"])
        assert len({t["id"] for t in result["text_items"]}) == len(result["text_items"])
        reports["normal_3_5in_8pt"] = result

        missing = Figure(figsize=(3.5, 2.2), dpi=150)
        ax = missing.subplots()
        ax.plot([0, 1], [0, 1])
        ax.set_title("测试缺字", fontfamily="DejaVu Sans")
        ax.text(0.40, 0.60, "Overlap A", transform=ax.transAxes)
        ax.text(0.42, 0.60, "Overlap B", transform=ax.transAxes)
        clipped = ax.text(0.97, 0.10, "Clipped label", transform=ax.transAxes, clip_on=True)
        clipped.set_clip_box(ax.bbox)
        missing.text(1.1, 0.15, "Outside export", fontsize=1, in_layout=False)
        result = check_export_readability(missing, 3.5, min_print_fontsize_pt=7)
        assert result["missing_glyph_warnings"]
        assert any(c["missing_cjk_characters"] for c in result["cjk_font_checks"])
        assert any({o["left_text"], o["right_text"]} == {"Overlap A", "Overlap B"}
                   for o in result["text_overlap_candidates"])
        assert any(o["text"] == "Clipped label" for o in result["out_of_bounds_candidates"])
        assert any(o["text"] == "Outside export" and "export_canvas" in o["reasons"]
                   for o in result["out_of_bounds_candidates"])
        assert result["minimum_visible_print_fontsize_pt"] > 7
        reports["missing_cjk_with_review_candidates"] = result

    return {
        "synthetic_only": True, "matplotlib_version": matplotlib.__version__,
        "tests": {name: {
            "actual_export_width_inches": report["actual_export_width_inches"],
            "minimum_visible_print_fontsize_pt": report["minimum_visible_print_fontsize_pt"],
            "missing_glyph_warning_count": len(report["missing_glyph_warnings"]),
            "small_text_candidate_count": len(report["small_text_candidates"]),
            "out_of_bounds_candidate_count": len(report["out_of_bounds_candidates"]),
            "text_overlap_candidate_count": report["text_overlap_candidate_count"],
        } for name, report in reports.items()},
        "assertions_passed": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="Run three in-memory synthetic tests")
    arguments = parser.parse_args()
    if not arguments.self_test:
        parser.error("Import check_export_readability(fig, target_width_inches), or pass --self-test")
    print(json.dumps(_self_test(), ensure_ascii=False, indent=2))
