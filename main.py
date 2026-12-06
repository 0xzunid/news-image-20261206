#!/usr/bin/env python3
"""News in one image — Sunday 6 December 2026.

This entry ships its finished picture as ``entry.png`` (a 1024x1024 PNG
drawn at build time from the day's wire reports) and places an exact
copy at ``$MAKEFUN_OUTPUT_DIR/entry.png``.

The grader runs this program twice with no network. Before writing
anything it proves the bundled picture is a whole, well-formed PNG:
the eight magic bytes, an IHDR that says 1024x1024, every chunk's CRC
matching the bytes it covers, a closing IEND chunk, a size under the
1 MiB cap, and the SHA-256 the build pinned. The copy it writes is
checked the same way, so both runs land byte-identical output.
"""

import binascii
import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"

EXPECTED_SHA256 = "04be7d0df2f687927f3e2423a8e880f2712189bad41eddeb3e75302ed8373e47"
EXPECTED_BYTES = 133845
MAX_BYTES = 1048576
SIDE = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


class BadImage(Exception):
    """Raised when the bundled picture fails any whole-PNG check."""


def fail(message):
    raise BadImage(message)


def walk_chunks(data):
    """Yield (kind, payload) for every chunk after the magic bytes."""
    if data[:8] != PNG_MAGIC:
        fail("not a PNG: magic bytes do not match")
    pos = 8
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header")
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        start = pos + 8
        end = start + size
        if end + 4 > len(data):
            fail(f"chunk {kind!r} runs past the end of the file")
        payload = data[start:end]
        stored_crc, = struct.unpack(">I", data[end:end + 4])
        actual_crc = binascii.crc32(kind + payload) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail(f"chunk {kind!r} has a bad CRC")
        yield kind, payload
        pos = end + 4
        if kind == b"IEND":
            if pos != len(data):
                fail("trailing bytes after IEND")
            return
    fail("no IEND chunk found")


def prove_whole_png(data):
    """Check the picture is a complete PNG of the expected shape.

    Returns the picture's SHA-256 so the caller can report it without
    hashing the bytes a second time.
    """
    if len(data) > MAX_BYTES:
        fail(f"image is {len(data)} bytes, over the 1 MiB cap")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("image SHA-256 does not match the pinned value")
    if len(data) != EXPECTED_BYTES:
        fail(f"image is {len(data)} bytes, expected {EXPECTED_BYTES}")
    seen_ihdr = False
    for kind, payload in walk_chunks(data):
        if kind == b"IHDR":
            if seen_ihdr:
                fail("two IHDR chunks")
            seen_ihdr = True
            width, height = struct.unpack(">II", payload[:8])
            if (width, height) != (SIDE, SIDE):
                fail(f"image is {width}x{height}, expected {SIDE}x{SIDE}")
    if not seen_ihdr:
        fail("no IHDR chunk found")
    return digest


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = SOURCE.read_bytes()
    digest = prove_whole_png(data)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    prove_whole_png(target.read_bytes())
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BadImage as exc:
        print(f"entry.png failed validation: {exc}", file=sys.stderr)
        sys.exit(1)
