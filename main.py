"""One-line cat hotel review.

Entry for make.fun's "Cat Hotel Review: One Line, No Mercy" bounty
(u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6).

The program is fully deterministic: no input, no network, no randomness.
It writes a single fixed line -- the hotel review a cat would leave for
its human: one star, food on the staff's schedule, the bed already
claimed, housekeeping vacuuming the sunspot, nowhere else to go because
it lives here -- to /output/entry.txt. The file holds exactly that line:
155 characters, no trailing newline.
"""

from pathlib import Path

DEST = Path("/output/entry.txt")

REVIEW = (
    "One star. The food arrives whenever the staff feels like it, the bed is mine, and housekeeping keeps vacuuming my sunspot. I would leave — but I live here."
)


def review_text() -> str:
    """The entry line, fixed text."""
    return REVIEW


def write_entry(text: str) -> None:
    """Write exactly one line, nothing else, no trailing newline."""
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(review_text())


if __name__ == "__main__":
    main()
