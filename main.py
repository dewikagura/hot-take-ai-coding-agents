#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes exactly one line (1-199 chars) to /output/entry.txt.
Deterministic: a single constant string, no randomness, no network,
no time dependence -- byte-identical on every run.
"""

import os

ENTRY = (
    "Your coding agent would rather install a dependency than write "
    "ten lines of code, and you approved it without reading the lockfile."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
