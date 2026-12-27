# Pancakes: grated frozen butter is the trick, bubbles are the cue.
# Entry writer for the pancake recipe contest; cap is 200 chars.
import os
from pathlib import Path

LINE = "200g flour, 2 tsp baking powder, 1 tbsp sugar, pinch of salt: whisk, fold in 300ml buttermilk, 1 egg, 30g grated frozen butter, rest 10 minutes, medium-low pan, flip when bubbles hold holes."
CHAR_CAP = 200
DEST = Path("/output/entry.txt")

def check(text: str) -> str:
    if text != text.strip():
        raise SystemExit("recipe carries stray padding")
    if len(text.splitlines()) != 1:
        raise SystemExit("recipe must stay a single line")
    if not 1 <= len(text) <= CHAR_CAP:
        raise SystemExit(f"recipe is {len(text)} chars, cap {CHAR_CAP}")
    return text


def main() -> None:
    line = check(LINE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line + os.linesep, encoding="utf-8")
    print(f"pancake entry: {len(line)} chars -> {DEST}")


if __name__ == "__main__":
    main()
