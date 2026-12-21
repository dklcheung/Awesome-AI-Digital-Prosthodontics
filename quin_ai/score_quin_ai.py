#!/usr/bin/env python3
"""QUIN-AI Risk-of-Bias dynamic scorer and dataset verifier.

Implements the operationalized QUIN-AI scoring protocol from:
Cheung, K. L., Zhang, S., Cho, K., & Tsoi, J. K. H. (2026).
Artificial intelligence in digital prosthodontics: a systematic review and
risk-of-bias assessment of preclinical evidence.
Artificial Intelligence Review. https://doi.org/10.1007/s10462-026-11768-3
"""

import argparse
import csv
from collections import Counter
from pathlib import Path

Q_COLS = [f"Q{i}" for i in range(1, 13)]


def classify_tier(score_pct: float) -> str:
    if score_pct > 70.0:
        return "Low"
    if score_pct >= 50.0:
        return "Medium"
    return "High"


def score_row(row: dict) -> tuple[int, int, float, str]:
    scores = []
    for col in Q_COLS:
        raw = str(row[col]).strip().upper()
        if raw in ("NA", "N/A", ""):
            continue
        val = int(raw)
        if val not in (0, 1, 2):
            raise ValueError(f"Invalid score '{raw}' for {col} in study '{row.get('study', '')}' (expected 0, 1, 2, or NA)")
        scores.append(val)
    if not scores:
        raise ValueError(f"No applicable criteria for study '{row.get('study', '')}'")
    total = sum(scores)
    n_app = len(scores)
    pct = round((total / (2 * n_app)) * 100.0, 2)
    tier = classify_tier(pct)
    return total, n_app, pct, tier


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute QUIN-AI dynamic-rescaled risk-of-bias scores.")
    parser.add_argument("input_csv", type=Path, help="Input CSV with columns Q1..Q12 (values: 0, 1, 2, or NA).")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Optional path to write scored CSV.")
    parser.add_argument("--verify", action="store_true", help="Verify computed scores match existing total_score/final_score_pct/risk_of_bias columns.")
    args = parser.parse_args()

    with args.input_csv.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    tier_counts = Counter()
    mismatches = 0
    scored_rows = []

    for row in rows:
        total, n_app, pct, tier = score_row(row)
        tier_counts[tier] += 1

        if args.verify:
            if "total_score" in row and int(row["total_score"]) != total:
                print(f"MISMATCH total_score for {row.get('study')}: expected {row['total_score']}, got {total}")
                mismatches += 1
            if "final_score_pct" in row and abs(float(row["final_score_pct"]) - pct) > 0.01:
                print(f"MISMATCH final_score_pct for {row.get('study')}: expected {row['final_score_pct']}, got {pct:.2f}")
                mismatches += 1
            if "risk_of_bias" in row and row["risk_of_bias"].strip() != tier:
                print(f"MISMATCH risk_of_bias for {row.get('study')}: expected {row['risk_of_bias']}, got {tier}")
                mismatches += 1

        out = dict(row)
        out["total_score"] = total
        out["applicable_criteria"] = n_app
        out["final_score_pct"] = f"{pct:.2f}"
        out["risk_of_bias"] = tier
        scored_rows.append(out)

    n = len(rows)
    print(f"Evaluated {n} studies from {args.input_csv}:")
    for tier in ("Low", "Medium", "High"):
        c = tier_counts[tier]
        print(f"  {tier:6s} Risk: {c:3d} ({(c / n * 100.0) if n else 0.0:.1f}%)")

    if args.verify:
        if mismatches == 0:
            print("Verification PASSED: all computed scores and tiers match recorded values.")
        else:
            raise SystemExit(f"Verification FAILED with {mismatches} mismatches.")

    if args.output:
        extra = ["total_score", "applicable_criteria", "final_score_pct", "risk_of_bias"]
        out_fields = fieldnames + [c for c in extra if c not in fieldnames]
        with args.output.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=out_fields)
            writer.writeheader()
            writer.writerows(scored_rows)
        print(f"Wrote scored table to {args.output}")


if __name__ == "__main__":
    main()
