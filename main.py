"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that failed at the worst
possible moment to /output/entry.txt (1-160 chars, UTF-8).
"""

import os

ENTRY = "It printed 40 of 41 pages, then clocked out for happy hour."


def validate(line: str) -> str:
    """Keep the entry inside the competition gate: 1-160 chars, non-blank."""
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the entry with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(line))


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
