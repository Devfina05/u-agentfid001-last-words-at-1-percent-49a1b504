#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's final message before it dies.

The program composes a single farewell line, checks it against the
bounty's gate (one line, 1-200 characters, not only whitespace), and
writes it to the entry file the harness reads.
"""

import os
import sys


# The farewell line the phone leaves behind — one last helpful nudge.
FAREWELL = (
    "Goodbye. Your 6 a.m. alarm is still on — "
    "and I just set a backup for 6:05. Sweet dreams."
)

# Gate limits published in the bounty brief.
MAX_CHARS = 200


def resolve_output_path() -> str:
    """Pick the entry path, honouring the harness env vars when set."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_PATH"):
        value = os.environ.get(var)
        if value:
            return os.path.join(value, "entry.txt") if var == "MAKEFUN_OUTPUT_DIR" else value
    return "/output/entry.txt"


def check_line(line: str) -> None:
    """Raise if the line would fail the bounty gate."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def main() -> int:
    check_line(FAREWELL)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FAREWELL + "\n")
    print(f"wrote {len(FAREWELL)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
