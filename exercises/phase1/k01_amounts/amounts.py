from decimal import Decimal


def parse_amount(text: str) -> Decimal:
    """Parse an amount written in FR, DE or EN style into a Decimal.

    Raises ValueError if the text is not an amount. See README.md for the rules.
    """
    raise NotImplementedError
