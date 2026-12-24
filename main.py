"""Write the entry picture to /output/entry.png.

The picture is a square JPEG of a house cat sitting calmly beside a
freshly knocked-over coffee mug, wearing its most convincing innocent
face while a trail of wet coffee pawprints gives it away. It ships in
this repository as entry.jpg; this program copies its bytes into place.
"""

import os

SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def checked_picture() -> bytes:
    with open(SOURCE_PATH, "rb") as handle:
        picture = handle.read()
    if not picture.startswith(b"\xff\xd8") or not picture.endswith(b"\xff\xd9"):
        raise ValueError("entry picture is not a whole JPEG")
    if len(picture) > MAX_BYTES:
        raise ValueError(f"entry picture is {len(picture)} bytes, over the 1 MiB cap")
    return picture


def main() -> None:
    picture = checked_picture()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(picture)


if __name__ == "__main__":
    main()
