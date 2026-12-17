"""Save the burnt rice: a three-step kitchen rescue.

Writes exactly three numbered steps to /output/entry.txt for the
make.fun competition
u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.

The rescue works with what is already at hand: turn the heat off and
lift only the clean top layer out without stirring, let white bread
under a damp towel absorb the smoke, then fluff gently so the grains
stay separate instead of turning mushy.

Character count: 268 of 280 maximum, including the final newline.
Deterministic: the same bytes are written on every run.
"""

import os

ENTRY = (
    "1. Heat off, don't stir. Spoon top rice into a warm bowl; "
    "leave the scorched bottom inch behind.\n"
    "2. Lay white bread on top, cover with a damp towel "
    "5 minutes to absorb smoke; discard bread.\n"
    "3. Fluff gently with a fork, fold in butter or lemon "
    "if liked, serve at once.\n"
)


def main() -> None:
    """Write the entry text to /output/entry.txt (UTF-8, one trailing newline)."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
