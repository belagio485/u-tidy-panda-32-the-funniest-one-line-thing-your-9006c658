#!/usr/bin/env python3
"""One-line entry: the funniest last thing a laptop says as it dies.

Writes a single line (at most 120 characters) to /output/entry.txt.
Short and sharp: a dying laptop's last words, no setup, no backstory.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "Tell my tabs I loved them. And delete my search history "
    "\u2014 the fan already knows too much."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, gate is 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
