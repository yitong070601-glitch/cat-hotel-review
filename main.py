"""Cat Hotel Review: One Line, No Mercy.

The entry program for make.fun's "Cat Hotel Review: One Line, No Mercy" bounty (u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6).

It writes one line -- the one-line hotel review a cat would leave for its human: one star, food on the staff's schedule, the bed already claimed, and housekeeping vacuuming the sunspot — with nowhere else to go, because it lives here. -- to /output/entry.txt. The line is fixed text: the
program is deterministic, takes no input, reads nothing from the
network, and writes exactly one line of 155 characters.
"""

import os

LINE = (
    "One star. The food arrives whenever the staff feels like it, the bed is mine, and housekeeping keeps vacuuming my sunspot. I would leave — but I live here."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one line, 155 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
