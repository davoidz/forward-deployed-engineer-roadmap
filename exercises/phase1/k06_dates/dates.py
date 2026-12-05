from datetime import date


def parse_date(text: str) -> date:
    """Parse ISO, FR/DE numeric, or FR/DE written dates. See README.md."""
    raise NotImplementedError


def due_date(invoice_date: date, terms: str) -> date:
    """Due date for payment terms like "net 30" or "30 jours fin de mois"."""
    raise NotImplementedError
