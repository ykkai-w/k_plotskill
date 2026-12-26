"""Rerender the supplied PDF-digitized figures from any working directory."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from check_export_readability import check_export_readability


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--highres", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    spec = importlib.util.spec_from_file_location("original_plot", HERE / "plot.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    payload = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    report = {}
    for case in payload["cases"]:
        cid = case["case_id"]
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fig = module.build_figures({"cases": [case]})[cid]
            check = check_export_readability(fig, case["target_width_inches"], export_dpi=180, min_print_fontsize_pt=7)
            fig.savefig(args.output / f"{cid}.png", dpi=180, facecolor="white", bbox_inches="tight")
            fig.savefig(args.output / f"{cid}.svg", facecolor="white", bbox_inches="tight")
            if args.highres:
                fig.savefig(args.output / f"{cid}-1200dpi.png", dpi=1200, facecolor="white", bbox_inches="tight")
            (args.output / f"{cid}-caption.txt").write_text(fig.k_plotskill_caption + "\n", encoding="utf-8")
            plt.close(fig)
        report[cid] = {"readability": check, "warnings": sorted({str(w.message) for w in caught})}
    (args.output / "run.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Rendered {len(report)} figures to {args.output.resolve()}")


if __name__ == "__main__":
    main()
