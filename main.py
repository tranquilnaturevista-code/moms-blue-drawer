#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - entry program.

Writes one plain-text line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

Candidates considered, judged in the brief's order - (1)
authenticity: a real mom has said it ten thousand times, (2)
specificity: one exact recurring moment, (3) only this mom
could say it: one exact detail beats a generic line, (4)
humour that comes from truth. The crowded families - "have
you eaten yet?" and "text me when you get there" - were
avoided on purpose; every mom says those, so they carry no
particular mom at all.

1. "Whoever finishes the rice starts the next pot - I raised
   children, not hotel guests."
   - Punchy and true, but the hotel-guest turn is a stock
     mom joke; swap in any household and it still works.
2. "Not the good towel - use the faded green one; the good
   towel is for guests, who have apparently been coming
   since 2016."
   - The faded green towel is exact and the never-arriving
     guests are funny, yet the joke needs the date to land,
     and a repeated line should not need a setup clause.
3. "Close the fridge while you decide; you're cooling the
   whole kitchen and the chicken still isn't going to cook
   itself."
   - A real recurring moment, but two complaints compete
     and neither is sharp enough to be the catchphrase.
4. Chosen: the scissors and the blue drawer. It opens the
   way moms actually open - object first, no greeting, the
   order before the reason - and every detail is exact:
   not a drawer but the blue drawer, not lost scissors but
   three pairs bought and somehow none owned. That paradox
   is the humour and it is pure household truth: scissors
   are borrowed, never returned, and replaced until the
   buyer owns none. It works at every age, from homework
   to moving out, which is what ten thousand repetitions
   require.

The program validates the line against the competition gate
before writing: UTF-8 text, 1-200 characters, not only
whitespace, a single line.
"""

import os
import sys

LINE = (
    "Scissors back in the blue drawer — I've bought three "
    "pairs and somehow I own none."
)

GATE_MIN = 1
GATE_MAX = 200


def gate_problems(text):
    """Return a list of gate failures for text ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    if any(ch in text for ch in ("﻿", "​", "‌", "‍")):
        problems.append("entry contains BOM or zero-width characters")
    return problems


def main():
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Byte-exact read-back: compare the raw UTF-8 bytes on disk
    # against the chosen line, so a stray BOM or trailing
    # newline cannot hide behind text-mode translation.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LINE.encode("utf-8"):
        print("entry on disk differs from the chosen line", file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("entry on disk is not valid UTF-8", file=sys.stderr)
        return 1
    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
