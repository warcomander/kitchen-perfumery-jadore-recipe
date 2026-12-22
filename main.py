"""Golden Orchard: inspired-by J'adore kitchen EDP recipe.

Renders one short recipe from the gram table below to
/output/entry.txt. Every oil weight is a multiple of 0.10 g for a
basic kitchen scale; oils total 4.50 g in a 30.00 g batch (15%).
"""

import os

BASE = [("musk", 0.40), ("vanilla", 0.30), ("cedar", 0.30),
        ("blackberry", 0.20)]
HEART = [("jasmine", 0.50), ("lily-of-the-valley", 0.30),
         ("tuberose", 0.20), ("freesia", 0.20), ("rose", 0.20),
         ("orchid", 0.10), ("plum", 0.20), ("violet", 0.10)]
TOP = [("pear", 0.50), ("melon", 0.30), ("magnolia", 0.20),
       ("peach", 0.20), ("mandarin", 0.20), ("bergamot", 0.10)]
ALCOHOL_G = 25.50


def row(name, notes):
    parts = ", ".join(f"{n} {g:.2f}" for n, g in notes)
    return f"{name}: {parts}."


def recipe():
    oils = sum(g for _, g in BASE + HEART + TOP)
    lines = [
        "Golden Orchard, inspired by J'adore: one 30.00 g "
        "bottle (~35 ml), 15% EDP. Weigh oils (fragrance/essential) "
        "on a 0.1 g scale, grams:",
        row("Base", BASE),
        row("Heart", HEART),
        row("Top", TOP),
        f"Oils {oils:.2f} g + perfumer's alcohol (96% ethanol, "
        f"never vodka) {ALCOHOL_G:.2f} g = {oils + ALCOHOL_G:.2f} g.",
        "Mix base in a clean glass bottle, swirl 1 minute, stir in "
        "heart florals. Add top notes last, rest capped 24 hours, "
        "add alcohol, cap, label date/formula.",
        "Macerate 3-4 weeks cool/dark, swirl weekly; if cloudy, "
        "chill 24 hours, coffee-filter into spray bottle.",
        "Safety: flammable, ventilate, avoid eyes/broken "
        "skin/children, obey IFRA supplier limits. Patch-test 1 "
        "spray inner forearm, wait 24 hours; stop if red/itchy.",
    ]
    return "\n".join(lines)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
