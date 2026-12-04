"""A small script that stores a doomsday prediction with a very precise time.

The joke sets the end of the world for next Tuesday, right after lunch,
and blames it on the last person who understands how anything works
walking out the door. The script writes that one sentence to a text file
for submission. At least the apocalypse is scheduled politely, after
lunch, with a handover note.
"""

import os

LINE = "The world will end next Tuesday, right after lunch, when the last person who knows how anything works finally retires and leaves a sticky note saying ‘good luck, it’s all held together with hope.’"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Save the doomsday one-liner to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
