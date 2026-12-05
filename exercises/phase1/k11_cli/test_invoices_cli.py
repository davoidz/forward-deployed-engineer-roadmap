from pathlib import Path

import pytest

from invoices_cli import main

CSV = str(Path(__file__).parent.parent / "k05_convert" / "invoices_dated.csv")


def test_validate_lists_invalid_and_returns_1(capsys):
    assert main(["validate", CSV]) == 1
    assert capsys.readouterr().out.splitlines() == [
        "INV-003: vat_mismatch",
        "INV-007: gross_mismatch",
        "INV-009: missing:supplier",
    ]


def test_validate_clean_file_returns_0(tmp_path, capsys):
    clean = tmp_path / "clean.csv"
    lines = Path(CSV).read_text(encoding="utf-8").splitlines()
    clean.write_text("\n".join(lines[:3]) + "\n", encoding="utf-8")
    assert main(["validate", str(clean)]) == 0
    assert capsys.readouterr().out == ""


def test_totals_by_month(capsys):
    assert main(["totals", CSV, "--by", "month"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "2026-01\t417.50",
        "2026-02\t1952.30",
        "2026-03\t1658.29",
    ]


def test_totals_by_supplier(capsys):
    assert main(["totals", CSV, "--by", "supplier"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "Bürobedarf Weber GmbH\t297.50",
        "Elektro Schulz\t1189.99",
        "Fournitures Martin\t120.00",
        "Imprimerie Laurent\t1440.00",
        "Logistik Braun\t512.30",
        "Nettoyage Pro\t90.00",
        "Transports Girard\t378.30",
    ]


def test_missing_file_returns_2_with_error_on_stderr(capsys):
    assert main(["validate", "does-not-exist.csv"]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err != ""


def test_bad_arguments_exit_with_2():
    with pytest.raises(SystemExit) as exc:
        main(["totals", CSV, "--by", "weekday"])
    assert exc.value.code == 2
