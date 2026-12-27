#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png for the Penguin lighthouse competition."""

import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST = "/output/entry.png"
LOCAL_DEST = "output/entry.png"


def validate_png(path: str) -> None:
    """Validate that a file has PNG magic bytes."""
    with open(path, "rb") as f:
        magic = f.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path!r} is not a valid PNG file (bad magic).")
    print(f"  PNG magic bytes verified — {path}")


def ensure_output_dir(dest: str) -> None:
    """Create output directory if it doesn't exist."""
    dir_path = os.path.dirname(dest)
    os.makedirs(dir_path, exist_ok=True)


def copy_entry() -> int:
    """Copy entry.png to the output path; fall back to ./output if /output is unwritable."""
    if not os.path.exists(SRC):
        raise FileNotFoundError(f"Source file not found: {SRC}")

    validate_png(SRC)

    for dest in (DEST, LOCAL_DEST):
        try:
            ensure_output_dir(dest)
            shutil.copy2(SRC, dest)
            size = os.path.getsize(dest)
            print(f"Copied to {dest} ({size:,} bytes)")
            return size
        except PermissionError as e:
            print(f"  Permission denied for {dest}: {e}", file=sys.stderr)
    raise RuntimeError("Could not write to any output path")


if __name__ == "__main__":
    size = copy_entry()
    print(f"Done — {size:,} bytes copied.")
