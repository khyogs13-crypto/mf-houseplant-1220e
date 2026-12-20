"""One line from a houseplant that has given up.

The plastic fern gets the Sunday watering and the apology.
The real plant beside it gets a compliment about needing nothing.
"""

from pathlib import Path

LINE = (
    "For 41 days, Maya has watered the plastic fern every Sunday "
    "and apologized to it. I sit beside it, dry. "
    "Low-maintenance, she says."
)

LIMIT = 160


def write_entry() -> Path:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry())
    print(LINE)
