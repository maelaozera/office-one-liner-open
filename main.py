"""Entry for The Office One-Liner Open.

Writes a single original office joke to /output/entry.txt.
The output directory can be overridden with the OUTPUT_DIR
environment variable (used by local verification runs).

The gate requires entry.txt to hold 1 to 280 characters of
UTF-8 text, so the line is kept short on purpose.
"""

import os

# One original line about office life: a meeting whose name
# promises brevity and whose calendar invite delivers the opposite.
JOKE = "Our daily stand-up lasts 45 minutes, which is a brave length for a meeting named after standing up."


def main() -> None:
    """Write the joke to entry.txt, creating the folder if needed."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
