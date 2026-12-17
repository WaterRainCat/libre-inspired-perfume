#!/usr/bin/env python3
"""Write a short Libre-inspired DIY perfume recipe to OUTPUT_PATH.

Standard library only. The recipe is an original kitchen-table
interpretation based on publicly listed fragrance notes; it is not
the proprietary formula of any commercial perfume.
"""

import os
from pathlib import Path

RECIPE = """Libre-Inspired Kitchen Perfume (30 ml)

Weigh into a clean glass bottle, base first:
Base: white musk oil 0.50 g, vanilla absolute 0.45 g, cedarwood oil 0.35 g, benzoin resinoid 0.30 g (warm stand-in for ambergris).
Heart: orange blossom absolute 0.60 g, jasmine absolute 0.40 g.
Top: lavender oil 0.60 g (also bridges into the heart), mandarin oil 0.50 g, petitgrain oil 0.35 g, blackcurrant bud absolute 0.15 g.
Add perfumer's alcohol 25.80 g (30.00 g total).

Cap, shake 1 minute until clear. Macerate 2-4 weeks in a cool, dark cupboard, shaking daily in week one. If cloudy, chill overnight and coffee-filter into a spray bottle.

Safety: patch-test one drop on the inner elbow; wait 24 hours before wearing and stop if irritated. Avoid eyes and flames.
"""


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if not 1 <= len(written) <= 800:
        raise ValueError(
            f"Recipe must be 1-800 characters, got {len(written)}"
        )
    if written != RECIPE:
        raise ValueError("Read-back does not match the recipe text")
    print(f"Wrote {len(written)} characters to {output_path}")


if __name__ == "__main__":
    main()
