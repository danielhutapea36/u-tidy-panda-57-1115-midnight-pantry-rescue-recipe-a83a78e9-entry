#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards - make.fun bounty entry.

A deterministic program that writes one original midnight-pantry recipe
card to the output path (default /output/entry.txt).

Gate (from the competition description):
- 600 to 950 characters, strict cap 1000
- laid out across several lines
- covers ingredients, exact ratios, a step-by-step method, one pro tip

Usage:
    python3 main.py [output_path]
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""

import os
import sys

TITLE = "Midnight Soy-Butter Garlic Noodles"

CARD = """Midnight Soy-Butter Garlic Noodles
5 minutes, 1 pan, no trip to the shop.

Ingredients
- 1 pack (85 g) instant noodles, seasoning sachet kept aside
- 1 tbsp butter (or 1 tbsp cooking oil)
- 2 garlic cloves, thinly sliced
- 1 tbsp soy sauce
- 1 tsp chilli flakes
- 1 egg
- 2 spring onions, finely chopped

Method
1. Boil the noodles for 2 minutes, then drain, saving 3 tbsp of the cooking water.
2. Melt the butter in the same pan and fry the garlic for 30 seconds until golden.
3. Add the noodles, soy sauce and chilli flakes; toss for 1 minute.
4. Push the noodles aside, crack in the egg and fry it for 1 minute, then scramble it through.
5. Take off the heat, stir in the spring onions and the saved water until glossy.

Pro tip: keep the seasoning sachet for tomorrow's fried rice -- half a sachet seasons a whole bowl, so tonight's noodles stay balanced instead of salty.
"""

MIN_CHARS = 600
MAX_CHARS = 950
HARD_CAP = 1000

REQUIRED_SECTIONS = ("Ingredients", "Method", "Pro tip:")


def check_card(card):
    """Assert the recipe card passes the competition gate."""
    n = len(card)
    assert MIN_CHARS <= n <= MAX_CHARS, (
        "card is %d chars, must be %d-%d" % (n, MIN_CHARS, MAX_CHARS)
    )
    assert n < HARD_CAP, "card is %d chars, over the 1000 hard cap" % n
    assert len(card.splitlines()) >= 10, "card must span several lines"
    for section in REQUIRED_SECTIONS:
        assert section in card, "card is missing section %r" % section
    # Clean layout: exactly one trailing newline, no trailing spaces.
    assert card.endswith("\n") and not card.endswith("\n\n"), (
        "card must end with exactly one newline"
    )
    for line in card.splitlines():
        assert line == line.rstrip(), "line has trailing whitespace: %r" % line
    return n


def resolve_output_path(argv):
    """Output path: argv[1] wins, then $MAKEFUN_OUTPUT_DIR, else /output."""
    if len(argv) > 1:
        return argv[1]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main(argv):
    n = check_card(CARD)
    path = resolve_output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)
    print("Wrote %s (%d chars)" % (path, n))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
