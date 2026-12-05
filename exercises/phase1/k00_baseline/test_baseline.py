from decimal import Decimal
from pathlib import Path

from baseline import report

CSV = Path(__file__).parent / "invoices.csv"


def test_counts_all_invoices():
    assert report(CSV)["count"] == 10


def test_lists_invalid_invoices_in_file_order():
    assert report(CSV)["invalid"] == ["INV-003", "INV-007", "INV-009"]


def test_total_gross_of_valid_invoices():
    total = report(CSV)["total_gross"]
    assert isinstance(total, Decimal)
    assert total == Decimal("4028.09")


def test_full_report():
    assert report(CSV) == {
        "count": 10,
        "invalid": ["INV-003", "INV-007", "INV-009"],
        "total_gross": Decimal("4028.09"),
    }
