#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry.

Writes one complete fried rice recipe (XO Lap Cheong Fried Rice) to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no file reads outside this repository.

The entry text is assembled from named parts, joined in a fixed order
with a single space, so each section of the recipe is visible and
editable on its own. The assembled text is validated before it is
written: it must be 1-1000 characters, valid UTF-8, and not blank.
"""

import os
import sys

TITLE = "XO Lap Cheong Fried Rice."
RICE = "2 cups day-old jasmine rice."
SAUCE = "Sauce: 1 tbsp light soy, 1 tbsp XO sauce, 1 tsp oyster sauce, 1/2 tsp sesame oil."
PROTEIN = "Protein: 2 lap cheong sausages (80 g), sliced thin, plus 100 g diced char siu."
VEG = "Veg: 80 g peas and 1/2 diced bell pepper."
EGG = "Egg: 2."
AROMATICS = "Aromatics: 3 garlic cloves, 3 spring onions, 1 tsp grated ginger."
STEPS = (
    "1 High heat, 1 tbsp oil, lap cheong 1 min until its fat renders and edges curl. "
    "2 Garlic and ginger 30 sec, rice in, press flat 2 min, toss, 2 min more. "
    "3 Push aside, scramble eggs 40 sec, fold in. "
    "4 XO sauce and soy around the edge, toss 1 min, char siu, peas and pepper 1 min, "
    "spring onions last."
)
VARIATIONS = "Variations: swap char siu for 150 g prawns, or add 1 tsp chilli oil for heat."
TIPS = (
    "Tips: separate \u2014 cold rice and the rendered sausage fat coat the grains; "
    "smoky \u2014 let the rice sit still until the bottom crackles; "
    "never soggy \u2014 XO sauce is oily, so no extra oil after step 1, and serve immediately."
)

PARTS = (
    TITLE,
    RICE,
    SAUCE,
    PROTEIN,
    VEG,
    EGG,
    AROMATICS,
    STEPS,
    VARIATIONS,
    TIPS,
)

ENTRY = " ".join(PARTS)


def validate(text: str) -> bytes:
    """Return the entry as UTF-8 bytes, or fail with a clear message."""
    if not text.strip():
        sys.exit("error: entry is blank")
    if not 1 <= len(text) <= 1000:
        sys.exit(f"error: entry is {len(text)} characters, must be 1-1000")
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("error: entry is not valid UTF-8")


def main() -> None:
    data = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
