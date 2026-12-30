# Chapter 15 parcel audit — scoring rubric

Score each row 0, 1, or 2 after running your audit on the printed week
and then, unchanged, on `variation/`. A 1 you understand beats a 2 you
flattered yourself into.

| Criterion | 0 — not yet | 1 — partly | 2 — solid |
|---|---|---|---|
| Grain declared | Tables joined without saying what one row means | Grain stated for orders only | Grain stated for orders, raw payments, unique payments, and paid-per-order before any join |
| Duplicate handling | Payment rows summed as payments | Duplicate noticed but removed by hand-editing the CSV | Duplicates removed in code by `payment_id`; raw file untouched |
| Reconciliation | Totals reported once, unchecked | Hand count or code total, not both | Hand count, table, and code agree; raw $96 vs unique $76 explained |
| Join safety | `order_value` summed after joining payments (fan-out) | Fan-out avoided by luck | Payments aggregated to one row per order before joining; join row count checked |
| Dates validated | Lateness computed blind | One date check | `shipped_date` present, promise and delivery never before shipping, transit days by zone verified |
| Disputed row | Dispute silently decided | Dispute mentioned | Totals shown with and without order 3006; conclusion stated either way |
| Zone split | Combined rate only | Split computed, not interpreted | Split interpreted with small-cell caution (2–4 orders per cell) |
| Brief | Recommendation without evidence | Evidence without caveats | Answer-first brief: recommendation, evidence, caveats, next step |
| Variation test | Logic changed to fit new data | Runs, totals unchecked | Same code, variation totals match `ANSWERS-variation.md` |

Printed-week targets: CityPost 6 orders / 2 late (33.3%) / $40 exposure
/ $40 paid / $0 unpaid. NorthStar 6 / 4 (66.7%) / $44 / $36 / $8 unpaid.
