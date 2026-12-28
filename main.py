#!/usr/bin/env python3
"""Write the make.fun entry for "One Polite Rule for the Office Microwave".

Writes ENTRY_TEXT to /output/entry.txt. If /output cannot be created or
written (e.g. on a local machine), falls back to output/entry.txt next to
this script, regardless of the current working directory.
"""

from pathlib import Path

# The exact entry, character for character (137 chars, ASCII). It is written
# with no trailing newline, so the file holds exactly these characters.
ENTRY_TEXT = "Please cover your soup: last Tuesday's tomato still freckles the ceiling in 14 places, and we have lovingly named the biggest one Gerald."

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path(__file__).resolve().parent / "output" / "entry.txt"


def write_entry(path: Path) -> None:
    assert 1 <= len(ENTRY_TEXT) <= 160 and ENTRY_TEXT.strip(), "entry fails gate"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


def main() -> None:
    try:
        write_entry(PRIMARY)
        print(f"wrote {PRIMARY}")
    except OSError:
        write_entry(FALLBACK)
        print(f"wrote {FALLBACK}")


if __name__ == "__main__":
    main()
