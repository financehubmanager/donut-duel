"""Golden Cloud Donuts - entry for the make.fun Donut Duel bounty.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Python standard library only, fully deterministic:
no network, no clock, no randomness, no environment input.

The recipe (988 characters, ASCII, within the 1-1000 character gate):
  - exact amounts for 1 kg flour (milk 450g, eggs 2, sugar 100g,
    butter 80g, salt 15g, instant yeast 11g, vanilla 1 tsp)
  - timed steps: bloom 10 min, rest 20 min, knead 10-12 min,
    bulk rise 60-90 min at 28C, proof 30-40 min,
    fry 175-180C, 60-90 sec a side
  - two glazes (vanilla, chocolate) and three fail-proof tips
    (not greasy / rise fully / stay soft)

Baker's percentages on 1000 g flour: hydration 55% (milk + eggs),
yeast 1.1%, salt 1.5%, sugar 10%, butter 8%. Dough total 1761 g,
24 donuts of about 73 g each. Verified: output is 988 characters,
inside the 1-1000 gate, and two runs produce byte-identical files
(sha256 3855fa780ffc2c4e8fd2f7407f9cd28e0d28997784eebadcad711320ea54c02e).
"""

import os

OUTPUT_PATH = "/output/entry.txt"

RECIPE = (
    "GOLDEN CLOUD DONUTS - pillowy, crisp, golden. 1 kg flour, makes 24.\n"
    "DOUGH: flour 1000g, milk 450g, eggs 2 (100g), sugar 100g, butter 80g, "
    "salt 15g, instant yeast 11g, vanilla 1 tsp.\n"
    "1. Stir yeast + 1 tbsp of the sugar into 35C milk; rest 10 min till foamy.\n"
    "2. Mix flour, sugar, salt; add milk mix, eggs, vanilla. "
    "Rest 20 min (strong flour relaxes).\n"
    "3. Knead 10-12 min till smooth (windowpane); work in butter till silky.\n"
    "4. Cover, rise 60-90 min at 28C till doubled.\n"
    "5. Roll 1.5cm thick, cut 8cm rings, rest 30-40 min till puffy.\n"
    "6. Fry 175-180C, 60-90 sec a side, till golden. Drain on a wire rack.\n"
    "GLAZES: (1) Vanilla: 200g icing sugar + 3 tbsp milk + 1/2 tsp vanilla. "
    "(2) Chocolate: 150g dark chocolate + 40g butter, melted; dip, sprinkle.\n"
    "TIPS: 1. Keep oil 175-180C: cooler oil soaks in (greasy), hotter burns "
    "outside, raw inside. 2. Fry when puffy, poke springs back slowly; "
    "over-proofed rings collapse, soak oil. 3. Glaze warm, store airtight; "
    "glaze seals moisture, keeps them soft."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
