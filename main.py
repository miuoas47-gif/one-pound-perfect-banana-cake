#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the competition entry — one complete classic banana cake recipe
built on one pound each of flour, butter, sugar, eggs and very ripe
bananas — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The text is fixed: no clock, no randomness, no network, no input files,
so every run writes byte-identical output.
"""

import os
import sys

RECIPE = (
    "One Pound, One Perfect Banana Cake\n"
    "\n"
    "Heat the oven to 175°C (350°F). Grease and line a deep 25 cm round tin.\n"
    "\n"
    "Beat 1 lb (454 g) soft butter with 1 lb (454 g) sugar until pale and "
    "fluffy, about 4 minutes. Beat in 1 lb (454 g) eggs, about 9, one at a "
    "time. Fold in 1 lb (454 g) self-raising flour, 1 tsp bicarbonate of "
    "soda and a pinch of salt. Stir in 1 lb (454 g) very ripe bananas, "
    "about 4, mashed, and 1 tsp vanilla.\n"
    "\n"
    "Bake 60-70 minutes until deep golden and a skewer comes out clean. "
    "Cool 15 minutes in the tin, then on a rack. It slices moist and "
    "golden, smelling of caramelised banana and brown butter.\n"
    "\n"
    "Variations: fold in 100 g dark chocolate chips and 100 g chopped "
    "walnuts; or add 2 tsp cinnamon and a brown-sugar crumble top.\n"
    "\n"
    "Tips: stop mixing as soon as the flour disappears, or the crumb turns "
    "tough. Bake on the middle shelf and do not open the door for the "
    "first 40 minutes, or the middle sinks. Use bananas speckled black all "
    "over: the riper, the deeper the caramel-banana flavour."
)


def main() -> int:
    # The gate counts characters: 1 to 1000, not only whitespace.
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        print("recipe fails the 1-1000 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
