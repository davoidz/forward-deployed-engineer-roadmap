REQUIRED_FIELDS = ["invoice_id", "supplier", "date", "net", "vat_rate", "gross"]


def validate_invoice(inv: dict) -> list[str]:
    """Return error codes for one invoice; [] when valid. See README.md."""
    raise NotImplementedError
