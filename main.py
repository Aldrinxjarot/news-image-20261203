#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

The repository holds one finished picture of the day's news, entry.png,
drawn by make_image.py at build time. This program's whole job is to
deliver those exact bytes to the grader: it copies entry.png from the
repository root into the output directory as entry.png.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable when it is set, and falls back to /output, which is where the
harness mounts the writable output volume. The copy is a plain byte
copy, so running the program twice writes identical bytes.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def source_path():
    """Absolute path of the image stored beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, IMAGE_NAME)


def output_path():
    """Where the finished image must land."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, IMAGE_NAME)


def main():
    src = source_path()
    dst = output_path()
    if not os.path.isfile(src):
        print("entry image missing from repository: " + src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
