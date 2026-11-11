# uba/

Source for the curriculum of the Licenciatura en Sistemas Complejos, shown at [federicocarrone.com/licenciatura-sistemas-complejos/](https://federicocarrone.com/licenciatura-sistemas-complejos/) and its `plan/` page.

The site's templates render the degree from `data/licenciatura.json`, and the plan is also published as `static/licenciatura-sistemas-complejos/plan.pdf` (copied to `static/uba/plan.pdf` for old links). All three are generated from this folder. Do not edit them by hand.

```
make uba        # rebuild data/licenciatura.json and both copies of plan.pdf
make uba-todo   # list Spanish text that has no English yet (writes uba/todo-refs.md)
```

## Contents

- `source/plan-de-estudios.docx`: the official plan de estudios. It is the source of truth for the plan text, subjects, hours, prerequisites and contents.
- `source/translations-en.json`: the English of every Spanish passage of the plan, course names included, as an object keyed by the Spanish plain text (tags stripped, whitespace collapsed), in document order.
- `scripts/`: the pipeline, run in order by `scripts/run.py` in a temporary directory:
  - pandoc converts the docx to HTML.
  - `parse.py` reads it into sections, courses, prerequisites and contents, and lists the passages missing from `translations-en.json` (the build stops if there are any) and the entries there that the docx no longer uses.
  - `export.py` writes `data/licenciatura.json`: terms, totals, the 42 courses, plan sections 1 to 12 as plain HTML and the course-map layout, all in Spanish and English. The interface text the docx does not carry (section titles, table headers, the notes above the tables) is a set of constants at the top of the script. The version is the docx's last-modified date. `check_data.py` validates the result.
  - `pdf.py` writes a Typst file for `plan.pdf`, set in Charter, which ships with macOS. Its timestamp is the docx's last-modified time, so the PDF only changes when the docx does.
  - `translation_refs.py` writes `todo-refs.md` for `make uba-todo`.

## Updating the plan

1. Replace `source/plan-de-estudios.docx` with the new version and run `make uba`.
2. If it stops on a missing translation, run `make uba-todo`. `uba/todo-refs.md` lists each new Spanish passage next to the closest one already translated. Add each one to `translations-en.json` as `"Spanish as printed": "English"`, remove the entries `make uba` reports as no longer in the docx, and run `make uba` again.
3. Check the result with `make build` and a browser, then commit `uba/`, `data/licenciatura.json` and both PDFs together.

Rules for the copy are the site's: Rioplatense Spanish with voseo, no em dashes, and nothing the plan does not support.
