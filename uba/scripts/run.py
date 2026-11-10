"""Build static/uba/index.html and static/uba/plan.pdf from the files in uba/.

Run through `make uba` (needs pandoc and typst; the Makefile provides them with nix).

Pipeline, all in a temporary work directory:
  1. pandoc converts uba/source/plan-de-estudios.docx to HTML.
  2. parse.py turns it into model.json (sections, courses, prerequisites, contents)
     and todo.json (Spanish text with no English yet).
  3. build.py renders the plan page and both landing pages from uba/base/
     and uba/source/translations-en.json.
  4. landing_*.py apply the landing-page copy, in order.
  5. The three pages are base64-encoded into the bundle in static/uba/index.html.
  6. pdf.py writes a Typst file and typst compiles it to static/uba/plan.pdf.

If the docx changes and step 3 fails on a missing translation, run
`make uba-todo` to list the new Spanish text next to the closest old English,
add the English to translations-en.json in the same order as todo.json, and rerun.
"""
import base64
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

UBA = Path(__file__).resolve().parent.parent
ROOT = UBA.parent
SCRIPTS = UBA / "scripts"
FONTS = "/System/Library/Fonts/Supplemental"  # Charter ships with macOS


def docx_timestamp(docx):
    """The docx's own last-modified date, so the PDF only changes when the docx does."""
    core = zipfile.ZipFile(docx).read("docProps/core.xml").decode()
    when = re.search(r"<dcterms:modified[^>]*>([^<]+)<", core)[1]
    return str(int(datetime.datetime.fromisoformat(when.replace("Z", "+00:00")).timestamp()))


def py(script, work):
    subprocess.run([sys.executable, "-I", str(SCRIPTS / script), str(work)], check=True)


def main():
    todo_only = "--todo" in sys.argv
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copy(UBA / "base/plan.html", work / "bundle-plan.html")
        shutil.copy(UBA / "base/landing-es.html", work / "bundle-doc-es.html")
        shutil.copy(UBA / "base/landing-en.html", work / "bundle-doc-en.html")
        shutil.copy(UBA / "source/translations-en.json", work / "en.json")
        shutil.copy(UBA / "source/plan-de-estudios.docx", work / "plan-new.docx")
        subprocess.run(["pandoc", "plan-new.docx", "-t", "html", "-o", "plan-new.html"], cwd=work, check=True)
        py("parse.py", work)
        if todo_only:
            py("translation_refs.py", work)
            out = UBA / "todo-refs.md"
            shutil.copy(work / "todo-refs.md", out)
            print(f"wrote {out.relative_to(ROOT)}")
            return
        py("build.py", work)
        for step in sorted(SCRIPTS.glob("landing_*.py")):
            py(step.name, work)

        index = ROOT / "static/uba/index.html"
        s = index.read_text()
        m = re.search(r"const bundle=(\{.*?\});", s, re.S)
        enc = lambda name: base64.b64encode((work / name).read_bytes()).decode()
        bundle = {"plan": enc("new-plan.html"), "docs": {"es": enc("new-doc-es.html"), "en": enc("new-doc-en.html")}}
        index.write_text(s[:m.start(1)] + json.dumps(bundle, separators=(",", ":")) + s[m.end(1):])
        print(f"wrote {index.relative_to(ROOT)}")

        py("pdf.py", work)
        pdf = ROOT / "static/uba/plan.pdf"
        subprocess.run(["typst", "compile", "--creation-timestamp", docx_timestamp(UBA / "source/plan-de-estudios.docx"), "--font-path", FONTS, str(work / "plan.typ"), str(pdf)], check=True)
        print(f"wrote {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
