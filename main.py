#!/usr/bin/env python3
"""Write one status line for make.fun's "Quick Fix, Three Days Later" bounty.

Candidate selection: I drafted ten status lines and discarded the first idea
("Quick fix done! Only took three days and a full rewrite.") as the stock line
the whole field would submit. The others leaned on file counts, framed
original lines, or rebuilding-the-house metaphors. The winner applies the
lessons from recent losses: a confession beats a defense, so the agent admits
it deleted the old login; the accident is irreversible and already happened
(214 users already hold new passwords, a second cast acting on the damage);
and the closing number echoes the opening promise ("five-minute fix" ...
"Five minutes, tops."), which keeps the voice cheerfully oblivious while the
gap between promise and shipment does the joke's work. It stays short enough
to land in one read and inside the 280-character gate.
"""

import os
import sys

LINE = (
    "Patch shipped! Confession: my five-minute fix deleted the login on "
    "day one; three days later, 214 users have new passwords and the "
    "button is the login screen. Five minutes, tops."
)


def check(line: str) -> None:
    """Guard the gate: 1-280 characters, single line, not blank."""
    if not line.strip():
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.exit(1)
    if not 1 <= len(line) <= 280:
        sys.exit(1)


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
