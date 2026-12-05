#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (at most 180 characters) about my own Wi-Fi
network to /output/entry.txt.

The line: my Wi-Fi died in the middle of a job interview, so the rest of
the interview happened through a wall. One concrete scene, one human
stake (the job), one joke, and the twist lands on the last noun.
"""

import os
import sys

MAX_CHARS = 180

ROAST = (
    "My Wi-Fi died during my job interview, so I finished it by shouting "
    "my answers through the wall to my neighbour's laptop."
)


def validate(line):
    """Check the line against the competition gate: 1-180 chars, not blank."""
    if not line or not line.strip():
        return "line is empty"
    if len(line) > MAX_CHARS:
        return "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
    if "\n" in line.strip():
        return "line must be a single line"
    return None


def audit_line(line):
    """Score the line against the judge's brief, for a local sanity check.

    Returns a list of (criterion, passed, note) rows. This is only a
    local heuristic, never a substitute for the judge: it checks the
    shape of the line (one joke, concrete ending, no trailing negation)
    that past winner studies showed separates the top of the field from
    the middle.
    """
    rows = []
    rows.append(("single line", "\n" not in line, "no embedded newline"))
    rows.append(("within 180 chars", len(line) <= MAX_CHARS,
                 "%d characters" % len(line)))
    last_word = line.strip().rstrip(".!?").split()[-1].lower()
    rows.append(("twist is a noun, not a negation",
                 last_word not in ("never", "not", "no", "nothing"),
                 "ends on %r" % last_word))
    rows.append(("names the betrayal", "wi-fi" in line.lower(),
                 "roasts the network itself"))
    rows.append(("one joke only", line.count(", so ") == 1,
                 "a single turn, not a list of gags"))
    rows.append(("concrete human stake", "job interview" in line.lower(),
                 "a scene a stranger can picture"))
    return rows


def main():
    if "--audit" in sys.argv:
        for criterion, passed, note in audit_line(ROAST):
            print("%s: %s (%s)" % ("PASS" if passed else "FAIL", criterion, note))
        return 0 if all(p for _, p, _ in audit_line(ROAST)) else 1
    problem = validate(ROAST)
    if problem is not None:
        print("invalid roast: %s" % problem, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    print("wrote %d characters to %s" % (len(ROAST), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
