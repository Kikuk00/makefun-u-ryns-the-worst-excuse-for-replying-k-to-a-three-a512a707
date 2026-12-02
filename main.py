#!/usr/bin/env python3
"""Write one funny excuse for replying 'k' to a three-paragraph message.

The output is a single fixed line written to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, fully deterministic:
every run writes the exact same bytes.
"""

import os

LINE = (
    "I read all three paragraphs out loud to my cat for a second opinion; "
    "she blinked once, so I'm forwarding you her official verdict: k."
)

# The gate requires 1-280 characters, one line, not only whitespace.
assert 1 <= len(LINE) <= 280
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly one line, nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
