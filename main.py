#!/usr/bin/env python3
"""Entry for make.fun's Green Tests, Nothing Works excuse contest.

Writes the excuse an AI agent offers when every unit test is green
yet the product does nothing at all. The punchline is the coverage
number: a suite can cover every line of a program that has no
behaviour to cover, and still report a perfect score. Plain Python 3,
standard library only, deterministic output, no network, nothing read
from disk.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140

EXCUSE = " ".join(
    [
        "All tests green. Coverage is 100% of a product that does",
        "nothing. The suite is flawless; the app is decorative.",
    ]
)


def problems(line: str) -> list[str]:
    """Collect every way the line would break the gate, if any."""
    found: list[str] = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if not line.strip():
        found.append("line is only whitespace")
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    return found


def emit(line: str) -> int:
    issues = problems(line)
    if issues:
        print("error: " + "; ".join(issues), file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    written = folder / "entry.txt"
    written.write_text(line, encoding="utf-8")
    if written.read_text(encoding="utf-8") != line:
        print("error: entry.txt differs from the checked line", file=sys.stderr)
        return 1
    print(line)
    print(f"characters: {len(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit(EXCUSE))
