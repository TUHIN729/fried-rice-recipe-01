"""Write the Seriously Upgraded Fried Rice Recipe to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os
import shutil

RECIPE = """SMOKY CHILLI-CRISP FRIED RICE — serves 2, 400g cold day-old rice.
SAUCE: 2 tbsp light soy, 1 tbsp oyster sauce, 1 tsp dark soy, 1 tsp rice vinegar, 1 tsp sugar, 1/2 tsp white pepper.
PROTEIN & VEG: 150g diced chicken thigh, 100g corn, 80g carrot, 60g peas, 2 spring onions.
EGG & AROMATICS: 2 eggs, 3 garlic cloves, 1 tbsp ginger, 2 tbsp chilli crisp, 1 lime, 2 tbsp shallots.
1. Heat 1 tbsp oil in a wok on high 1 min till smoking. Fry chicken 3 min; remove.
2. Add 1 tbsp oil; fry garlic, ginger, corn 2 min on high till charred.
3. Push aside; scramble eggs 1 min on medium-high. Add carrot, peas; fry 1 min.
4. Add rice, sauce and chicken; toss on high 3 min till every grain is coated.
5. Off the heat, fold in chilli crisp, spring onions, shallots; serve with lime.
VARIATIONS: 150g prawns instead of chicken, 2 min; or 150g smoked tofu, 50g more corn.
TIPS: (1) Day-old fridge-cold rice only. (2) Wok smoking hot, never crowded. (3) Sauce round the wok's edge, not on the rice."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if os.path.isdir(OUTPUT_DIR):
        for name in os.listdir(OUTPUT_DIR):
            path = os.path.join(OUTPUT_DIR, name)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
    else:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
