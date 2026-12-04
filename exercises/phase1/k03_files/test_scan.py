from pathlib import Path

import pytest

from scan import scan_folder


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    (tmp_path / "2026" / "janvier").mkdir(parents=True)
    (tmp_path / "2026" / "janvier" / "facture-001.txt").write_text("ligne 1\nligne 2\n", encoding="utf-8")
    (tmp_path / "2026" / "export.csv").write_text("a,b\n1,2\n3,4", encoding="utf-8")
    (tmp_path / "meta.json").write_text('{"ok": true}', encoding="utf-8")
    (tmp_path / "empty.txt").write_text("", encoding="utf-8")
    (tmp_path / "photo.jpg").write_bytes(b"\xff\xd8\xff")
    (tmp_path / ".hidden.txt").write_text("secret\n", encoding="utf-8")
    (tmp_path / ".cache").mkdir()
    (tmp_path / ".cache" / "x.txt").write_text("x\n", encoding="utf-8")
    return tmp_path


def test_finds_only_supported_visible_files_sorted(folder):
    paths = [item["path"] for item in scan_folder(folder)]
    assert paths == ["2026/export.csv", "2026/janvier/facture-001.txt", "empty.txt", "meta.json"]


def test_item_fields(folder):
    items = {item["path"]: item for item in scan_folder(folder)}
    assert items["2026/janvier/facture-001.txt"] == {
        "path": "2026/janvier/facture-001.txt",
        "suffix": ".txt",
        "size_bytes": len("ligne 1\nligne 2\n".encode("utf-8")),
        "lines": 2,
    }


def test_last_line_without_newline_counts(folder):
    items = {item["path"]: item for item in scan_folder(folder)}
    assert items["2026/export.csv"]["lines"] == 3
    assert items["meta.json"]["lines"] == 1


def test_empty_file_has_zero_lines(folder):
    items = {item["path"]: item for item in scan_folder(folder)}
    assert items["empty.txt"]["lines"] == 0


def test_empty_folder(tmp_path):
    assert scan_folder(tmp_path) == []
