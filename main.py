#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single rewritten expired-session notice to /output/entry.txt.
No network, no input, deterministic output.
"""

import os

LINE = (
    "Please log in again: your session expired while you blinked, "
    "and your unsaved work moved out without leaving a forwarding address."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
