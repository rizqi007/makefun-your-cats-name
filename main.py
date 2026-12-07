#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line — make.fun entry.

Writes a single line of plain text: a cat's name, and why it is called
that. Short and honest beats long and invented. The line is plain UTF-8
text, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "My cat is called Wifi, because the moment we brought him home he connected himself to every lap in the house and never logged off."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
