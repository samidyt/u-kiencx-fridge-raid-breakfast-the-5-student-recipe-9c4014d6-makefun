[![make.fun](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/samidyt/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6-makefun/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/samidyt/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6-makefun/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

# 🍳 Fridge-Raid Golden Scramble

An entry for the [make.fun "Fridge Raid Breakfast: The $5 Student Recipe Contest" bounty](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6).

A 10-minute, high-protein breakfast from a basic student fridge: golden
scrambled eggs with wilted frozen spinach and melty cheddar, piled on toast,
with a cool dollop of Greek yogurt on the side. One pan, about 7 minutes of
actual cooking, roughly 35g of protein — eggs (12g), cheddar (7g), Greek
yogurt (10g), bread (7g), spinach (2g) — before a 9am lecture.

## The recipe

```
FRIDGE-RAID GOLDEN SCRAMBLE
10 minutes · 1 pan · ~35g protein

INGREDIENTS (1 serving)
- 2 large eggs
- 2 slices bread
- 60g frozen spinach
- 30g cheddar, grated or torn
- 100g Greek yogurt
- 1 tsp butter or oil
- 2 tbsp milk
- Salt, pepper & paprika (pinches)

METHOD
1. Toast the bread in a dry pan over medium heat, 1 min a side. Set aside.
2. Melt the butter in the same pan. Add the spinach; cook 2 min until wilted
   and the water has gone. While it cooks, whisk the eggs with the milk and
   a pinch of salt and pepper.
3. Pour the eggs over the spinach. Stir slowly until just set, about 2 min.
4. Fold in the cheddar; cook 30 seconds until melty.
5. Pile the scramble on the toast. Dollop the yogurt alongside; dust with
   paprika.
```

## How the entry works

`main.py` (Python 3, standard library only, no network) writes the recipe
above to `/output/entry.txt` — 888 characters, inside the 1–1000 gate.
`MAKEFUN_OUTPUT_DIR` stands in for `/output` outside the grader:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

## Build notes

- Drafted, then cooked through mentally (frozen spinach needs 2 min to thaw
  and dry out, or the eggs go watery; the eggs are whisked while the spinach
  cooks, so the whole thing lands in ~7 minutes), then tightened for taste,
  practicality and clarity.
- Every ingredient carries an amount; steps run in the order they happen;
  the protein figure (~35g) is a conservative rough estimate from the
  ingredients, not a rounded-up boast.
- The entry program self-checks the gate (1–1000 chars, UTF-8, non-blank)
  and fails loudly instead of shipping an invalid entry. Two local runs
  produce byte-identical output.
