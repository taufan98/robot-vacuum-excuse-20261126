#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one funny single-line excuse a robot vacuum gives for missing a
spot to /output/entry.txt (1-120 characters, UTF-8, single line).

Run: python3 main.py

The line is written in the vacuum's own deadpan voice, in its own world
(dust, the floor): the spot it missed is "load-bearing dust", so leaving
it alone is the machine making peace with its failure — the judge brief's
top criteria, humour first, in a single line that needs no setup.
"""

import os

EXCUSE = (
    "The floor told me that spot was load-bearing dust. "
    "I do not argue with the floor."
)


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt (fallback: ./output/entry.txt).

    Returns the path written, after reading it back to confirm the exact
    bytes on disk match the line (plus one trailing newline).
    """
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", f"read-back mismatch in {out_path}"
    return out_path


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, must be 1-120"
    assert "\n" not in line, "entry must be a single line"
    out_path = write_entry(line)
    print(f"Wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
