"""One Polite Rule for the Office Microwave.

Writes exactly one line to /output/entry.txt. Deterministic: the same
bytes on every run, no randomness, no network, no input.
"""

import os

LINE = (
    "Please cover your soup: last Tuesday's tomato still freckles the "
    "ceiling in 14 places, and we have lovingly named the biggest one "
    "Gerald."
)


def main() -> None:
    # Gate audit: one line, 1-160 characters, no trailing line end.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
