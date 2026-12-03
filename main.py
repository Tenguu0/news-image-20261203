#!/usr/bin/env python3
"""Ship the finished front page for news-image-20261203.

The entry image is drawn once, by build_page.py (variant B, the
map-lead composition that won the three-variant simulation), and
held in this repository as entry.png. This program only carries
that file to the directory the grader names, so the output is
byte-identical on every run: no network, no clock, no randomness,
nothing drawn here.

Before copying, the source image is validated: it must be a real
PNG (magic bytes), at most 1 MiB, and at most 1024x1024 pixels,
decoded from the IHDR header with the standard library only.
A failed check exits non-zero and writes nothing.
"""
import sys
from os import environ
from pathlib import Path
from shutil import copyfile
from struct import unpack

IMAGE_NAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def validate_png(source: Path) -> str | None:
    """Return an error message if source is not a valid entry image."""
    try:
        data = source.read_bytes()
    except OSError as exc:
        return "cannot read entry image %s: %s" % (source, exc)
    if len(data) < 24:
        return "entry image too short to be a PNG: %d bytes" % len(data)
    if data[:8] != PNG_MAGIC:
        return "entry image is not a PNG (bad magic bytes)"
    if data[12:16] != b"IHDR":
        return "entry image has no IHDR chunk"
    if len(data) > MAX_BYTES:
        return "entry image too large: %d bytes (max %d)" % (
            len(data), MAX_BYTES)
    width, height = unpack(">II", data[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        return "entry image too large: %dx%d (max %dx%d)" % (
            width, height, MAX_WIDTH, MAX_HEIGHT)
    return None


def ship() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print("missing entry image next to main.py: %s" % source)
        return 2
    error = validate_png(source)
    if error is not None:
        print("invalid entry image: %s" % error, file=sys.stderr)
        return 3
    target_dir = Path(environ.get(OUTPUT_ENV, "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / IMAGE_NAME
    copyfile(source, destination)
    print("wrote %s (%d bytes)" % (destination,
                                   destination.stat().st_size))
    return 0


raise SystemExit(ship())
