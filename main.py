#!/usr/bin/env python3
"""Write the one-line entry for make.fun's song-on-repeat bounty."""

import os

LINE = (
    "'Dreams' by Fleetwood Mac — on night buses I keep rewinding to "
    "Stevie's tired 'thunder only happens when it's raining,' advice "
    "I have almost taken for three years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
