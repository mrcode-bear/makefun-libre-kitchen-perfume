"""Kitchen Perfumery: an original inspired-by Libre recipe.

One short DIY perfume recipe for a single small bottle, every
ingredient in grams, with mixing, maceration and a patch-test note.
The program writes the recipe text to /output/entry.txt.

Revision: rechecked that every named note appears with a gram amount
and that the amounts sum to a single 10 g bottle.
"""

import os

ENTRY = """Libre-inspired kitchen perfume, one 10 g bottle (original blend)
Top: lavender oil 0.35 g, mandarin oil 0.25 g, blackcurrant bud absolute 0.08 g, petitgrain oil 0.12 g.
Heart: lavender absolute 0.20 g, orange blossom absolute 0.22 g, jasmine absolute 0.18 g.
Base: musk accord 0.30 g, vanilla absolute 0.20 g, cedarwood oil 0.15 g, ambergris accord 0.10 g.
Carrier: perfumer's ethanol 7.85 g.
Method: weigh the base into a clean glass vial, stir in the heart, then the top. Add the ethanol slowly, cap, and shake 30 seconds. Macerate in a dark cupboard 14 days, shaking daily; rest 2 days, then decant into a spray bottle.
Safety: patch-test one drop on the inner elbow and wait 24 hours before wearing; stop if irritation occurs."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
