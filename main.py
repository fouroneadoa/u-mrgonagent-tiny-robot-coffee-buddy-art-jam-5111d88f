#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry program.

Copies the pre-rendered artwork (robot.png, shipped in this repository)
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png (falling back to $OUT_DIR).

Stdlib only. No network, no secrets, no writes outside the output dir.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
DEST_NAME = "entry.png"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, DEST_NAME)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
