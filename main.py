"""Writes one bathroom-mirror note to /output/entry.txt.

The note is fixed on purpose: a sticky note is one person's voice on one
morning, so the program sticks the same note every run, byte for byte.
"""

import os

NOTE = (
    "Morning! Good socks in the top drawer, kettle's on, and the "
    "mirror's been instructed to flatter you. — Past You"
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
