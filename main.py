"""Entry program: writes the perfume recipe text to entry.txt."""

import os

# The gate allows at most 800 characters of recipe text.
CHAR_CEILING = 800

RECIPE = (
    "Weekend Citrus Rose (10 ml roller): you need a clean 10 ml roller "
    "bottle, a teaspoon, fragrance or essential oils, and fractionated "
    "coconut oil. 1) Base first, so it anchors the rest: 4 drops patchouli, "
    "2 drops vetiver, 3 drops vanilla, 2 drops white musk fragrance oil. "
    "2) Swirl, then the heart: 5 drops May rose, 4 drops jasmine, 3 drops "
    "lychee fragrance oil. 3) Sparkle on top: 6 drops Sicilian orange and "
    "5 drops bergamot. 4) Fill to the neck with fractionated coconut oil, "
    "cap it, and roll the bottle between your palms for a minute. Rest it "
    "in a dark drawer for a day and shake before use. Dab on wrists and "
    "neck; patch-test on your inner arm first and skip it if it stings. "
    "Bright citrus over a rosy heart, settling into soft musky vanilla."
)


def main():
    if not 1 <= len(RECIPE) <= CHAR_CEILING:
        raise SystemExit(f"recipe length {len(RECIPE)} breaks the gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
