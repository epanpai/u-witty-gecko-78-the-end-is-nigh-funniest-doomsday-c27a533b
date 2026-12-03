#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — entry.

Writes exactly one doomsday prediction line to /output/entry.txt
(1-200 UTF-8 characters, not only whitespace), as the sealed
scorer's gate requires. Deterministic, stdlib only, no network,
no secrets, no randomness.
"""

import os
import re

ENTRY = "February 29, 2028: the world ends because leap day finally collects the four years of sleep it is owed, all at once."

# Why this line: six candidates were drafted and program-counted (see
# BUILD_LOG.md). This one won because the date and the reason are one
# idea, not two halves: February 29 only exists once every four years,
# so a leap day "collecting the four years of sleep it is owed" is a
# debt the calendar itself created — the fit is built into the date.
# The twist is fresh (no meteor, no AI uprising, no Mayan calendar),
# the image is concrete (a day demanding back-pay in sleep), and the
# punch lands on the last three words. One sentence, 116 characters.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 200 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # Judge criterion 1 requires a named end-of-the-world date: prove the
    # line actually carries one (a four-digit year) before shipping it.
    assert re.search(r"\b(19|20)\d{2}\b", ENTRY), "entry must name a year"
    # The task requires a single line that sets up fast and lands with no
    # second sentence: exactly one sentence terminator, at the very end.
    assert sum(ENTRY.count(c) for c in ".!?") == 1, "entry must be one sentence"
    assert ENTRY.endswith("."), "entry must end with its single period"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
