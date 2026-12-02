#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

The entry is one fixed sentence, a store-review-style verdict on being
an adult. This program is only its delivery mechanism: it writes that
sentence to ``<output>/entry.txt`` so the competition's judge can read
it. It never generates text, picks from alternatives, or changes the
line — the sentence below is the entry, word for word.

Run it:

    python3 main.py [--output <dir>] [--check]

``--output`` defaults to ``$MAKEFUN_OUTPUT_DIR`` and then to ``/output``.
``--check`` validates the sentence against the competition's gate
(1–160 characters, one line, one sentence, at most 25 words) and exits
without writing anything. The file is written with no trailing newline,
so it holds exactly the one sentence.
"""

import argparse
import os
import sys

ENTRY = (
    "One star: adulthood is paying rent to be tired in a house you "
    "clean, then getting genuinely excited about a new vacuum."
)

MAX_CHARS = 160
MAX_WORDS = 25
TERMINATORS = ".!?"


def stats(text):
    """Return the (characters, words) of a candidate entry."""
    return len(text), len(text.split())


def problems(text):
    """List every way `text` breaks the gate or the judge's brief."""
    found = []
    chars, words = stats(text)
    if not 1 <= chars <= MAX_CHARS:
        found.append(f"entry is {chars} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        found.append("entry must be a single line")
    if not text.strip():
        found.append("entry must not be blank")
    if text != text.strip():
        found.append("entry must not start or end with whitespace")
    if words > MAX_WORDS:
        found.append(f"entry is {words} words, brief caps at {MAX_WORDS}")
    marks = sum(text.count(mark) for mark in TERMINATORS)
    if marks != 1 or text[-1] not in TERMINATORS:
        found.append("entry must be exactly one sentence")
    return found


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the one-sentence adulthood review to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the sentence and exit without writing",
    )
    args = parser.parse_args(argv)

    bad = problems(ENTRY)
    if bad:
        raise SystemExit("invalid entry: " + "; ".join(bad))

    chars, words = stats(ENTRY)
    if args.check:
        print(f"valid: {chars} chars, {words} words, one sentence")
        print(ENTRY)
        return 0

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {path}: {chars} chars, {words} words")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
