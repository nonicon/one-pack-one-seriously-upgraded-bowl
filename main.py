#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to <OUTPUT_DIR>/entry.txt
(default /output). Standard library only; no network, no third-party packages, and fully
deterministic, so every run produces exactly the same text.
"""

import os
import sys

RECIPE = """MISO-BUTTER SWEETCORN RAMEN (1 pack)

BROTH BOOST: 1 tbsp white miso, 10 g butter, 1 tsp chilli crisp, 1 tsp lime juice.
PROTEIN: 1 egg. VEG: 1/2 cup frozen sweetcorn, 2 spring onions, sliced.
TOPPINGS: 1 tsp toasted sesame seeds, 1 tsp crispy fried garlic.

1. Boil 450 ml water in a pot over high heat. Add noodles; cook 2 min.
2. Whisk in seasoning and miso until silky, 30 sec.
3. Drop in sweetcorn; simmer on medium 1 min. Gently crack in egg; poach covered 2 min.
4. Kill heat. Melt in butter, chilli crisp and lime juice. Rest 30 sec off heat.
5. Pour into a wide bowl. Garnish with spring onions, sesame and fried garlic.

VARIATIONS: (1) Swap sweetcorn for edamame and lime for lemon. (2) Swap egg for 60 g pan-fried tofu cubes.

TIPS: (1) Simmer on medium; rushing boils water down and thins the broth. (2) Stir acid in at the end so bright citrus pops against rich miso. (3) Eat immediately; noodles bloat and turn soggy fast."""


def main() -> int:
    # The gate requires UTF-8 text of 1 to 1000 characters, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"entry text is {len(text)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry text is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
