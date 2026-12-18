#!/usr/bin/env python3
"""Write the one-line late-to-work excuse entry to entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my toddler hid my shoe, demanded crackers "
    "as ransom, then still charged me a second breakfast for "
    "releasing the hostage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
