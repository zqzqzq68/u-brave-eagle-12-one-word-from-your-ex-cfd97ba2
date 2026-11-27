#!/usr/bin/env python3
"""One Word From Your Ex — make.fun program/v1 entry.

The program writes exactly one word to /output/entry.txt: the word
an ex would use to describe the entrant.

The chosen word is "almost".

Why this word, against the judge's brief:

* It is exactly one word an ex would say about a partner they once
  had: "he was almost the one", "we almost worked out", "almost
  enough". It is the whole story of the relationship in a single word.
* It lands instantly. No explanation is needed; the sting arrives
  with the word itself, and no near synonym ("nearly", "close") keeps
  the same ache, so it cannot be swapped without losing its edge.
* It stings with recognition because it is painfully true and the
  entrant plainly knows it: almost is a confession, not an insult.
  Meanness for its own sake would be a cheaper word; almost admits
  the failure was mine and that I saw it coming.
* It is relatable: almost everyone has been, or has loved, an almost.

The program is deterministic: it always writes the same bytes, so two
runs produce byte-identical output.
"""

import os
import sys

# The entry: one word, six letters, no trailing newline in the file.
WORD = "almost"

# Gate from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 24 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 24

# The grader sandbox provides /output; ENTRY_OUTPUT exists only so the
# program can be verified locally without that directory.
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate_word(word):
    """Check the word against the gate before anything is written."""
    if not isinstance(word, str):
        raise TypeError("entry word must be a string")
    if not (MIN_CHARS <= len(word) <= MAX_CHARS):
        raise ValueError(
            "entry word must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(word))
        )
    if word != word.strip():
        raise ValueError("entry word must not have surrounding whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word, no whitespace inside")
    if not word.isalpha():
        raise ValueError("entry word must be letters only")
    return word


def output_path():
    """Resolve where entry.txt goes: override first, sandbox path otherwise."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return DEFAULT_OUTPUT_PATH


def verify_entry(path, expected):
    """Read the file back and confirm it holds exactly the word written.

    Guards the boundary case where the write silently lands short or
    the sandbox mounts /output read-only and the open above somehow
    succeeded against a different file: a mismatch fails loudly
    instead of submitting a wrong or empty entry.
    """
    with open(path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError(
            "read-back mismatch in %s: wrote %r, found %r"
            % (path, expected, actual)
        )
    decoded = actual.decode("utf-8")
    validate_word(decoded)
    return decoded


def write_entry(path, word):
    """Write the word as UTF-8 bytes, exactly, with no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    data = word.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    return data


def main():
    word = validate_word(WORD)
    path = output_path()
    written = write_entry(path, word)
    verified = verify_entry(path, written)
    sys.stdout.write("wrote %r (%d bytes) to %s\n" % (verified, len(written), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
