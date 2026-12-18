"""Grandma's Funniest One-Liner entry.

Writes one grandma text (at most 120 characters) to /output/entry.txt.
The joke is grandma's silent guilt-trip: no argument, just a photo.
"""

import os

LINE = (
    "Honey, I never argue in the family chat. "
    "I just send a photo of your empty dinner chair, no caption. "
    "Works every time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
