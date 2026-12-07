#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe — Nasi Goreng entry."""

import os

ENTRY = """NASI GORENG: THE WOK THAT NEVER SLEEPS

Heat a screaming-hot wok until it smokes. Fry two eggs sunny-side up and set them aside. In the same oil, sizzle garlic, shallot, and red chili until the kitchen smells like a Jakarta street at midnight. Toss in yesterday's cold rice — never fresh, it must be dry enough to dance — plus shredded chicken and a spoonful of shrimp paste. Splash kecap manis until every grain turns glossy amber. Crack an egg into the rice, scramble it through, fold in chopped scallions. Serve on a banana leaf with the fried egg on top, cucumber ribbons, tomato wedges, and a mountain of kerupuk. The secret is the wok's breath: high heat, fast hands, no hesitation. One pan, ten minutes, and the whole room gathers."""

MAX_LEN = 1000


def main():
    # Deterministic output: same bytes on every run, no clock or random input.
    assert 1 <= len(ENTRY) <= MAX_LEN, "entry length out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
