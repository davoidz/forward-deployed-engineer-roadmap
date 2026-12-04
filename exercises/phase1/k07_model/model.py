from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


@dataclass
class Line:
    description: str
    quantity: Decimal
    unit_price: Decimal
    vat_rate: Decimal

    @property
    def net(self) -> Decimal:
        raise NotImplementedError

    @property
    def vat(self) -> Decimal:
        raise NotImplementedError


@dataclass
class Invoice:
    invoice_id: str
    supplier: str
    date: date
    lines: list[Line]

    @property
    def net(self) -> Decimal:
        raise NotImplementedError

    @property
    def vat(self) -> Decimal:
        raise NotImplementedError

    @property
    def gross(self) -> Decimal:
        raise NotImplementedError

    @classmethod
    def from_dict(cls, d: dict) -> Invoice:
        raise NotImplementedError
