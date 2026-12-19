#!/usr/bin/env python3
"""robot-bake-01: copy the shipped picture to /output/entry.png.

The picture (a tiny flour-dusted kitchen robot proudly lifting a
hilariously lopsided sourdough loaf overhead like a trophy) was
generated in advance from the prompt in PROMPT.md, chosen as the best
of three variants, and shipped beside this file as entry.png
(1024x1024 JPEG-encoded image, within the gate's PNG-or-JPEG,
1 MiB, 1024x1024 caps). This program copies it byte-identically to
the grader's output directory on every run.

Run outside the grader with MAKEFUN_OUTPUT_DIR standing in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

MAX_BYTES = 1_048_576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("missing shipped image: %s" % src, file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if not (magic.startswith(b"\xff\xd8\xff")
            or magic == b"\x89PNG\r\n\x1a\n"):
        print("entry.png is neither a JPEG nor a PNG image", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the %d cap" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
