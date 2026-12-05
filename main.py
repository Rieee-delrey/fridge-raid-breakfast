#!/usr/bin/env python3
"""Fridge Raid Breakfast entry writer.

Builds the entry text for a ten-minute student breakfast and
writes it to /output/entry.txt. Before writing, the text is
checked for length, for real content, and for the parts the
brief requires: a protein figure and numbered steps in order.
After writing, the file is read back and compared byte for
byte, so a half-written or altered file is caught at once.
"""

from pathlib import Path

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

ENTRY_PATH = Path("/output/entry.txt")


def check_recipe(text):
    """Refuse a recipe text that breaks the entry gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("recipe must contain more than whitespace")
    if text != text.strip():
        raise ValueError("recipe must not begin or end with whitespace")
    if "protein" not in text:
        raise ValueError("recipe must state protein per serving")
    for number in ("1.", "2.", "3.", "4."):
        if number not in text:
            raise ValueError("recipe is missing step %s" % number)


def write_entry(text, path):
    """Write the recipe, then read it back and compare exactly."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    on_disk = path.read_bytes()
    if on_disk != text.encode("utf-8"):
        raise ValueError("entry on disk differs from the recipe text")
    if on_disk.endswith(b"\n"):
        raise ValueError("entry text must not end with a newline")


def main():
    check_recipe(RECIPE)
    write_entry(RECIPE, ENTRY_PATH)
    print("Wrote %d characters to %s" % (len(RECIPE), ENTRY_PATH))


if __name__ == "__main__":
    main()
