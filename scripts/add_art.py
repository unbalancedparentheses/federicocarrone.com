#!/usr/bin/env python3
"""Add a piece to the Art page: download the image, convert it to WebP, and
print the data/art.toml entry to paste under the right [[sections]].

Two ways in:

  python3 scripts/add_art.py --card "Force of Will" [--set all]
      A Magic card, looked up on Scryfall: the full card at Scryfall's best
      quality (745x1040 PNG), artist, year, set and the card's Scryfall page
      are filled in for you.

  python3 scripts/add_art.py --url https://example.com/painting.jpg --id my-slug
      Any image URL. You fill in title, artist, year and source by hand.

Images go to static/images/art/<id>.webp (cwebp -q 92, longest side capped
at 2000px). Nothing is written to data/art.toml: paste the snippet yourself,
so the order and the notes stay yours.
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "images" / "art"
UA = {"User-Agent": "federicocarrone.com-art/1.0", "Accept": "application/json"}


def slugify(text: str) -> str:
    # Juzám -> juzam, Yawgmoth's -> yawgmoths: fold accents, drop apostrophes.
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def fetch(url: str, headers=None) -> bytes:
    req = urllib.request.Request(url, headers=headers or {"User-Agent": UA["User-Agent"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def to_webp(data: bytes, dest: pathlib.Path) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".img") as tmp:
        tmp.write(data)
        tmp.flush()
        subprocess.run(
            ["cwebp", "-quiet", "-q", "92", "-resize", "0", "0", tmp.name, "-o", str(dest)],
            check=True,
        )
        # Cap the longest side at 2000px; cwebp -resize needs explicit sizes.
        info = subprocess.run(["webpinfo", str(dest)], capture_output=True, text=True).stdout
        m = re.search(r"Width: (\d+)\s+Height: (\d+)", info)
        if m:
            w, h = int(m.group(1)), int(m.group(2))
            if max(w, h) > 2000:
                size = ["2000", "0"] if w >= h else ["0", "2000"]
                subprocess.run(
                    ["cwebp", "-quiet", "-q", "92", "-resize", *size, tmp.name, "-o", str(dest)],
                    check=True,
                )


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def snippet(fields: dict) -> str:
    lines = ["[[sections.items]]"]
    for key in ("id", "title", "artist", "artist_url", "year", "source", "source_es", "image", "url",
                "description", "description_es"):
        if key in fields:
            lines.append(f"{key} = {toml_str(str(fields[key]))}")
    return "\n".join(lines)


def from_card(name: str, set_code: str | None) -> dict:
    q = {"exact": name}
    if set_code:
        q["set"] = set_code
    card = json.loads(fetch("https://api.scryfall.com/cards/named?" + urllib.parse.urlencode(q), UA))
    faces = card.get("card_faces") or [card]
    images = card.get("image_uris") or faces[0].get("image_uris", {})
    art = images.get("png") or images.get("large")
    if not art:
        sys.exit(f"Scryfall has no image for {name!r}")
    slug = slugify(f"{card['name']}-{card['set']}")
    dest = OUT / f"{slug}.webp"
    to_webp(fetch(art), dest)
    return {
        "id": slug,
        "title": card["name"],
        "artist": card.get("artist", ""),
        "artist_url": "https://mtg.wtf/artist/" + re.sub(r"[^a-z0-9]+", "_", card.get("artist", "").lower()).strip("_"),
        "year": card.get("released_at", "")[:4],
        "source": f"Magic: The Gathering, {card['set_name']}",
        "source_es": f"Magic: The Gathering, {card['set_name']}",
        "image": f"/images/art/{dest.name}",
        "url": card.get("scryfall_uri", "").split("?")[0],
        "description": "",
        "description_es": "",
    }


def from_url(url: str, slug: str) -> dict:
    dest = OUT / f"{slugify(slug)}.webp"
    to_webp(fetch(url), dest)
    return {
        "id": slugify(slug),
        "title": "",
        "artist": "",
        "year": "",
        "source": "",
        "source_es": "",
        "image": f"/images/art/{dest.name}",
        "url": "",
        "description": "",
        "description_es": "",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--card", help="Magic card name, looked up on Scryfall")
    ap.add_argument("--set", help="Scryfall set code for a specific printing, e.g. all (Alliances)")
    ap.add_argument("--url", help="any image URL")
    ap.add_argument("--id", help="slug for --url images (becomes the anchor and file name)")
    a = ap.parse_args()
    if a.card:
        fields = from_card(a.card, a.set)
    elif a.url and a.id:
        fields = from_url(a.url, a.id)
    else:
        ap.error("give --card NAME, or --url URL --id SLUG")
    print(f"Saved {fields['image']}. Paste under its [[sections]] in data/art.toml"
          " (newest first), and write the description if you want one:\n")
    print(snippet(fields))
    return 0


if __name__ == "__main__":
    sys.exit(main())
