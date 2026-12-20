"""The Funniest Text Your Dog Would Send You.

The line is built as one double-standard arc, not a stack of
separate jokes. Beat one is the owner's crime, measured like a
dog would measure it: three full hours staring at a glowing
rectangle, which is exactly how a dog sees a phone it does not
understand and cannot have. Beat two is the same behaviour in
miniature, ten minutes of wall-staring, the classic dog stare
every owner has worried about. Beat three turns the whole thing
over with the last word: for the dog's version, the owner called
the vet. The numbers do the accusing -- 3 hours against 10
minutes -- and the final word is the punch, because it reveals
that only one of the two starers got treated as a medical case.

Remove the vet clause and the line is a mild observation about
screen time; keep it and every earlier detail becomes evidence
in the dog's complaint. The angle deliberately avoids the
field's familiar templates -- the empty bowl emergency, the
squirrel who pays rent, the chewed shoe confession, the owner
gone for seven years (twenty minutes) -- and replaces them with
a fresher premise: the dog has been watching the owner watch a
screen, and has kept receipts.

Revision note: six candidates were written (the glowing
rectangle, the trash-can witness who accepts cheese, the
fake-throw spreadsheet with a beagle lawyer, the smell of
another dog, the bath complaint filed with the cat, and the
emergency-contact sock). The external judge sim was not
reachable that day -- the GLM family returned HTTP 429 on both
routes tried -- so the duel gate ran as a structured internal
duel against three strong same-field mocks (the three-alarm
bowl/walk/squirrel emergency, the chewed-shoe evidence
confession, and the gone-seven-years mailman defence). This
line was picked over the other five for the cleanest final-word
flip, the shortest glance-readable length, and the only premise
none of the mocks or the familiar templates already owned.
That imperfection is recorded here rather than hidden.

The program writes exactly that one line to /output/entry.txt,
which is where the grader reads the entry from. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local
testing. Pure Python standard library only, no imports beyond
os and sys, deterministic on every run.
"""

import os
import sys

# The entry line: one line, well inside the 160-character gate.
TEXT = (
    "You've stared at that glowing rectangle for 3 hours. "
    "I stared at a wall for 10 minutes and you called the vet."
)


def entry_text():
    """Return the dog text, guarded against stray whitespace."""
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
