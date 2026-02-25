#!/usr/bin/env python3
import re
import sys
from pathlib import Path
from urllib.parse import urlparse, urljoin
from urllib.request import urlopen, Request

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "backlog.toml"
OUT_DIR = ROOT / "static" / "images" / "backlog-logos"
OUT_DIR.mkdir(parents=True, exist_ok=True)

KEY_ORDER = {
    "gallery": ["title", "url", "image", "alt"],
    "list": ["title", "url", "image", "alt"],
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
                if key in item:
                    lines.append(f'{key} = {toml_string(str(item[key]))}')
    DATA_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def domain_from_url(url: str) -> str:
    parsed = urlparse(url)
    host = parsed.netloc
    if not host:
        return ""
    return host.lower()


def safe_name(domain: str) -> str:
    return re.sub(r"[^a-z0-9.-]+", "-", domain)

def find_existing_logo(domain: str) -> Path | None:
    base = safe_name(domain)
    for ext in [".png", ".svg", ".ico", ".jpg", ".jpeg"]:
        path = OUT_DIR / f"{base}{ext}"
        if path.exists():
            return path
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
    if content_type == "image/svg+xml":
        return ".svg"
    if content_type in {"image/x-icon", "image/vnd.microsoft.icon"}:
        return ".ico"
    if content_type == "image/png":
        return ".png"
    if content_type == "image/jpeg":
        return ".jpg"
    match = re.search(r"\.(svg|png|ico|jpg|jpeg)(?:\\?|#|$)", url, re.I)
    if match:
        ext = match.group(1).lower()
        return ".jpg" if ext == "jpeg" else f".{ext}"
    return ".png"


def fetch_favicon_from_google(domain: str) -> tuple[bytes, str] | tuple[None, None]:
    url = f"https://www.google.com/s2/favicons?domain={domain}&sz=128"
    return fetch_bytes(url)


def find_icon_links(html: str) -> list[str]:
    links = []
    for match in re.finditer(r"<link\\s+[^>]*>", html, re.I):
        tag = match.group(0)
        rel_match = re.search(r'rel=[\"\\\']([^\"\\\']+)[\"\\\']', tag, re.I)
        href_match = re.search(r'href=[\"\\\']([^\"\\\']+)[\"\\\']', tag, re.I)
        if not rel_match or not href_match:
            continue
        rel = rel_match.group(1).lower()
        href = href_match.group(1)
        if "icon" not in rel:
            continue
        links.append((rel, href))
    # prioritize apple-touch-icon, then icon, then mask-icon/shortcut
    def score(rel: str) -> int:
        if "apple-touch-icon" in rel:
            return 0
        if "icon" in rel and "mask" not in rel:
            return 1
        if "mask-icon" in rel:
            return 2
        return 3

    links.sort(key=lambda pair: score(pair[0]))
    return [href for _, href in links]


def fetch_favicon_for_domain(domain: str) -> tuple[bytes, str] | tuple[None, None]:
    data, content_type = fetch_favicon_from_google(domain)
    if data:
        return data, content_type

    home_url = f"https://{domain}/"
    html_bytes, _ = fetch_bytes(home_url)
    if html_bytes:
        html = html_bytes.decode("utf-8", errors="ignore")
        for href in find_icon_links(html):
            icon_url = urljoin(home_url, href)
            data, content_type = fetch_bytes(icon_url)
            if data:
                return data, content_type

    for path in [
        "/apple-touch-icon.png",
        "/apple-touch-icon-precomposed.png",
        "/favicon-32x32.png",
        "/favicon-16x16.png",
        "/android-chrome-192x192.png",
        "/favicon.ico",
    ]:
        data, content_type = fetch_bytes(f"https://{domain}{path}")
        if data:
            return data, content_type

    data, content_type = fetch_bytes(f"https://logo.clearbit.com/{domain}?size=128")
    if data:
        return data, content_type

    return None, None


def fetch_favicon(domain: str) -> tuple[bytes, str] | tuple[None, None]:
    data, content_type = fetch_favicon_for_domain(domain)
    if data:
        return data, content_type

    if domain.startswith("www."):
        alt = domain[4:]
    else:
        alt = f"www.{domain}"

    return fetch_favicon_for_domain(alt)


def main():
    data = tomllib.loads(DATA_PATH.read_text(encoding="utf-8"))
    sections = data.get("sections", [])
    updated = False
    missing = []

    for section in sections:
        if section.get("kind") != "list":
            continue
        for item in section.get("items", []):
            url = item.get("url", "")
            if not url:
                continue
            domain = domain_from_url(url)
            if not domain:
                continue
            existing = find_existing_logo(domain)
            if existing:
                rel_path = f"/images/backlog-logos/{existing.name}"
                if item.get("image") != rel_path:
                    item["image"] = rel_path
                    item["alt"] = item.get("title", "")
                    updated = True
                continue

            icon_bytes, content_type = fetch_favicon(domain)
            if not icon_bytes:
                missing.append(domain)
                continue

            ext = guess_ext(f"https://{domain}/", content_type)
            filename = safe_name(domain) + ext
            out_path = OUT_DIR / filename
            if not out_path.exists():
                out_path.write_bytes(icon_bytes)

            rel_path = f"/images/backlog-logos/{filename}"
            if item.get("image") != rel_path:
                item["image"] = rel_path
                item["alt"] = item.get("title", "")
                updated = True

    if updated:
        write_toml(data["title"], data["description"], sections)

    if missing:
        print("Missing logos for:")
        for domain in sorted(set(missing)):
            print(f"- {domain}")


if __name__ == "__main__":
    sys.exit(main() or 0)
