#!/usr/bin/env python3
"""Copy the finished illustration to /output/entry.png.

The picture itself (entry.png, 960x960) ships in this repository; this
program only delivers it to the place the grader reads.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB ceiling


def check_source() -> None:
    """Refuse to ship anything the gate would reject outright."""
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(SOURCE, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("entry.png does not start with a PNG signature")


def main() -> None:
    check_source()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
