# Parcel audit — Chapter 20 fresh extract answers

> **ANSWER KEY — open only after you have run your own audit.**

## Reconciliation

| Measure | CityPost | NorthStar | Total |
|---|---|---|---|
| Orders | 7 | 7 | 14 |
| Late orders | 2 | 3 | 5 |
| Late rate | 28.6% | 42.9% | 35.7% |
| Refund exposure (owed) | $28 | $48 | $76 |
| Paid, raw rows | $36 | $25 | $61 |
| Paid, unique payments | $28 | $25 | $53 |
| Still unpaid | $0 | $23 | $23 |

Payment rows: 5. Unique payments: 4. Raw paid rows total: $61. Unique payments total: $53.

## Split by zone

| Courier and zone | Orders | Late | Late rate | Exposure |
|---|---|---|---|---|
| CityPost, rural | 3 | 1 | 33.3% | $20 |
| CityPost, urban | 4 | 1 | 25.0% | $8 |
| NorthStar, rural | 3 | 2 | 66.7% | $40 |
| NorthStar, urban | 4 | 1 | 25.0% | $8 |

## What was planted

- Payment P801 (CityPost, order 5001) is duplicated; raw CityPost paid overstates by $8.
- Order 5010 (NorthStar, urban, late) was paid $5 of $8; $3 unpaid.
- Order 5013 (NorthStar, rural, late) is unpaid: $20.
- Narrate grain, traps, and reconciliation aloud before opening this file (Chapter 20).
