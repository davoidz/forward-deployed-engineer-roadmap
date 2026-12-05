from decimal import Decimal
from pathlib import Path


def report(csv_path: Path) -> dict:
    """Return {"count": int, "invalid": [invoice_id, ...], "total_gross": Decimal}.

    See README.md for the rules.
    """
    raise NotImplementedError
