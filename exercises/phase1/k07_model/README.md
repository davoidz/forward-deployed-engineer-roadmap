# k07 · Model (75 min)

Dicts get messy. A small class gives invoices a clear shape and puts the arithmetic in one place.

## The task

In `model.py`, complete two dataclasses:

- `Line(description, quantity, unit_price, vat_rate)`, all amounts `Decimal`, with properties:
  - `net`: `quantity × unit_price`, rounded to 0.01 with `ROUND_HALF_UP`
  - `vat`: `net × vat_rate` (using the rounded net), rounded the same way
- `Invoice(invoice_id, supplier, date, lines)`, with properties:
  - `net`: sum of the lines' `net`
  - `vat`: sum of the lines' `vat`
  - `gross`: `net + vat`
- `Invoice.from_dict(d)`: a class method that builds an `Invoice` from a dict whose amounts are strings and whose date is ISO (`"2026-01-15"`). See the test for the exact shape.

Rounding each line before summing is what most accounting software does. That's why the totals can differ by a cent from rounding only at the end.

## Concepts

`@dataclass`, `@property`, `@classmethod`, `Decimal.quantize`, list comprehensions, `sum`.

## Docs

- https://docs.python.org/3/library/dataclasses.html
- https://docs.python.org/3/library/decimal.html#decimal.Decimal.quantize
- https://docs.python.org/3/library/functions.html#classmethod
