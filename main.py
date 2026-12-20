#!/usr/bin/env python3
"""Write the entry image: a reindeer caught napping in its half-on harness.

Deterministic: the JPEG bytes are stored as base64 split across
data0.txt..data5.txt beside this file (kept small for web upload),
joined in order, decoded, and written verbatim to
$MAKEFUN_OUTPUT_DIR/entry.jpg (default /output/entry.jpg).
"""
import base64
import os

DATA_FILES = [f"data{i}.txt" for i in range(6)]


def load_image() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    parts = []
    for name in DATA_FILES:
        with open(os.path.join(here, name), "r", encoding="ascii") as fh:
            parts.append(fh.read())
    return base64.b64decode("".join(parts))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = load_image()
    # Guard: joined bytes must be a complete JPEG (SOI + EOI markers).
    assert data[:2] == b"\xff\xd8", "joined image is not a JPEG"
    assert data[-2:] == b"\xff\xd9", "joined JPEG is truncated"
    out_path = os.path.join(out_dir, "entry.jpg")
    with open(out_path, "wb") as fh:
        fh.write(data)
    # Read back and confirm the file on disk matches the joined bytes.
    with open(out_path, "rb") as fh:
        assert fh.read() == data, "written entry.jpg does not match source"


if __name__ == "__main__":
    main()
