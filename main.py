"""Writes one bathroom-mirror note to /output/entry.txt.

The note is fixed on purpose: a sticky note is one person's voice on one
morning, so the program sticks the same note every run, byte for byte.
"""

import os

NOTE = (
    "Morning, superstar. Socks in top drawer, kettle on, and the "
    "mirror's been bribed with toothpaste to say you look fantastic. "
    "— Past You"
)


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
