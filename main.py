"""Golden Hour 15ml roller: inspired-by J'adore recipe.

Renders one short recipe from the drop tables below to
/output/entry.txt. Counts are drops from one dropper style;
60 drops of oil (about 3ml) plus 12ml perfumer's alcohol
makes a 15ml roller at 20%. Layer totals are 16, 24 and 20
drops, checked in recipe() before anything is written.
"""

import os

BASE = [("musk", 7), ("vanilla", 5), ("cedar", 2), ("blackberry", 2)]
HEART = [("jasmine", 8), ("lily-of-the-valley", 4), ("tuberose", 3),
         ("freesia", 2), ("rose", 3), ("orchid", 1), ("plum", 2),
         ("violet", 1)]
TOP = [("pear", 8), ("melon", 3), ("magnolia", 3), ("peach", 3),
       ("mandarin", 2), ("bergamot", 1)]
ALCOHOL_ML = 12


def row(prefix, notes):
    parts = ", ".join(f"{n} {d}" for n, d in notes)
    return f"{prefix}: {parts}"


def recipe():
    base = sum(d for _, d in BASE)
    heart = sum(d for _, d in HEART)
    top = sum(d for _, d in TOP)
    oils = base + heart + top
    assert (base, heart, top, oils) == (16, 24, 20, 60)
    assert oils // 20 + ALCOHOL_ML == 15
    lines = [
        "Golden Hour 15ml roller \u2014 inspired by J'adore",
        "Original inspired-by blend, not J'adore itself. Skin-safe "
        "dropper oils, ten minutes, no scale.",
        row(f"BASE {base} drops, warm anchor", BASE),
        row(f"HEART {heart}, golden glow", HEART),
        row(f"TOP {top}, juicy opening", TOP),
        f"Oils total {oils} drops, about 3ml; add {ALCOHOL_ML}ml "
        "perfumer's alcohol for 15ml at 20%, never vodka, using "
        "one dropper style throughout.",
        "Swirl the base in the roller, stir in the heart, then add "
        f"the top last, checking {base}, {base + heart} and {oils}. "
        "Cap, shake and label.",
        "Rest 14 days cool and dark, rolling daily in week one. "
        "Too strong? Add alcohol 1ml at a time; harsh? Rest it "
        "a week.",
        "Roll on pulse points, never rub. Flammable; ventilate. "
        "Patch-test inside elbow 24 hours; stop if red or itchy.",
    ]
    return "\n".join(lines)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
