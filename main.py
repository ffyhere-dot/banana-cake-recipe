#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun bounty entry.

The entry program for make.fun's competition
u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

It writes one complete classic banana cake recipe to
/output/entry.txt (or to the directory named by MAKEFUN_OUTPUT_DIR
when set, for local runs). The gate checks entry.txt is UTF-8 text
of 1 to 1000 characters; the judge then compares entries two at a
time against its brief: completeness of the five one-pound
ingredients in pounds and grams, clarity for a beginner, how
delicious the cake sounds, two variations and three fail-proof tips.

The recipe (991 characters) is built on one pound each of flour,
butter, sugar, eggs and very ripe bananas — 454 g of each — with
mixing and baking steps, times and temperatures, two variations
(chocolate marble, walnut crunch) and three tips covering a moist
crumb, an even rise and a banana flavour that comes through.
"""

import os
import sys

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


def main() -> int:
    # The gate refuses anything but UTF-8 text of 1 to 1000
    # characters, so fail loudly here instead of shipping an
    # invalid entry.
    if not 1 <= len(RECIPE) <= 1000:
        print(f"recipe is {len(RECIPE)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    # The judge's first criterion is a complete five-pound recipe:
    # one pound (454 g) of each of the five base ingredients. If an
    # edit ever drops one, fail here rather than ship an
    # incomplete entry.
    required = (
        "Flour 1 lb (454 g)",
        "butter 1 lb (454 g)",
        "sugar 1 lb (454 g)",
        "eggs 1 lb (454 g",
        "bananas 1 lb (454 g",
    )
    for item in required:
        if item not in RECIPE:
            print(f"recipe is missing {item!r}", file=sys.stderr)
            return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
