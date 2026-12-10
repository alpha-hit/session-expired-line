#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (make.fun).

The entry is the session-expired notice itself, rewritten funny AND painful:
three escalating pains in one line -- the lost work, the forgotten password,
the dying 2FA code -- with the sting landing on the last clause.

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (CHOSEN -- the triple sting): "Your session has expired, so the 47
  minutes you spent on that form are now a blank page -- please log in
  again, retype last week's password, and wait for a 2FA code that dies
  in 30 seconds." 188 chars. Most specific (47 minutes, last week's
  password, 30 seconds), freshest (three pains stacked, each worse than
  the last, instead of one generic complaint), most painful twist (the
  rescue code itself dies while you wait for it), tightest wording, and
  the comic timing is right: the notice opens the line, the losses pile
  up, and the punchline -- the 2FA code dying in 30 seconds -- lands
  last. It IS the notice, not a joke about the notice.

  B (rejected -- the 2:47 AM essay): "Your session expired at 2:47 AM,
  taking your 3,000-word essay, your password, and your will to live --
  please log in again, preferably before the 2FA code expires in 30
  seconds." 176 chars. Vivid and specific, but "your will to live" is
  a generic internet punchline the judge has seen a hundred times, and
  the 2FA sting is softened by "preferably" -- it hedges instead of
  landing.

  C (rejected -- the exclamation-mark password): "Your session has
  expired: your 2,000-word form is now a blank page, your password is
  still 'the one with the exclamation mark', and the 2FA code just
  expired too -- please log in again." 184 chars. The single freshest
  gag of the three (a password remembered only as "the one with the
  exclamation mark"), but it spends its best joke in the middle and
  ends on the flat "please log in again" -- the sting is not last.

  D (rejected -- the Remember-me box): "Your session has expired -- the
  4,312 words you typed are gone, the password you forgot is still
  forgotten, and the 'Remember me' box you ticked was apparently just
  decoration." 175 chars. A fresh angle (the betrayal of "Remember me"),
  but it ends on a flat observation rather than a sting, and it drops
  the "log in again" instruction, so it reads as a complaint about the
  notice instead of being the notice itself.

The program is deterministic and stdlib-only. It writes the entry line to
entry.txt inside $MAKEFUN_OUTPUT_DIR and verifies it on the way out:
exactly one line, at most 199 characters, the pinned character count, the
notice's required beats present, and a read-back round-trip that matches
byte for byte.
"""

import os
import sys

ENTRY = (
    "Your session has expired, so the 47 minutes you spent on that form "
    "are now a blank page \u2014 please log in again, retype last week's "
    "password, and wait for a 2FA code that dies in 30 seconds."
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_CHARS = 188
MAX_CHARS = 199

# The beats the notice must carry: it opens as the expiry notice, it tells
# the user to log in again, and it ends on the dying 2FA code.
REQUIRED_BEATS = (
    "Your session has expired",  # the notice itself, first words
    "log in again",              # the instruction the notice carries
    "2FA code that dies in 30 seconds",  # payoff: the sting, last words
)


def check(entry):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    if "\n" in entry or "\r" in entry:
        failures.append("not exactly one line")
    if entry != entry.strip():
        failures.append("leading or trailing whitespace in the line")
    if len(entry) > MAX_CHARS:
        failures.append("line is %d chars, over the 199-char cap"
                        % len(entry))
    if len(entry) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d"
                        % (len(entry), EXPECTED_CHARS))
    for beat in REQUIRED_BEATS:
        if beat not in entry:
            failures.append("required beat missing: %r" % beat)
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="\n" pins the line ending so the file is byte-exact on any
    # platform the grader runs on, not just this machine.
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Read-back round-trip: what landed on disk must be the line, byte exact.
    with open(out_path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(ENTRY)
    print("chars: %d (cap 199)  lines: 1  beats: %d/3"
          % (len(ENTRY), len(REQUIRED_BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
