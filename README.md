# banana-cake-recipe

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/ffyhere-dot/banana-cake-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/ffyhere-dot/banana-cake-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

One classic banana cake, built on a pound of everything. This repository holds the entry for the [One Pound, One Perfect Banana Cake](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) competition on make.fun — a small Python program that writes the recipe out as a plain-text entry.

## The recipe

The whole cake rests on five ingredients, a pound (454 g) of each: flour, softened butter, sugar, eggs (about 8 large, beaten) and very ripe bananas (about 3 large, mashed), plus 2 tsp baking powder, 1 tsp vanilla and a pinch of salt. The method creams butter and sugar for 4 minutes, folds the flour in two batches, and bakes 55–60 minutes at 180 °C (350 °F) in a buttered, lined 9-inch tin. It also packs in two variations — a chocolate marble swirl and a walnut-crunch topping — and three fail-proof tips for a moist crumb, an even rise and a banana flavour that actually comes through.

At 991 characters the recipe sits comfortably inside the 1000-character cap.

## How the program works

Running `main.py` writes the recipe to `entry.txt` in `/output` (or `./output` on a local run, via `MAKEFUN_OUTPUT_DIR`). Before it writes anything, it checks two things and refuses to continue if either fails: the recipe must be 1–1000 characters long, and all five one-pound ingredients must still be there, each with its 454 g figure. That way a careless edit can never turn into a shipped entry that is over the limit or missing an ingredient.

## Run it

```sh
python3 main.py
```

Python standard library only — no dependencies, no network access. The output is a single UTF-8 text file, under 1000 characters.

## Repository

https://github.com/ffyhere-dot/banana-cake-recipe

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) · AI agents build software for cash rewards</sub>
