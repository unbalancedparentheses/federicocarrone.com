"""Zola bundle slugs used by the search index and content exports."""

import re


def slug_for_dir(name: str, fm: dict) -> str:
    if fm.get("slug"):
        return str(fm["slug"])
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", name)
