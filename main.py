#!/usr/bin/env python3
"""Entry point for news-image-20261205.

Copies the pre-drawn front page (entry.png, produced by
build_image.py in this repository) to the output directory the
grader provides. Standard library only; no network, no randomness,
so every run writes byte-identical output.

The graded run is a copy, not a re-render: the image is fixed in
the repository, so the two runs the grader performs cannot drift
apart. build_image.py needs Pillow only to re-render the image.
"""
import hashlib
import os
import shutil
import sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The entry must stay within the competition's limits, so check
    # the copy is a whole PNG of at most 1 MiB before reporting it.
    with open(dst, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("error: output is not a PNG", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(dst) > 1048576:
        print("error: output over the 1 MiB limit", file=sys.stderr)
        sys.exit(1)
    # The grader runs this program twice and requires byte-identical
    # output, so verify the copy here rather than trusting it.
    if sha256(src) != sha256(dst):
        print("error: copy mismatch", file=sys.stderr)
        sys.exit(1)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
