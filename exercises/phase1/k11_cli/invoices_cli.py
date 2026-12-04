import sys


def main(argv: list[str]) -> int:
    """`validate <csv>` or `totals <csv> --by supplier|month`. See README.md."""
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
