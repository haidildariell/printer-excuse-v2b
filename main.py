"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that failed at the worst
possible moment to /output/entry.txt (1-160 chars, UTF-8).

The joke works on a near-miss: 40 of 41 pages made it out, so the
printer did almost all of the job and then quit like a worker
clocking out for happy hour — one page short of done.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"

ENTRY = "It printed 40 of 41 pages, then clocked out for happy hour."


def check_length(line: str) -> None:
    """Enforce the competition gate: MIN_CHARS..MAX_CHARS characters."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")


def validate(line: str) -> str:
    """Keep the entry inside the competition gate: 1-160 chars, non-blank."""
    check_length(line)
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def write_entry(line: str, path: str = DEFAULT_OUTPUT) -> None:
    """Write the entry with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(line))


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
