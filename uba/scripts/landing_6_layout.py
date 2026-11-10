"""Sixth pass: layout.

- One navigation per width: the left rail on desktop, the 'En esta página' bar only
  where the rail is hidden (900px and below).
- The header lead keeps only its first sentence as the hook; the rest moves to a
  smaller line below. The meta description keeps the full text.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])

CSS = (".lead-sub{font-size:16px;line-height:1.6;color:var(--muted);max-width:600px;margin:-14px 0 28px}"
       "@media(min-width:901px){.section-nav{display:none}}")

for l in ("es", "en"):
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    m = re.search(r'<p class="lead">(.*?)</p>', s)
    assert m and s.count('<p class="lead">') == 1, l
    first, rest = m[1].split(". ", 1)
    s = s.replace(m[0], f'<p class="lead">{first}.</p><p class="lead-sub">{rest}</p>')
    assert s.count("</style>") >= 1
    s = s.replace("</style>", CSS + "</style>", 1)
    p.write_text(s)
print("ok")
