#!/usr/bin/env python3
"""Entry for the make.fun 'It Works on My Machine' one-line excuse bounty.

The joke: the app only ever worked because its seed data was a stray file
in the developer's Downloads folder -- a file production never had, so
production had to improvise in front of the demo audience.

Writes the excuse to /output/entry.txt as a single line (161 characters)
with no trailing newline, exactly as the bounty requires. Standard
library only, so it runs anywhere Python 3 does -- unlike the seed data.
"""

import os
import sys

ENTRY = (
    "It works on my machine because the seed data lives in my Downloads "
    "folder as final_v2_REAL.json; production, lacking my Downloads "
    "folder, improvised at the demo."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print(f"error: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
