"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (1 to 1000 characters)
to entry.txt in the output directory.
"""

import os

RECIPE = """MISO-CHILI SMOKED FRIED RICE serves 2
3 cups cold cooked rice, clumps broken. Savoury, honeyed.
Sauce, mix: 1 Tbsp miso, 2 tsp soy, 1 tsp honey, 1 tsp rice vinegar, 1 Tbsp chili crisp, 2 Tbsp water.
Protein/egg: 100g lap cheong/bacon diced; 2 beaten eggs.
Veg/aromatics: 100g corn, 80g peas, 3 spring onions whites/greens, 3 garlic minced, 1 tsp grated ginger.
1. Wok high 1 min smoking. Sausage 2 min, crisp. Out, keep fat.
2. Medium-high 1 Tbsp oil. Egg 30 sec, ribbons. Out glossy.
3. High. Corn 2 min no stir, char. Onion whites, garlic, ginger 30 sec.
4. Rice in, spread 60 sec, toast, toss 2 min.
5. Sauce round hot edge, sizzle, toss 1 min. Sausage, egg, peas back 30 sec. Off heat: greens, lime, chili crisp.
Variations: A) 100g kimchi for corn, 1 tsp juice in sauce, sesame. B) 150g mushrooms seared 4 min for sausage, 1 tsp dark soy.
Tips, separate/smoky/never soggy: 1) Cold dry day-old rice. 2) Ripping-hot wok, thin layer; crowding steams. 3) Little sauce late, hot edge: fry not boil."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"chars={len(RECIPE)} bytes={len(RECIPE.encode('utf-8'))}")


if __name__ == "__main__":
    main()
