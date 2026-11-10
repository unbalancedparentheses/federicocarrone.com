"""Sanity checks for data/licenciatura.json. Usage: check_data.py path/to/licenciatura.json"""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text())
courses = d["courses"]
ids = [c["id"] for c in courses]
assert len(courses) == 42 and len(set(ids)) == 42, len(courses)
t = d["totals"]
assert sum(x["hours"] for x in d["terms"]) == t["total_hours"] == t["intro_hours"] + t["regular_hours"] == 2272, t
for term in d["terms"]:
    assert term["hours"] == sum(int(c["hours"].split()[0]) for c in courses if c["term"] == term["term"]), term
for c in courses:
    assert all(r in ids for r in c["requires"]), c["id"]
    for l in ("es", "en"):
        assert c["name_" + l] and c["duration_" + l], (c["id"], l)
        assert c["contents_" + l] and all(isinstance(p, str) and p.strip() for p in c["contents_" + l]), (c["id"], l)
    assert len(c["contents_es"]) == len(c["contents_en"]), c["id"]
plan = d["plan"]
want = [f"section-{n}" for n in range(1, 13)]
for l in ("es", "en"):
    assert [s["id"] for s in plan[l]] == want, l
    assert all(s["title"] and s["html"] for s in plan[l]), l
for l in ("es", "en"):
    assert all("\u2014" not in s["html"] + s["title"] for s in plan[l]), "em dash in plan text"
m = d["map"]
assert {n["id"] for n in m["nodes"]} == set(ids) and len(m["columns"]) == 9
assert all(e["from"] in ids and e["to"] in ids for e in m["edges"])
assert len(m["edges"]) == sum(len(c["requires"]) for c in courses)
print("data ok:", len(courses), "courses,", t["total_hours"], "h,", len(m["edges"]), "edges")
