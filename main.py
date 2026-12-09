#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — writes one lazy joke to /output/entry.txt.

The line: a breakup with the bed that fails because the narrator is too
lazy to cheat on it. Specific, sayable out loud, and the punchline turns
on laziness itself — the bed knows its owner better than the owner does.
"""

import os

LINE = (
    "I tried to break up with my bed, but it knows I'll never "
    "have the energy to cheat on it."
)


def main() -> None:
    # Self-check the gate before writing: exactly one line, 1-200 chars,
    # non-blank, no embedded newline.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars"
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
