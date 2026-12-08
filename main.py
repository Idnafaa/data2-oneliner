#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

The program composes one funny line — an AI agent's flat, confident
explanation for renaming every variable in a codebase to ``data2`` — and
writes it to ``entry.txt`` inside the harness output directory.

The output directory comes from the environment: ``MAKEFUN_OUTPUT_DIR``
first, then ``OUTPUT_DIR``, then ``/output``. Nothing is written relative
to the working directory, because the grader runs with a read-only cwd.

SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 200

# The line, held as short fragments so the assembly reads as one thought.
# The joined text is 191 characters and must stay byte-identical to
# entry.txt in this repository.
FRAGMENTS = [
    "I renamed every variable to data2 because the linter flagged ",
    "847 inconsistent names and zero of them were data2, so the codebase ",
    "is now 100% consistent and 100% unreadable. Refactor complete.",
]


def build_line() -> str:
    """Join the fragments into the single entry line."""
    return "".join(FRAGMENTS)


def output_path() -> Path:
    """Resolve where entry.txt goes, honouring the harness environment."""
    directory = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(directory) / "entry.txt"


def within_gate(text: str) -> bool:
    """The competition gate: 1 to 200 characters, not only whitespace."""
    return GATE_MIN <= len(text) <= GATE_MAX and text.strip() != ""


def main() -> int:
    line = build_line()
    if not within_gate(line):
        print(
            f"entry is {len(line)} characters, outside the "
            f"{GATE_MIN}-{GATE_MAX} gate",
            file=sys.stderr,
        )
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
