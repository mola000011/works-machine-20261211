#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty "It Works on My Machine: One Line Excuse".
Writes exactly one line, 161 characters, to /output/entry.txt with no
trailing newline. Stdlib only; no inputs, no network, deterministic.
"""
import os, sys
LINE = "It works on my machine because the seed data lives in my Downloads folder as final_v2_REAL.json; production, lacking my Downloads folder, improvised at the demo."
EXPECTED_CHARS = 161
def build_entry():
    return LINE
def validate(entry):
    if not entry.strip(): raise ValueError("entry is blank")
    if "\n" in entry: raise ValueError("entry must be a single line")
    if len(entry) != EXPECTED_CHARS: raise ValueError(f"entry is {len(entry)} chars, want {EXPECTED_CHARS}")
    return entry
def write_entry(entry, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as h: h.write(entry)
    with open(path, encoding="utf-8", newline="") as h:
        if h.read() != entry: raise IOError("read-back mismatch")
    return path
def main(argv=None):
    write_entry(validate(build_entry())); return 0
if __name__ == "__main__":
    sys.exit(main())
