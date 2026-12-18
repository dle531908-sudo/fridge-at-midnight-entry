"""make.fun entry for One Line: The Fridge at Midnight.

Writes one original midnight-fridge sentence to entry.txt on every run.
"""

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight makes you the main character for as long as the light is on; "
    "then the door closes and you're just a person eating handfuls of shredded cheese in the dark."
)
OUTPUT_FILE = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the grader's output directory, or ./output when run by hand."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (destination / OUTPUT_FILE).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
