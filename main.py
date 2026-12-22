"""Golden Orchard spray: inspired-by J'adore recipe.

Renders one short recipe from the drop tables below to
/output/entry.txt. Counts are drops from one dropper style;
31 drops of oil (about 1.55ml) plus 8.5ml perfumer's alcohol
makes a 10ml spray at about 15%. Layer totals are 8, 13 and
10 drops (cumulative checks 8, 21, 31 for the beginner),
checked in recipe() before anything is written.
"""

import os

BASE = [("musk", 3), ("vanilla", 3), ("cedar", 1), ("blackberry", 1)]
HEART = [("jasmine", 4), ("lily-of-the-valley", 2), ("tuberose", 1),
         ("freesia", 1), ("rose", 2), ("orchid", 1), ("plum", 1),
         ("violet", 1)]
TOP = [("pear", 4), ("melon", 2), ("magnolia", 1), ("peach", 1),
       ("mandarin", 1), ("bergamot", 1)]
# Perfumer's alcohol measured by syringe; never vodka.
ALCOHOL_ML = 8.5


def row(prefix, notes):
    parts = ", ".join(f"{n} {d}" for n, d in notes)
    return f"{prefix}: {parts}"


def recipe():
    base = sum(d for _, d in BASE)
    heart = sum(d for _, d in HEART)
    top = sum(d for _, d in TOP)
    oils = base + heart + top
    assert (base, heart, top, oils) == (8, 13, 10, 31)
    assert abs(oils / 20 + ALCOHOL_ML - 10.05) < 1e-9
    lines = [
        "Golden Orchard spray \u2014 J'adore-inspired",
        "Original inspired-by blend, not J'adore. Skin-safe oils, "
        "ten minutes, no scale.",
        row(f"BASE {base} drops, anchor", BASE),
        row(f"HEART {heart} drops, bloom", HEART),
        row(f"TOP {top} drops, opening", TOP),
        f"Oils total {oils} drops, about 1.55ml; syringe in "
        f"{ALCOHOL_ML}ml perfumer's alcohol for 10ml at 15%, "
        "never vodka, one dropper style.",
        "Swirl base in the bottle, stir in heart, then add top "
        f"last, checking {base}, {base + heart} and {oils}. "
        "Cap, shake, label date.",
        "Rest 14 days cool/dark, shaking daily week one; it "
        "opens pear, blooms jasmine-rose, settles musk-vanilla.",
        "Too strong? Add alcohol 1ml at a time; harsh? Rest "
        "another week. Spray pulse points, never rub. "
        "Flammable; ventilate.",
        "Patch-test inside elbow 24 hours; stop if red or itchy.",
    ]
    return "\n".join(lines)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
