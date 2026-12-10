#!/usr/bin/env python3
"""One-line entry: your session has expired.

The rewrite keeps the sting of the original notice — the session is
gone, the login screen is back, and the unsaved work has already left
— but it lands the punchline in the final words, where the forwarding
address should have been.

Writes a single line to /output/entry.txt. Deterministic, stdlib only,
no network.
"""

import os

ENTRY_TEXT = (
    "Please log in again: your session expired while you blinked, "
    "and your unsaved work moved out without leaving a forwarding address."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the entry line."""
    return ENTRY_TEXT


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry line to path and return the text written."""
    text = build_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return text


def main() -> None:
    text = write_entry()
    # Simple validation: one non-blank line, 1-199 characters.
    assert 1 <= len(text) <= 199, "entry length out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    # Verify what actually landed on disk matches the in-memory text.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        on_disk = fh.read()
    assert on_disk == text + "\n", "entry.txt content mismatch"
    assert on_disk.count("\n") == 1, "entry.txt must hold exactly one line"
    print(f"Wrote {len(text)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
