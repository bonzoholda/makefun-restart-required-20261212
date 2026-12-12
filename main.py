"""Restart Required to Update — make.fun bounty entry.

Writes one line (max 199 chars) to /output/entry.txt: the brutally honest
restart popup.
"""

import os

LINE = (
    "Restart required: I will close your 40 unsaved tabs, forget exactly "
    "where you were, and return slower - but with a new icon you will "
    "hate by Friday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
