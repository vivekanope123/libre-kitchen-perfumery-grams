"""Kitchen perfumery: inspired-by Libre recipe, <=800 characters.

Every ingredient is weighed in grams for one 30 g bottle, grouped
into top, heart and base so a beginner can follow the structure,
with short mixing, maceration and patch-test steps.
"""

import os

# (note, grams) -- the formula must total exactly one small bottle.
TOP = [("mandarin oil", 0.8), ("blackcurrant bud", 0.4), ("petitgrain", 0.6)]
HEART = [("lavender oil", 1.2), ("orange blossom", 1.0), ("jasmine absolute", 0.7)]
BASE = [
    ("white musk", 0.5),
    ("vanilla extract", 0.6),
    ("cedarwood oil", 0.4),
    ("ambergris accord", 0.3),
]
ALCOHOL_GRAMS = 23.5


def render():
    def group(name, items):
        parts = ", ".join(f"{n} {g:.1f} g" for n, g in items)
        return f"{name}: {parts}."

    lines = [
        "Inspired-by Libre, one 30 g bottle (original blend, not the formula).",
        group("Top", TOP),
        group("Heart", HEART),
        group("Base", BASE),
        f"Perfumer's alcohol {ALCOHOL_GRAMS:.1f} g.",
        "Mix: weigh base, heart, then top into a clean glass bottle, "
        "add alcohol, cap and shake 30 seconds.",
        "Macerate: rest dark and cool 14 days, shaking gently daily; "
        "then rest 2 more days before spraying.",
        "Patch test first: spray inner elbow, wait 24 hours, and do "
        "not use if red or itchy. Keep away from flame and eyes.",
    ]
    return "\n".join(lines)


def main():
    total = ALCOHOL_GRAMS + sum(g for _, g in TOP + HEART + BASE)
    assert abs(total - 30.0) < 1e-9, total
    text = render()
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in text, note
    assert text.count(" g") >= 11  # every ingredient weighed in grams
    assert "Patch test" in text and "Macerate" in text
    assert 1 <= len(text) <= 800, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(len(text), "characters")
    print(text)


if __name__ == "__main__":
    main()
