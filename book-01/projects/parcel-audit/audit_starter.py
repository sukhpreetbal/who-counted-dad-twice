"""Starter skeleton for the Chapter 15 audit. Fill in each TODO.

Run your finished version on the printed week first. Expected:
CityPost 6 orders, 2 late, $40 exposure, $40 paid.
NorthStar 6 orders, 4 late, $44 exposure, $36 paid.
Raw paid rows $96; unique payments $76.
Then run the same logic on variation/ without changing it.
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


orders = read("orders.csv")
payments = read("refund_payments.csv")

# TODO 1: validate shipped_date / promised_date / delivered_date.
# TODO 2: mark each order late when delivered_date > promised_date;
#         exposure is the delivery_fee for late orders.
# TODO 3: remove duplicate payment rows by payment_id (grain first!).
# TODO 4: aggregate unique payments to one row per order BEFORE joining.
# TODO 5: print orders, late, late rate, exposure, paid, unpaid
#         per courier, plus raw vs unique paid totals.
print(f"Loaded {len(orders)} orders, {len(payments)} payment rows.")
print("Now finish the TODOs.")
