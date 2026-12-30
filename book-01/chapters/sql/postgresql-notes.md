# Chapter 8 — PostgreSQL notes (kept out of print)

Chapter 8 teaches SQL on your own files with DuckDB: no server, no
accounts, no passwords. Companies also run server databases such as
PostgreSQL, where many people query shared tables at once. The SQL you
learned — `SELECT`, `WHERE`, `GROUP BY`, `HAVING`, `NULL` handling,
joins, window functions — is the same language there. These notes are
the setup story the chapter deliberately left to the companion.

## What changes on a server

- **Accounts and passwords exist.** A server decides who may read or
  change which tables. Never share credentials, never commit them to
  Git, and never run a query you cannot explain on production data.
- **The database outlives your laptop.** Tables are shared, so grain
  declarations and reconciliation checks matter even more: your
  `SUM` lands in someone else's dashboard.
- **Types are stricter.** PostgreSQL will refuse some silent
  conversions DuckDB tolerates. That strictness is a friend; read the
  error, it usually names the column and the mismatch.

## Trying it safely, later

1. Install PostgreSQL from postgresql.org for your operating system,
   or use a hosted free tier for practice — either is fine for
   learning, neither is needed for this book.
2. Create a practice database that is yours alone. Load the parcel
   audit CSVs into it and rerun the Chapter 15 SQL; the totals must
   match the book exactly (CityPost 6/2/$40/$40, NorthStar 6/4/$44/$36).
3. Practice read-only first: `SELECT` statements cannot damage data.
   Treat `UPDATE` and `DELETE` the way Chapter 15 treats a disputed
   row — state the grain, count affected rows before and after, and
   keep a way back.

## Dialect differences you will meet

- String quoting: single quotes for values in both; PostgreSQL is
  stricter about double quotes meaning identifiers.
- Date arithmetic: DuckDB `datediff('day', a, b)` becomes
  `b - a` (in days) or `AGE(b, a)` in PostgreSQL.
- `read_csv_auto('orders.csv')` is DuckDB convenience; on a server,
  data arrives through `COPY` or an ingestion pipeline someone owns.

Learn the questions in the book, on your own files, where a mistake
costs nothing. The questions transfer.
