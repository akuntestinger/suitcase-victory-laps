"""One Line From Your Suitcase After the Trip.

The suitcase speaks in first person, like it kept a small travel diary
from the baggage carousel. It did three victory laps while its owner
checked a phone, then got yanked off by the one handle that was never
meant for lifting. The joke lands because the handle complaint is oddly
specific, and the owner is the villain of the whole tiny story.

Gate format: exactly one line of 1-160 characters, written as UTF-8
text to entry.txt with a single trailing newline.
"""

import os

LINE = (
    "I did three victory laps on the carousel while you checked your phone, "
    "then you yanked me off by the one handle that was never meant for lifting."
)
MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def output_dir():
    """Return the gate output directory, honoring MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Assert the line fits the one-line, 1-160 character gate."""
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-160 characters"


def write_entry():
    """Validate the line and write it to entry.txt, returning the path."""
    validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    path = write_entry()
    print(f"Wrote {len(LINE)}-character entry to {path}")


if __name__ == "__main__":
    main()
