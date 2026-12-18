"""Entry for make.fun's One Line: The Fridge at Midnight bounty.

Writes one original sentence about opening the fridge at midnight to entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Opening the fridge at midnight makes you the main character for as long as the light is on; "
    "then the door closes and you're just a person eating handfuls of shredded cheese in the dark."
)

OUTPUT_NAME = "entry.txt"


def output_dir() -> Path:
    """Use the grader's output directory, with a local fallback for manual runs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/bot").is_dir() or Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / OUTPUT_NAME).write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
