#!/usr/bin/env python3
"""Reproduce dataset-size summaries and exploratory Spearman rank correlation.

Reproduces Section 4.1 statistics from:
Cheung, K. L., Zhang, S., Cho, K., & Tsoi, J. K. H. (2026).
Artificial intelligence in digital prosthodontics: a systematic review and
risk-of-bias assessment of preclinical evidence.
Artificial Intelligence Review. https://doi.org/10.1007/s10462-026-11768-3
"""

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

# 34 studies reporting a bounded [0, 1] classification, segmentation (DSC/Dice),
# or detection (mAP) score selected by the manuscript's predefined hierarchy:
# classification accuracy > segmentation overlap (DSC/Dice) > detection precision (mAP).
BOUNDED_METRIC_COHORT = np.array([
    # Fixed & Removable Prosthodontics (k = 13)
    [1113, 0.986], [5884, 0.9648], [30, 0.6], [400, 0.98], [26005, 0.924],
    [404, 0.885], [8640, 0.985], [3608, 0.967], [1000, 0.9815], [1000, 0.935],
    [500, 0.8851], [2888, 0.9437], [637, 0.9448],
    # Implantology (k = 13)
    [2920, 0.7175], [210, 0.943], [353, 0.7315], [1320, 0.994], [403683, 0.6867],
    [1626, 0.9446], [14037, 0.934], [13500, 0.993], [9767, 0.9908], [874, 0.9542],
    [1670, 0.73], [747, 0.7021], [59, 0.93],
    # Maxillofacial Prosthetics & Esthetics (k = 4)
    [3541, 0.95], [1276, 0.9492], [1200, 0.975], [500, 0.987],
    # Dental Materials & Manufacturing (k = 4)
    [180, 0.895], [750, 0.99], [133, 0.859], [950, 0.9854],
])


def parse_int(val: str) -> int | None:
    cleaned = val.replace(",", "").strip()
    return int(cleaned) if cleaned.isdigit() else None


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Reproduce exploratory Spearman correlation and optional domain size summaries."
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="Optional path to included_studies_66.csv (columns: domain, total_n, test_set) for domain summaries.",
    )
    args = parser.parse_args()

    if args.csv is not None:
        by_domain: dict[str, list[int]] = defaultdict(list)
        n_total_lt_100 = 0
        n_test_lt_100 = 0

        with args.csv.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                n_val = parse_int(row["total_n"])
                if n_val is not None:
                    by_domain[row["domain"]].append(n_val)
                    if n_val < 100:
                        n_total_lt_100 += 1
                t_val = parse_int(row["test_set"])
                if t_val is not None and t_val < 100:
                    n_test_lt_100 += 1

        print("=== Dataset Size Distribution Across Domains (n = 66) ===")
        for domain, vals in by_domain.items():
            arr = np.array(vals)
            print(f"  {domain:38s}: n={len(arr):2d}, median={np.median(arr):7.0f}, range={arr.min():,}–{arr.max():,}")
        print(f"  Studies with total N < 100: {n_total_lt_100}/66 ({n_total_lt_100 / 66 * 100:.1f}%)")
        print(f"  Studies with numeric N_test < 100: {n_test_lt_100}\n")
    else:
        print("Skipping domain-level CSV summaries (pass --csv path/to/included_studies_66.csv to include them).\n")

    # Exploratory Spearman rank correlation: log10(N) vs bounded [0, 1] score
    n_vals = BOUNDED_METRIC_COHORT[:, 0]
    scores = BOUNDED_METRIC_COHORT[:, 1]
    rho, p_val = stats.spearmanr(np.log10(n_vals), scores)

    # 95% confidence interval via Fisher z transformation
    k = len(n_vals)
    z = np.arctanh(rho)
    se = 1.0 / math.sqrt(k - 3)
    ci_low, ci_high = np.tanh([z - 1.96 * se, z + 1.96 * se])

    print("=== Exploratory Sample-Size vs. Performance Correlation ===")
    print(f"  Bounded [0, 1] subset: n = {k}")
    print(f"  Two-sided Spearman rho = {rho:+.3f} (95% CI {ci_low:+.2f} to {ci_high:+.2f}), p = {p_val:.3f}")


if __name__ == "__main__":
    main()
