# Parcel audit — variation test answers

> **ANSWER KEY — open only after you have run your own audit.**

## Reconciliation

| Measure | CityPost | NorthStar | Total |
|---|---|---|---|
| Orders | 8 | 8 | 16 |
| Late orders | 3 | 3 | 6 |
| Late rate | 37.5% | 37.5% | 37.5% |
| Refund exposure (owed) | $48 | $36 | $84 |
| Paid, raw rows | $48 | $24 | $72 |
| Paid, unique payments | $48 | $16 | $64 |
| Still unpaid | $0 | $20 | $20 |

Payment rows: 7. Unique payments: 6. Raw paid rows total: $72. Unique payments total: $64.

## Split by zone

| Courier and zone | Orders | Late | Late rate | Exposure |
|---|---|---|---|---|
| CityPost, rural | 4 | 2 | 50.0% | $40 |
| CityPost, urban | 4 | 1 | 25.0% | $8 |
| NorthStar, rural | 3 | 1 | 33.3% | $20 |
| NorthStar, urban | 5 | 2 | 40.0% | $16 |

## What was planted

- Payment P704 (NorthStar, order 4009) appears twice: one payment, two rows. Raw NorthStar paid is inflated by $8.
- Order 4008 (CityPost, rural, late) was paid in part: $12 of $20 exposure, $8 still unpaid.
- Order 4013 (NorthStar, rural, late) has no payment: $20 unpaid, disputed scan — report totals with and without it.
- Order 4001 (CityPost, urban, on time) received an $8 goodwill payment with no exposure behind it; paid can exceed exposure for a courier once goodwill is included — name it, don't hide it.
- Your audit code should reach these numbers with no logic changes from the printed week.
