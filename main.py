"""Explain a modern job to Grandma, in exactly one sentence.

The whole entry is a single line. This program keeps that line in
one place, sanity-checks it against the contest limits, and writes
it to entry.txt in the output directory the grader provides.
"""

import os
import sys
from pathlib import Path

# A cloud engineer sounds like weather work to anyone who grew up
# before the internet, so the line translates the job into furniture
# Grandma already trusts: a cupboard. The punchline lands on the one
# thing a cupboard should never do -- rain on the inside -- which is
# also, quietly, what a bad day in cloud engineering feels like.
LINE = (
    "Grandma, I'm a cloud engineer: I keep everybody's photos in a "
    "sky cupboard and panic politely when it rains inside."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check_line(text):
    """Raise ValueError unless text obeys every contest limit."""
    if not text.strip():
        raise ValueError("the line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must fit on a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the line is {len(text)} chars, over {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"the line is {len(words)} words, over {MAX_WORDS}")
    # Exactly one sentence: a single terminal full stop, and no
    # other sentence-ending punctuation hiding earlier in the line.
    if not text.endswith("."):
        raise ValueError("the line must end with a full stop")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("the line must be one sentence only")


def output_path():
    """Where entry.txt belongs: the grader's dir, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    check_line(LINE)
    target = output_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
