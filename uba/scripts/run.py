"""Build data/licenciatura.json and the plan PDF from the files in uba/.

Run through `make uba` (needs pandoc and typst; the Makefile provides them with nix).

Pipeline, all in a temporary work directory:
  1. pandoc converts uba/source/plan-de-estudios.docx to HTML.
  2. parse.py turns it into model.json (sections, courses, prerequisites, contents)
     and todo.json (Spanish passages with no entry in uba/source/translations-en.json).
  3. export.py writes data/licenciatura.json (courses, plan sections 1 to 12 as HTML,
     course map, both languages) for the site's Zola pages; check_data.py validates it.
     The version is the docx's last-modified date.
  4. pdf.py writes a Typst file and typst compiles it to
     static/licenciatura-sistemas-complejos/plan.pdf, also copied to static/uba/plan.pdf
     so links to the old address keep working (/uba/ itself redirects to the new page).

If the docx changes and step 2 finds Spanish text with no English, the build stops.
`make uba-todo` (run.py --todo) writes uba/todo-refs.md with each new passage next to
the closest one already translated; add the English to translations-en.json, keyed by
the Spanish text as todo-refs.md prints it, and rerun.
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
DOCX = UBA / "source/plan-de-estudios.docx"
FONTS = "/System/Library/Fonts/Supplemental"  # Charter ships with macOS


def docx_modified(docx):
    """The docx's own last-modified time, so the outputs only change when the docx does."""
    core = zipfile.ZipFile(docx).read("docProps/core.xml").decode()
    when = re.search(r"<dcterms:modified[^>]*>([^<]+)<", core)[1]
    return datetime.datetime.fromisoformat(when.replace("Z", "+00:00"))


def py(script, work, *args):
    subprocess.run([sys.executable, "-I", str(SCRIPTS / script), str(work), *args], check=True)


def main():
    todo_only = "--todo" in sys.argv
    modified = docx_modified(DOCX)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copy(UBA / "source/translations-en.json", work / "en.json")
        shutil.copy(DOCX, work / "plan-new.docx")
        subprocess.run(["pandoc", "plan-new.docx", "-t", "html", "-o", "plan-new.html"], cwd=work, check=True)
        py("parse.py", work)
        if todo_only:
            py("translation_refs.py", work)
            out = UBA / "todo-refs.md"
            shutil.copy(work / "todo-refs.md", out)
            print(f"wrote {out.relative_to(ROOT)}")
            return
        if json.loads((work / "todo.json").read_text()):
            sys.exit("Spanish text without English in uba/source/translations-en.json: run `make uba-todo`")

        py("export.py", work, modified.date().isoformat())
        data = ROOT / "data/licenciatura.json"
        shutil.copy(work / "licenciatura.json", data)
        subprocess.run([sys.executable, "-I", str(SCRIPTS / "check_data.py"), str(data)], check=True)
        print(f"wrote {data.relative_to(ROOT)}")

        py("pdf.py", work)
        pdf = ROOT / "static/licenciatura-sistemas-complejos/plan.pdf"
        pdf.parent.mkdir(exist_ok=True)
        subprocess.run(["typst", "compile", "--creation-timestamp", str(int(modified.timestamp())), "--font-path", FONTS,
                        str(work / "plan.typ"), str(pdf)], check=True)
        print(f"wrote {pdf.relative_to(ROOT)}")
        copy = ROOT / "static/uba/plan.pdf"
        shutil.copy(pdf, copy)
        print(f"wrote {copy.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
