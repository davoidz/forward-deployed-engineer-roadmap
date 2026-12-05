import sqlite3
from decimal import Decimal


class DuplicateInvoice(Exception):
    """An invoice with this invoice_id is already stored."""


def init_db(conn: sqlite3.Connection) -> None:
    raise NotImplementedError


def insert_invoice(conn: sqlite3.Connection, inv: dict) -> None:
    raise NotImplementedError


def totals_by_month(conn: sqlite3.Connection) -> list[tuple[str, Decimal]]:
    raise NotImplementedError
