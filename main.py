"""A tiny Python program that writes one funny line, the text a houseplant sends after a week without water, to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 160 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = "Day 7, no water: I've written my will (the cactus gets everything) and told the succulents you did this on purpose."


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
