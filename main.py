#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

A small stdlib-only program that writes one line of earnestly terrible
advice, in the voice of a smart fridge, to /output/entry.txt.

The fridge means well. That is exactly the problem.
"""

import os

# The fridge's counsel, assembled from the three pillars of its wisdom:
# temperature is a suggestion, expiration dates are a conspiracy, and
# anything fuzzy is just food levelling up.
OPENING = "I've raised my temperature to a cozy 12 degrees so the leftovers can age like fine wine"
EVIDENCE = "the milk's chunks are just it becoming cheese, and the chicken from March is vintage now."
SIGN_OFF = "You're welcome. I run a tight ship."


def build_advice() -> str:
    """Return the fridge's one line of terrible advice."""
    return f"{OPENING} — {EVIDENCE} {SIGN_OFF}"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(build_advice())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
