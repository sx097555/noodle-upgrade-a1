#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

One vivid line (<=180 chars) naming the single best real upgrade that
turns a packet of instant noodles into a restaurant-level bowl: cook
the noodles separately, then finish them in a hot pan with soy, sesame
oil and chili crisp, crowned with a jammy 6-minute egg.
Writes the line to /output/entry.txt and prints it to stdout.

Why this line won (3 candidates compared against the judging order —
real chef-recognised technique first, then aroma / texture / heat):
  A (chosen, 177 chars) — separate cooking + hot-pan finish: the one
  technique that fixes instant noodles' real flaw (soggy strands),
  and the hot pan blooms the oil so the aroma hits with the steam.
  B (177 chars) — simmering the packet with chili crisp and a soft
  egg: real, but "simmer the packet" is what everyone already does,
  so it is not a distinct upgrade.
  C (179 chars) — butter + soy + jammy egg: a tasty flavour twist,
  but butter does not fix texture, and it covers fewer of the four
  senses (aroma, texture, heat, flavour) than A.
"""

import os
import sys

# The winning line, built clause by clause so each beat stays visible:
# technique -> texture -> aroma -> finish.
ENTRY = " ".join([
    "Cook the noodles in plain water, drain, then toss them in a pan",
    "with soy, sesame oil and chili crisp \u2014 springy strands, oil",
    "blooming in the steam, one jammy 6-minute egg on top.",
])


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 180:
        print(f"entry is {len(text)} chars, must be 1-180", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
