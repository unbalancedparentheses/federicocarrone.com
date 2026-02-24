#!/usr/bin/env python3
import json
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
STATIC = ROOT / "static"


def load_toml(name: str) -> dict:
    path = DATA / f"{name}.toml"
    return tomllib.loads(path.read_text(encoding="utf-8"))


def build_collections():
    from datetime import date

    collections = []
    for name, title, description in [
        ("reading", "Reading", "Book recommendations from Federico Carrone"),
        ("watching", "Watching", "Anime, animation, movies, and series recommendations from Federico Carrone"),
        ("listening", "Listening", "Podcasts and videos I recommend"),
        ("backlog", "Backlog", "Books, series, movies, anime, and podcasts I want to read, watch, or listen to"),
    ]:
        collections.append(
            {
                "title": title,
                "url": f"https://federicocarrone.com/{name}/",
                "description": description,
            }
        )
    return {
        "site": "https://federicocarrone.com",
        "title": "Federico Carrone Collections",
        "updated": date.today().isoformat(),
        "items": collections,
    }


def format_llms_block():
    reading = load_toml("reading")
    listening = load_toml("listening")
    watching = load_toml("watching")
    backlog = load_toml("backlog")

    lines = []
    lines.append("## Collections")
    lines.append("")
    lines.append("- [Reading](https://federicocarrone.com/reading/): Book recommendations")
    lines.append("- [Watching](https://federicocarrone.com/watching/): Anime, animation, movies, and series")
    lines.append("- [Listening](https://federicocarrone.com/listening/): Podcasts and videos")
    lines.append("- [Backlog](https://federicocarrone.com/backlog/): What I plan to read, watch, and listen to")
    lines.append("")

    lines.append("### Reading (selected)")
    lines.append("")
    for section in reading.get("sections", []):
        for item in section.get("items", [])[:3]:
            lines.append(f"- {item['title']} — {item.get('author', '').strip()}")
        break
    lines.append("")

    lines.append("### Listening (recent)")
    lines.append("")
    for section in listening.get("sections", [])[:1]:
        for item in section.get("items", [])[:5]:
            lines.append(f"- [{item['title']}]({item['url']})")
    lines.append("")

    lines.append("### Watching (selected)")
    lines.append("")
    for section in watching.get("sections", [])[:1]:
        for item in section.get("items", [])[:6]:
            lines.append(f"- [{item['title']}]({item['url']})")
    lines.append("")

    lines.append("### Backlog (sections)")
    lines.append("")
    for section in backlog.get("sections", []):
        lines.append(f"- {section['title']}")

    return "\n".join(lines) + "\n"


def update_llms_txt(block: str):
    llms_path = STATIC / "llms.txt"
    text = llms_path.read_text(encoding="utf-8")
    begin = "<!-- BEGIN COLLECTIONS -->"
    end = "<!-- END COLLECTIONS -->"
    if begin in text and end in text:
        pre, rest = text.split(begin, 1)
        _, post = rest.split(end, 1)
        new_text = pre + begin + "\n" + block + end + post
    else:
        new_text = text.rstrip() + "\n\n" + begin + "\n" + block + end + "\n"
    llms_path.write_text(new_text, encoding="utf-8")


def main():
    collections = build_collections()
    (STATIC / "collections.json").write_text(
        json.dumps(collections, indent=2) + "\n", encoding="utf-8"
    )
    update_llms_txt(format_llms_block())


if __name__ == "__main__":
    main()
