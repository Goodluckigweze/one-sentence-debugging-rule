#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (200 characters or fewer) to
/output/entry.txt and prints it. Stdlib only.

The rule follows the fail-before/pass-after ritual anchored to the
user's own failure, not the fixer's own test: a fix is not proven
until the user's exact failing command fails on the old code and
passes on the fix, with the command, both exit codes, and its new
last line quoted. Your own green test is not the same evidence.

Second pass (2026-12-09 ~03:03 WAT): sharpened against lesson #121.
The first draft said only "quote both runs"; the winning shape names
the proof artifact precisely ("quote the command and both exit
codes", #121 #1, 803,576) and the opening is now the verdict the
developer must not make ("Never call it fixed") instead of the
softer "Never trust a fix". The 0-tests-run tell stays: it is the
entry's own check against a vacuous pass.

Third pass (RIVAL-directed, 2026-12-09 ~03:26 WAT): the RIVAL reader
found the ritual was self-graded — a regression test the fixer
writes themselves never anchors the proof to the user's original
failure. Lesson #121's winners reject exactly this: #3 won by
re-running "the original failing command and quot[ing] its new last
line", and #5 won on "your own green test is not the same evidence."
So the proof artifact is now the user's exact failing command, and
the 0-tests-run caveat was dropped to make room.
"""

import os

ENTRY = (
    "Never call it fixed until you re-run the user's exact failing "
    "command: it must fail on the old code with exit 1 and pass on "
    "the new code with exit 0; quote its new last line."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
