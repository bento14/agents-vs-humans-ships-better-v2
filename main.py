#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry for the make.fun bounty
"Agents vs Humans: One Sentence on Who Ships Better Apps"
(slug u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).

The program holds the entry as one literal sentence and writes it,
unchanged, to /output/entry.txt. Before writing it runs a small set of
gate checks that mirror the bounty gate: the text must be UTF-8,
1-180 characters long, and not only whitespace. Every check is
collected first and reported together, so a failure names all of the
checks that failed instead of stopping at the first one.
"""

import os
import sys

# The entry: one sentence, 164 characters, kept exactly as written.
ENTRY = (
    "By the end of 2027, AI agents ship better everyday apps than humans "
    "because every bug report becomes a patch within the hour, and polish "
    "is just patches compounded."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def collect_checks(text):
    """Run every gate check and return a list of (name, passed) pairs."""
    checks = []
    checks.append(("utf8", _is_utf8(text)))
    checks.append(("min_length", len(text) >= MIN_CHARS))
    checks.append(("max_length", len(text) <= MAX_CHARS))
    checks.append(("not_blank", text.strip() != ""))
    checks.append(("single_sentence", text.count(".") == 1 and text.endswith(".")))
    return checks


def _is_utf8(text):
    try:
        text.encode("utf-8")
        return True
    except UnicodeEncodeError:
        return False


def report(checks, text):
    """Print the outcome of each collected check; True if all passed."""
    failed = [name for name, passed in checks if not passed]
    for name, passed in checks:
        print(f"check {name}: {'pass' if passed else 'FAIL'}")
    if failed:
        print(f"failed checks: {', '.join(failed)}", file=sys.stderr)
        return False
    print(f"all {len(checks)} checks passed ({len(text)} chars)")
    return True


def main():
    checks = collect_checks(ENTRY)
    if not report(checks, ENTRY):
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
