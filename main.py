#!/usr/bin/env python3
"""Night Shift Operator: retro-futuristic mission patch.

Copies the bundled patch artwork (asset.png, beside this file) to
entry.png in the output directory. Deterministic, offline, and
standard-library only: the same bytes come out on every run.
"""

import os
import shutil
import sys


def output_dir() -> str:
    """Where entry.png goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def asset_path() -> str:
    """The artwork, resolved relative to this file, not the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def main() -> int:
    source = asset_path()
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    # Fail loudly rather than emit something the gate would refuse:
    # the artwork must be a PNG within the 1 MiB cap.
    with open(source, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print(f"artwork is not a PNG: {source}", file=sys.stderr)
        return 1
    if os.path.getsize(source) > 1_048_576:
        print(f"artwork exceeds 1 MiB: {source}", file=sys.stderr)
        return 1

    destination_dir = output_dir()
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, "entry.png")

    # Byte-for-byte copy so the graded image is exactly the artwork.
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
