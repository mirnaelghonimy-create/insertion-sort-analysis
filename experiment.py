"""
Empirical analysis of insertion sort.

Times insertion sort for n = 100 .. 5,000 on sorted, reverse-sorted and random
input, counts comparisons and shifts, and compares with merge sort.

Usage:  python experiment.py
Writes: results/results.csv, results/time_vs_n.png, results/time_loglog.png,
        results/comparisons.png
"""

import csv
import os
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sorting import insertion_sort, merge_sort

SIZES = [100, 250, 500, 1000, 2000, 3000, 4000, 5000]
REPEATS = 3          # best of 3 runs
OUT = "results"
COLORS = {"sorted": "#2a9d5c", "random": "#2a6fdb", "reverse": "#d1495b", "merge": "#7b4fc9"}


def make_input(kind, n, seed=42):
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    rng = random.Random(seed + n)
    return [rng.randint(0, 10 * n) for _ in range(n)]


def timed(sort, data):
    best = float("inf")
    for _ in range(REPEATS):
        t = time.perf_counter()
        _, comps, moves = sort(data)
        best = min(best, time.perf_counter() - t)
    return best * 1000, comps, moves


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for n in SIZES:
        for kind in ("sorted", "random", "reverse"):
            data = make_input(kind, n)
            ms, comps, shifts = timed(insertion_sort, data)
            m_ms, m_comps, _ = timed(merge_sort, data)
            rows.append({"n": n, "input": kind, "insertion_ms": round(ms, 4),
                         "comparisons": comps, "shifts": shifts,
                         "merge_ms": round(m_ms, 4), "merge_comparisons": m_comps})
            print(rows[-1])

    with open(os.path.join(OUT, "results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)

    def series(kind, key):
        return [r[key] for r in rows if r["input"] == kind]

    ns = SIZES
    rev, rnd, srt = series("reverse", "insertion_ms"), series("random", "insertion_ms"), series("sorted", "insertion_ms")
    mrg = series("random", "merge_ms")
    c2 = rev[-1] / ns[-1] ** 2          # fit c·n² to the worst case
    c1 = srt[-1] / ns[-1]               # fit c·n to the best case

    # Figure 1: linear axes (what the curves really look like)
    fig, ax = plt.subplots(figsize=(6.4, 4))
    ax.plot(ns, rev, "o-", color=COLORS["reverse"], label="Insertion: reverse-sorted (worst)")
    ax.plot(ns, rnd, "o-", color=COLORS["random"], label="Insertion: random (average)")
    ax.plot(ns, srt, "o-", color=COLORS["sorted"], label="Insertion: sorted (best)")
    ax.plot(ns, mrg, "s-", color=COLORS["merge"], label="Merge sort: random")
    ax.plot(ns, [c2 * n * n for n in ns], "--", color="#888888", lw=1, label="c·n² reference")
    ax.set_xlabel("n"); ax.set_ylabel("time (ms)")
    ax.set_title("Running time vs n")
    ax.grid(True, alpha=0.25); ax.legend(frameon=False, fontsize=8.5)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "time_vs_n.png"), dpi=200); plt.close(fig)

    # Figure 2: log-log axes (slope 1 = O(n), slope 2 = O(n²))
    fig, ax = plt.subplots(figsize=(6.4, 4))
    ax.plot(ns, rev, "o-", color=COLORS["reverse"], label="Insertion: reverse")
    ax.plot(ns, rnd, "o-", color=COLORS["random"], label="Insertion: random")
    ax.plot(ns, srt, "o-", color=COLORS["sorted"], label="Insertion: sorted")
    ax.plot(ns, mrg, "s-", color=COLORS["merge"], label="Merge sort: random")
    ax.plot(ns, [c2 * n * n for n in ns], "--", color="#555555", lw=1, label="O(n²) slope")
    ax.plot(ns, [c1 * n for n in ns], ":", color="#555555", lw=1.2, label="O(n) slope")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("n (log scale)"); ax.set_ylabel("time (ms, log scale)")
    ax.set_title("Running time vs n (log–log)")
    ax.grid(True, which="both", alpha=0.25); ax.legend(frameon=False, fontsize=8.5)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "time_loglog.png"), dpi=200); plt.close(fig)

    # Figure 3: measured comparisons vs the formulas
    fig, ax = plt.subplots(figsize=(6.4, 4))
    for kind, lab in [("reverse", "reverse"), ("random", "random"), ("sorted", "sorted")]:
        ax.plot(ns, series(kind, "comparisons"), "o", color=COLORS[kind], label=f"measured: {lab}")
    fine = list(range(100, 5001, 50))
    ax.plot(fine, [n * (n - 1) / 2 for n in fine], "-", color=COLORS["reverse"], lw=1, label="n(n−1)/2")
    ax.plot(fine, [n * (n - 1) / 4 for n in fine], "-", color=COLORS["random"], lw=1, label="n(n−1)/4")
    ax.plot(fine, [n - 1 for n in fine], "-", color=COLORS["sorted"], lw=1, label="n − 1")
    ax.set_xlabel("n"); ax.set_ylabel("comparisons")
    ax.set_title("Comparisons: measured vs formula")
    ax.grid(True, alpha=0.25); ax.legend(frameon=False, fontsize=8.5)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "comparisons.png"), dpi=200); plt.close(fig)


if __name__ == "__main__":
    main()
