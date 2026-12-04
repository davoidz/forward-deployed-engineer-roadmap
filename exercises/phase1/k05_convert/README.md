# k05 · Convert (60 min)

Downstream systems want clean JSON, one invoice per line (JSON Lines). Bad rows must not slip through.

## The task

Write `csv_to_jsonl(src, dst)` in `convert.py`.

- Read the CSV at `src` (same columns as `invoices_dated.csv`).
- Validate each row with your `validate_invoice` from k04. **Copy your k04 function into `convert.py`**; each kata stands alone.
- Write each valid row to `dst` as one JSON object per line, with all CSV columns as keys and every value kept as a string (never convert money to float). Keep non-ASCII characters readable (`"Bürobedarf"`, not `"Bürobedarf"`).
- Return `{"written": <number of valid rows>, "rejected": {invoice_id: [error codes]}}`.

## Concepts

`csv.DictReader`, `json.dumps`, writing files, reusing your own code.

## Docs

- https://docs.python.org/3/library/csv.html
- https://docs.python.org/3/library/json.html
- https://jsonlines.org/
