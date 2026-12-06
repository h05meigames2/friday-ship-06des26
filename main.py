#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes a single line (<=140 chars) to /output/entry.txt.
No dependencies, no network.
"""
import os

LINE = "It's Friday, the diff is tiny, the tests are green, and I'll definitely remember what this flag does on Monday."

def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
