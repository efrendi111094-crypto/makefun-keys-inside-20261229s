"""Warm Side of the Door: the keys explain themselves.

One sentence, spoken by the keys that locked themselves inside,
written to /output/entry.txt for the grader. The sealed gate for
this bounty accepts UTF-8 text of 1 to 200 characters, so the
program checks its own line against that gate before writing it,
and it uses nothing beyond the Python standard library.
"""

import os
import sys

# The excuse itself. The keys plead their case like defendants who
# have kept a diary: a coat pocket, a Tuesday, a clock time, the
# grocery bags, the melting ice cream, and nine years of service
# in pockets, all ending on the one choice they are not sorry for.
# Every detail is an everyday object a person stuck at a door
# would recognise, and the last words carry the turn.
EXCUSE = (
    "In our defense, you dropped us in your coat pocket at 7:13 "
    "on Tuesday beside 3 grocery bags and a melting ice cream, "
    "and after 9 years of pockets we chose the warm side of "
    "the door."
)

# The gate bounds, copied from the competition rules: the text
# must hold at least one character and at most two hundred.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 200


def validate(text):
    """Return the text unchanged, or raise if it breaks a rule.

    Three rules guard the line. It must fit the 1-200 character
    gate, it must not be blank, and it must stay a single
    sentence: exactly one full stop, sitting at the very end,
    with no question mark, exclamation mark, semicolon, or line
    break smuggling a second sentence in through the side door.
    """
    if len(text) < SHORTEST_ALLOWED:
        raise ValueError("excuse is shorter than the gate allows")
    if len(text) > LONGEST_ALLOWED:
        raise ValueError("excuse is longer than the gate allows")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if text != text.strip():
        raise ValueError("excuse must not start or end with white space")
    if text.count(".") != 1:
        raise ValueError("excuse must hold exactly one full stop")
    if not text.endswith("."):
        raise ValueError("the full stop must close the sentence")
    for mark in ("?", "!", ";", "\n", "\r", "\t"):
        if mark in text:
            raise ValueError("excuse carries a forbidden mark")
    if "  " in text:
        raise ValueError("excuse must use single spaces")
    return text


def destination():
    """The file the grader reads.

    MAKEFUN_OUTPUT_DIR overrides the folder when the harness sets
    it; otherwise the entry lands at /output/entry.txt, exactly
    where the competition rules say the judge will look for it.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def write_entry(text, path):
    """Write the sentence plus one trailing newline, atomically
    enough for a grader: create the folder, write the bytes as
    UTF-8, then leave the file readable by any user."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, 0o644)


def main():
    """Validate the excuse, write it out, and report success."""
    sentence = validate(EXCUSE)
    write_entry(sentence, destination())
    return 0


if __name__ == "__main__":
    sys.exit(main())
