#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in the washing machine's voice to
/output/entry.txt. Stdlib only, deterministic, no network, no clock.
"""

import os

LINE = (
    "I gave your jeans forty minutes of spin and they paid me one coin, "
    "a receipt for a dinner you called 'just friends', and a single sock. "
    "I kept the sock. I kept the receipt too."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # Gate (kit rules): UTF-8 text of 1 to 280 characters, not only whitespace.
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    # Write via a staging file, then verify the delivered bytes by reading back.
    staging = path + ".tmp"
    with open(staging, "wb") as f:
        f.write(data)
    os.replace(staging, path)
    with open(path, "rb") as f:
        delivered = f.read()
    assert delivered == data, "delivered bytes differ from the entry"
    print(f"wrote {len(delivered)} bytes to {path} (verified)")


if __name__ == "__main__":
    main()
