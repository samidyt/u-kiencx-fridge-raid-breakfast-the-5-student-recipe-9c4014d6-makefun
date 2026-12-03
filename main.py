#!/usr/bin/env python3
"""Fridge Raid Breakfast entry (make.fun, program/v1).

Writes the recipe to /output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for
/output outside the grader, e.g. MAKEFUN_OUTPUT_DIR=out python3 main.py).
Standard library only; no network; deterministic output.
"""

import os
from pathlib import Path

ENTRY = """FRIDGE-RAID GOLDEN SCRAMBLE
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
2. Melt the butter in the same pan. Add the spinach; cook 2 min until wilted and the water has gone. While it cooks, whisk the eggs with the milk and a pinch of salt and pepper.
3. Pour the eggs over the spinach. Stir slowly until just set, about 2 min.
4. Fold in the cheddar; cook 30 seconds until melty.
5. Pile the scramble on the toast. Dollop the yogurt alongside; dust with paprika.

Why it works: one pan, about 7 minutes all in, and the eggs, cheddar and yogurt stack up to a genuinely filling ~35g of protein before your 9am lecture.
"""


def main() -> None:
    # Gate self-check (mirrors the sealed scorer): 1-1000 chars, UTF-8, non-blank.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    assert ENTRY.strip(), "entry is blank"
    ENTRY.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
