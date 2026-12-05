# k09 · SQLite (90 min)

Every pilot needs somewhere to keep what it processed. SQLite is a full SQL database in a single file, built into Python.

## The task

In `store.py`:

1. `init_db(conn)` creates the table, if it doesn't exist:

   ```sql
   invoices(invoice_id TEXT PRIMARY KEY, supplier TEXT NOT NULL, date TEXT NOT NULL, gross_cents INTEGER NOT NULL)
   ```

2. `insert_invoice(conn, inv)` stores one invoice. `inv` has string values `invoice_id`, `supplier`, `date` (ISO) and `gross` (`"120.00"`). Store money as **integer cents** (`12000`): integers are exact, and SQLite has no decimal type. Inserting an `invoice_id` that already exists raises `DuplicateInvoice` and leaves the existing row unchanged.
3. `totals_by_month(conn)` returns `[("2026-01", Decimal("417.50")), ...]`: the gross total per month, oldest first. Do the grouping in SQL (`GROUP BY`), not in Python.

Always use `?` placeholders for values, never string formatting. That's what stops SQL injection.

## Concepts

`sqlite3`, `CREATE TABLE`, `INSERT`, `SELECT ... GROUP BY ... ORDER BY`, `substr`, parameters, transactions (`commit`), catching `sqlite3.IntegrityError`.

## Docs

- https://docs.python.org/3/library/sqlite3.html
- https://www.sqlite.org/lang_select.html
- https://www.sqlite.org/lang_corefunc.html#substr
