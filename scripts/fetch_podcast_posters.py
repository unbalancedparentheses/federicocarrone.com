#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "backlog.toml"
OUT_DIR = ROOT / "static" / "images" / "backlog" / "podcasts"
OUT_DIR.mkdir(parents=True, exist_ok=True)

KEY_ORDER = {
    "gallery": ["title", "url", "image", "alt"],
    "list": ["title", "url", "image", "alt", "format"],
}


def toml_string(value: str) -> str:
    if "\n" in value:
        return f'"""{value.replace("\"\"\"", "\\\"\\\"\\\"")}"""'
    return f'"{value.replace("\\", "\\\\").replace("\"", "\\\"")}"'


def write_toml(title: str, description: str, sections):
    lines = []
    lines.append(f'title = {toml_string(title)}')
    lines.append(f'description = {toml_string(description)}')
    for section in sections:
        lines.append("")
        lines.append("[[sections]]")
        lines.append(f'title = {toml_string(section["title"])}')
        lines.append(f'kind = {toml_string(section["kind"])}')
        kind = section["kind"]
        item_keys = KEY_ORDER.get(kind, None)
        for item in section.get("items", []):
            lines.append("")
            lines.append("[[sections.items]]")
            keys = item_keys or list(item.keys())
            for key in keys:
                if key in item and item[key] != "":
                    lines.append(f'{key} = {toml_string(str(item[key]))}')
    DATA_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\b(podcast|show|with|the|a|an)\b", "", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def score_match(query: str, candidate: str) -> int:
    q = normalize(query)
    c = normalize(candidate)
    if not q or not c:
        return 0
    if q == c:
        return 100
    if q in c:
        return 80
    # token overlap
    q_tokens = set(q.split())
    c_tokens = set(c.split())
    if not q_tokens:
        return 0
    overlap = len(q_tokens & c_tokens)
    return int(60 * overlap / max(len(q_tokens), 1))


def fetch_json(url: str) -> dict | None:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(req, timeout=20) as resp:
            if resp.status != 200:
                return None
            return json.loads(resp.read().decode("utf-8"))
    except (OSError, ValueError):
        return None


def fetch_bytes(url: str) -> tuple[bytes, str] | tuple[None, None]:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(req, timeout=20) as resp:
            if resp.status != 200:
                return None, None
            data = resp.read()
            if not data:
                return None, None
            content_type = resp.headers.get("Content-Type", "").split(";")[0].strip()
            return data, content_type
    except (OSError, ValueError):
        return None, None


def guess_ext(url: str, content_type: str | None) -> str:
    if content_type == "image/png":
        return ".png"
    if content_type == "image/jpeg":
        return ".jpg"
    if content_type == "image/webp":
        return ".webp"
    match = re.search(r"\.(png|jpg|jpeg|webp)(?:\?|#|$)", url, re.I)
    if match:
        ext = match.group(1).lower()
        return ".jpg" if ext == "jpeg" else f".{ext}"
    return ".jpg"


def itunes_lookup(title: str) -> str | None:
    query = quote(title)
    url = f"https://itunes.apple.com/search?term={query}&media=podcast&entity=podcast&limit=10"
    data = fetch_json(url)
    if not data or "results" not in data:
        return None
    best = None
    best_score = 0
    for item in data["results"]:
        candidates = [
            item.get("collectionName", ""),
            item.get("trackName", ""),
        ]
        score = max(score_match(title, c) for c in candidates if c)
        if score > best_score:
            best_score = score
            best = item
    if not best or best_score < 40:
        return None
    art = best.get("artworkUrl600") or best.get("artworkUrl100") or best.get("artworkUrl60")
    if not art:
        return None
    # try higher res
    art = art.replace("100x100bb", "600x600bb").replace("60x60bb", "600x600bb")
    return art


def safe_slug(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "podcast"


def main():
    data = tomllib.loads(DATA_PATH.read_text(encoding="utf-8"))
    sections = data.get("sections", [])
    updated = False
    missing = []
    used = set()

    for section in sections:
        if section.get("title") != "Podcasts":
            continue
        for item in section.get("items", []):
            title = item.get("title", "")
            if not title:
                continue

            art_url = itunes_lookup(title)
            if not art_url:
                missing.append(title)
                continue

            img_bytes, content_type = fetch_bytes(art_url)
            if not img_bytes:
                missing.append(title)
                continue

            ext = guess_ext(art_url, content_type)
            base = safe_slug(title)
            filename = f"{base}{ext}"
            if filename in used or (OUT_DIR / filename).exists():
                # avoid collisions
                idx = 2
                while True:
                    alt_name = f"{base}-{idx}{ext}"
                    if alt_name not in used and not (OUT_DIR / alt_name).exists():
                        filename = alt_name
                        break
                    idx += 1
            used.add(filename)

            out_path = OUT_DIR / filename
            if not out_path.exists():
                out_path.write_bytes(img_bytes)

            rel_path = f"/images/backlog/podcasts/{filename}"
            if item.get("image") != rel_path or item.get("format") != "poster":
                item["image"] = rel_path
                item["alt"] = title
                item["format"] = "poster"
                updated = True

    if updated:
        write_toml(data["title"], data["description"], sections)

    if missing:
        print("Missing posters for:")
        for name in missing:
            print(f"- {name}")


if __name__ == "__main__":
    sys.exit(main() or 0)
