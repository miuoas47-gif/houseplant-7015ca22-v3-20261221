#!/usr/bin/env python3
"""Write one resigned line from a houseplant to entry.txt.

The grader runs this file with no arguments. It writes the single line
to entry.txt inside MAKEFUN_OUTPUT_DIR when that variable is set, and
to the current directory otherwise, then prints the line as well.
"""

import os
from pathlib import Path

# The joke escalates through everything the plant has endured, then
# lands on envy of the one houseplant that never needs anything.
LINE = (
    "I've survived three moves, two cats, and your 'plant parent' era; "
    "the plastic fern had the right idea."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
