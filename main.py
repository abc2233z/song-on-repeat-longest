#!/usr/bin/env python3
"""Write the one-line entry for make.fun's song-on-repeat bounty."""

import os

LINE = (
    "'Dreams' by Fleetwood Mac — on night buses I keep rewinding to "
    "Stevie's tired 'thunder only happens when it's raining,' advice "
    "I have almost taken for three years."
)


def validate_entry(line: str) -> None:
    """Fail fast if the entry ever stops satisfying the bounty format."""
    assert line.strip(), "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be between 1 and 200 characters"


def main() -> None:
    validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
