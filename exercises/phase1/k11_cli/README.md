# k11 · CLI (90 min)

Clients' operations people don't run Python functions. They run a command. Put your earlier katas behind one.

## The task

Write `main(argv)` in `invoices_cli.py` with `argparse`. It returns an exit code (int) and prints to standard output. It works on CSV files shaped like `../k05_convert/invoices_dated.csv`.

1. `validate <csv>`: print one line per invalid invoice, `INV-003: vat_mismatch`. Several codes for one invoice are joined with `, `. Return `1` if any invoice is invalid, else `0`.
2. `totals <csv> --by supplier` or `--by month`: print one line per group, `key<TAB>amount`, sorted by key. Only valid invoices count. Months look like `2026-01`. Amounts keep two decimals (`417.50`). Return `0`.
3. If the CSV file doesn't exist, print an error to standard error and return `2`.
4. Missing or wrong arguments: let `argparse` handle it (it exits with code 2 by itself).

Copy in what you need from k04. The `if __name__ == "__main__":` block at the bottom is already there, so you can run it for real:

```bash
uv run python exercises/phase1/k11_cli/invoices_cli.py totals exercises/phase1/k05_convert/invoices_dated.csv --by month
```

## Concepts

`argparse` with subcommands, `sys.stderr`, exit codes, reusing your own functions.

## Docs

- https://docs.python.org/3/library/argparse.html
- https://docs.python.org/3/howto/argparse.html
