"""Chapter 18 companion: bootstrap interval + sample-size sweeps.

bootstrap_ci(values) works on any column of numbers you point it at.
sample_size(p1, mde) reproduces the chapter formula (two-sided 0.05,
80% power) without scipy: z values are the standard constants.
"""
import math

import numpy as np


def bootstrap_ci(values, resamples=10_000, seed=42):
    """Median bootstrap CI, exactly the Chapter 18 method."""
    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    draws = rng.choice(values, size=(resamples, len(values)),
                       replace=True)
    medians = np.median(draws, axis=1)
    low, high = np.percentile(medians, [2.5, 97.5])
    return float(np.median(values)), float(low), float(high)


def sample_size(baseline, mde, z_alpha=1.959964, z_power=0.841621):
    p1, p2 = baseline, baseline + mde
    p_bar = (p1 + p2) / 2
    top = (z_alpha * math.sqrt(2 * p_bar * (1 - p_bar))
           + z_power * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2)))
    return math.ceil(top ** 2 / (p2 - p1) ** 2)


if __name__ == "__main__":
    delays = [18, 22, 25, 27, 29, 31, 33, 35,
              38, 42, 48, 55, 70, 95, 140]
    print("Chapter 18 delays, median bootstrap CI:",
          bootstrap_ci(delays), "(chapter: 35.0, 27.0, 48.0)")
    print("Baseline 10%, MDE 2 pts, per group:",
          sample_size(0.10, 0.02), "(chapter: 3841)")
    print("Baseline 12%, MDE 2 pts, per group:",
          sample_size(0.12, 0.02), "(chapter exercise: about 4438)")
