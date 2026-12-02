#!/usr/bin/env python3
"""Write the pitch for the 1 kg high-protein pizza to /output/entry.txt.

Deterministic: the same text is written on every run. Standard library only;
no network, no environment variables, no secrets, no git history and no file
outside this repository is read.
"""

from pathlib import Path

PITCH = (
    "Friday night, one kilo, one pan. Mix 200 g Greek yogurt with 270 g flour "
    "and a pinch of salt, knead ten minutes, stretch it thin while the oven "
    "hits 220\u00b0C. Spoon on 100 g tomato sauce, scatter 180 g mozzarella and "
    "250 g chicken breast in garlic and paprika. Bake 18 minutes till "
    "the crust crackles, the cheese browns and the chicken chars. That is "
    "165 g of protein in a 1 kg pizza, every gram counted, nothing diet about "
    "it. Cut it in eight, eat it hot, cheese stretching off each slice, watch "
    "it vanish by the opening scene. No shake, no sad salad, just "
    "pizza that happens to be a protein bomb."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
