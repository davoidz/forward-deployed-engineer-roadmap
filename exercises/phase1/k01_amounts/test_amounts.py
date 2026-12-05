from decimal import Decimal

import pytest

from amounts import parse_amount


@pytest.mark.parametrize(
    "text, expected",
    [
        ("12", "12"),
        ("€12", "12"),
        ("12 €", "12"),
        ("12 EUR", "12"),
        ("12,5", "12.5"),
        ("12.5", "12.5"),
        ("-3,00", "-3.00"),
        ("1 234,56 €", "1234.56"),
        ("1 234,56 €", "1234.56"),
        ("1 234,56", "1234.56"),
        ("1.234,56", "1234.56"),
        ("1,234.56", "1234.56"),
        ("1.234.567,89", "1234567.89"),
        ("1,234", "1234"),
        ("1.234", "1234"),
        ("1,23", "1.23"),
        ("0,5", "0.5"),
    ],
)
def test_parse_amount(text, expected):
    assert parse_amount(text) == Decimal(expected)


def test_returns_decimal_not_float():
    assert isinstance(parse_amount("12,5"), Decimal)


@pytest.mark.parametrize("text", ["abc", "", "   ", "€", "1,2,3,4", "12,34,56", "1.2.3"])
def test_rejects_non_amounts(text):
    with pytest.raises(ValueError):
        parse_amount(text)
