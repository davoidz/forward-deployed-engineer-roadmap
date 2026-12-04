import json

import pytest

from extract import ExtractionError, build_prompt, extract_invoice

DOC = "FACTURE N° INV-001\nFournitures Martin\nDate : 15/01/2026\nTotal TTC : 120,00 €"
GOOD = {"invoice_id": "INV-001", "supplier": "Fournitures Martin", "date": "2026-01-15", "gross": "120.00"}


class FakeClient:
    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []

    def complete(self, prompt):
        self.prompts.append(prompt)
        return self.replies.pop(0)


def test_success_first_time():
    client = FakeClient([json.dumps(GOOD)])
    assert extract_invoice(DOC, client) == GOOD
    assert client.prompts == [build_prompt(DOC)]


def test_strips_markdown_fence():
    client = FakeClient(["```json\n" + json.dumps(GOOD) + "\n```"])
    assert extract_invoice(DOC, client) == GOOD


def test_retries_on_invalid_json_and_says_so():
    client = FakeClient(["Sure! Here is the data: {invoice_id: INV-001", json.dumps(GOOD)])
    assert extract_invoice(DOC, client) == GOOD
    assert len(client.prompts) == 2
    assert client.prompts[1].startswith(build_prompt(DOC))
    assert "json" in client.prompts[1][len(build_prompt(DOC)):].lower()


def test_retry_names_missing_keys():
    partial = {k: v for k, v in GOOD.items() if k != "gross"}
    client = FakeClient([json.dumps(partial), json.dumps(GOOD)])
    assert extract_invoice(DOC, client) == GOOD
    assert "gross" in client.prompts[1][len(build_prompt(DOC)):]


def test_json_that_is_not_an_object_is_rejected():
    client = FakeClient([json.dumps([GOOD]), json.dumps(GOOD)])
    assert extract_invoice(DOC, client) == GOOD
    assert len(client.prompts) == 2


def test_gives_up_after_three_bad_replies():
    client = FakeClient(["nope", "still nope", "{}", json.dumps(GOOD)])
    with pytest.raises(ExtractionError):
        extract_invoice(DOC, client)
    assert len(client.prompts) == 3
