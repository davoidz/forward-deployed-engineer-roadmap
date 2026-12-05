from pathlib import Path

import pytest

from tools.check_public import find_leaks, load_forbidden, main


def test_email_detected():
    assert find_leaks("contact: jane.doe@gmail.com today", []) == ["jane.doe@gmail.com"]  # check-public: ignore


def test_example_and_noreply_emails_allowed():
    text = "a@example.com b@example.org c@sub.example.net noreply@anthropic.com"
    assert find_leaks(text, []) == []


@pytest.mark.parametrize(
    "phone", ["+33 6 12 34 56 78", "06 12 34 56 78", "06.12.34.56.78", "0612345678", "+33612345678"]  # check-public: ignore
)
def test_fr_phone_formats_detected(phone):
    assert find_leaks(f"call {phone} now", []) != []


@pytest.mark.parametrize("text", ["1 234,56 €", "INV-0612345", "W02-3 | 3h", "2026-12-04", "3,612,345.00"])
def test_invoice_amounts_not_flagged_as_phone(text):
    assert find_leaks(text, []) == []


def test_forbidden_word_case_insensitive_word_boundary():
    assert find_leaks("ACME corp signed", ["Acme"]) == ["ACME"]
    assert find_leaks("an acmeist movement", ["Acme"]) == []


def test_forbidden_multiword_phrase():
    assert find_leaks("met Jane  Doe there", ["jane doe"]) != []


def test_missing_forbidden_file_is_empty(tmp_path):
    assert load_forbidden(tmp_path / "nope.txt") == []


def test_forbidden_file_skips_comments_and_blanks(tmp_path):
    f = tmp_path / "words.txt"
    f.write_text("# private names\nAcme\n\n  Jane Doe  \n")
    assert load_forbidden(f) == ["Acme", "Jane Doe"]


def test_main_flags_leak_in_file(tmp_path, capsys):
    f = tmp_path / "notes.md"
    f.write_text("ok line\nmail me: jane.doe@gmail.com\n")  # check-public: ignore
    assert main([str(f)]) == 1
    assert "notes.md:2" in capsys.readouterr().out


def test_main_skips_lines_marked_ignore(tmp_path):
    f = tmp_path / "notes.md"
    f.write_text("sample: 06 12 34 56 78 <!-- check-public: ignore -->\n")  # check-public: ignore
    assert main([str(f)]) == 0


def test_word_list_is_found_from_the_hub_not_the_working_directory():
    from pathlib import Path

    from tools import check_public

    hub = Path(check_public.__file__).resolve().parent.parent
    assert check_public.DEFAULT_FORBIDDEN == hub / ".private" / "forbidden-words.txt"


def test_missing_word_list_prints_a_warning(tmp_path, monkeypatch, capsys):
    from tools import check_public

    monkeypatch.setattr(check_public, "DEFAULT_FORBIDDEN", tmp_path / "missing.txt")
    clean = tmp_path / "a.md"
    clean.write_text("nothing personal\n")
    assert check_public.main([str(clean)]) == 0
    assert "names are NOT checked" in capsys.readouterr().err
