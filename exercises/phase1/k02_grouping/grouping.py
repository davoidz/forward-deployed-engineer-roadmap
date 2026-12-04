from decimal import Decimal


def totals_by_supplier(lines: list[dict]) -> dict[str, Decimal]:
    """Sum `gross` per supplier. Keys stripped and in alphabetical order."""
    raise NotImplementedError


def top_suppliers(lines: list[dict], n: int) -> list[tuple[str, Decimal]]:
    """The n suppliers with the highest totals, biggest first, ties by name."""
    raise NotImplementedError
