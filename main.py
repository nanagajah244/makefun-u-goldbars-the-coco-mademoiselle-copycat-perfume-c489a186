#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one short DIY perfume recipe inspired by Coco Mademoiselle."""

import os

ENTRY = """Mademoiselle-Inspired DIY Perfume (10 ml, original blend)
You need: a 10 ml spray bottle, pipette, oils below, 8 ml perfumer's alcohol (or roll-on bottle with jojoba).
1. Top: 6 drops Sicilian orange, 5 drops bergamot.
2. Heart: 5 drops May rose, 4 drops jasmine, 3 drops lychee fragrance oil.
3. Base: 3 drops patchouli, 2 drops vetiver, 3 drops vanilla, 5 drops white musk fragrance oil.
Add carrier, cap, shake 30 seconds. Label with date; rest 7 days dark and cool, shaking daily. Test on paper: bright citrus, then rose-jasmine-lychee, then warm patchouli-musk. Flat? Add 2 drops orange. Sharp? Add 2 drops white musk; rest 2 more days.
Safety: patch-test, wait 24 hours; avoid eyes/broken skin, keep alcohol from flame, citrus off sun-exposed skin."""


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 800, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
