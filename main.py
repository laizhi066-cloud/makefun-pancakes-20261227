"""Emit the pancake sentence for the make.fun judges.

The batter rests ten minutes; the pan stays at medium-low heat.
Frozen butter, grated straight in, keeps the middle tender.
"""

import os

SENTENCE = (
    "200g flour, 2 tsp baking powder, 1 tbsp sugar, pinch of salt: whisk, "
    "fold in 300ml buttermilk, 1 egg, 30g grated frozen butter, rest 10 "
    "minutes, medium-low pan, flip when bubbles hold holes."
)
LIMIT = 200
TARGET = "/output/entry.txt"


def validate(candidate):
    """Reject padding, extra lines, or anything past the limit."""
    if candidate.strip() != candidate:
        raise ValueError("padding around the sentence")
    if "\n" in candidate:
        raise ValueError("sentence split across lines")
    if not candidate or len(candidate) > LIMIT:
        raise ValueError("sentence outside the allowed length")
    return candidate


def emit():
    """Write the validated sentence where the harness reads it."""
    sentence = validate(SENTENCE)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print("pancakes:", len(sentence), "characters written")


if __name__ == "__main__":
    emit()
