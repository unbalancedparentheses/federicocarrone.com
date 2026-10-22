#!/usr/bin/env python3
"""Give every raster <img> in the built site its width and height.

Images that go through templates/macros/image.html already carry their size.
Images written in Markdown do not, because Zola renders them as a bare
<img src alt>, so the browser cannot reserve their box and the page jumps as
they load. This runs after `zola build` and reads each file's header from
public/ to fill the attributes in. The Markdown stays as written.

SVGs are skipped: their size comes from CSS.

Usage:
  python3 scripts/add_image_dimensions.py [public_dir]
"""

import pathlib
import re
import struct
import sys
from urllib.parse import unquote

IMG = re.compile(r"<img\b[^>]*>", re.I)
SRC = re.compile(r'\bsrc="([^"]+)"')


def size_of(path):
    """(width, height) from a PNG, JPEG, GIF or WebP header, or None."""
    with open(path, "rb") as f:
        head = f.read(64 * 1024)
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return struct.unpack(">II", head[16:24])
    if head[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", head[6:10])
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        chunk = head[12:16]
        if chunk == b"VP8 ":
            w, h = struct.unpack("<HH", head[26:30])
            return w & 0x3FFF, h & 0x3FFF
        if chunk == b"VP8L":
            b = head[21:25]
            w = 1 + (((b[1] & 0x3F) << 8) | b[0])
            h = 1 + (((b[3] & 0x0F) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
            return w, h
        if chunk == b"VP8X":
            w = 1 + int.from_bytes(head[24:27], "little")
            h = 1 + int.from_bytes(head[27:30], "little")
            return w, h
        return None
    if head[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(head):
            if head[i] != 0xFF:
                i += 1
                continue
            marker = head[i + 1]
            length = struct.unpack(">H", head[i + 2:i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", head[i + 5:i + 9])
                return w, h
            i += 2 + length
    return None


def resolve(public, page, src):
    src = unquote(src.replace("&#x2F;", "/").split("?")[0].split("#")[0])
    if src.startswith(("http://", "https://", "//", "data:")):
        return None
    if src.startswith("/"):
        return public / src.lstrip("/")
    return page.parent / src


def main():
    public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    cache, added, missing = {}, 0, set()
    for page in public.rglob("*.html"):
        text = page.read_text(encoding="utf-8")

        def fill(m):
            nonlocal added
            tag = m.group(0)
            if re.search(r"\bwidth=", tag):
                return tag
            src = SRC.search(tag)
            if not src:
                return tag
            path = resolve(public, page, src.group(1))
            if path is None or path.suffix.lower() == ".svg":
                return tag
            if path not in cache:
                cache[path] = size_of(path) if path.is_file() else None
            dims = cache[path]
            if not dims:
                missing.add(src.group(1))
                return tag
            added += 1
            return tag[:4] + f' width="{dims[0]}" height="{dims[1]}"' + tag[4:]

        new = IMG.sub(fill, text)
        if new != text:
            page.write_text(new, encoding="utf-8")
    print(f"add_image_dimensions: sized {added} images")
    for src in sorted(missing):
        print(f"  could not size {src}")


if __name__ == "__main__":
    main()
