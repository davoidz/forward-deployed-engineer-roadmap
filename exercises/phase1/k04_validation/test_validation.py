from validation import validate_invoice


def invoice(**changes):
    inv = {
        "invoice_id": "INV-001",
        "supplier": "Fournitures Martin",
        "date": "2026-01-15",
        "net": "100.00",
        "vat_rate": "0.20",
        "vat": "20.00",
        "gross": "120.00",
    }
    inv.update(changes)
    return {k: v for k, v in inv.items() if v is not None}


def test_valid_invoice():
    assert validate_invoice(invoice()) == []


def test_missing_fields_in_field_order():
    assert validate_invoice(invoice(date=None, supplier="")) == ["missing:supplier", "missing:date"]


def test_blank_counts_as_missing():
    assert validate_invoice(invoice(supplier="   ")) == ["missing:supplier"]


def test_missing_amount_returns_only_missing_codes():
    assert validate_invoice(invoice(net=None, vat="99.00")) == ["missing:net"]


def test_negative_net():
    assert validate_invoice(invoice(net="-100.00", vat="-20.00", gross="-120.00")) == ["negative_net"]


def test_vat_mismatch():
    assert validate_invoice(invoice(vat="18.00", gross="118.00")) == ["vat_mismatch"]


def test_gross_mismatch():
    assert validate_invoice(invoice(gross="121.00")) == ["gross_mismatch"]


def test_both_mismatches_in_order():
    assert validate_invoice(invoice(vat="18.00", gross="125.00")) == ["vat_mismatch", "gross_mismatch"]


def test_tolerance_of_one_cent():
    assert validate_invoice(invoice(vat="20.01", gross="120.01")) == []
    assert validate_invoice(invoice(vat="20.02", gross="120.02")) == ["vat_mismatch"]


def test_vat_optional_is_computed():
    assert validate_invoice(invoice(vat=None)) == []
    assert validate_invoice(invoice(vat="")) == []
    assert validate_invoice(invoice(vat=None, gross="125.00")) == ["gross_mismatch"]


def test_reduced_rate_rounding():
    assert validate_invoice(invoice(net="42.00", vat_rate="0.055", vat="2.31", gross="44.31")) == []
