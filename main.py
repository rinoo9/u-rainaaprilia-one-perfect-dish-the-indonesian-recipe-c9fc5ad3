#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe — Soto Ayam Lamongan.

Writes one recipe (max 1000 characters) to /output/entry.txt.
"""

import os

RECIPE = (
    "SOTO AYAM LAMONGAN — the soup that fixes everything.\n"
    "\n"
    "For 4 bowls: 1 whole chicken (1.2 kg), 2 L water, 3 stalks lemongrass "
    "(bruised), 4 cm galangal, 3 bay leaves, 1 tbsp salt, 1 tsp sugar. "
    "Spice paste: 8 shallots, 4 garlic cloves, 3 cm turmeric, 2 cm ginger, "
    "4 candlenuts, 1 tsp coriander, 1/2 tsp white pepper.\n"
    "\n"
    "Simmer the chicken in the water with lemongrass, galangal and bay until "
    "tender, about 40 minutes. Lift it out, shred the meat, keep the broth. "
    "Fry the paste until it smells like a market at dawn and the oil turns "
    "gold, then stir it into the broth and season.\n"
    "\n"
    "Serve over rice vermicelli and shredded cabbage, top with chicken, a "
    "halved boiled egg, fried shallots, celery and a squeeze of lime. The "
    "first spoonful is steam, turmeric and home."
)


def main():
    # Grader runs with working directory / — use absolute output paths.
    # The recipe text is deterministic: same input, same bytes, every run.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
