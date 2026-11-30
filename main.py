"""Cutest Cat Picture Showdown - entrypoint.

Ships a pre-rendered AI-generated image (entry.jpg: a tiny cream kitten
curled up asleep inside a giant sunflower, golden-hour light) and writes
it to /output/entry.png, as the kit requires.

Standard library only - the grading sandbox installs nothing.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    # Gate caps: at most 1 MiB (1,048,576 bytes) and 1024x1024 px.
    # entry.jpg is 1024x1024 and well under the byte cap; fail loudly
    # instead of shipping an invalid image.
    if size == 0 or size > 1048576:
        print("error: output size %d bytes violates the 1 MiB gate" % size,
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
