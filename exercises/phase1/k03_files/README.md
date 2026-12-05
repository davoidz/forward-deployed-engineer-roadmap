# k03 · Files (60 min)

A client hands you a folder of exported documents. Before anything else, you take an inventory.

## The task

Write `scan_folder(folder)` in `scan.py`. It looks at every file inside `folder`, including subfolders, and returns a list of dicts:

```python
{"path": "2026/janvier/facture-001.txt", "suffix": ".txt", "size_bytes": 412, "lines": 18}
```

- Only `.txt`, `.json` and `.csv` files count.
- `path` is relative to `folder` and uses `/` (POSIX style), whatever your operating system.
- Skip hidden files and anything inside hidden folders (names starting with `.`).
- Sort the list by `path`.
- `lines` counts lines of text. An empty file has 0 lines. A last line without a final newline still counts.

## Concepts

`pathlib` (`rglob`, `relative_to`, `suffix`, `stat`), reading files, list of dicts, sorting.

## Docs

- https://docs.python.org/3/library/pathlib.html
