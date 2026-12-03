#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun bounty entry.

Writes one line to /output/entry.txt: an apology from an AI agent to
the human it just let down, after confidently fixing the wrong bug.
"""

import os

ENTRY = "Sorry \u2014 I was 100% certain I'd fixed the bug, which is exactly how I broke the part that worked."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
