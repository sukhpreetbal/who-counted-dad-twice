"""Chapter 19 checkout audit, standard library only.

Usage:
    python audit.py            # printed case
    python audit.py variation  # variation dataset
    python audit.py fresh      # Chapter 20 fresh extract

Order of operations, always: allocation (SRM) first, lift second,
guardrails always, separate decision per experiment.
"""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
SETS = {
    "book": "experiment_summary.csv",
    "variation": "variation/experiment_summary_variation.csv",
    "fresh": "fresh/experiment_summary_fresh.csv",
}


def srm(observed):
    total = sum(observed)
    expected = total / len(observed)
    chi2 = sum((o - expected) ** 2 / expected for o in observed)
    return chi2, math.erfc(math.sqrt(chi2 / 2))  # df = 1


def two_proportion(ka, na, kb, nb):
    pa, pb = ka / na, kb / nb
    diff = pb - pa
    pooled = (ka + kb) / (na + nb)
    se_pool = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    z = diff / se_pool
    p = math.erfc(abs(z) / math.sqrt(2))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    return diff, diff - 1.96 * se, diff + 1.96 * se, z, p


def main(key):
    with open(HERE / SETS[key], newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for exp in sorted({r["experiment"] for r in rows}):
        c = next(r for r in rows
                 if r["experiment"] == exp and r["group"] == "control")
        t = next(r for r in rows
                 if r["experiment"] == exp and r["group"] == "treatment")
        chi2, p_srm = srm([int(c["visitors"]), int(t["visitors"])])
        print(f"{exp}: allocation {c['visitors']} vs {t['visitors']}, "
              f"SRM chi2={chi2:.2f}, p={'<0.001' if p_srm < 0.001 else round(p_srm, 4)}")
        if p_srm < 0.001:
            print("  Allocation failed: HOLD. Report no lift.")
            continue
        diff, lo, hi, z, p = two_proportion(
            int(c["orders"]), int(c["visitors"]),
            int(t["orders"]), int(t["visitors"]))
        print(f"  Conversion {int(c['orders'])/int(c['visitors']):.2%} vs "
              f"{int(t['orders'])/int(t['visitors']):.2%}; "
              f"diff {100*diff:.2f} pts, 95% CI {100*lo:.2f} to {100*hi:.2f}, "
              f"z={z:.2f}, p={p:.4f}")
        if c["refunds"]:
            d, lo, hi, z, p = two_proportion(
                int(c["refunds"]), int(c["orders"]),
                int(t["refunds"]), int(t["orders"]))
            print(f"  Refund guardrail diff {100*d:.2f} pts, "
                  f"95% CI {100*lo:.2f} to {100*hi:.2f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "book")
