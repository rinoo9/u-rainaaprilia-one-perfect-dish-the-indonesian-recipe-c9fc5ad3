"""One perfect Indonesian dish: rendang daging sapi.

Writes a single short recipe (1-1000 chars) to /output/entry.txt.
Pure standard library, deterministic.
"""

import os


def build_recipe():
    title = "RENDANG DAGING SAPI - the slow-cooked king of Indonesian food."
    ingredients = (
        "Ingredients: 500 g beef chuck, cut into cubes; 400 ml coconut milk; "
        "2 stalks lemongrass, bruised; 3 kaffir lime leaves; "
        "1 turmeric leaf (optional); 2 tbsp tamarind water; "
        "salt and palm sugar to taste."
    )
    paste = (
        "Spice paste: 8 shallots, 5 garlic cloves, 5 red chilies, "
        "3 cm ginger, 3 cm galangal, 3 cm turmeric, "
        "1 tsp coriander, 1/2 tsp cumin."
    )
    steps = (
        "Steps: 1) Blend the paste and fry in a little oil until fragrant. "
        "2) Add the beef and stir until browned. "
        "3) Pour in the coconut milk, lemongrass, leaves and tamarind, "
        "then simmer on low for 2.5-3 hours, stirring now and then, "
        "until the sauce thickens, darkens and turns glossy. "
        "4) Season, rest 10 minutes and serve with warm rice."
    )
    closer = (
        "Your kitchen will smell like a celebration - "
        "and the beef will surrender to your spoon."
    )
    return "\n\n".join([title, ingredients, paste, steps, closer])


def main():
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 1000, "recipe must be 1-1000 characters"
    assert recipe == recipe.strip(), "no leading or trailing whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(recipe)


if __name__ == "__main__":
    main()
