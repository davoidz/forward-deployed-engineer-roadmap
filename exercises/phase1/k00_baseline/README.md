# k00 · Baseline (90 min)

Your starting point. You will do this exact kata three times: in week 1, week 9 and week 26. Write your time and how far you got in the journal each time. Commit your solution after each run, then reset the file so the next run starts from scratch:

```bash
cp exercises/phase1/k00_baseline/stub/baseline.py exercises/phase1/k00_baseline/baseline.py
```

Never edit `stub/baseline.py`.

## The task

A client exports supplier invoices to `invoices.csv`. Columns: `invoice_id, supplier, net, vat_rate, vat, gross`. Amounts use a decimal point.

Write `report(csv_path)` in `baseline.py`. It returns a dict:

- `count`: number of invoices in the file
- `invalid`: list of `invoice_id`s that fail a check, in file order
- `total_gross`: sum of `gross` over the **valid** invoices, as a `Decimal`

An invoice is invalid if any of these is true:

- a field is empty
- `vat` differs from `net × vat_rate` by more than 0.01
- `gross` differs from `net + vat` by more than 0.01

## Concepts

Reading CSV, `Decimal` for money (never `float`), loops, conditions, lists, dicts.

## Docs

- https://docs.python.org/3/library/csv.html#csv.DictReader
- https://docs.python.org/3/library/decimal.html
- https://docs.python.org/3/library/pathlib.html

## Run

```bash
uv run pytest exercises/phase1/k00_baseline -v
```
