#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry, account A.

A deterministic, stdlib-only program. It writes one complete fried rice
recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The upgrade: miso and chilli crisp in the sauce, lap cheong fried until
its edges crisp, and the sauce drizzled round the edges of a screaming-hot
wok so the rice fries instead of steaming — grains stay separate, smoky,
and never soggy. Exact amounts for sauce, protein, vegetables, egg and
aromatics; timed steps with heat levels; two variations; three tips.
"""

import os
import sys
import textwrap
from pathlib import Path

# Sealed gate, RULES.txt: 1-1000 characters of UTF-8 text.
CHAR_LIMIT = 1000

# Every section the judge brief requires, in the order it lists them.
RECIPE = textwrap.dedent(
    """\
    MISO-CHILLI CRISP FRIED RICE (serves 2)
    Sauce: 1 tbsp white miso, 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch white pepper. Rice: 3 cups cold day-old rice. Protein: 2 eggs, 100g lap cheong, sliced. Veg: 1/2 cup peas, 2 spring onions. Aromatics: 4 garlic cloves, 1 tbsp ginger, 1 tbsp chilli crisp.
    1. Whisk sauce. 2. Wok on max heat, 1 tbsp oil, scramble eggs 60 sec, set aside. 3. Fry lap cheong 2 min until edges crisp, add garlic, ginger, chilli crisp 30 sec. 4. Add rice, press flat, fry 3 min untouched for wok hei, toss, drizzle sauce round the edges, add peas and eggs, toss 2 min, finish with spring onions.
    Variations: swap lap cheong for prawns with lime and extra chilli crisp; or go meat-free with mushrooms, tofu and a second egg.
    Tips: (1) day-old cold rice only, warm rice steams soggy; (2) wok screaming hot and never crowded; (3) sauce round the edges, not on top, so grains stay separate, smoky, never soggy."""
)

# The brief's completeness checklist: sauce, protein, veg, egg,
# aromatics, steps, two variations, three tips.
REQUIRED_PARTS = (
    "Sauce:",
    "Protein:",
    "Veg:",
    "Aromatics:",
    "eggs",
    "Variations:",
    "Tips:",
)


def validate_entry(text: str) -> None:
    """Fail loudly unless the recipe passes the gate and is complete."""
    if not text.strip():
        raise ValueError("recipe is empty or only whitespace")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"recipe is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )
    for part in REQUIRED_PARTS:
        if part not in text:
            raise ValueError(f"recipe is missing a required part: {part}")


def emit(text: str) -> Path:
    """Write the validated recipe to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main() -> int:
    validate_entry(RECIPE)
    target = emit(RECIPE)
    print(f"wrote {target}: {len(RECIPE)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
