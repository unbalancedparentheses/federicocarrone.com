"""Build data/licenciatura.json and the plan PDF from the files in uba/.

Run through `make uba` (needs pandoc and typst; the Makefile provides them with nix).

Pipeline, all in a temporary work directory:
  1. pandoc converts uba/source/plan-de-estudios.docx to HTML.
  2. parse.py turns it into model.json (sections, courses, prerequisites, contents)
     and todo.json (Spanish text with no English yet).
  3. build.py renders the plan page and both landing pages from uba/base/
     and uba/source/translations-en.json.
  4. landing_*.py apply the landing-page copy, in order.
  5. export.py writes data/licenciatura.json (courses, plan sections 1 to 12, course map,
     both languages) for the site's Zola pages; check_data.py validates it.
  6. pdf.py writes a Typst file and typst compiles it to
     static/licenciatura-sistemas-complejos/plan.pdf, also copied to static/uba/plan.pdf
     so links to the old address keep working (/uba/ itself redirects to the new page).

The old standalone page (a base64 bundle at static/uba/index.html) is gone; the site's
templates render the degree from data/licenciatura.json. Steps 3 and 4 still build the old
pages in the work directory because export.py reads the plan sections from them.

If the docx changes and step 3 fails on a missing translation, run
`make uba-todo` to list the new Spanish text next to the closest old English,
add the English to translations-en.json in the same order as todo.json, and rerun.
"""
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

        py("export.py", work)
        data = ROOT / "data/licenciatura.json"
        shutil.copy(work / "licenciatura.json", data)
        subprocess.run([sys.executable, "-I", str(SCRIPTS / "check_data.py"), str(data)], check=True)
        print(f"wrote {data.relative_to(ROOT)}")

        py("pdf.py", work)
        pdf = ROOT / "static/licenciatura-sistemas-complejos/plan.pdf"
        pdf.parent.mkdir(exist_ok=True)
        subprocess.run(["typst", "compile", "--creation-timestamp", docx_timestamp(UBA / "source/plan-de-estudios.docx"), "--font-path", FONTS, str(work / "plan.typ"), str(pdf)], check=True)
        print(f"wrote {pdf.relative_to(ROOT)}")
        copy = ROOT / "static/uba/plan.pdf"
        shutil.copy(pdf, copy)
        print(f"wrote {copy.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
