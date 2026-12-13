"""
Funniest one-line review of being human.

The review frames being human as a device with great
graphics, awful battery, eye leaks, and no respawns.
"""

from pathlib import Path

ENTRY = (
    "Great graphics, terrible battery: eight hours charging "
    "nightly, leaks from the eyes at sad scenes, zero save "
    "points or respawns. ★★★☆☆"
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the human review as one line to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
