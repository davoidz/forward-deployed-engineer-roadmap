from datetime import date

import pytest

from dates import due_date, parse_date


@pytest.mark.parametrize(
    "text, expected",
    [
        ("2026-12-04", date(2026, 12, 4)),
        ("04/12/2026", date(2026, 12, 4)),
        ("04.12.2026", date(2026, 12, 4)),
        ("4/1/2027", date(2027, 1, 4)),
        ("4 décembre 2026", date(2026, 12, 4)),
        ("4 Décembre 2026", date(2026, 12, 4)),
        ("1er mars 2027", date(2027, 3, 1)),
        ("15 août 2026", date(2026, 8, 15)),
        ("4. Dezember 2026", date(2026, 12, 4)),
        ("3 März 2027", date(2027, 3, 3)),
        ("  12 février 2027 ", date(2027, 2, 12)),
    ],
)
def test_parse_date(text, expected):
    assert parse_date(text) == expected


@pytest.mark.parametrize("text", ["", "hier", "2026-13-01", "31/02/2026", "4 brumaire 2026", "12/2026"])
def test_parse_date_rejects(text):
    with pytest.raises(ValueError):
        parse_date(text)


@pytest.mark.parametrize(
    "start, terms, expected",
    [
        (date(2026, 1, 15), "net 30", date(2026, 2, 14)),
        (date(2026, 1, 15), "Net 60", date(2026, 3, 16)),
        (date(2026, 1, 15), "30 jours fin de mois", date(2026, 2, 28)),
        (date(2026, 12, 10), "30 jours fin de mois", date(2027, 1, 31)),
        (date(2027, 1, 31), "45 jours fin de mois", date(2027, 3, 31)),
        (date(2028, 1, 20), "30 jours fin de mois", date(2028, 2, 29)),
        (date(2026, 5, 5), "à réception", date(2026, 5, 5)),
        (date(2026, 5, 5), "sofort", date(2026, 5, 5)),
    ],
)
def test_due_date(start, terms, expected):
    assert due_date(start, terms) == expected


def test_due_date_unknown_terms():
    with pytest.raises(ValueError):
        due_date(date(2026, 1, 1), "when we feel like it")
