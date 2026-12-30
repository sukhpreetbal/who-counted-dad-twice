"""Chapter 15 parcel audit, standard library only.

Usage:
    python audit.py                 # printed week (orders.csv beside this file)
    python audit.py variation       # variation dataset
    python audit.py fresh           # Chapter 20 fresh extract

One row in orders.csv is one order. One row in refund_payments.csv is
supposed to be one payment; duplicate payment_ids are removed before
any join, and payments are aggregated to one row per order first.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
SETS = {
    "book": ("orders.csv", "refund_payments.csv"),
    "variation": ("variation/orders_variation.csv",
                  "variation/refund_payments_variation.csv"),
    "fresh": ("fresh/orders_fresh.csv",
              "fresh/refund_payments_fresh.csv"),
}


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def audit(orders, payments):
    for o in orders:  # validate dates before any SLA math
        assert o["shipped_date"], o
        assert o["promised_date"] >= o["shipped_date"], o
        assert o["delivered_date"] >= o["shipped_date"], o
    seen, unique = set(), []
    for p in payments:
        if p["payment_id"] not in seen:
            seen.add(p["payment_id"])
            unique.append(p)
    paid_by_order = defaultdict(int)
    for p in unique:
        paid_by_order[int(p["order_id"])] += int(p["amount"])
    per = {}
    for o in orders:
        late = o["delivered_date"] > o["promised_date"]
        c = per.setdefault(o["courier"], dict(
            orders=0, late=0, exposure=0, paid=0))
        c["orders"] += 1
        c["late"] += late
        c["exposure"] += int(o["delivery_fee"]) if late else 0
        c["paid"] += paid_by_order.get(int(o["order_id"]), 0)
    for courier in sorted(per):
        c = per[courier]
        rate = 100 * c["late"] / c["orders"]
        print(f"{courier}: orders={c['orders']} late={c['late']} "
              f"late_rate={rate:.1f}% exposure=${c['exposure']} "
              f"paid=${c['paid']} unpaid=${c['exposure'] - c['paid']}")
    raw = sum(int(p["amount"]) for p in payments)
    uniq = sum(int(p["amount"]) for p in unique)
    print(f"Raw paid rows total: ${raw}")
    print(f"Unique payments total: ${uniq}")
    return per


if __name__ == "__main__":
    key = sys.argv[1] if len(sys.argv) > 1 else "book"
    orders_name, payments_name = SETS[key]
    audit(read(orders_name), read(payments_name))
