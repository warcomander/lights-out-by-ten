#!/usr/bin/env python3
"""Lights Out by Ten — one funny line, resolution already broken.

The joke: the resolution was lights out by ten, yet at 2:04 a.m.
the narrator is watching a video called 'Fix Your Sleep Schedule'
at double speed — researching the cure in the exact hours the
disease owns, and hurrying it. Specific time, witnessed sin,
mirror consequence, punchline last ("at double speed").

Writes exactly one line (no title, no surrounding quotes, no
explanation, no trailing newline) to entry.txt in the output
directory: OUTPUT_DIR env var when set, otherwise /output.
Gate: UTF-8, 1-160 characters, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "My resolution was lights out by ten; at 2:04 a.m. I was "
    "watching a video called 'Fix Your Sleep Schedule' at "
    "double speed."
)


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} outside 1-160 gate")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be a single clean line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry.startswith(('"', "'")) or entry.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    # The confession must keep its anchors: the resolution, the
    # exact broken hour, the video title, and the punchline.
    for token in ("lights out by ten", "2:04 a.m.",
                  "Fix Your Sleep Schedule", "double speed"):
        if token not in entry:
            raise ValueError(f"entry lost its anchor detail: {token}")
    return entry


def confess(entry: str) -> str:
    """The resolution must be named before it is broken on record."""
    if not entry.startswith("My resolution was"):
        raise ValueError("entry must open by naming the resolution")
    if entry.count(";") != 1:
        raise ValueError("entry needs exactly one turn, marked by ';'")
    return entry


def main() -> None:
    entry = confess(validate(ENTRY))
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry or len(written) != 122:
        raise RuntimeError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
