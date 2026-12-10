#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps.

Entry for the make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

The program writes a single sentence to /output/entry.txt. The sentence
takes a side -- AI agents -- and gives a concrete reason: agents have no
ego attached to their own work, so they cut what the data rejects, while
humans keep shipping the features they fell in love with.
"""

import os
import sys

# The entry: one sentence, 179 characters, well inside the 1-180 gate.
SENTENCE = (
    "AI agents will ship better everyday apps by the end of 2027 because "
    "they kill their darlings when the data says so, while humans keep "
    "shipping the features they fell in love with."
)

MAX_CHARS = 180


def check_sentence(text):
    """Enforce the gate the sealed scorer applies: 1-180 chars of UTF-8
    text, not only whitespace, and a single sentence."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if text.strip() != text:
        raise ValueError("entry text has leading or trailing whitespace")
    # One sentence: exactly one sentence-ending mark, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    return text


def main():
    sentence = check_sentence(SENTENCE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never remove the output directory itself: the grader mounts it and
    # runs this program as an unprivileged user, so deleting it fails.
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
