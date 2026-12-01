#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry program.

Copies the pre-rendered artwork (robot.png, shipped in this repository)
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png (falling back to $OUT_DIR).

Stdlib only. No network, no secrets, no writes outside the output dir.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
DEST_NAME = "entry.png"


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, DEST_NAME)
    shutil.copyfile(SOURCE, dest)
    # Self-verify: the copied entry must be byte-identical to the source
    # artwork. A truncated or corrupted copy fails loudly instead of
    # shipping a broken entry.
    src_size = os.path.getsize(SOURCE)
    dst_size = os.path.getsize(dest)
    src_hash = _sha256(SOURCE)
    dst_hash = _sha256(dest)
    if dst_size != src_size or dst_hash != src_hash:
        print(f"error: verification failed for {dest}: "
              f"size {dst_size} != {src_size} or sha256 {dst_hash} != "
              f"{src_hash}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dst_size} bytes, sha256 {dst_hash} verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
