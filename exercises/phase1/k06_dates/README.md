# k06 · Dates (90 min)

Invoices write dates in every format, and payment terms decide when money is due.

## The task

In `dates.py`:

1. `parse_date(text)` returns a `datetime.date`. It accepts:
   - ISO: `"2026-12-04"`
   - French and German numeric, day first: `"04/12/2026"`, `"04.12.2026"`
   - French words: `"4 décembre 2026"`, `"1er mars 2027"`
   - German words: `"4. Dezember 2026"`, `"3 März 2027"`

   Month names are case-insensitive. Surrounding spaces are ignored. Anything else, including impossible dates like `"31/02/2026"`, raises `ValueError`.

2. `due_date(invoice_date, terms)` returns the date payment is due:
   - `"net 30"` (any number, any case): invoice date + that many days
   - `"30 jours fin de mois"` (any number): add the days, then move to the **last day of that month**
   - `"à réception"` or `"sofort"`: the invoice date itself
   - anything else raises `ValueError`

## Concepts

`datetime.date`, `timedelta`, `calendar.monthrange`, dictionaries as lookup tables, regular expressions (optional; `split` also works).

## Docs

- https://docs.python.org/3/library/datetime.html#date-objects
- https://docs.python.org/3/library/calendar.html#calendar.monthrange
- https://docs.python.org/3/library/re.html
