"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse (<= 280 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry — I read all three paragraphs in the grocery checkout line, "
    "started crying by the frozen peas, and 'k' was all I could send "
    "without making the cashier my therapist."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
