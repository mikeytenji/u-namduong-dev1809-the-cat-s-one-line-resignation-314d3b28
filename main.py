#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter - make.fun bounty entry.

Design notes, chosen by pairwise elimination against the judge
brief: at most 25 words, a formal resignation register played
straight, real cat-owner frictions, and a fresh angle instead
of the stock nap, box or knocked-off-table jokes.

The grievances are a cat's actual terms of employment. A bowl
that is merely full is an insult, a closed door in the cat's
own house is a management scandal, and the closing clause
turns the 6 a.m. yowling from a habit into a contractual duty
management still expects. The deadpan list rhythm is the craft:
three complaints, rising, no wasted word.
"""

import os

ENTRY = (
    "I hereby resign: my bowl was merely full, a door was closed in "
    "my own house, and management still expects 6 a.m. yowling."
)


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert text.endswith("."), "one line, properly signed off"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
