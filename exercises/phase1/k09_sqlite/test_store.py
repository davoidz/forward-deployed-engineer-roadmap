import sqlite3
from decimal import Decimal

import pytest

from store import DuplicateInvoice, init_db, insert_invoice, totals_by_month

INVOICES = [
    {"invoice_id": "INV-001", "supplier": "Fournitures Martin", "date": "2026-01-15", "gross": "120.00"},
    {"invoice_id": "INV-002", "supplier": "Bürobedarf Weber GmbH", "date": "2026-01-28", "gross": "297.50"},
    {"invoice_id": "INV-004", "supplier": "Imprimerie Laurent", "date": "2026-02-10", "gross": "1440.00"},
    {"invoice_id": "INV-005", "supplier": "Logistik Braun", "date": "2026-02-21", "gross": "512.30"},
    {"invoice_id": "INV-008", "supplier": "Elektro Schulz", "date": "2026-03-15", "gross": "1189.99"},
]


@pytest.fixture
def conn():
    c = sqlite3.connect(":memory:")
    init_db(c)
    yield c
    c.close()


def test_init_db_is_idempotent(conn):
    init_db(conn)


def test_amounts_stored_as_integer_cents(conn):
    insert_invoice(conn, INVOICES[4])
    row = conn.execute("SELECT gross_cents, typeof(gross_cents) FROM invoices WHERE invoice_id = ?", ("INV-008",)).fetchone()
    assert row == (118999, "integer")


def test_totals_by_month(conn):
    for inv in reversed(INVOICES):
        insert_invoice(conn, inv)
    assert totals_by_month(conn) == [
        ("2026-01", Decimal("417.50")),
        ("2026-02", Decimal("1952.30")),
        ("2026-03", Decimal("1189.99")),
    ]


def test_totals_of_empty_db(conn):
    assert totals_by_month(conn) == []


def test_duplicate_raises_and_keeps_original(conn):
    insert_invoice(conn, INVOICES[0])
    with pytest.raises(DuplicateInvoice):
        insert_invoice(conn, {**INVOICES[0], "gross": "999.00"})
    assert conn.execute("SELECT gross_cents FROM invoices").fetchall() == [(12000,)]


def test_hostile_input_is_stored_as_text(conn):
    evil = {"invoice_id": "X'); DROP TABLE invoices; --", "supplier": "O'Brien", "date": "2026-04-01", "gross": "1.00"}
    insert_invoice(conn, evil)
    assert conn.execute("SELECT supplier FROM invoices").fetchone() == ("O'Brien",)
