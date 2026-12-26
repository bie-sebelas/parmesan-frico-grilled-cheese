"""8-Minute Parmesan Frico Grilled Cheese.

One sentence, one pan, one lacy Parmesan crust. The recipe has to fit
the 200-byte cap without losing a step, so the checks below walk the
method in cooking order and refuse any edit that drops a beat.
"""

import os
from pathlib import Path

RECIPE = (
    "Spread thin mayo outside thick sourdough slices; fill with grated "
    "sharp cheddar and American; grill low-and-slow 4 min per side, "
    "pressing fine Parmesan onto the mayo for a lacy golden frico crust."
)
MAX_BYTES = 200


def taste_check(recipe: str) -> None:
    assert 150 <= len(recipe.encode("utf-8")) <= MAX_BYTES, len(recipe)
    # One sentence only: the single full stop is the serving bell.
    assert recipe.count(".") == 1 and recipe.endswith("frico crust.")
    # Method order a cook can follow: fat outside, filling, heat, crust.
    beats = ["mayo", "sourdough", "cheddar", "American", "4 min per side",
             "Parmesan", "frico"]
    positions = [recipe.index(beat) for beat in beats]
    assert positions == sorted(positions), "steps out of cooking order"
    # Timing is the promise in the title: 4 minutes a side, twice.
    assert "low-and-slow 4 min per side" in recipe
    assert recipe.count(";") == 2, "three moves: spread, fill, grill"
    # A recipe card line: printable, single-spaced, no stray padding.
    assert all(32 <= ord(ch) < 127 for ch in recipe), "non-printable in recipe"
    assert "  " not in recipe and recipe == recipe.strip()


def main() -> None:
    taste_check(RECIPE)
    counter = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    counter.mkdir(parents=True, exist_ok=True)
    card = counter / "entry.txt"
    card.write_text(RECIPE + "\n", encoding="utf-8")
    # The card on the counter must read exactly like the recipe above.
    assert card.read_bytes() == (RECIPE + "\n").encode("utf-8")


if __name__ == "__main__":
    main()
