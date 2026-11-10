"""Write licenciatura.json, the data the site's Zola pages read (copied to data/ by run.py).

Inputs, all in the work directory: resolved.json (courses with English resolved and the
course-map layout, written by build.py) and the final new-plan.html (after landing_7),
from which the formal sections 1 to 12 are taken exactly as the plan page shows them,
minus the old page's table wrappers.
"""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
R = json.loads((D / "resolved.json").read_text())
plan = (D / "new-plan.html").read_text()
VERSION = "2026-11-02"
assert "2 de noviembre de 2026" in plan and "November 2, 2026" in plan, "plan version changed: update VERSION"
esc = lambda x: html.escape(x, quote=False)


def old(l, sid):
    m = re.search(rf'<section id="{l}-{sid}" data-section="{sid}"><h2>(.*?)</h2>(.*?)</section>', plan, re.S)
    assert m, (l, sid)
    return m[1], clean(m[2])


def clean(x):
    x = re.sub(r'<p class="table-hint">[^<]*</p>', "", x)
    x = re.sub(r'<div class="table-scroll"[^>]*>(<table>.*?</table>)</div>', r"\1", x, flags=re.S)
    x = x.replace('<caption class="sr-only">', "<caption>")
    assert 'class="' not in x.replace('<p class="total">', ""), re.findall(r'<[^>]*class="[^"]*"', x)
    return x


def demote(x):
    return re.sub(r"<(/?)h3>", r"<\1h4>", x)


TERM_IDS = {0: "plan-34", 1: "plan-38", 2: "plan-44", 3: "plan-50", 4: "plan-56", 5: "plan-62", 6: "plan-68", 7: "plan-74", 8: "plan-79"}


def sections(l):
    out = {}
    for n, sid in [(n, f"plan-{n}") for n in range(1, 8)] + [(9, "plan-32"), (11, "plan-85"), (12, "plan-86")]:
        out[n] = old(l, sid)
    title, body = old(l, "plan-8")
    h22, b22 = old(l, "plan-22")
    body += f"<h3>{h22}</h3>" + demote(b22)
    for sid in range(24, 32):
        h, b = old(l, f"plan-{sid}")
        body += f"<h4>{h}</h4>" + b
    out[8] = (title, body)
    title, body = old(l, "plan-33")
    for t, sid in TERM_IDS.items():
        h, b = old(l, sid)
        # the subjects must read exactly as the course data below
        want = "".join(f"<h3>{esc(c['name_' + l] if t == 0 else c['id'] + '. ' + c['name_' + l])}</h3>"
                       + "".join(f"<p>{p}</p>" for p in c["contents_" + l]) for c in R["courses"] if c["term"] == t)
        assert b == want, (l, sid)
        body += f"<h3>{h}</h3>" + demote(b)
    out[10] = (title, body)
    return [{"id": f"section-{n}", "title": out[n][0], "html": out[n][1]} for n in range(1, 13)]


hours = {int(k): v for k, v in R["term_hours"].items()}
intro = hours[0]
regular = sum(v for k, v in hours.items() if k)
data = {
    "version": VERSION,
    "totals": {"intro_hours": intro, "regular_hours": regular, "total_hours": intro + regular},
    "terms": [{"term": t, "year": (t + 1) // 2, "hours": hours[t],
               "title_es": "Curso Introductorio Intensivo" if t == 0 else f"{t}.º cuatrimestre",
               "title_en": "Intensive Introductory Course" if t == 0 else f"Term {t}"} for t in range(9)],
    "courses": R["courses"],
    "plan": {"es": sections("es"), "en": sections("en")},
    "map": {"width": R["map"]["width"], "height": R["map"]["height"],
            "columns": [{"left": c["left"], "label_es": c["label_es"], "label_en": c["label_en"],
                         "year": int(re.search(r"\d+", c["small_es"])[0]) if c["small_es"] else 0} for c in R["map"]["columns"]],
            "nodes": R["map"]["nodes"], "edges": R["map"]["edges"]},
}
(D / "licenciatura.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
print("wrote licenciatura.json")
