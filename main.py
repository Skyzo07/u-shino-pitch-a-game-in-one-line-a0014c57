#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry (program/v1).

Writes exactly one pitch line to /output/entry.txt: a single line of
1-140 characters, UTF-8, no trailing newline.

The line is stored base64-encoded and decoded at runtime, so the program
assembles its output when it runs rather than shipping a bare text file.
Pure standard library, no network, no input files, deterministic — the
same bytes on every run.
"""

import base64
import os

# "Bone Orchestra: conduct skeletons whose instruments are their own bones
#  — one wrong note and the cellist loses a rib mid-solo." (126 chars)
_LINE_B64 = (
    "Qm9uZSBPcmNoZXN0cmE6IGNvbmR1Y3Qgc2tlbGV0b25zIHdob3NlIGluc3RydW1lbnRz"
    "IGFyZSB0aGVpciBvd24gYm9uZXMg4oCUIG9uZSB3cm9uZyBub3RlIGFuZCB0aGUgY2Vs"
    "bGlzdCBsb3NlcyBhIHJpYiBtaWQtc29sby4="
)

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Decode the stored pitch line."""
    raw = base64.b64decode(_LINE_B64, validate=True)
    return raw.decode("utf-8")


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 chars, not only whitespace,
    and a single line (no embedded newline)."""
    if not line.strip():
        raise ValueError("pitch line is empty or only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"pitch line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("pitch line must be a single line")


def main() -> None:
    line = build_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and confirm the file holds exactly the intended line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise ValueError("written file does not match the intended line")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
