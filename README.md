# Who Counted Dad Twice? — Companion Repository

Free companion files for **_Who Counted Dad Twice? Python, SQL, and Data
Analysis for Complete Beginners Through Everyday Stories_** (Book 1 of
*Data at the Dinner Table*, by Sukhpreet Singh).

Chapter 1 sends you to a browser Python runner so you can run code
before installing anything. Later chapters send you here for datasets,
audit scripts, charts, and practice files. Everything the printed book
promises lives in this repository, at the paths the book names.

## Start here (Chapter 1)

Open the runner page — `book-01/chapters/guest-count/` on the published
GitHub Pages site (the landing page links straight to it). No install,
no login. Type the four lines from Chapter 1, press **Run Python**, and
check you see `40` then `39`. Then press **Save guest_count.py**;
Chapter 2 runs that same file on your own computer.

Prefer your own editor? `book-01/chapters/guest-count/guest_count.py`
holds the same four lines.

## Chapter-by-chapter map

| Chapter | Files here |
|---|---|
| 1 Two Dinners for Dad | `book-01/chapters/guest-count/index.html` (browser runner), `guest_count.py` |
| 2 Setup & First Local Run | `book-01/chapters/setup/troubleshooting.md` — Windows, macOS, Linux notes for every install screen the chapter shows |
| 3 Terminal & Tracebacks | `book-01/chapters/terminal/cli-cheat-sheet.md` |
| 8 What Does One Row Mean? | `book-01/chapters/sql/postgresql-notes.md` — server setup steps kept out of print |
| 10 Who Came Back? | `book-01/chapters/sql/window-drills.md` — the remaining timed-practice drills, answers at the end |
| 14 A Chart the Manager Can Use | `book-01/figures/fig14_1_on_time_makeover.png`, `fig14_2_courier_trend.png`, `fig14_3_delivery_spread.png`; `book-01/chapters/charts/interactive-parcel-chart.html` |
| 15 The Late Parcel Report (Portfolio A) | `book-01/projects/parcel-audit/` — `orders.csv`, `refund_payments.csv`, `audit.py`, `audit_starter.py`, `rubric.md`, `report.html`, `variation/` (hidden variation test + answer key), `fresh/` (Chapter 20 extract + answer key), `README-template.md`; chart `book-01/figures/fig15_1_parcel_audit.png` |
| 18 Bootstrap, Power, and Sample-Size Planning | `book-01/chapters/bootstrap/sample-size-sweeps.csv`, `bootstrap.py` |
| 19 Someone Ordered a Cake (Portfolio B) | `book-01/projects/checkout-test/` — `experiment_summary.csv`, `audit.py`, `simulation.py` (twenty noise metrics), `metrics20-note.md`, `variation/`, `fresh/`, `README-template.md` |
| 20 Defend Your Numbers | `book-01/interview/scorecard.html` / `scorecard.md` (printable); fresh extracts in both project folders |
| Pro D Offline-Testable HTTP Clients | `book-01/pro/menu.html` |
| Pro E CLI Data Collector & Validator | `book-01/pro/frozen_pages.json` |

Answer-key files are named `ANSWERS-*.md` and marked clearly. Run your
own audit first; the variation and fresh datasets only teach if your
code meets them unseen.

## Running the project audits

Both audit scripts use only the Python standard library:

```bash
cd book-01/projects/parcel-audit
python audit.py            # printed week: CityPost 6/2/$40/$40, NorthStar 6/4/$44/$36
python audit.py variation  # hidden variation dataset
python audit.py fresh      # Chapter 20 fresh extract

cd ../checkout-test
python audit.py            # printed case: redirect held, checkout shipped
python audit.py variation
python audit.py fresh
python simulation.py       # twenty noise metrics, about 64%
```

## License

Code and data in this repository are free for readers to use, copy, and
adapt in their own learning and portfolio projects, with attribution
appreciated. The book's text, story, and cover are not included and
remain the author's. See `LICENSE.md`.
