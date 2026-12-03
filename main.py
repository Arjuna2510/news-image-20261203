#!/usr/bin/env python3
"""news-image-20261203 entry: copy the composed front page to /output.

The image is built at authoring time by compose.py (PIL layout over four
original generated panels) and shipped in this repository as entry.png.
This program does no network and no drawing: it copies those exact bytes
to the output path, so two runs are byte-identical.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
