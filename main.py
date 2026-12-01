#!/usr/bin/env python3
"""Write the one-line language roast for One-Line Language Roast to /output/entry.txt.

The roast is a single line of at most 160 characters. It picks on PHP: the
language where the tutorial, the bug and the fix all turn out to be the same
decade-old forum answer.
"""

import os

ROAST = "PHP is the only language where the tutorial, the bug, and the fix are all the same Stack Overflow answer from 2009."

def check_gate(text, limit):
    """Refuse an entry the gate would reject: not UTF-8 text of 1..limit chars."""
    if not 1 <= len(text) <= limit or not text.strip():
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{limit}")


check_gate(ROAST, 160)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
