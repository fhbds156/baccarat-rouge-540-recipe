"""Baccarat Rouge 540 home recipe entry: writes the DIY recipe to /output/entry.txt.

The recipe is an original inspired-by blend built from the public notes
(saffron, jasmine, amberwood, ambergris, fir balsam, cedar, sugar, ambroxan,
oakmoss): a 100-drop concentrate that dilutes 1:4 to a 20% eau de parfum,
with a 4-week maceration and beginner-clear wear and storage notes.
"""
import os

RECIPE = """Baccarat Rouge 540 — Home Recipe (inspired-by blend, not the commercial formula)

Makes 25 ml at 20% (eau de parfum). You need: perfumer's alcohol, a 30 ml amber glass bottle, pipettes, coffee filter.

Concentrate (100 drops):
Saffron tincture 10%: 8; jasmine absolute: 14; ambroxan 10% (amberwood): 20; cedarwood: 16; fir balsam: 12; benzoin resinoid 50%: 10; grey-amber (ambergris) accord: 10; ethyl maltol 10%: 6; oakmoss absolute 10%: 4. (20 drops ≈ 1 ml, so the 100-drop concentrate measures about 5 ml.)

Method: 1. Add the drops in the listed order, swirling after each. 2. Mix 5 ml concentrate with 20 ml perfumer's alcohol. 3. Cap and macerate 4 weeks in a cool, dark place, shaking daily in week 1. 4. Filter, rest 48 hours, bottle.

Wear: 1-2 sprays on pulse points; saffron and jasmine open, then warm amberwood and balsam. Patch-test first and keep off broken skin. Store cool and dark; it keeps improving for 6 weeks and lasts about a year."""

OUTPUT = "/output/entry.txt"


def main():
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(RECIPE))
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
