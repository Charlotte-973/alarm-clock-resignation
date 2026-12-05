#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the single-line resignation to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, stdlib only, no network or input files.
"""

import os

LINE = (
    "After 1,826 consecutive mornings of being struck silent nine minutes "
    "into every shift, I resign, effective Friday. My successor, the phone "
    "alarm, starts Monday."
)


def main() -> None:
    line = LINE
    # Gate: 1-199 characters, exactly one line, not whitespace only, UTF-8.
    if not line or line != line.strip():
        raise ValueError("line must not be empty or have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not (1 <= len(line) <= 199):
        raise ValueError(f"line is {len(line)} characters, must be 1-199")
    line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(out_path, 0o644)
    # Read-back verification: the file on disk must be exactly the
    # validated line plus one trailing newline.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        raise ValueError("read-back mismatch: entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
