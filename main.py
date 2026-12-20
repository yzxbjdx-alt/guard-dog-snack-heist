"""Guard dog snack heist entry for make.fun.

Wordless comedy image: a proud guard dog in a tilted cap holds
the cookie jar open for a masked raccoon stuffing a sack with
cookies and cheese. The picture is embedded as base64 data in
image_data.py; this program decodes it to /output/entry.png.
"""

import base64
from pathlib import Path

from image_data import IMAGE_B64

OUTPUT_PATH = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MIN_BYTES = 100_000


def validate(data: bytes) -> None:
    """Fail loudly if the embedded picture is not a whole PNG."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("embedded image is not a PNG")
    if len(data) < MIN_BYTES:
        raise ValueError(f"image is only {len(data)} bytes, looks truncated")
    if b"IEND" not in data[-64:]:
        raise ValueError("PNG has no IEND trailer, file is incomplete")


def main() -> None:
    data = base64.b64decode(IMAGE_B64)
    validate(data)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
