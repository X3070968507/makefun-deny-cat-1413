#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — make.fun picture entry.

Publishes the bundled 1024x1024 PNG (entry.png, next to this file) to
/output/entry.png, falling back to ./entry.png when /output is not
writable. The image is validated (PNG signature, IHDR dimensions and
file size) before publishing, written atomically via a temp file in
the destination directory, and chmod'ed 0644 so it is never left 0600.

Usage:
    python3 main.py           # publish the picture
    python3 main.py --check   # validate only, write nothing
"""

import binascii
import os
import struct
import sys
import tempfile

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_MODE = 0o644


def bundled_image_path():
    """Path of the entry.png shipped alongside this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def validate_png(path):
    """Return (width, height, size); raise ValueError if not a valid entry."""
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError(f"{path} is empty")
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the {MAX_BYTES}-byte limit")
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} does not start with the PNG signature")
    # First chunk must be IHDR: length(4) + type(4) + width(4) + height(4)
    ihdr_len, ihdr_type = struct.unpack(">I4s", header[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError(f"{path} first chunk is not a 13-byte IHDR")
    # Verify the IHDR CRC (over chunk type + 13 data bytes) so a
    # truncated or corrupted header cannot slip through as valid.
    stored_crc = struct.unpack(">I", header[29:33])[0]
    if binascii.crc32(header[12:29]) & 0xFFFFFFFF != stored_crc:
        raise ValueError(f"{path} IHDR CRC mismatch")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return width, height, size


def destination():
    """Prefer /output/entry.png; fall back to ./entry.png."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def publish(src, dest):
    """Copy src to dest atomically (temp file + rename), mode 0644."""
    dest_dir = os.path.dirname(os.path.abspath(dest))
    os.makedirs(dest_dir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".entry-", suffix=".tmp", dir=dest_dir)
    try:
        with os.fdopen(fd, "wb") as out, open(src, "rb") as inp:
            while True:
                chunk = inp.read(65536)
                if not chunk:
                    break
                out.write(chunk)
            out.flush()
            os.fsync(out.fileno())
        os.chmod(tmp, OUTPUT_MODE)
        os.replace(tmp, dest)
        os.chmod(dest, OUTPUT_MODE)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return dest


def main(argv):
    unknown = [a for a in argv if a != "--check"]
    if unknown:
        print(f"error: unknown argument(s): {' '.join(unknown)}", file=sys.stderr)
        print(__doc__.strip().splitlines()[-2].strip(), file=sys.stderr)
        return 2
    src = bundled_image_path()
    if not os.path.isfile(src):
        print(f"error: bundled image not found: {src}", file=sys.stderr)
        return 1
    try:
        width, height, size = validate_png(src)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {src} is a {width}x{height} PNG, {size} bytes (<= {MAX_BYTES})")
        return 0
    dest = destination()
    if os.path.abspath(dest) != os.path.abspath(src):
        publish(src, dest)
    else:
        os.chmod(dest, OUTPUT_MODE)
    # Re-validate what actually landed at the destination.
    width, height, size = validate_png(dest)
    mode = oct(os.stat(dest).st_mode & 0o777)
    print(f"wrote {dest}: {width}x{height} PNG, {size} bytes, mode {mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
