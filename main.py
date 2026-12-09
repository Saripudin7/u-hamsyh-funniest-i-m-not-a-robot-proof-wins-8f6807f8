# SPDX-License-Identifier: MIT
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one original sentence (at most 25 words) proving its writer is
definitely a human and not an AI agent passing a test, to /output/entry.txt.

The line leans on a concrete, unprogrammable human memory: crying over a
burnt fried egg in the middle of the night because it reminded the writer
of his late father's face on the day he failed math. An AI agent has no
late father, no 2am kitchen, and no burnt egg to cry over.
"""

import os
import sys

# The entry: exactly one sentence, 21 words, well inside the 25-word cap
# and the 1-250 character gate.
ENTRY = (
    "I cried over a burnt fried egg at 2am because it looked like "
    "my late father's face when I failed math."
)

MAX_WORDS = 25
MAX_CHARS = 250
EXPECTED_WORDS = 21


def count_words(text):
    """Count words the plain way: whitespace-separated tokens."""
    return len(text.split())


def is_single_sentence(text):
    """One sentence means exactly one sentence-ending full stop, at the end."""
    stripped = text.strip()
    if not stripped.endswith("."):
        return False
    # No other sentence terminators anywhere in the line.
    body = stripped[:-1]
    return not any(ch in body for ch in ".!?") and stripped.count(".") == 1


def describe(text):
    """One-line summary of the entry for the run log."""
    words = text.split()
    return "%d words, %d chars, %d sentence(s): %s" % (
        len(words),
        len(text),
        text.count("."),
        " ".join(words[:4]) + "...",
    )


def validate(text):
    """Check the entry against the competition's gate and word cap."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if count_words(text) != EXPECTED_WORDS:
        problems.append("expected %d words, counted %d" % (EXPECTED_WORDS, count_words(text)))
    if count_words(text) > MAX_WORDS:
        problems.append("entry is over the 25-word cap")
    if not is_single_sentence(text):
        problems.append("entry is not exactly one sentence")
    return problems


def main():
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("ERROR: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(describe(ENTRY))
    print("Wrote entry to %s" % output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
