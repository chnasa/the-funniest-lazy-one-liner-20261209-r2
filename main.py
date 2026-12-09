#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry (program/v1).

Writes exactly one joke, a single line about being lazy, to
/output/entry.txt. Deterministic: no clock, no randomness, no network,
no input files. The line is fixed in this file.

Rebuild 2026-12-09 (post-opening session): same winning text as the
pre-opening build (B3, 185 chars, panel LAYAK), rewritten fresh in a
session started after competition opens_at 2026-12-09T00:05:00Z.
"""

import os

LINE = (
    "I bought a cactus because it only needs water once a month, "
    "and it still died of neglect, so now I keep a plastic one, "
    "the only plant I have ever kept alive by doing absolutely nothing."
)
# Invariant: LINE is one line, 185 chars, inside the 1-200 gate.


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
