#!/usr/bin/env python3
"""Write the one-pound banana cake recipe to the entry file.

Entry program for the make.fun bounty "One Pound, One Perfect
Banana Cake" (u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5).

The whole recipe lives in one string below and is copied verbatim
to entry.txt in the output directory: /output by default, or the
directory named by MAKEFUN_OUTPUT_DIR when that variable is set
(useful for local test runs). Two sanity checks run before the
write, so a bad edit can never ship as an entry: the text has to
fit the 1-1000 character gate, and every one of the five
one-pound ingredients has to still be present.
"""

from pathlib import Path
import os
import sys

# Gate limits from the competition brief: entry.txt must be UTF-8
# text between 1 and 1000 characters long.
MAX_CHARS = 1000

# Each of the five base ingredients, exactly as it must appear in
# the recipe: one pound, written out with its gram equivalent.
FIVE_POUNDS = (
    ("flour", "Flour 1 lb (454 g)"),
    ("butter", "butter 1 lb (454 g)"),
    ("sugar", "sugar 1 lb (454 g)"),
    ("eggs", "eggs 1 lb (454 g"),
    ("bananas", "bananas 1 lb (454 g"),
)

RECIPE = (
    "One-Pound Banana Cake \u2014 buttery, golden, deeply banana.\n"
    "Flour 1 lb (454 g), butter 1 lb (454 g) softened, sugar 1 lb "
    "(454 g), eggs 1 lb (454 g, about 8 large, beaten), very ripe "
    "bananas 1 lb (454 g, about 3 large, mashed). Also 2 tsp baking "
    "powder, 1 tsp vanilla, pinch of salt.\n"
    "Heat oven 180\u00b0C (350\u00b0F); butter, line a 9in tin. Cream "
    "butter and sugar 4 min till pale and fluffy. Beat in eggs bit by "
    "bit, then vanilla. Stir in banana, then fold in flour, baking "
    "powder and salt in two batches; stop when no dry flour shows. "
    "Spoon in, level top. Bake 55-60 min till deep gold and a skewer "
    "comes out clean. Cool 10 min in tin, then on rack.\n"
    "Variations: 1) Chocolate marble \u2014 swap 60 g flour for cocoa; "
    "swirl in. 2) Walnut crunch \u2014 top with 60 g walnuts, 2 tbsp "
    "brown sugar.\n"
    "Tips: 1) Moist crumb \u2014 cream a full 4 min, and stop mixing "
    "once flour disappears. 2) Even rise \u2014 middle shelf; don't "
    "open the door before 45 min. 3) Banana flavour \u2014 bananas "
    "black-speckled, mashed by fork, lumps left in."
)


def recipe_is_shippable(text):
    """Return an error message if the recipe fails a gate check."""
    if not 1 <= len(text) <= MAX_CHARS:
        return f"recipe is {len(text)} chars, must be 1-{MAX_CHARS}"
    for name, fragment in FIVE_POUNDS:
        if fragment not in text:
            return f"recipe is missing the one-pound {name}"
    # The gram figure is the judge's cross-check for the pound
    # amounts, so it must show up once per ingredient, five times.
    grams = text.count("454 g")
    if grams != len(FIVE_POUNDS):
        return f"recipe lists 454 g {grams} times, expected {len(FIVE_POUNDS)}"
    return None


def output_folder():
    """Pick the output directory, creating it if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def run():
    problem = recipe_is_shippable(RECIPE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    entry = output_folder() / "entry.txt"
    entry.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {entry} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
