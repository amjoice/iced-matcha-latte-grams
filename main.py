import os
from pathlib import Path

RECIPE_LINES = (
    "Perfect Iced Matcha Latte (grams)",
    "4 g ceremonial matcha",
    "60 g water at 75C",
    "180 g cold whole milk",
    "12 g honey",
    "120 g ice",
    "1. Sift the matcha, pour in the water, and whisk in a brisk",
    "   M motion until it becomes a smooth, frothy paste.",
    "2. Whisk the honey in now, while the matcha is still warm.",
    "3. Fill a glass with the ice and milk, then pour the matcha",
    "   slowly over the top so it settles in green layers.",
    "Tip: 75C is the sweet spot; boiling water makes matcha bitter.",
)


def build_recipe():
    text = "\n".join(RECIPE_LINES)
    assert len(text) <= 480, len(text)
    return text + "\n"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
