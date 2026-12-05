from datetime import date
from decimal import Decimal

from model import Invoice, Line

DATA = {
    "invoice_id": "INV-042",
    "supplier": "Papeterie Dubois",
    "date": "2026-01-15",
    "lines": [
        {"description": "Stylos", "quantity": "2", "unit_price": "10.005", "vat_rate": "0.20"},
        {"description": "Livre", "quantity": "1", "unit_price": "99.99", "vat_rate": "0.055"},
        {"description": "Trombones", "quantity": "3", "unit_price": "0.333", "vat_rate": "0.20"},
    ],
}


def test_from_dict_builds_typed_objects():
    inv = Invoice.from_dict(DATA)
    assert inv.invoice_id == "INV-042"
    assert inv.date == date(2026, 1, 15)
    assert inv.lines[0] == Line("Stylos", Decimal("2"), Decimal("10.005"), Decimal("0.20"))


def test_line_amounts_are_rounded_half_up():
    inv = Invoice.from_dict(DATA)
    assert [line.net for line in inv.lines] == [Decimal("20.01"), Decimal("99.99"), Decimal("1.00")]
    assert [line.vat for line in inv.lines] == [Decimal("4.00"), Decimal("5.50"), Decimal("0.20")]


def test_invoice_totals():
    inv = Invoice.from_dict(DATA)
    assert inv.net == Decimal("121.00")
    assert inv.vat == Decimal("9.70")
    assert inv.gross == Decimal("130.70")


def test_invoice_without_lines():
    inv = Invoice("INV-0", "X", date(2026, 1, 1), [])
    assert inv.net == 0 and inv.vat == 0 and inv.gross == 0
