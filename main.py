"""Golden retriever innocence entry for make.fun.

One big hero dog in a perfect proud sit on top of the torn sofa
cushion, fluff leaking from both sides and a single feather on its
nose: the cover-up is the joke, wordless and readable at 300px.
Copies the bundled 1024x1024 entry.png (under 1 MiB) to
/output/entry.png, falling back to ./output/entry.png locally,
after checking the PNG header really is 1024x1024.
Standard library only.
"""

import os
import shutil
import struct


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    assert os.path.getsize(src) <= 1024 * 1024, os.path.getsize(src)
    with open(src, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    assert (width, height) == (1024, 1024), (width, height)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"{src} -> {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
