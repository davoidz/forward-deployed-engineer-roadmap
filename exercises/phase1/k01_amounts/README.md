# k01 · Amounts (60 min)

Invoices from French and German suppliers write amounts in many ways. Turn them into exact numbers.

## The task

Write `parse_amount(text)` in `amounts.py`. It returns a `Decimal`.

It must handle:

- currency signs before or after: `"€12"`, `"12 €"`, `"12 EUR"`
- spaces as thousands separators, including the non-breaking space (`" "`) and the narrow non-breaking space (`" "`) that French software uses: `"1 234,56 €"`
- comma or dot as the decimal separator: `"12,5"`, `"12.5"`
- dot or comma as the thousands separator when both appear: `"1.234,56"` (German), `"1,234.56"` (English)
- a minus sign: `"-3,00"`

When only one kind of separator appears once, decide like this: followed by exactly 3 digits, it is a thousands separator (`"1,234"` is 1234); otherwise it is the decimal separator (`"1,23"` is 1.23).

Anything that is not an amount raises `ValueError`: `"abc"`, `""`, `"1,2,3,4"`.

## Concepts

String methods (`strip`, `replace`, `split`, `count`), conditions, raising exceptions, `Decimal`.

## Docs

- https://docs.python.org/3/library/stdtypes.html#string-methods
- https://docs.python.org/3/library/decimal.html
- https://docs.python.org/3/tutorial/errors.html#raising-exceptions
