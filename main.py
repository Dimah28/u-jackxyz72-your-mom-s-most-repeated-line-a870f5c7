#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun bounty.

Writes one single-line sentence — the sentence the entrant's mom has
repeated ten thousand times, word for word the way she says it — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python standard library only; deterministic: the same text every run.

Entry (60 characters, one line): at the dinner table, mom's triple
"nambah" ("have more, son, have more") followed by the worry only
this mom voices — that her son is too skinny to pull a full day of
driving. Specific moment (the dinner table), specific phrase, and a
detail only this mom could say (her son drives for a living all day).
Authentic Indonesian mom's voice, not a translated generic line.
"""

import os
import sys

# Gate: 1-200 characters, exactly one line, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = "Nambah, nak, nambah \u2014 kurus begitu mana kuat narik seharian?"
# The em dash above is U+2014, part of the 60-character count.


def build_entry() -> str:
    """Return the exact entry text."""
    return ENTRY


def _check_non_blank(text: str) -> None:
    if not text.strip():
        raise SystemExit("invalid entry: entry must not be blank")


def _check_length(text: str) -> None:
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "invalid entry: entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )


def _check_single_line(text: str) -> None:
    if len(text.split("\n")) != 1:
        raise SystemExit("invalid entry: entry must be exactly one line")


def validate_entry(text: str) -> str:
    """Return the entry if it passes the gate, else fail loudly.

    Checks: non-blank, 1-200 characters, exactly one line.
    Raises SystemExit with a clear message on any failure so a bad
    entry can never be written silently.
    """
    _check_non_blank(text)
    _check_length(text)
    _check_single_line(text)
    return text


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry plus a trailing newline; return path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def _resolve_out_dir() -> str:
    """Return the output directory from the environment, default /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = validate_entry(build_entry())
    write_entry(text, _resolve_out_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
