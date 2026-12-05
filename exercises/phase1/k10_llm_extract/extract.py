from typing import Protocol

REQUIRED_KEYS = ["invoice_id", "supplier", "date", "gross"]
MAX_ATTEMPTS = 3

PROMPT_TEMPLATE = """Extract these fields from the invoice below: {keys}.
Reply with one JSON object and nothing else. Dates as YYYY-MM-DD, amounts as strings like "120.00".

<invoice>
{text}
</invoice>"""

RETRY_TEMPLATE = "\n\nYour previous reply was not usable: {problem}. Reply again with one JSON object only."


class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...


class ExtractionError(Exception):
    """The model did not return usable JSON after MAX_ATTEMPTS tries."""


def build_prompt(text: str) -> str:
    return PROMPT_TEMPLATE.format(keys=", ".join(REQUIRED_KEYS), text=text)


def extract_invoice(text: str, client: LLMClient) -> dict:
    """Ask the model for the invoice fields, validate, retry. See README.md."""
    raise NotImplementedError
