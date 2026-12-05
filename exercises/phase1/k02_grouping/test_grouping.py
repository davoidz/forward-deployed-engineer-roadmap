from decimal import Decimal

from grouping import top_suppliers, totals_by_supplier

LINES = [
    {"supplier": "Martin", "gross": "120.00"},
    {"supplier": " Weber ", "gross": "50.50"},
    {"supplier": "Martin ", "gross": "30.00"},
    {"supplier": "Dubois", "gross": "150.00"},
    {"supplier": "Arnaud", "gross": "10.00"},
]


def test_totals_by_supplier():
    assert totals_by_supplier(LINES) == {
        "Arnaud": Decimal("10.00"),
        "Dubois": Decimal("150.00"),
        "Martin": Decimal("150.00"),
        "Weber": Decimal("50.50"),
    }


def test_totals_keys_are_alphabetical():
    assert list(totals_by_supplier(LINES)) == ["Arnaud", "Dubois", "Martin", "Weber"]


def test_totals_of_empty_list():
    assert totals_by_supplier([]) == {}


def test_top_suppliers_biggest_first_ties_by_name():
    assert top_suppliers(LINES, 3) == [
        ("Dubois", Decimal("150.00")),
        ("Martin", Decimal("150.00")),
        ("Weber", Decimal("50.50")),
    ]


def test_top_suppliers_n_larger_than_count():
    assert len(top_suppliers(LINES, 10)) == 4


def test_top_suppliers_of_empty_list():
    assert top_suppliers([], 3) == []
