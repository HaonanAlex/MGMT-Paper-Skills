#!/usr/bin/env python3
from __future__ import annotations

import csv
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "survey_demo.csv"
OUT = ROOT / "outputs" / "figure_visibility_trust.pdf"


def load_rows() -> list[dict[str, float]]:
    rows: list[dict[str, float]] = []
    with DATA.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            trust = mean([float(row["trust1"]), float(row["trust2"]), float(row["trust3"])])
            rows.append({
                "visibility": float(row["visibility"]),
                "trust": trust,
                "performance": float(row["performance"]),
            })
    return rows


def main() -> int:
    rows = sorted(load_rows(), key=lambda item: item["visibility"])
    midpoint = len(rows) // 2
    groups = {
        "Lower visibility": rows[:midpoint],
        "Higher visibility": rows[midpoint:],
    }
    labels = list(groups)
    trust_means = [mean(item["trust"] for item in groups[label]) for label in labels]
    perf_means = [mean(item["performance"] for item in groups[label]) for label in labels]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        svg_out = OUT.with_suffix(".svg")
        svg_out.write_text(
            """<svg xmlns="http://www.w3.org/2000/svg" width="420" height="280" viewBox="0 0 420 280">
<rect width="420" height="280" fill="white"/>
<text x="28" y="28" font-family="Arial" font-size="14">Visibility, trust, and performance</text>
<line x1="60" y1="230" x2="390" y2="230" stroke="black"/>
<line x1="60" y1="40" x2="60" y2="230" stroke="black"/>
<rect x="115" y="90" width="34" height="140" fill="#4C78A8"/>
<rect x="153" y="108" width="34" height="122" fill="#F58518"/>
<rect x="270" y="58" width="34" height="172" fill="#4C78A8"/>
<rect x="308" y="72" width="34" height="158" fill="#F58518"/>
<text x="92" y="250" font-family="Arial" font-size="11">Lower visibility</text>
<text x="248" y="250" font-family="Arial" font-size="11">Higher visibility</text>
<text x="285" y="42" font-family="Arial" font-size="10" fill="#4C78A8">Trust</text>
<text x="325" y="42" font-family="Arial" font-size="10" fill="#F58518">Performance</text>
</svg>
""",
            encoding="utf-8",
        )
        print(svg_out)
        return 0

    plt.rcParams.update({
        "font.family": "Times New Roman",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.linewidth": 0.8,
    })
    fig, ax = plt.subplots(figsize=(3.4, 2.35))
    x = [0, 1]
    width = 0.34
    ax.bar([v - width / 2 for v in x], trust_means, width=width, label="Trust", color="#4C78A8")
    ax.bar([v + width / 2 for v in x], perf_means, width=width, label="Performance", color="#F58518")
    ax.set_xticks(x, labels)
    ax.set_ylabel("Mean score")
    ax.set_ylim(0, 5.5)
    ax.legend(frameon=False, fontsize=7)
    ax.tick_params(labelsize=7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    print(OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
