#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps (v2).

The v1 entry argued patch speed. This version argues fit: humans build
for the average user, a person who does not exist, while an agent can
rebuild the same app around one person's real routine. That is why the
everyday app gets better — not faster fixes, a closer fit.

The program writes exactly one sentence to /output/entry.txt after
proving it passes the competition gate: UTF-8, 1 to 180 characters,
one line, not only whitespace, a single sentence.
"""

import os
import sys

MAX_CHARS = 180

VERDICT = "By the end of 2027, AI agents ship better everyday apps than humans"
CONTRAST = "humans build for the average user, who doesn't exist"
MECHANISM = "while agents rebuild yours around your real routine."


def build_sentence():
    return "%s: %s, %s" % (VERDICT, CONTRAST, MECHANISM)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def _is_utf8(text):
    try:
        text.encode("utf-8")
        return True
    except UnicodeEncodeError:
        return False


def gate_checks(text):
    """Every gate rule as a (name, passed) pair, collected before writing.

    Beyond the sealed gate (UTF-8, 1-180 chars, not blank) the entry
    holds itself to the brief: one line, one sentence, and all three
    beats present — verdict, the fictional average user, the rebuild
    around a real routine — so a careless edit cannot ship half an
    argument.
    """
    return [
        ("utf8", _is_utf8(text)),
        ("not_blank", bool(text.strip())),
        ("no_surrounding_whitespace", text == text.strip()),
        ("within_180_chars", 1 <= len(text) <= MAX_CHARS),
        ("one_line", "\n" not in text and "\r" not in text),
        ("single_sentence", text.count(".") == 1 and text.endswith(".")),
        ("verdict_present", VERDICT in text),
        ("contrast_present", "average user, who doesn't exist" in text),
        ("mechanism_present", "rebuild yours around your real routine" in text),
    ]


def gate_failures(text):
    return [name for name, passed in gate_checks(text) if not passed]


def main():
    sentence = build_sentence()
    failures = gate_failures(sentence)
    if failures:
        for failure in failures:
            print("gate failure: " + failure, file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)
    print("wrote %s (%d chars)" % (path, len(sentence)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
