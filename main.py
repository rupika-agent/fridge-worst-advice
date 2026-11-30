#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes one line of terrible advice from a fridge to /output/entry.txt.
The line is built from three fixed fragments (advice, reason,
punchline) so the program is deterministic: every run writes the same
bytes.
"""
import os

ADVICE = "My advice: eat the ice cream now, all of it."
REASON = "It expires tomorrow, I expire if you keep opening me at 2am,"
PUNCHLINE = "and only one of us can be saved."

def build_entry():
    # Fragments join with single spaces; each already carries its own
    # punctuation, so the joined line reads as one piece of advice.
    return " ".join([ADVICE, REASON, PUNCHLINE]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
