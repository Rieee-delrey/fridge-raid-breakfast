#!/usr/bin/env python3
"""Fridge Raid Breakfast: Crispy Hash & Egg Stack.

Writes the recipe to /output/entry.txt, then validates the bytes on
disk and reads them back to confirm they match exactly what was
written. The entry is a complete 10-minute, high-protein breakfast
a student can make from a basic fridge with one pan and a hob.

The plate is one composed stack, not an assembly: the hash browns
fry crisp in the same pan, the eggs fry beside them, the beans warm
in the pan and the cheddar melts over everything under the lid,
then the eggs stack on the hash browns and the beans spoon over.
Protein is an honest rough estimate from the ingredients themselves:
2 frozen hash browns about 2g, 3 eggs about 18g, 100g baked beans
about 5g and 30g cheddar about 7g, roughly 32g a serving.
"""

import os

RECIPE = """CRISPY HASH & EGG STACK (serves 1, 10 minutes, ~32g protein)

You need:
- 2 frozen hash browns
- 3 eggs
- 100g baked beans
- 30g grated cheddar
- 1 tsp oil, salt, pepper, hot sauce

1. Heat the oil in one pan. Fry the hash browns 4 minutes, turning once, until crisp and golden.
2. Push them aside, crack in the eggs and fry 2 minutes until the whites set.
3. Spoon the beans into the pan to warm 1 minute, then scatter the cheddar over everything.
4. Lid on 1 minute until the cheese melts. Stack the eggs on the hash browns, spoon the beans over, hot sauce to finish."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Validate the recipe before writing: 1-1000 chars, not only whitespace.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} chars, must be 1-1000")
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")
    if RECIPE != RECIPE.strip():
        raise ValueError("recipe must not start or end with whitespace")
    # The brief asks for amounts, numbered steps and a protein figure.
    if "protein" not in RECIPE:
        raise ValueError("recipe must carry a protein figure per serving")
    for step in ("1.", "2.", "3.", "4."):
        if step not in RECIPE:
            raise ValueError(f"recipe is missing step {step}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)

    # Read back and verify: exact bytes, no trailing newline.
    with open(OUTPUT_PATH, "rb") as handle:
        data = handle.read()
    if data != RECIPE.encode("utf-8"):
        raise ValueError("read-back bytes do not match the recipe")
    if data.endswith(b"\n"):
        raise ValueError("entry must not end with a newline")

    print(f"Wrote {len(RECIPE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
