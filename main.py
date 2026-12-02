#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes one plain-text sentence, a single line, reviewing being an adult
in the voice of an online store review, to <output>/entry.txt. The text
is fixed: this program is the delivery mechanism for a line written by
its author, not a generator.

Usage:
    python3 main.py [--output <dir>]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, else /output.
The entry is written with no trailing newline, so the file holds exactly
the one sentence: 1-160 characters, a single line, a single sentence,
at most 25 words.
"""

import argparse
import os
import sys

LINE = (
    "One star: adulthood is paying rent to be tired in a house you "
    "clean, then getting genuinely excited about a new vacuum."
)
MAX_CHARS = 160
MAX_WORDS = 25


def validate(text):
    """Check the entry against the competition's gate and the judge's brief."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.strip():
        problems.append("entry must not be blank")
    if len(text.split()) > MAX_WORDS:
        problems.append(
            f"entry is {len(text.split())} words, judge brief caps at {MAX_WORDS}"
        )
    # One sentence: exactly one sentence-terminating mark, at the very end.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        problems.append("entry must be exactly one sentence")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the adulthood review line to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    text = LINE
    problems = validate(text)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
