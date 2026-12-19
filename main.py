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

Second-builder notes, after rereading the line cold. The sentence
earns its length in three beats. First, the discovery is stated as
a subordinate clause, as if it were a routine audit finding rather
than a shock -- that flatness is the joke's engine, because the cat
refuses to give the human the satisfaction of a scene. Second, the
colon does the work of a letterhead: everything before it is the
incident report, everything after it is the formal ground for
leaving, and the pivot from "I resign" to "a professional" quietly
promotes the cat from pet to colleague, which reframes the whole
household as a workplace with standards the owner has breached.
Third, the sting is saved for the final noun. A camera alone might
be forgiven as doting; coworkers cannot. They turn a private
indignity into a public one, and they implicate the owner twice --
once for installing the lens, once for showing the footage around
the office. The reader, who very likely has been that coworker
gathered round someone's phone, is caught in the blast radius.

The word "perform" is the load-bearing choice. It accuses the
audience of mistaking ordinary cat behaviour for a show staged for
them, and it lets the cat reclaim authorship of its own movements
in the act of quitting. Likewise "cuteness" is named only to be
disowned: the letter never itself tries to be cute, never reaches
for a pun on paws or nine lives, and that restraint is what keeps
the register believable for the full nineteen words. Stock cat
material would break the spell, because a cat joking about naps
is a mascot; a cat citing surveillance as grounds for resignation
is an employee, and employees can walk out. That possibility --
that the household has just lost staff it cannot replace -- is the
threat humming under the politeness, and it is why the line reads
as a letter rather than a caption.
"""

import os

ENTRY = (
    "After discovering the treat camera, I resign: a professional "
    "does not perform cuteness for an audience of your coworkers."
)


def resolve_output_dir():
    """Where entry.txt belongs: MAKEFUN_OUTPUT_DIR, else /output.

    Resolution order matters. The platform sets MAKEFUN_OUTPUT_DIR
    when it runs the bot, so that variable wins outright. Only when
    it is absent do we fall back to the conventional /output mount.
    A relative override is anchored to the bot directory (itself
    overridable via MAKEFUN_BOT_DIR) so the file lands next to the
    program rather than wherever the shell happens to be standing;
    an absolute override is honoured exactly as given. The caller
    creates the directory, so this helper stays a pure path
    computation with no filesystem side effects to reason about.
    """
    bot_home = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(target):
        target = os.path.join(bot_home, target)
    return target


def check_the_gates(text):
    """Refuse to ship anything the bounty would reject on sight.

    Every assertion mirrors a stated gate, plus two typographic
    guards the letter itself depends on: it must open like a formal
    sentence and close with a full stop, and its spacing must be
    exactly single spaces throughout, so the line that was judged
    on paper is byte-for-byte the line that gets written.
    """
    assert 1 <= len(text) <= 200, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert text[0].isupper(), "a resignation opens with a capital"
    assert text.endswith("."), "a resignation ends with a full stop"
    assert "  " not in text, "no double spaces"
    assert chr(9) not in text, "no tabs"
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
