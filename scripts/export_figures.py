"""Export figures/figure_A1_network.svg to PNG and PDF.

Uses CairoSVG if installed (pip install cairosvg); otherwise falls back to
the rsvg-convert command-line tool (librsvg). Run from the repository root:
    python scripts/export_figures.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

FIG = Path(__file__).resolve().parent.parent / "figures"
SVG = FIG / "figure_A1_network.svg"


def export_with_cairosvg():
    import cairosvg  # noqa: WPS433 (optional dependency)

    cairosvg.svg2png(url=str(SVG), write_to=str(FIG / "figure_A1_network.png"), scale=1.5)
    cairosvg.svg2pdf(url=str(SVG), write_to=str(FIG / "figure_A1_network.pdf"))


def export_with_rsvg():
    subprocess.run(["rsvg-convert", "-z", "1.5", str(SVG), "-o", str(FIG / "figure_A1_network.png")], check=True)
    subprocess.run(["rsvg-convert", "-f", "pdf", str(SVG), "-o", str(FIG / "figure_A1_network.pdf")], check=True)
    # Text converted to outlines, for journals that ask for fonts to be embedded.
    subprocess.run(["rsvg-convert", "-f", "svg", str(SVG), "-o", str(FIG / "figure_A1_network_outlined.svg")], check=True)


def main():
    if not SVG.exists():
        sys.exit("Run scripts/make_network.py first.")
    try:
        export_with_cairosvg()
        print("Exported PNG and PDF with CairoSVG.")
    except ImportError:
        if shutil.which("rsvg-convert") is None:
            sys.exit("Install CairoSVG (pip install cairosvg) or librsvg (rsvg-convert).")
        export_with_rsvg()
        print("Exported PNG, PDF, and outlined SVG with rsvg-convert.")


if __name__ == "__main__":
    main()
