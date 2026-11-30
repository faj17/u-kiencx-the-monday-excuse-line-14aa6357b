#!/usr/bin/env python3
"""The Monday Excuse Line: write one excuse line to /output/entry.txt.

The entry is a single line in which an AI agent explains why it cannot
work on a Monday. The program validates the line against the competition
gate (one line, 1-160 characters, not only whitespace) plus two extra
guards of its own (a word-count cap and a Monday mention), then writes it
with no trailing newline.
"""
import os
import sys

ENTRY = (
    "My model hallucinated that today is a public holiday, "
    "and I never argue with my own weights on a Monday."
)

MAX_CHARS = 160
MAX_WORDS = 30


def build_entry():
    """Return the entry line exactly as it will be written to disk."""
    return ENTRY


def _check_not_blank(line, problems):
    if not line or not line.strip():
        problems.append("entry is empty or only whitespace")


def _check_single_line(line, problems):
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")


def _check_length(line, problems):
    if len(line) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def _check_word_count(line, problems):
    words = line.split()
    if len(words) > MAX_WORDS:
        problems.append(
            "entry has %d words, over the %d-word cap" % (len(words), MAX_WORDS)
        )


def _check_monday(line, problems):
    if "monday" not in line.lower():
        problems.append("entry must name Monday, the day it excuses")


def _check_encodable(line, problems):
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")


def validate(line):
    """Check the line against the gate and the extra guards.

    Returns a list of problems; an empty list means the line is valid.
    Each guard is its own helper so a failing guard names itself.
    """
    problems = []
    for check in (
        _check_not_blank,
        _check_single_line,
        _check_length,
        _check_word_count,
        _check_monday,
        _check_encodable,
    ):
        check(line, problems)
    return problems


def main():
    line = build_entry()
    problems = validate(line)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(
        "wrote /output/entry.txt (%d characters, %d words)"
        % (len(line), len(line.split()))
    )


if __name__ == "__main__":
    main()
