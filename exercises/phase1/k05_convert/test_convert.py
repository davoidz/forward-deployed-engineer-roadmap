import json
from pathlib import Path

from convert import csv_to_jsonl

CSV = Path(__file__).parent / "invoices_dated.csv"


def test_summary(tmp_path):
    assert csv_to_jsonl(CSV, tmp_path / "out.jsonl") == {
        "written": 7,
        "rejected": {
            "INV-003": ["vat_mismatch"],
            "INV-007": ["gross_mismatch"],
            "INV-009": ["missing:supplier"],
        },
    }


def test_output_has_one_valid_invoice_per_line(tmp_path):
    dst = tmp_path / "out.jsonl"
    csv_to_jsonl(CSV, dst)
    rows = [json.loads(line) for line in dst.read_text(encoding="utf-8").splitlines()]
    assert [r["invoice_id"] for r in rows] == ["INV-001", "INV-002", "INV-004", "INV-005", "INV-006", "INV-008", "INV-010"]
    assert rows[0] == {
        "invoice_id": "INV-001",
        "supplier": "Fournitures Martin",
        "date": "2026-01-15",
        "net": "100.00",
        "vat_rate": "0.20",
        "vat": "20.00",
        "gross": "120.00",
    }


def test_non_ascii_kept_readable(tmp_path):
    dst = tmp_path / "out.jsonl"
    csv_to_jsonl(CSV, dst)
    assert "Bürobedarf" in dst.read_text(encoding="utf-8")
