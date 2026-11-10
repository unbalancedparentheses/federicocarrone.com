# /uba/

Source for [federicocarrone.com/uba/](https://federicocarrone.com/uba/), the proposal for the Licenciatura en Sistemas Complejos at the UBA.

The page is a single file, `static/uba/index.html`, that embeds three HTML documents: the landing page ('La carrera') in Spanish and in English, and the plan page ('Plan de estudios', the formal document in both languages) plus `static/uba/plan.pdf`. Both are generated from this folder. Do not edit them by hand.

```
make uba        # rebuild static/uba/index.html, static/uba/plan.pdf and data/licenciatura.json
make uba-todo   # list Spanish text that has no English yet (writes uba/todo-refs.md)
```

## Contents

- `source/plan-de-estudios.docx`: the official plan de estudios. It is the source of truth for the plan text, subjects, hours, prerequisites and contents.
- `source/translations-en.json`: English for every Spanish passage of the plan that the original English page did not already cover, in the order `parse.py` lists them.
- `base/`: the landing and plan pages as they were before the November 2026 plan, used as templates for markup, styles and interface text, and as the source of the English that still applies.
- `scripts/`: the pipeline, run in order by `scripts/run.py`:
  - `parse.py` reads the docx into sections, courses, prerequisites and contents.
  - `build.py` renders the plan page (sections, tables, course map) and the landing catalogue in both languages.
  - `landing_1` to `landing_6` apply the landing-page copy and layout, each a list of checked replacements.
  - `landing_7_merge.py` splits the roles of the two tabs: the plan tab keeps only the formal document, and the landing page takes the learning pathway, the course map (with its CSS and script) and the final-project modalities.
  - `export.py` writes `data/licenciatura.json` for the site's own Zola pages: terms, totals, the 42 courses, plan sections 1 to 12 as plain HTML and the course-map layout, all in Spanish and English. `check_data.py` validates it.
  - `pdf.py` writes a Typst file for `plan.pdf`, set in Charter, which ships with macOS. The PDF is written to `static/uba/plan.pdf` and copied to `static/licenciatura-sistemas-complejos/plan.pdf`.

## Updating the plan

1. Replace `source/plan-de-estudios.docx` with the new version and run `make uba`.
2. If it stops on a missing translation, run `make uba-todo`, translate each new passage in `uba/todo-refs.md` (it shows the closest old English for reference), add them to `translations-en.json` in that order, and run `make uba` again.
3. If a landing-page replacement no longer matches, the page text it targets changed; update the pair in the relevant `landing_*.py`.
4. Check the result with `make build` and a browser, then commit `uba/` and `static/uba/` together.

Rules for the copy are the site's: Rioplatense Spanish with voseo, no em dashes, and nothing the plan does not support.
