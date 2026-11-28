"""Copy the committed news image to the grader's output directory.

This entry is one image summing up the world news of Saturday
28 November 2026. The image itself ships in this repository as
``entry.png``; this program only places those exact bytes where the
grader looks for them. Copying a committed asset is deterministic by
construction: the same input bytes always produce the same output
bytes, with no network, no randomness, no time dependence and no
timestamps anywhere in the process.
"""

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
ASSET_NAME = "entry.png"
TEMP_NAME = ".entry.png.tmp"


def validate_asset(data):
    """Check the asset bytes and return its (width, height) in pixels.

    Raises ValueError with a plain message when the bytes are not a
    usable PNG within the competition limits.
    """
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset is not a PNG file (bad signature)")
    if len(data) > MAX_BYTES:
        raise ValueError(
            "asset is %d bytes, over the 1048576-byte limit" % len(data)
        )
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("asset has no PNG IHDR chunk")
    (ihdr_length,) = struct.unpack(">I", data[8:12])
    if ihdr_length != 13:
        raise ValueError(
            "asset IHDR chunk declares length %d, not 13" % ihdr_length
        )
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError("asset has a zero dimension (%dx%d)" % (width, height))
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            "asset is %dx%d pixels, over the 1024x1024 limit"
            % (width, height)
        )
    return width, height


def fail(message):
    """Print a clean error and exit 1; never an uncaught traceback."""
    print("error: %s" % message, file=sys.stderr)
    raise SystemExit(1)


def main():
    script_dir = Path(__file__).resolve().parent
    asset_path = script_dir / ASSET_NAME
    try:
        data = asset_path.read_bytes()
    except FileNotFoundError:
        fail("asset %s is missing" % ASSET_NAME)
    except OSError as exc:
        fail("cannot read asset %s: %s" % (ASSET_NAME, exc))

    try:
        validate_asset(data)
    except ValueError as exc:
        fail(str(exc))

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination = output_dir / ASSET_NAME
    temp_path = output_dir / TEMP_NAME
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %s: %s" % (output_dir, exc))

    try:
        temp_path.write_bytes(data)
        os.replace(temp_path, destination)
    except OSError as exc:
        try:
            temp_path.unlink(missing_ok=True)
        except OSError:
            pass
        fail("cannot write %s: %s" % (destination, exc))

    try:
        written = destination.read_bytes()
    except OSError as exc:
        fail("cannot read back %s: %s" % (destination, exc))
    if written != data:
        fail("verification failed: %s differs from the asset" % destination)

    print("wrote %s (%d bytes)" % (destination, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
