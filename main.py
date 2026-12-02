#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (XO lap cheong fried rice) to
/output/entry.txt. Deterministic, standard library only: no network, no
clock, no environment, no files outside this repository.

The recipe is one fixed string: exact sauce amounts, protein, vegetables,
egg and aromatics, step-by-step cooking with times and heat levels, two
variation ideas, and three tips for grains that stay separate, smoky and
never soggy. 917 characters, inside the gate's 1-1000.
"""

import os
import sys

RECIPE = (
    "XO LAP CHEONG FRIED RICE \u2014 the upgrade is the oil: garlic-chilli "
    "crisp fried in lap cheong fat.\n"
    "SAUCE: 2 tbsp light soy, 1 tbsp oyster sauce, 1 tsp dark soy, 1 tsp "
    "sesame oil, 1/2 tsp sugar, 1 tbsp XO sauce, pinch white pepper.\n"
    "BOWL: 3 cups day-old jasmine rice, 2 lap cheong sliced thin, 2 eggs, "
    "1 cup pickled mustard greens chopped, 3 garlic cloves, 1 tbsp ginger, "
    "3 spring onions.\n"
    "1. Wok screaming hot, 1 tbsp oil; fry lap cheong 1 min till edges "
    "curl. 2. Garlic+ginger 20 sec. 3. Eggs in, scramble 30 sec, break up. "
    "4. Rice in, press flat, leave 90 sec to char. 5. Greens in, sauce "
    "around the wok edge, toss 1 min on high. 6. Off heat, spring onions + "
    "chilli crisp.\n"
    "VARIATIONS: swap sausage for prawns + extra XO; or char siu + "
    "pineapple.\n"
    "TIPS: 1. Cold day-old rice only \u2014 warm rice steams and clumps. "
    "2. Don't crowd the wok; char in batches. 3. Sauce hits the hot wok "
    "edge first so it smokes, never pour on rice."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(RECIPE) <= 1000:
        print(f"recipe is {len(RECIPE)} chars, outside 1-1000",
              file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    try:
        os.chmod(OUTPUT_DIR, 0o755)
    except OSError:
        pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
