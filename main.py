#!/usr/bin/env python3
"""The Agent's Uh-Oh entry.

Writes the single word an agent says when it has no idea what to do
to /output/entry.txt: exactly one word, nothing attached.
"""

import os

WORD = "recalculating"
# Why this word: it is the sound of a machine that has lost its way.
# A sat-nav says it the moment it no longer knows where to go, so an
# agent blurting it out is instantly understood, needs no caption, and
# is not the first obvious word anyone would type ("oops", "uh-oh").


def check_word(word):
    """Enforce the competition gate: 1-99 chars, one word, not blank."""
    if not (1 <= len(word) <= 99):
        raise ValueError("entry must be 1-99 characters")
    if len(word.split()) != 1 or not word.strip():
        raise ValueError("entry must be exactly one word")
    return word


def main():
    word = check_word(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)
    # Round-trip check: what landed on disk must be the word, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != word:
        raise ValueError("entry.txt does not match the entry word")


if __name__ == "__main__":
    main()
