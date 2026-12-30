# Parcel Audit — [your headline finding in one line]

[Two sentences: the duplicate row, the courier saved. A busy reader
decides in ten seconds whether to keep reading.]

## Headline result

[Figure 15.1 or your chart. Then the reconciliation table: orders,
late, late rate, exposure, paid (unique), unpaid — per courier.]

## Evidence log

| Table | One row is | Key | Rows |
|---|---|---|---|
| orders | one customer order | order_id | [ ] |
| refund_payments (raw) | one exported payment record | payment_id | [ ] |
| refund_payments (unique) | one actual payment | payment_id | [ ] |
| paid_by_order | one order's total paid | order_id | [ ] |

Decisions, in plain words: [duplicate payment rows removed by
payment_id; exposure = delivery fee when delivered after promised;
disputed orders reported both ways; payments aggregated per order
before joining.]

## How to reproduce

1. [Files to run, in order — for example `python audit.py`.]
2. [Expected output, so a stranger knows it worked.]

## Limitations

[One week, twelve orders: rates will move. Disputed rows. What would
change your mind.]

## Next step

[The operational recommendation and the re-check date.]
