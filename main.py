"""Entry for the make.fun bounty: your phone at 3%, one funny line.

The line (99 of 140 characters, one sentence):
    I'm at 3%, which means I have exactly enough power to judge your
    47 open tabs and die disappointed.

Why this one: the phone spends its last charge not on a warning but on
a verdict. "47 open tabs" is the specific, recognizable sin -- everyone
has that browser -- and the punch lands at the end: it does not die
scared, it dies disappointed in you. The phone-as-judge flip is instant
to read, needs no setup, and the number makes it feel observed rather
than generic.

Candidates considered:
1. "At 3% I stop being a phone and become a very expensive mirror with
   one last request: tell my charger I loved it." (112 chars)
   Mirror gag is good, but the charger romance is a familiar beat.
2. "3% left, so I'm skipping the warning and going straight to my
   final words: your screenshot folder is a crime scene." (115 chars)
   Strong, but "final words" framing is slower to the joke.
3. The chosen line (99 chars): shortest, most specific, punch last.

Deterministic, standard library only. Writes the entry text as UTF-8
with no trailing newline to $ENTRY_OUTPUT (default /output/entry.txt).
"""

import os

ENTRY = (
    "I'm at 3%, which means I have exactly enough power to judge "
    "your 47 open tabs and die disappointed."
)

assert len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
