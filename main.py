#!/usr/bin/env python3
"""Write the locked one-line suitcase entry to entry.txt."""

import os

LINE = "I did three victory laps on the carousel while you checked your phone, then you yanked me off by the one handle that was never meant for lifting."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
