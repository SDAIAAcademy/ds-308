# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4", "vl-convert-python>=1.7"]
# ///
"""Draw the charts the Day 2 slides show, from the lab solutions themselves, into ../assets/.

    cd labs
    uv run --with vl-convert-python python _tools/make_figures.py

Runs the solution sources of Labs 2.1, 2.2 and 2.4 and saves their charts as SVG, so every number on a
slide's chart is the number the lab computes.
"""
import io
import contextlib
import runpy
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
ASSETS = LABS.parent / "assets"
ASSETS.mkdir(exist_ok=True)


def run(name):
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(LABS / "_src" / f"{name}.py"))


def svg(chart, name, width=720, height=250):
    """Larger type and a wider frame than the notebook's, for a projected slide."""
    grid = chart.to_dict().get("config", {}).get("axis", {}).get("grid", True)
    chart = chart.properties(width=width, height=height).configure_title(fontSize=19, subtitleFontSize=15).configure_axis(
        labelFontSize=14, titleFontSize=14, grid=grid).configure_legend(labelFontSize=13, titleFontSize=13).configure_text(fontSize=15)
    chart.save(str(ASSETS / f"{name}.svg"))
    print("wrote assets/" + name + ".svg")


g = run("D2_1_explanatory_charts")
for k in ("lead", "monthly", "mobile"):
    svg(g["before"][k], f"fig-{k}-before")
    svg(g["after"][k], f"fig-{k}-after")
g = run("D2_2_bilingual_annotation")
svg(g["chart_en"], "fig-pilot-en")
svg(g["chart_ar"], "fig-pilot-ar")
g = run("D2_4_what_would_change")
svg(g["curve"], "fig-cost-curve")
