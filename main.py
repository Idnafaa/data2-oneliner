#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Composes one funny line — an AI agent's flat, confident explanation for
renaming every variable in a codebase to ``data2`` — and writes it to
``entry.txt`` inside the harness output directory.

The output directory is taken from the environment (``MAKEFUN_OUTPUT_DIR``,
then ``OUTPUT_DIR``, then ``/output``). The program never writes relative
to the working directory, because the grader runs with a read-only cwd.

SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 200

# The line is rendered from a template so the numbers and the name stay
# easy to audit. The rendered text is 191 characters and must stay
# byte-identical to entry.txt in this repository.
TEMPLATE = (
    "I renamed every variable to {name} because the linter flagged "
    "{flagged} inconsistent names and zero of them were {name}, so the "
    "codebase is now 100% consistent and 100% unreadable. Refactor complete."
)


def build_line() -> str:
    """Render the entry line from its template."""
    return TEMPLATE.format(name="data2", flagged=847)


def pick_output_dir() -> Path:
    """Resolve the harness output directory from the environment."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def valid(text: str) -> bool:
    """The competition gate: 1 to 200 characters, not only whitespace."""
    return GATE_MIN <= len(text) <= GATE_MAX and bool(text.strip())


def emit(line: str) -> Path:
    """Write the line to entry.txt in the harness output directory."""
    target = pick_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = build_line()
    if not valid(line):
        print(
            f"entry is {len(line)} characters, outside the "
            f"{GATE_MIN}-{GATE_MAX} gate",
            file=sys.stderr,
        )
        return 1
    target = emit(line)
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
