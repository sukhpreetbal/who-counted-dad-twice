"""Chapter 19, Exhibit D: twenty noise metrics.

Simulates experiments where nothing truly changed and counts how often
at least one of 20 metrics produces p < 0.05. Expect about 64%:
1 - 0.95**20 = 0.642. Standard library only; fixed seed.
"""
import random

rng = random.Random(42)
TRIALS, METRICS = 10_000, 20
hits = 0
for _ in range(TRIALS):
    # Under no true effect, each p-value is uniform on [0, 1).
    if any(rng.random() < 0.05 for _ in range(METRICS)):
        hits += 1
print(f"At least one p < 0.05 among {METRICS} noise metrics: "
      f"{hits / TRIALS:.1%} of {TRIALS} simulated experiments")
print(f"Exact: 1 - 0.95**{METRICS} = {1 - 0.95 ** METRICS:.3f}")
print(f"Bonferroni threshold: 0.05 / {METRICS} = {0.05 / METRICS}")
