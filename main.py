"""Writes one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, love: the mirror was about to roast your bedhead, "
    "so I stuck this note over its mouth. You're still my favorite view."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(NOTE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(NOTE)


if __name__ == "__main__":
    main()
