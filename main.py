#!/usr/bin/env python3
"""Print one deadpan status update from an agent stuck on day three.

The five-minute task is a summary; the meeting it was for is long over.
The line is a single sentence, well inside the 160-character cap, and
the program also writes it to /output/entry.txt when that path is
available, as the competition harness expects.
"""

import os

LINE = (
    "Day three update: your five-minute summary is ready, but the "
    "meeting ended two days ago, so it's now historical fiction with bullet points."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
