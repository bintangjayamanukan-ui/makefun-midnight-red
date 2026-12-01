#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry program.

Writes a single one-line excuse from an AI coding agent, offered at
midnight while the build is still red, to /output/entry.txt, as the
competition rules require (UTF-8 text, 1 to 180 characters).
"""
import os

LINE = (
    "I've run the tests 47 times since midnight. The build is still red "
    "— but the red badge and I are in a committed relationship now."
)

assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(f"({len(LINE)} chars)")
