"""Donut Duel entry: writes a 1 kg high-protein donut recipe to /output/entry.txt.

The recipe is a complete, beginner-friendly guide: exact amounts for 1 kg of
high-protein flour, kneading / proofing / frying steps with times and
temperatures, two topping variations and three fail-proof tips.
The output text is kept under the competition gate of 1000 characters.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS (makes 24)

DOUGH: 1000 g high-protein flour, 14 g instant yeast, 120 g sugar, 4 large eggs (about 200 g), 380 ml whole milk, 80 g soft butter, 12 g salt.

KNEAD: Mix flour, yeast, sugar and salt. Add eggs and milk at 35°C. Knead 8 min, add butter, knead 8 min more until smooth and stretchy. Rest 10 min.
RISE: Cover and rise 60-90 min at 26-28°C until doubled.
SHAPE: Roll 1 cm thick; cut 8 cm rings with 2.5 cm holes. Rest 15 min.
PROOF: 30-40 min until puffy and springy to the touch.
FRY: Oil at 175°C; fry 60-75 sec a side until deep golden. Drain on a rack.

TOPPINGS: 1) Glaze: 150 g icing sugar, 3 tbsp milk, 1/2 tsp vanilla; dip warm donuts. 2) Cinnamon sugar: toss hot donuts in 100 g sugar + 2 tsp cinnamon.

TIPS: 1) Not greasy: hold oil at 175°C, fry 3-4 at a time; cool oil soaks in. 2) Rise fully: milk at 35°C, never hotter; proof until rings spring back slowly. 3) Stay soft: knead fully, add butter late; eat the same day or microwave 10 sec."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(RECIPE) + 1 <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE) + 1} characters, outside the 1-1000 gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
        f.write("\n")
    # The grader collects outputs as another user, so leave it world-readable.
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(RECIPE) + 1} characters")


if __name__ == "__main__":
    main()
