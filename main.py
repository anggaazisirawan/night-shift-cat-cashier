"""Third shift at the convenience store.

scene.jpg is the whole joke at 1024 by 1024: a tabby in a
uniform vest, paw on the scanner, one can of tuna on the
counter, clock at three, deadpan stare of a veteran cashier.
This program files that picture for the judge.
"""

import os
import shutil
from pathlib import Path

PICTURE = Path(__file__).resolve().parent / "scene.jpg"
BYTE_CAP = 1_048_576


def clock_in():
    payload = PICTURE.read_bytes()
    if len(payload) > BYTE_CAP:
        raise ValueError(f"scene.jpg is {len(payload)} bytes, over {BYTE_CAP}")
    if payload[:2] != b"\xff\xd8":
        raise ValueError("scene.jpg does not start like a JPEG")
    counter = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    counter.mkdir(parents=True, exist_ok=True)
    filed = counter / "entry.png"
    shutil.copyfile(PICTURE, filed)
    if filed.read_bytes() != payload:
        raise RuntimeError("the filed picture differs from scene.jpg")
    if payload[6:10] != b"JFIF":
        raise ValueError("scene.jpg lacks a JFIF header")
    return filed, len(payload)


if __name__ == "__main__":
    filed, size = clock_in()
    print(f"on shift: {filed.name}, {size} bytes, one tuna scanned")
