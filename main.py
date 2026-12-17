"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os

ENTRY = """Iced Matcha Latte
4 g ceremonial matcha · 60 g water at 75°C · 180 g cold whole milk · 12 g honey · 120 g ice
1. Sift matcha into a bowl. Whisk in 30 g water to a smooth paste, add the rest, and whisk briskly in an M motion 20 seconds, until glossy and foamy. Stir in honey while warm.
2. Fill a glass with ice, add milk, then slowly pour matcha over the ice so it layers green on top. Stir before drinking.
Tip: water at 75°C, never boiling — hotter makes matcha bitter and dull."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
