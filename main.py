"""Write one funny line to /output/entry.txt.

The line is the text message a houseplant sends its owner after a week
without water. The competition gate reads /output/entry.txt and requires
UTF-8 text of 1 to 160 characters, so the line is checked against that
cap, and against stray padding, before anything is written.
"""

import os

TEXT = (
    "Day 7, no water: I've written my will (the cactus gets everything) "
    "and told the succulents you did this on purpose."
)


def validate(text: str) -> str:
    """Return text unchanged if it fits the gate, else raise."""
    assert text == text.strip(), "entry must carry no padding"
    # One line only: a stray newline would break the one-line premise.
    assert "\n" not in text and "\r" not in text and "\t" not in text
    assert 1 <= len(text) <= 160, len(text)
    return text


def main() -> None:
    # The grader may run this in a bare sandbox, so create /output first
    # rather than assuming some earlier step already made it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(TEXT))


if __name__ == "__main__":
    main()
