"""Render two English research examples from the adjacent data.json."""
from pathlib import Path
import argparse
import json
import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_agg import FigureCanvasAgg
import matplotlib.pyplot as plt
from plot import build_figures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--highres", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    data = json.loads(Path(__file__).with_name("data.json").read_text(encoding="utf-8"))
    for name, fig in build_figures(data).items():
        FigureCanvasAgg(fig)
        fig.savefig(args.output / f"{name}.png", dpi=180, bbox_inches="tight", facecolor="white")
        fig.savefig(args.output / f"{name}.svg", bbox_inches="tight", facecolor="white")
        if args.highres:
            fig.savefig(args.output / f"{name}-1200dpi.png", dpi=1200, bbox_inches="tight", facecolor="white")
        (args.output / f"{name}-caption.md").write_text(fig.k_plotskill_caption + "\n", encoding="utf-8")
        plt.close(fig)
        print(name)


if __name__ == "__main__":
    main()
