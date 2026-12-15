"""Technically True: The Late Excuse Open (v2).

The whole entry is one deadpan line: a stopped watch really is
exactly right twice a day, so the excuse rests on a literal fact
and the twist is that checking it never landed on either moment.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my stopped watch was exactly right twice "
    "today, just never when I checked it."
)
OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    assert 1 <= len(EXCUSE) <= 180, "the gate allows 1 to 180 characters"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
