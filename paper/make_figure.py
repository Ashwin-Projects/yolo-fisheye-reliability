"""Draw the paper's figure from the confirmatory results of the research archive.

Inputs (read only), in results_confirmatory/results/confirmatory/ of the archive:
  targets.csv                     per-target AUC for each condition (eligible targets)
  summary.csv                     median paired differences and bootstrap CIs
  summary_confidence_control.csv  regression intercept and its CI

Outputs: paper/figures/fig_auc_difference.svg and .png, drawn at their printed width.

Usage: python paper/make_figure.py [--results DIR]
By default DIR is the archive checkout that contains this repository (C:\\research).
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

PAPER = Path(__file__).resolve().parent
DEFAULT_RESULTS = PAPER.parents[1] / "results_confirmatory" / "results" / "confirmatory"
PRIMARY = "edge - center_shrunk"
COMPARISONS = [PRIMARY, "edge - center", "center_shrunk - center"]
BLUE, GRAY, INK, INK2 = "#257de0", "#9a9a9a", "#191919", "#666666"
XLIM = (-0.4, 0.4)
FIGSIZE = (7.0, 2.55)  # inches, equal to the printed width in paper.md


def lookup(df, section, name, statistic):
    row = df[(df.iloc[:, 0] == section) & (df["name"] == name) & (df["statistic"] == statistic)]
    if len(row) != 1:
        raise KeyError((section, name, statistic))
    return float(row["value"].iloc[0])


def minus(text):
    return text.replace("-", "\u2212")


def pretty(comparison):
    return comparison.replace(" - ", " \u2212 ")


def paired_auc_diff(targets):
    eligible = targets[targets["eligible"]]
    wide = eligible.pivot(index="image_id", columns="condition", values="auc")
    return (wide["edge"] - wide["center_shrunk"]).dropna().to_numpy(dtype=float)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=DEFAULT_RESULTS)
    args = parser.parse_args(argv)
    targets = pd.read_csv(args.results / "targets.csv")
    summary = pd.read_csv(args.results / "summary.csv")
    control = pd.read_csv(args.results / "summary_confidence_control.csv")

    d = paired_auc_diff(targets)
    med = lookup(summary, "auc", PRIMARY, "median_diff")
    lo, hi = lookup(summary, "auc", PRIMARY, "ci_low"), lookup(summary, "auc", PRIMARY, "ci_high")
    if not np.isclose(np.median(d), med, rtol=0, atol=1e-12):
        raise ValueError("targets.csv and summary.csv disagree on the primary median")
    outside = int(((d < XLIM[0]) | (d > XLIM[1])).sum())

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                         "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "svg.fonttype": "path", "svg.hashsalt": "paper"})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=FIGSIZE, gridspec_kw={"width_ratios": [1, 1]})

    # (a) distribution of the 772 per-target paired differences
    bins = np.arange(XLIM[0], XLIM[1] + 1e-9, 0.02)
    ax1.hist(np.clip(d, *XLIM), bins=bins, color=BLUE, edgecolor="white", linewidth=0.6)
    ax1.axvspan(lo, hi, color=INK, alpha=0.18, linewidth=0)
    ax1.axvline(0, color=INK2, linewidth=0.8, linestyle=(0, (3, 2)))
    ax1.axvline(med, color=INK, linewidth=1.2)
    ax1.annotate(minus(f"median {med:.4f}\n95% CI [{lo:.4f}, {hi:.4f}]"), xy=(med, ax1.get_ylim()[1] * 0.93),
                 xytext=(0.13, ax1.get_ylim()[1] * 0.8), fontsize=7, color=INK,
                 arrowprops={"arrowstyle": "-", "color": INK2, "linewidth": 0.6})
    ax1.set_xlim(*XLIM)
    ax1.set_xlabel("Paired AUC difference, edge − center_shrunk")
    ax1.set_ylabel("Targets")
    ax1.set_title(f"(a) Per-target differences (n = {len(d)})", fontsize=8, loc="left", color=INK)

    # (b) median paired differences and the confidence-adjusted intercept, with 95% CIs
    rows = [(f"{pretty(c)} (median)", lookup(summary, "auc", c, "median_diff"), lookup(summary, "auc", c, "ci_low"),
             lookup(summary, "auc", c, "ci_high")) for c in COMPARISONS]
    sec = "regression_auc_on_clean_conf"
    rows.insert(1, (f"{pretty(PRIMARY)} (intercept)",
                    lookup(control, sec, PRIMARY, "intercept"),
                    lookup(control, sec, PRIMARY, "intercept_ci_low"),
                    lookup(control, sec, PRIMARY, "intercept_ci_high")))
    ys = np.arange(len(rows))[::-1]
    for y, (label, est, low, high) in zip(ys, rows):
        color = BLUE if label.startswith(pretty(PRIMARY)) else GRAY
        ax2.plot([low, high], [y, y], color=color, linewidth=2, solid_capstyle="round")
        ax2.plot(est, y, "o", color=color, markersize=5.5, markeredgecolor="white", markeredgewidth=1)
    ax2.axvline(0, color=INK2, linewidth=0.8, linestyle=(0, (3, 2)))
    ax2.set_yticks(ys, [r[0] for r in rows], fontsize=7)
    ax2.set_ylim(ys[-1] - 0.6, ys[0] + 0.6)
    ax2.set_xlim(-0.045, 0.005)
    ax2.set_xlabel("AUC difference (smaller: more vulnerable)")
    ax2.set_title("(b) Estimates with 95% CIs", fontsize=8, loc="left", color=INK)

    for ax in (ax1, ax2):
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=2.5, width=0.6)
    ax1.grid(axis="y", color="#e6e6e6", linewidth=0.6)
    ax1.set_axisbelow(True)
    fig.tight_layout(w_pad=1.2)
    out = PAPER / "figures"
    out.mkdir(exist_ok=True)
    svg = out / "fig_auc_difference.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib ends SVG path lines with a space; newlines still separate the tokens.
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text(encoding="utf-8").splitlines()) + "\n",
                   encoding="utf-8", newline="\n")
    fig.savefig(out / "fig_auc_difference.png", dpi=220, metadata={"Software": None})
    print(f"Wrote {out / 'fig_auc_difference.svg'} and .png; {outside} of {len(d)} differences "
          f"outside {XLIM} are drawn in the end bins")


if __name__ == "__main__":
    main()
