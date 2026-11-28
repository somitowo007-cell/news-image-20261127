#!/usr/bin/env python3
"""Entry point for the 27 November 2026 news-image bounty.

The front-page artwork ships beside this script as a base64 blob named
image.b64. Running the script materialises the PNG at /output/entry.png
so the grader can pick it up. The decode is a pure function of the blob:
every run emits byte-identical output.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLOB_NAME = "image.b64"
TARGET = "/output/entry.png"


def load_blob():
    path = os.path.join(HERE, BLOB_NAME)
    with open(path, "r", encoding="ascii") as handle:
        return handle.read().strip()


def main():
    # Decode the blob and write the PNG bytes out unchanged.
    encoded = load_blob()
    png_bytes = base64.b64decode(encoded)
    if not png_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.stderr.write("decoded payload is not a PNG\n")
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as out:
        out.write(png_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
