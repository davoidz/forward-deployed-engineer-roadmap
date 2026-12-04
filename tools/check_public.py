"""Block personal data from reaching this public repo.

Flags email addresses, French phone numbers, and any word or phrase listed in
the git-ignored file .private/forbidden-words.txt (one per line, # comments).

    uv run python -m tools.check_public [files...]

With no files, checks the files staged for commit. Exit code 1 on any leak.
The word list is read from the hub, so a portfolio repo can be checked with

    uv run --project <hub> python <hub>/tools/check_public.py $(git ls-files)
A line containing "check-public: ignore" is skipped (for deliberate fake samples).
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

EMAIL_RE = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")
PHONE_RE = re.compile(r"(?<![\w.,+-])(?:\+33\s?|0)[1-9](?:[\s.]?\d{2}){4}(?![\w.,])")
DEFAULT_FORBIDDEN = Path(__file__).resolve().parent.parent / ".private" / "forbidden-words.txt"
IGNORE_MARKER = "check-public: ignore"


def _email_allowed(match: re.Match) -> bool:
    address, domain = match.group(0), match.group(1).lower()
    if address.lower().startswith("noreply@"):
        return True
    return any(domain == d or domain.endswith("." + d) for d in ALLOWED_EMAIL_DOMAINS)


def find_leaks(text: str, forbidden: list[str]) -> list[str]:
    leaks = [m.group(0) for m in EMAIL_RE.finditer(text) if not _email_allowed(m)]
    leaks += [m.group(0) for m in PHONE_RE.finditer(text)]
    for word in forbidden:
        pattern = r"\b" + r"\s+".join(re.escape(part) for part in word.split()) + r"\b"
        leaks += [m.group(0) for m in re.finditer(pattern, text, re.IGNORECASE)]
    return leaks


def load_forbidden(path: Path | None = None) -> list[str]:
    path = path or DEFAULT_FORBIDDEN
    if not path.exists():
        return []
    words = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            words.append(line)
    return words


def _staged_files() -> list[str]:
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
        capture_output=True, text=True, check=True,
    )
    return [line for line in out.stdout.splitlines() if line]


def main(argv: list[str]) -> int:
    files = argv or _staged_files()
    forbidden = load_forbidden()
    if not DEFAULT_FORBIDDEN.exists():
        print(f"WARNING: {DEFAULT_FORBIDDEN} is missing, so names are NOT checked. "
              "Recreate it (fde-start does this from the tracker).", file=sys.stderr)
    found = False
    for name in files:
        path = Path(name)
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # binary file
        for lineno, line in enumerate(text.splitlines(), start=1):
            if IGNORE_MARKER in line:
                continue
            for leak in find_leaks(line, forbidden):
                print(f"{name}:{lineno}: {leak}")
                found = True
    if found:
        print("Personal data found. Remove it before committing (this repo is public).", file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
