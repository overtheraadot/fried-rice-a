#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry (account A).

Writes one complete fried rice recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, stdlib only.

The upgrade: garlic-butter fried rice built on day-old rice, with a
measured sauce, scrambled egg folded back in, and the sauce poured
round the edges of a screaming-hot wok so the grains stay separate
and smoky instead of steaming soggy.
"""

import os
import sys
import textwrap

# Gate from RULES.txt: 1-1000 characters of UTF-8 text.
MAX_CHARS = 1000

RECIPE = textwrap.dedent(
    """\
    SMOKY GARLIC-BUTTER FRIED RICE (serves 2)
    Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch white pepper. Rice: 3 cups cold day-old rice. Protein: 2 eggs, 100g diced ham. Veg: 1/2 cup peas, 2 spring onions. Aromatics: 4 garlic cloves, 1 tbsp ginger, 1 chilli.
    1. Mix sauce. 2. Wok on max heat, 1 tbsp oil, scramble eggs 60 sec, set aside. 3. Fry garlic, ginger, chilli 30 sec, add ham 1 min. 4. Add rice, press flat, fry 3 min undisturbed, toss, pour sauce round the edges, add peas and eggs, toss 2 min.
    Variations: swap ham for prawns with lime; or go veggie with mushrooms and an extra egg.
    Tips: (1) day-old cold rice only; (2) wok screaming hot, never crowd it; (3) sauce round the edges keeps grains separate, smoky, never soggy."""
)


def gate(text: str) -> None:
    """Raise unless the recipe passes the sealed gate in RULES.txt."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, over the {MAX_CHARS} limit")
    for must in ("Sauce:", "eggs", "Variations:", "Tips:"):
        if must not in text:
            raise ValueError(f"recipe is missing required part: {must}")


def main() -> int:
    gate(RECIPE)
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(RECIPE)
    print(f"wrote {entry_path}: {len(RECIPE)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
