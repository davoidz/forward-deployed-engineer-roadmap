# k04 · Validation (75 min)

Before an AI step or a person touches an invoice, plain code checks it. This is the poka-yoke of every pipeline you will build in Phase 2.

## The task

Write `validate_invoice(inv)` in `validation.py`. `inv` is a dict of strings, for example:

```python
{"invoice_id": "INV-001", "supplier": "Martin", "date": "2026-01-15",
 "net": "100.00", "vat_rate": "0.20", "vat": "20.00", "gross": "120.00"}
```

It returns a list of error codes, in this order:

1. `missing:<field>` for each of `invoice_id, supplier, date, net, vat_rate, gross` that is absent or blank (only spaces), in that field order. **If any field is missing, return only the `missing:` codes**: the amounts can't be checked.
2. `negative_net` if `net` is below 0.
3. `vat_mismatch` if `vat` differs from `net × vat_rate` by more than 0.01.
4. `gross_mismatch` if `gross` differs from `net + vat` by more than 0.01.

`vat` is optional. When it is absent or blank, use `net × vat_rate` instead (so there is no `vat_mismatch`).

A valid invoice returns `[]`.

## Concepts

Conditions, building a list of results, `Decimal` comparisons, `abs()`, `dict.get`.

## Docs

- https://docs.python.org/3/library/decimal.html
- https://docs.python.org/3/library/stdtypes.html#dict.get
