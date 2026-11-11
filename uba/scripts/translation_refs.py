"""Write todo-refs.md: each Spanish passage in todo.json next to the closest passage that
already has English in en.json (uba/source/translations-en.json), as a reference."""
import difflib
import json
import sys
from pathlib import Path

D = Path(sys.argv[1])
EN = json.loads((D / "en.json").read_text())
todo = json.loads((D / "todo.json").read_text())
known = list(EN)


def score(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio() if abs(len(b) - len(a)) < len(a) else 0


out = []
for i, t in enumerate(todo):
    best = max(known, key=lambda k: score(t, k), default=None)
    r = score(t, best) if best else 0
    out.append(f"### {i}\nES: {t}\n" + (f"REF({r:.2f}) ES: {best}\nREF EN: {EN[best]}\n" if r > 0.5 else ""))
(D / "todo-refs.md").write_text("\n".join(out))
print(len(out), "passages without English")
