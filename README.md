# Clearly Not Me

One square picture of a house cat sitting calmly beside a freshly
knocked-over coffee mug, acting completely innocent, while a trail of
wet coffee pawprints leads straight to it.

Run `python3 main.py` and it writes the picture to `/output/entry.png`.
The picture itself is stored in `entry_image.py` as base64-encoded JPEG
bytes; `main.py` checks it is a whole JPEG under 1 MiB before writing.
