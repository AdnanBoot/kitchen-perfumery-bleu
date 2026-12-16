#!/usr/bin/env python3
"""Bleu-at-Home: a short DIY perfume recipe inspired by Bleu de Chanel.

Writes one plain-text recipe to /output/entry.txt. Stdlib only,
deterministic: the same recipe every run.
"""

import os

RECIPE = """Bleu-at-Home: Kitchen Perfume (100 g)

Oils - top: lemon 5 g, grapefruit 3 g, mint 2 g. Heart: ginger 4 g, grapefruit 2 g. Base: cedarwood 5 g, sandalwood 3 g, incense 1 g. Perfumer's alcohol 75 g. Total 100 g.

1. Weigh the oils into a clean dark-glass bottle. 2. Pour in the alcohol, cap and shake gently for 30 seconds. 3. Macerate 3 weeks in a cool, dark cupboard; shake every 2-3 days. 4. Decant into a small spray bottle and label it.

Store away from heat and sunlight; use within 6 months.

Patch test: dab one drop on your inner arm and wait 24 hours. If it reddens or itches, do not use it. Keep off broken skin and out of eyes.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
