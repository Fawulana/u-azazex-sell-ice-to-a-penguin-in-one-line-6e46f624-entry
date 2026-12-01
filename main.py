"""Sell ice to a penguin in one line.

Writes a single pitch line (no trailing newline) to /output/entry.txt.
Deterministic, offline, stdlib-only.
"""

import os

LINE = (
    "Your iceberg is melting, your landlord is the ocean, and this is "
    "the only ice in Antarctica with a five-year warranty \u2014 "
    "buy it before your neighbor does."
)


def main() -> None:
    if not (1 <= len(LINE) <= 199):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line, byte for byte.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not match the pitch line")


if __name__ == "__main__":
    main()
