"""The Cat Clearly Did Not Knock Over That Mug entry.

Writes one original funny sentence (at most 140 characters), spoken by a
cat denying it knocked over the mug, to /output/entry.txt.
"""

import os

LINE = (
    "I did not knock over the mug. It jumped. "
    "Any paw prints are circumstantial, and my lawyer is asleep on your keyboard."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
