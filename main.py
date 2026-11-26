"""The Internet in One Word.

One word for the whole internet: doomscrolling.

It is the internet's signature act - an endless feed you never asked
to finish, doom and all, scrolled one more thumb-flick at a time.
Funny on its own, true of the whole internet rather than one app,
and short enough to land in a single beat.

The program writes exactly that one word to /output/entry.txt:
UTF-8, 13 characters, no trailing newline, world-readable.
"""

import os
from pathlib import Path

WORD = "doomscrolling"


def validate(word: str) -> str:
    """The sealed gate accepts UTF-8 text of 1 to 30 characters that is
    not only whitespace, and the judge only rates a single word."""
    text = word.strip()
    if not (1 <= len(text) <= 30):
        raise ValueError(f"entry must be 1-30 characters, got {len(text)}")
    if len(text.split()) != 1:
        raise ValueError("entry must be a single word")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(validate(WORD), encoding="utf-8", newline="")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
