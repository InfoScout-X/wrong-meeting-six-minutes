"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Believable, specific, no alarm/traffic clichés.
Gate: /output/entry.txt, UTF-8, 1-120 characters, not only whitespace.
Revised: kept the six-minute wrong-meeting detail, cut everything else.
"""

import os

TEXT = (
    "Sorry, I joined at 9:00, muted, camera off, and confidently "
    "presented to the wrong meeting for six minutes."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
