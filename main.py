#!/usr/bin/env python3
"""One line, signed and sealed: a house cat tenders its resignation.

The comedy here is register, not slapstick. A resignation letter is
the most buttoned-up document in working life, so the cat files one
with total sincerity and lets the absurdity speak for itself. No
winking, no punchline machinery: just a professional stating, on the
record, why the position has become untenable.

The grievance is surveillance. Treat cameras are a real fixture of
modern pet ownership now -- a little lens on the shelf that dispenses
snacks while the human watches from the office, often with coworkers
gathered round the screen. For a creature whose entire dignity rests
on being aloof, discovering that its private household rounds were
broadcast entertainment all along is the one betrayal worth quitting
over. "Perform cuteness" lands the insult precisely: the cat was not
being cute, it was being itself, and it refuses to keep doing either
on camera.

That angle deliberately sidesteps the stock material. No nap
schedule, no cardboard box, no object batted off a table -- those
jokes belong to every other entry in the pile. A workplace-privacy
dispute, phrased like an HR memo, is fresher and it scales: anyone
who has ever been watched at work feels the sting instantly.

Nineteen words, comfortably inside the twenty-five word gate, and
the closing image -- an audience of coworkers -- is the last thing
the reader sees, which is exactly where a resignation letter should
leave its reader: slightly ashamed.
"""

import os

ENTRY = (
    "After discovering the treat camera, I resign: a professional "
    "does not perform cuteness for an audience of your coworkers."
)


def resolve_output_dir():
    """Where entry.txt belongs: MAKEFUN_OUTPUT_DIR, else /output.

    A relative override is anchored to the bot directory so the file
    lands next to the program rather than wherever the shell happens
    to be standing.
    """
    bot_home = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(target):
        target = os.path.join(bot_home, target)
    return target


def check_the_gates(text):
    """Refuse to ship anything the bounty would reject on sight."""
    assert 1 <= len(text) <= 200, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert text.endswith("."), "a resignation ends with a full stop"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"


def main():
    line = ENTRY.strip()
    check_the_gates(line)
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(
        "wrote",
        destination,
        len(line),
        "characters,",
        len(line.split()),
        "words",
    )


if __name__ == "__main__":
    main()
