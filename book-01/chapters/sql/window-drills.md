# Chapter 10 — the remaining window drills

Five patterns are printed in the chapter. These are the rest of the
drill set, for timed practice: give yourself five minutes each, say
the grain out loud before writing SQL, then check the answers at the
end. All drills run in DuckDB on tables you create inline.

## Drill 6: Running total per courier

Daily late counts: CityPost — Mon 1, Tue 0, Wed 2. NorthStar — Mon 2,
Tue 1, Wed 1. For each courier and day, show the running total of late
parcels up to and including that day.

## Drill 7: Days since previous order

Customer orders on 2026-03-02, 2026-03-05, 2026-03-05, 2026-03-11
(one customer, four orders; two share a day). Show each order with the
days since that customer's previous order. Decide what the two
same-day orders mean before you write the query.

## Drill 8: Above the group median

Orders with values 40, 55, 60, 90, 150 (one courier). Flag each order
whose value is above the courier's median value, without collapsing
rows. Hint: a window aggregate can carry the median beside every row.

## Drill 9: First order per customer, ties kept honest

Two customers each placed two orders on their first day. Return each
customer's first-day orders — all of them, not an arbitrary one — and
say why `ROW_NUMBER() = 1` would be the wrong tool.

## Drill 10: Share of the whole

Courier late counts: CityPost 2, NorthStar 4. Beside each row, show
that courier's share of all late parcels as a percentage, keeping one
row per courier.

---

## Answers

**Drill 6.** `SUM(late) OVER (PARTITION BY courier ORDER BY day)` —
CityPost running totals 1, 1, 3; NorthStar 2, 3, 4. The frame is the
default range up to the current row; with one row per courier-day that
is exactly "up to and including today."

**Drill 7.** `order_date - LAG(order_date) OVER (ORDER BY order_date,
order_id)` gives NULL, 3, 0, 6. The same-day pair yields 0 days, which
is honest: two orders, same customer, same day. Ordering by date alone
leaves the pair's internal order to chance; add a tiebreaker key.

**Drill 8.** `value > MEDIAN(value) OVER ()` flags 90 and 150 (median
60). Window aggregates repeat the group statistic on every row instead
of collapsing the group — compare `GROUP BY`, which would return one
row and lose the orders you wanted to flag.

**Drill 9.** Rank by day with `DENSE_RANK() OVER (PARTITION BY
customer ORDER BY order_date)` and keep rank 1: both first-day orders
survive. `ROW_NUMBER() = 1` keeps one arbitrary order per customer and
silently discards the other — a grain decision disguised as a filter.

**Drill 10.** `100.0 * late / SUM(late) OVER ()` — CityPost 33.3%,
NorthStar 66.7%. The empty `OVER ()` means "the whole result is the
window," so each row can see the total without a self-join.
