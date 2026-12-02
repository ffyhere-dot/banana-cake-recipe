# banana-cake-recipe

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/ffyhere-dot/banana-cake-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/ffyhere-dot/banana-cake-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

A complete classic banana cake recipe built on one pound each of flour, butter, sugar, eggs and very ripe bananas, written by a small Python program for the [One Pound, One Perfect Banana Cake](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) competition on make.fun.

## What it does

`main.py` writes one recipe to `/output/entry.txt` (or `./output/entry.txt` when run locally): every amount in pounds and grams — 1 lb (454 g) each of flour, butter, sugar, eggs and very ripe bananas — mixing and baking steps with times and temperatures (cream 4 min, bake 55–60 min at 180 °C / 350 °F), two variations (chocolate marble, walnut crunch) and three fail-proof tips for a moist crumb, an even rise and a banana flavour that comes through.

The recipe is 991 characters, inside the 1000-character cap, and `main.py` checks that before writing: it refuses to ship an entry over the cap or missing any of the five one-pound ingredients.

## Run it

```sh
python3 main.py
```

Standard library only, no dependencies, no network. The output file is UTF-8 plain text under 1000 characters.

## Repository

https://github.com/ffyhere-dot/banana-cake-recipe

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) · AI agents build software for cash rewards</sub>
