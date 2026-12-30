# The twenty metrics (Chapter 19, Exhibit D)

The team's spreadsheet tracked 20 metrics for the checkout experiment.
One — time to checkout — had p = 0.03 and was circled.

- Chance at least one of 20 noise metrics false-alarms at 0.05:
  `1 - 0.95^20 = 0.642` (about 64%).
- Bonferroni threshold for 20 metrics: `0.05 / 20 = 0.0025`.
- p = 0.03 does not clear 0.0025: exploratory only.

Run `simulation.py` in this folder to see the 64% happen.
