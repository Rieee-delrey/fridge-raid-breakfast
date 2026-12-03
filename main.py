#!/usr/bin/env python3
"""Fridge Raid Breakfast: One-Pan Golden Eggy Bread.

Writes the recipe to /output/entry.txt, then validates the bytes on
disk and reads them back to confirm they match exactly what was
written. The entry is a complete 10-minute, high-protein breakfast
a student can make from a basic fridge with one pan and a hob.

The plate is one composed dish, not an assembly: the cheddar melts
on the hot bread under the lid, the peas go over the top, and the
yogurt is dolloped on as a cool topping against the chilli heat.
Protein is an honest rough estimate from the ingredients themselves:
2 eggs about 12g, 2 slices of bread about 7g, 30g cheddar about 7g
and 2 tablespoons of Greek yogurt about 3g, roughly 29g a serving.
"""

import os

RECIPE = """ONE-PAN GOLDEN EGGY BREAD (serves 1, 10 minutes, ~29g protein)

You need:
- 2 slices white or wholemeal bread
- 2 eggs
- 100g frozen peas
- 30g grated cheddar
- 2 tbsp Greek yogurt
- 1 tsp oil, 1 garlic clove, salt, pepper, chilli flakes

1. Beat the eggs in a bowl with salt and pepper. Soak each bread slice 20 seconds a side until soaked through.
2. Heat the oil in one pan. Fry the bread 2 minutes a side until golden.
3. Push the bread aside, crush in the garlic, add the peas and fry 2 minutes until hot.
4. Lay the cheddar over the hot bread, lid on 30 seconds until melted. Spoon the peas over, dollop the yogurt on top with a pinch of chilli flakes."""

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
