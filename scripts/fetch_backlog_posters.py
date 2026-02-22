#!/usr/bin/env python3
"""Fetch posters/covers for backlog items (TMDB for movies/series, Open Library for books)"""

import urllib.request
import os

DEST_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "images", "backlog")
TMDB_IMG_BASE = "https://image.tmdb.org/t/p/w500"
OL_COVER_BASE = "https://covers.openlibrary.org/b/isbn"

# TMDB poster paths (series/movies)
TMDB_POSTERS = {
    "fallout.jpg": "/c15BtJxCXMrISLVmysdsnZUPQft.jpg",
    "oppenheimer.jpg": "/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
}

# Open Library book covers (by ISBN)
BOOK_COVERS = {
    "amp-it-up.jpg": "9781119836117",
    "the-technological-republic.jpg": "9780593798690",
    "the-age-of-ai.jpg": "9780316273800",
    "source-book-chinese-philosophy.jpg": "9780691019642",
    "history-western-philosophy.jpg": "9780671201586",
    "greeks-and-the-irrational.jpg": "9780520242302",
    "bacteria-to-bach-and-back.jpg": "9780393242072",
    "godel-escher-bach.jpg": "9780465026562",
}

HEADERS = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}


def download(url, filename):
    dest = os.path.join(DEST_DIR, filename)
    print(f"Downloading {filename}...")
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            if data[:2] == b'\xff\xd8' or data[:4] == b'\x89PNG':
                with open(dest, 'wb') as f:
                    f.write(data)
                print(f"  ✓ Saved ({len(data)//1024}KB)")
                return True
            else:
                print(f"  ✗ Not an image ({len(data)} bytes)")
                return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    print(f"Saving to: {DEST_DIR}\n")

    success = 0
    total = len(TMDB_POSTERS) + len(BOOK_COVERS)

    for filename, poster_path in TMDB_POSTERS.items():
        if download(f"{TMDB_IMG_BASE}{poster_path}", filename):
            success += 1

    for filename, isbn in BOOK_COVERS.items():
        if download(f"{OL_COVER_BASE}/{isbn}-L.jpg", filename):
            success += 1

    print(f"\nDone! {success}/{total} posters downloaded.")


if __name__ == "__main__":
    main()
