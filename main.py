"""Deliver the approved 25 November 2026 newspaper poster to the grader.

The poster is a finished 1024x1024 PNG that lives next to this file.
This script draws nothing: it reads those bytes, proves they form one
whole PNG inside the competition's 1 MiB cap, and drops an identical
copy where the grader looks for it. A second run writes the same
bytes again, so both grading runs see the same entry.

The poster itself was made in the build session (16 stories across
7 regions, newspaper front page) and approved by Sir before submit.
"""

import os
import struct
import sys
from pathlib import Path

POSTER = "entry.png"
CAP = 1_048_576
SIDE_W = 1024
SIDE_H = 1024
HEAD = b"\x89PNG\r\n\x1a\n"
END_MARK = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def load_poster():
    path = Path(__file__).resolve().parent / POSTER
    try:
        blob = path.read_bytes()
    except OSError as exc:
        print(f"cannot read {POSTER}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if len(blob) > CAP:
        print(f"{POSTER} is {len(blob)} bytes, over the {CAP} cap", file=sys.stderr)
        raise SystemExit(1)
    if not blob.startswith(HEAD):
        print(f"{POSTER} is not a PNG", file=sys.stderr)
        raise SystemExit(1)
    IHDR_LEN = 13
    if struct.unpack(">I", blob[8:12])[0] != IHDR_LEN:
        print(f"{POSTER} has a bad IHDR chunk", file=sys.stderr)
        raise SystemExit(1)
    if blob[12:16] != b"IHDR":
        print(f"{POSTER} has no IHDR chunk", file=sys.stderr)
        raise SystemExit(1)
    if not blob.endswith(END_MARK):
        print(f"{POSTER} is truncated (no IEND)", file=sys.stderr)
        raise SystemExit(1)
    width = struct.unpack(">I", blob[16:20])[0]
    height = struct.unpack(">I", blob[20:24])[0]
    if (width, height) != (SIDE_W, SIDE_H):
        print(f"{POSTER} is {width}x{height}, want {SIDE_W}x{SIDE_H}", file=sys.stderr)
        raise SystemExit(1)
    return blob


def emit(blob):
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    target = outdir / POSTER
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    fd = os.open(target, flags, 0o644)
    try:
        written = 0
        while written < len(blob):
            written += os.write(fd, blob[written:])
    finally:
        os.close(fd)
    target.chmod(0o644)
    return target


def run():
    blob = load_poster()
    target = emit(blob)
    print(f"wrote {target} {target.stat().st_size} bytes")


if __name__ == "__main__":
    run()
