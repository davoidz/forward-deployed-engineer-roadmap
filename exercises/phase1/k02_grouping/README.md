# k02 · Grouping (60 min)

A client wants to know how much they spend per supplier.

## The task

In `grouping.py`, each invoice line is a dict like `{"supplier": " Martin ", "gross": "120.00"}`. `gross` is a string.

1. `totals_by_supplier(lines)` returns a dict `{supplier: Decimal total}`.
   - Strip spaces around supplier names: `" Martin "` and `"Martin"` are the same supplier.
   - The dict's keys are in alphabetical order.
   - An empty list gives `{}`.
2. `top_suppliers(lines, n)` returns the `n` biggest suppliers as a list of `(supplier, total)` tuples, biggest first. When two totals are equal, alphabetical order decides. If `n` is larger than the number of suppliers, return all of them.

## Concepts

Dicts, loops, `sorted` with a `key`, tuples.

## Docs

- https://docs.python.org/3/tutorial/datastructures.html#dictionaries
- https://docs.python.org/3/howto/sorting.html
