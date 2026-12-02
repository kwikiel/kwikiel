"""Rebuild the Slayer1B figures from the public benchmark catalogue."""

import argparse
import csv
import json
from io import StringIO
from math import sqrt
from pathlib import Path
from urllib.request import urlopen

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, MaxNLocator, NullLocator

SPACE = "https://huggingface.co/spaces/SlayerLab/Slayer1B"
REVISION = "c01a4e2e6116a152d3c27cda4c0be311dfaac282"
TRACK = "https://track.fabryka.ai/api/runs/71cf98ec-7c60-54a8-ac47-0ea7a23f573a"
FIGURES = Path(__file__).resolve().parents[1] / "figures"

PAPER, INK, SOFT, GRID = "#191715", "#f6f1e9", "#c5bcb1", "#49423e"
TEAL, AMBER, CORAL = "#82d7cf", "#fac583", "#ff8e88"
STYLE = {
    "figure.facecolor": PAPER, "savefig.facecolor": PAPER, "axes.facecolor": PAPER,
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.labelcolor": SOFT, "axes.edgecolor": GRID, "xtick.color": SOFT, "ytick.color": SOFT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.axisbelow": True, "xtick.major.size": 3, "ytick.major.size": 0,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "lines.solid_capstyle": "round",
}

# The run groups follow the Space's measured history. Early branches overlap in token count.
HISTORY_GROUPS = (
    ("1.00", ("1.00",), "#95dfba"), ("1.01", ("1.01",), "#85b8f5"),
    ("1.02", ("1.02",), "#efc47e"), ("1.03", ("1.03",), "#c7a6eb"),
    ("1.04–1.06", ("1.04", "1.05", "1.06"), "#e69bb6"),
    ("1.07", ("1.07",), TEAL), ("1.08–1.09", ("1.08", "1.09"), "#dce999"),
)
# Primary metric and evaluation-set size from the Space's katalog_wydan.py.
TRACK_TASKS = (
    ("ARC-Challenge", "arc_challenge_acc_norm", 1172),
    ("HellaSwag", "hellaswag_acc_norm", 10042),
    ("PIQA", "piqa_acc_norm", 1838),
    ("WinoGrande", "winogrande_acc", 1267),
    ("BoolQ", "boolq_acc", 3270),
    ("OpenBookQA", "openbookqa_acc_norm", 500),
    ("Belebele · PL", "belebele_pol_acc", 900),
    ("HellaSwag · PL", "hellaswag_pl_acc_norm", 10042),
    ("MMLU · PL", "mmlu_pl_acc", 14042),
)


def source(name):
    with urlopen(f"{SPACE}/resolve/{REVISION}/{name}", timeout=30) as response:
        return response.read().decode("utf-8-sig")


def table(name):
    return list(csv.DictReader(StringIO(source(name))))


def xy(rows, metric, origin=0):
    return ([(int(row["tokens"]) - origin) / 1e9 for row in rows],
            [float(row[metric]) for row in rows])


def grid(ax):
    ax.yaxis.grid(True, color=GRID, lw=0.65)
    ax.tick_params(pad=5)


def header(fig, title, subtitle, left):
    fig.text(left, 0.965, title, ha="left", va="top", fontsize=18, weight="bold")
    fig.text(left, 0.899, subtitle, ha="left", va="top", fontsize=10.4, color=SOFT)


def save(fig, name):
    fig.savefig(FIGURES / name, dpi=180, metadata={"Software": "Matplotlib"})
    plt.close(fig)


def history_chart():
    history = table("scores-history-109.csv")
    if any(row["seria"] != "historia" for row in history):
        raise ValueError("A separate protocol is present in the historical series")
    branches = table("scores-history-110.csv")
    arms = json.loads(source("experiment-108b.json"))["models"]
    parent = next(r for r in history if r["model"] == "1.09" and r["step"] == "95000")
    origin = int(parent["tokens"])

    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.2), gridspec_kw={"width_ratios": [1.73, 1]})
    fig.subplots_adjust(left=.065, right=.985, bottom=.26, top=.73, wspace=.23)
    header(fig, "Slayer1B on Polish science questions",
           "ARC-Easy-PL accuracy across the bilingual model family", .065)
    a.set_title("Training history  ·  1.00–1.09", loc="left", fontsize=12, weight="bold", pad=11)
    for label, versions, color in HISTORY_GROUPS:
        segment = sorted((r for r in history if r["model"] in versions), key=lambda r: int(r["tokens"]))
        a.plot(*xy(segment, "arc_easy_pl"), color=color, lw=1.5, marker="o", ms=3.6,
               markeredgecolor=PAPER, markeredgewidth=.45, label=label)
    for arm in arms:
        if arm["role"] in ("experiment", "control"):
            shape, color = ("D", "#ff9eb2") if arm["role"] == "experiment" else ("s", AMBER)
            a.scatter(arm["tokens"] / 1e9, arm["metrics"]["arc_easy_pl"], marker=shape, s=44,
                      facecolor="none", edgecolor=color, linewidths=1.5, zorder=5)
    control = next(x for x in arms if x["role"] == "control")
    a.annotate("1.08b and control", xy=(control["tokens"]/1e9, control["metrics"]["arc_easy_pl"]),
               xytext=(12.5, 37.2), color=SOFT, fontsize=9,
               arrowprops={"arrowstyle": "-", "color": SOFT, "lw": .7})
    a.annotate(f'{float(parent["arc_easy_pl"]):.2f}%', xy=(origin/1e9, float(parent["arc_easy_pl"])),
               xytext=(0, 7), textcoords="offset points", ha="right", fontsize=9, weight="bold")
    a.set(xscale="log", xlim=(.13, 155), ylim=(25, 54), ylabel="Accuracy (%)",
          xlabel="Cumulative training tokens (billions, log scale)")
    a.set_xticks([.16, .5, 1.5, 5, 15, 50, 125], ["0.16", "0.5", "1.5", "5", "15", "50", "125"])
    a.xaxis.set_minor_locator(NullLocator())
    a.set_yticks([25, 30, 35, 40, 45, 50])
    a.legend(loc="upper left", bbox_to_anchor=(-.016, -.24), ncol=4, frameon=False,
             fontsize=9, handlelength=1.15, columnspacing=.94, handletextpad=.45)

    b.set_title("Two continuations from 1.09", loc="left", fontsize=12, weight="bold", pad=11)
    for version, color, marker in (("1.10", TEAL, "o"), ("1.10b-NC", AMBER, "^")):
        rows = [parent] + sorted((r for r in branches if r["model"] == version), key=lambda r: int(r["tokens"]))
        x, y = xy(rows, "arc_easy_pl", origin)
        b.plot(x, y, marker=marker, ms=4, markevery=range(1, len(x)), lw=1.55,
               color=color, markeredgecolor=PAPER, markeredgewidth=.45, label=version)
        b.annotate(f"{y[-1]:.2f}%", (x[-1], y[-1]), xytext=(2, -15) if version == "1.10" else (0, 8),
                   textcoords="offset points", ha="center", color=color, weight="bold", fontsize=9)
    b.scatter(0, float(parent["arc_easy_pl"]), s=37, facecolors=PAPER, edgecolors=INK, zorder=4)
    b.set(xlim=(-1.0, 24.5), ylim=(49.1, 53.35), ylabel="Accuracy (%)",
          xlabel="Additional training tokens (billions)")
    b.set_xticks([0, 5, 10, 15, 20])
    b.set_yticks([50, 51, 52, 53])
    b.legend(loc="upper left", bbox_to_anchor=(-.02, -.24), ncol=2, frameon=False, handlelength=1.5)
    for ax in (a, b):
        grid(ax)
    save(fig, "slayer1b-history.png")


def pointwise_error(score, n):
    p = score / 100
    return 100 * 1.96 * sqrt(p * (1 - p) / n)


def compare_track(rows):
    with urlopen(TRACK, timeout=30) as response:
        metrics = json.load(response)["metrics"]
    matched = 0
    for _, field, _ in TRACK_TASKS:
        logged = {p["step"]: p["value"] for p in metrics["eval/" + field]}
        for row in rows:
            step = int(row["step"])
            value = logged.get(step)
            if value is not None and f"{value:.2f}" == f"{float(row[field]):.2f}":
                matched += 1
            else:
                print(f"{field} at step {step}: Space {row[field]}%, Track {value}%")
    print(f"{matched}/{len(rows) * len(TRACK_TASKS)} scores agree to two decimals.")


def track_chart(check_track):
    rows = table("scores-track9-108-109.csv")
    parent = next(r for r in rows if r["model"] == "1.08")
    runs = sorted((r for r in rows if r["model"] == "1.09"), key=lambda r: int(r["step"]))
    if check_track:
        compare_track(runs)
    fig, axes = plt.subplots(3, 3, figsize=(10.4, 8.6), sharex=True)
    fig.subplots_adjust(left=.065, right=.976, top=.816, bottom=.09, wspace=.30, hspace=1.00)
    fig.text(.065, .965, "Which benchmarks improved during Slayer1B 1.09?",
             fontsize=17, weight="bold", va="top")
    fig.text(.065, .913, "19 checkpoints  ·  5,000 to 95,000 updates  ·  Accuracy (%)", color=SOFT, fontsize=11)
    fig.legend(handles=[
        Line2D([], [], marker="o", linestyle="none", markerfacecolor=PAPER, color=INK, label="1.08 parent"),
        Line2D([], [], marker="o", lw=1.5, color=CORAL, label="1.09 checkpoints"),
    ], loc="upper right", bbox_to_anchor=(.984, .939), frameon=False, ncol=2,
               fontsize=9, columnspacing=1.1, handlelength=1.6)
    for ax, (label, field, n) in zip(axes.flat, TRACK_TASKS):
        x, y = xy(runs, field)
        xp, yp = xy([parent], field)
        half = [pointwise_error(v, n) for v in y]
        ax.fill_between(x, [v-h for v, h in zip(y, half)], [v+h for v, h in zip(y, half)],
                        color=CORAL, alpha=.19, linewidth=0)
        ax.plot(x, y, color=CORAL, marker="o", ms=2.8, lw=1.5)
        ax.errorbar(xp, yp, yerr=pointwise_error(yp[0], n), fmt="o", ms=4.8, mfc=PAPER, color=INK, lw=.9)
        kind = "acc_norm" if field.endswith("_norm") else "acc"
        ax.set_title(label, loc="left", fontsize=11.6, weight="bold", pad=20)
        ax.text(0, 1.035, f"{kind}   ·   {y[-1]:.2f}% final   ·   {y[-1]-y[0]:+.2f} pp",
                color=SOFT, transform=ax.transAxes, ha="left", va="bottom", fontsize=9)
        ax.set_xlim(20, 130)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=3, steps=[1, 2, 2.5, 5, 10]))
        ax.xaxis.set_major_locator(FixedLocator([25, 50, 75, 100, 125]))
        ax.margins(y=.10)
        grid(ax)
    fig.text(.525, .045, "Cumulative training tokens (billions)", ha="center", color=SOFT, fontsize=10)
    save(fig, "slayer1b-nine-benchmarks.png")


def capability_chart():
    rows = table("scores-110-panel.csv")
    origin = min(int(row["tokens"]) for row in rows)
    first_stage_end = next(int(r["tokens"]) for r in rows if r["model"] == "1.10" and r["step"] == "9530")
    metrics = (("HumanEval", "humaneval/pass@1", TEAL), ("MBPP", "mbpp/pass@1", TEAL),
               ("BoolQ", "boolq/acc", AMBER), ("HellaSwag", "hellaswag/acc_norm", AMBER))
    fig, axes = plt.subplots(2, 2, figsize=(9.6, 6), sharex=True)
    fig.subplots_adjust(left=.08, right=.967, top=.737, bottom=.14, wspace=.23, hspace=.45)
    header(fig, "Slayer1B 1.10 across 22.49B additional tokens",
           "The 1.09 parent and all 20 evaluated checkpoints. The dashed line marks the end of stage one.", .08)
    for ax, (label, field, color) in zip(axes.flat, metrics):
        segment = sorted((r for r in rows if r["metric"] == field), key=lambda r: int(r["tokens"]))
        x, y = xy(segment, "score_pct", origin)
        ax.axvline((first_stage_end - origin)/1e9, lw=.9, ls="--", color=SOFT)
        ax.plot(x, y, color=color, lw=1.65, marker="o", ms=3.5)
        ax.plot(x[0], y[0], "o", ms=5, mfc=PAPER, mec=INK)
        metric = {"pass@1": "pass@1", "acc": "accuracy", "acc_norm": "length-normalized accuracy"}[field.split("/")[1]]
        ax.set_title(f"{label}  ·  {metric} (%)", loc="left", fontsize=11.4, weight="bold", pad=8)
        ax.set_xticks([0, 5, 10, 15, 20])
        ax.yaxis.set_major_locator(MaxNLocator(4))
        grid(ax)
    fig.text(.515, .045, "Additional training tokens (billions)", ha="center", color=SOFT)
    save(fig, "slayer1b-checkpoints.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-track", action="store_true", help="Check all nine 1.09 series against the live public run")
    args = parser.parse_args()
    with plt.rc_context(STYLE):
        history_chart()
        track_chart(args.check_track)
        capability_chart()
