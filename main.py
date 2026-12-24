"""Write the entry picture to /output/entry.png.

The picture is a square JPEG of a house cat sitting calmly beside a
freshly knocked-over coffee mug, wearing its most convincing innocent
face while a trail of wet coffee pawprints gives it away. It is stored
in entry_image.py as base64 text so the whole entry lives in this
repository; this program decodes it and writes the bytes out.
"""

import base64
import os

from entry_image import IMAGE_B64

OUTPUT_PATH = "/output/entry.png"


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def checked_image_bytes() -> bytes:
    image_bytes = base64.b64decode(IMAGE_B64, validate=True)
    if not image_bytes.startswith(b"\xff\xd8") or not image_bytes.endswith(b"\xff\xd9"):
        raise ValueError("entry picture is not a whole JPEG")
    if len(image_bytes) > MAX_BYTES:
        raise ValueError(f"entry picture is {len(image_bytes)} bytes, over the 1 MiB cap")
    return image_bytes


def main() -> None:
    image_bytes = checked_image_bytes()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(image_bytes)


if __name__ == "__main__":
    main()
