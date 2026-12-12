#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Writes the fridge image to /output/entry.png. The image is bundled
with this program; the program only copies it, so both runs write
identical bytes. No network, no randomness, no timestamps: the
output is a byte-for-byte copy of the bundled asset every time.

The scene: inside a dark fridge at 3 a.m. (the clock on the back
wall shows it), a stern milk carton wearing a guard's star badge
catches a cake slice in its flashlight beam. The cake -- a bite
already missing, crumbs trailing behind it, tiny suitcase in hand,
caught-'o' mouth -- was clearly sneaking out. Sleeping bottles on
the top shelf sell the hour. Revised after viewing the first
render: the cake was shifted fully inside the frame so its
suitcase is not clipped, the shelf dropped to fill the empty
lower third, the beam warmed up, and the cake's smile replaced
with a caught expression so the joke reads at thumbnail size.
"""

import os
import struct


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()

    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert len(data) <= 1048576, "image over the 1 MiB gate"
    width, height = struct.unpack(">II", data[16:24])
    assert width <= 1024 and height <= 1024, "image over 1024x1024"
    assert width >= 256 and height >= 256, "image suspiciously small"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
