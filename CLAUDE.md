# Project Instructions

Personal website built with [Zola](https://www.getzola.org/) static site generator.

## Development Environment

Use **Nix** for dependencies and the **Makefile** for common tasks:

- `make build` — build the site (zola build via nix)
- `make build-css` — minify CSS with lightningcss
- `make watch` — start dev server (zola serve)
- `make check` — run syntax/template checks (Python, shell, JS, zola check)
- `make test-scripts` — lightweight script checks (Python + shell)
- `make add-video URL=<youtube-url>` — add a video to the listening page
- `make add-art CARD="<card name>"` or `make add-art URL=<image> ID=<slug>` — add a piece to the Art page
- `make fetch-posters` — download posters for anime, movies, series, and games pages
- `make optimize-images` — compress JPEGs and PNGs in static/images/

All `make` targets that need zola/lightningcss/python run through `nix develop` automatically.

## Scripts

- **Adding a YouTube video to Listening**: Run `make add-video URL=<youtube-url>` (or `python3 scripts/add-video.py <youtube-url>`) to fetch the title, download the thumbnail, and get the HTML snippet. Then add the snippet to `content/library/listening/_index.md` at the top of the current year's gallery.
- **Adding a poster**: Add the TMDB poster path to the `POSTERS` dict in `scripts/fetch_posters.py`, then run `make fetch-posters`. The destination directory is `static/images/screens/`.

## Site Structure

- **Articles**: `content/articles/` — standalone blog posts
- **Series**: `content/series/` — multi-part article series (e.g. Ethereum, Concrete)
- **Talks**: `content/talks/` — talks and podcast appearances
- **Library URLs**: every collection lives under `content/library/` and is served at `/library/<name>/` (anime, movies, tv-series, games, music, reading, listening, sources, quotes, art). Until December 2026 they were top-level (`/movies/`, ...); each `_index` keeps an `aliases` entry for its old address, and Zola's redirect page carries the `#anchor` over, so old deep links still land on their item. Never remove those aliases.
- **Anime & Animation**: `content/library/anime/_index.md` — recommendations only (backlog is a separate page)
- **Movies**: `content/library/movies/_index.md` — movie recommendations by genre (backlog is a separate page)
- **Series**: `content/library/tv-series/_index.md` — TV series recommendations (URL is `/library/tv-series/`; backlog is a separate page)
- **Games**: `content/library/games/_index.md` — game recommendations, sorted by Metacritic rating (backlog is a separate page)
- Movies, Series and Games all render through the generic **`templates/medium.html`**, configured from `[extra]` in each section's `_index.md` (`data`, `rating_source`, `group_headings`, `single_heading`, `backlog_url`, `backlog_label`, `backlog_blurb`). Add a new poster-grid medium by writing a data file and an `_index.md`, not a template. Anime keeps its own template for the Canon/Watched buckets, and Music, Reading, YouTube & Podcasts, and Sources keep theirs because their layouts genuinely differ.
- **Backlogs**: each medium's "want to watch/play/read" list lives on its own page at `content/library/<medium>/backlog/_index.md` (URL `/library/<medium>/backlog/`), for anime, movies, tv-series, games, and reading. Data stays in `data/<medium>-backlog.toml` (books use `data/book-backlog.toml`). Rendered by `templates/backlog.html` (the generic one: movies/tv-series/games/reading) or `templates/anime-backlog.html` (anime, which has Priority/Texture tiers and category subheadings). The recommendations page keeps an `id="backlog"` (or `id="want-to-read"`) callout linking to it so old `/library/<medium>/#backlog` deep links still resolve. Every Library grid card shows a **Recommendations** button, plus a second button pointing at that medium's backlog when it has one (Music points at its in-page `/library/music/#backlog` section, and only while `data/music-backlog.toml` has albums, since the music page hides an empty backlog). YouTube & Podcasts and Sources have no backlog and show a single button; the actions row is always present so the card grid keeps its rhythm.
- **YouTube & Podcasts**: `content/library/listening/_index.md` — YouTube podcasts and videos grouped by year (newest first within each year). When a new year starts, add a new `## YYYY` heading and `<div class="listening-gallery">` section above the previous year.
- **Reading**: `content/library/reading/_index.md` — book recommendations grouped by theme plus book backlog
- **Explore**: `content/explore/` — standalone entry points to the interactive simulations that live inside the essays. Three pages grouped by subject; each demo is an `<h2>` with a stable anchor, listed in the page's `[extra].demos` as `"anchor|Title"` pairs, which is what `templates/explore.html` and the on-page jump list read. Adding a simulation means adding the section *and* its `demos` entry. Each entry states a question, embeds the existing shortcode, gives a guided experiment, and states assumptions and limits — the demos are models that generate their own data, never fits to real market data, and the pages have to say so.
- **Explore**: `/explore/` holds three things on one page: the **Ideas** constellation (the recurring ideas and how they connect, built by `scripts/generate_ideas.py` into `data/ideas.json`; `make generate-ideas` after writing, `make check` fails if it is stale), the simulations, and the open datasets (the `data/` section, whose index now redirects to `/explore/#data`). Ideas are defined as phrase lists in the script, each tagged Technology, Capital or Culture; a piece uses an idea when its text mentions it often enough. `/explore/#idea=<id>` opens the page with that idea selected, and every essay and episode ends with "Ideas in this piece" links to those anchors.
- **Quotes**: `content/library/quotes/_index.md` — favourite quotes, data in `data/quotes.toml` (`id` is the anchor, `text_es` the translation, newest first), rendered by `templates/quotes.html`. Linked from the Library page next to Sources.
- **Art**: `content/library/art/_index.md` (URL `/library/art/`; `/art/` redirects) — illustrations and paintings the author likes (Magic, Warhammer, other), data in `data/art.toml` (`[[sections]]` with `[[sections.items]]`; `id` is the anchor, `source`/`description` need `*_es` siblings, optional `artist_url` links the artist's name, optional `era`/`era_es` groups items under subheadings such as Modern and Premodern, empty sections are hidden), images in `static/images/art/` (always stored locally, never hotlinked), rendered by `templates/art.html` as a grid of small thumbnails; `static/js/art-viewer.js` opens the full image in a dialog (arrow keys step through, Escape closes). Add a piece with `make add-art CARD="Force of Will" SET=all` (Magic card via Scryfall) or `make add-art URL=<image> ID=<slug>`, then paste the printed entry. Copyrighted art is fine here: every piece is credited to its artist and linked to its source. Has its own shelf at the top of the Library page, above Anime (button "View all", no backlog).
- **Work**: `content/work/` (`/work/`, `/es/work/`) — a year of GitHub activity: a day calendar, a "Lately" block (busiest public projects of the last 30 days) and every public project week by week, grouped by area, rendered by the `worklog()` shortcode from `data/worklog.json`. Each project's area and short EN/ES description live in `data/worklog_projects.toml` (`hide = true` drops one from the list); a public repo missing from it lands under "Other" with its GitHub description, so add it there when one shows up. `scripts/generate_worklog.py` (`make generate-worklog`) builds it from GitHub's GraphQL API using only public profile data: private repositories count in the calendar as bare numbers and are never named. The deploy workflow refreshes it on every run and daily on a schedule with the workflow's own token; the committed file is the fallback. No secrets are involved.
- **About**: `content/about/_index.md`
- **Licenciatura en Sistemas Complejos**: `content/licenciatura-sistemas-complejos/` (degree page, prose in markdown, template `licenciatura.html`) and its `plan/` subsection (the formal plan de estudios, template `licenciatura-plan.html`). The curriculum (subjects, prerequisites, contents, plan sections 1 to 12, course-map layout) is generated from the official docx in `uba/` by `make uba` into `data/licenciatura.json` and `static/licenciatura-sistemas-complejos/plan.pdf`; never edit those by hand (see `uba/README.md`). The page renders it through the `licenciatura_catalog()` and `licenciatura_map()` shortcodes and `static/js/course-map.js`. Spanish is the author's original here, so the Spanish page has no `machine_translated`. `/uba/` redirects to the Spanish page; `/uba/plan.pdf` is kept for old links.

## Thumbnails

Every article, series episode, and series `_index.md` **must** have a `header_image` in its `[extra]` frontmatter. The house style is **scientific and historical photography**, stored in `static/images/photos/` as WebP (2400px wide where the source allows, `cwebp -q 78`): NASA, NOAA, USGS, Library of Congress, NARA, museum collections, early science and engineering photographs. No paintings and no generic mood shots. Prefer public domain; CC BY and CC BY-SA are fine with credit.

Each image carries an idea that pairs with the essay's argument, like a museum label, and the frontmatter says both what the picture is and why it is there:

- `header_image_caption`: what it is, place, year, then the credit and licence.
- `header_image_note`: one or two plain sentences on why this picture belongs to this piece. Rendered in the caption strip under the hero.
- `header_image_alt`: a literal description of what is visible.

Each header image **must be unique** across articles, episodes, and series. Talks use a `thumbnail` field instead (stored in `static/images/talks/`). The homepage hero (Earthrise) is fixed in `templates/index.html`.

Heroes are full-bleed and cropped with `object-fit: cover`, so landscape sources work best. Two optional `[extra]` keys tune this:

- `header_image_position = "center 35%"` moves the focal point when the default centre crop cuts the subject.
- `header_image_uncropped = true` is for portrait or square sources: the hero switches to a two-column layout with the title beside the whole picture.

Example:
```toml
[extra]
header_image = "/images/photos/difference-engine.webp"
header_image_caption = "Babbage's Difference Engine No. 2, a working build of his 1847 to 1849 design. Photo: Jitze Couperus, CC BY 2.0, via Wikimedia Commons."
header_image_note = "The engine computes exactly what its design says, to the last digit. Whether the design asks the right question is something the machine cannot tell you."
header_image_alt = "Brass columns of numbered gear wheels on a working Babbage Difference Engine"
```

Example talk frontmatter:
```toml
[extra]
thumbnail = "talk-name.jpg"
```

## Spanish

The site has a Spanish version under `/es/` (Zola's multilingual support). A page is translated by adding `index.es.md` (or `_index.es.md` for a section) next to the English file; Spanish interface strings live in `[languages.es.translations]` in `config.toml` and are read with `trans()`. The About page's Spanish text is in `templates/about-es.html`.

**Always write Spanish as an Argentine.** The author is from Argentina, so every translation and every Spanish string on the site uses Rioplatense Spanish:

- Voseo whenever the text addresses the reader: "vos podés", "tenés", "mirá", "fijate", "querete". Never "tú" or "usted" forms.
- Argentine vocabulary and idiom over Spain's or a neutral register: "armar empresas", "laburo" only where the English is that informal, "pibe", "potrero", "las inferiores", "colgarse del travesaño" rather than "aparcar el autobús", "computadora" rather than "ordenador", "celular" rather than "móvil".
- Argentine number format: "1.000", "34.000 millones", "99,8%".
- The author's own voice: plain, direct, personal. Same rules as English prose: no em dashes, no AI tics (mirrored pairs, colon reveals, fragment lists), nothing self-important.
- Keep English technical terms that Argentine engineers actually use (type checker, borrow checker, commit, paper), giving the Spanish term with the English in parentheses the first time when one exists.

Translated pages carry `machine_translated = true` in `[extra]`, which shows a "Traducción automática… todavía sin revisar" note linking to the original; remove the key once the author has reviewed the page. Copy `[taxonomies]` into Spanish pages unchanged: keywords stay English in frontmatter so topic URLs match across languages, and `[extra.keyword_display_es]` in `config.toml` gives each one its Spanish name (the check fails on a keyword without one). A cross-post whose official Spanish version lives elsewhere (e.g. on 421) gets `translation_url` in the English page's `[extra]` instead of a translation, so the ES/EN switch points there.

**Every page has a Spanish version**: articles, series and their episodes, Library, talks, Explore, Data, search. A new English page needs its `.es.md` sibling in the same change. Templates branch on `lang` for interface text and link to `/es/...` in Spanish; macros take a `lang="en"` argument from their callers.

**Feeds and search.** Spanish has its own feeds (`/es/rss.xml` from `templates/rss.xml`, `/es/atom.xml`). The English `rss.xml` is written by `scripts/generate_collections.py` into `static/rss.xml` and enriched with full-text `<content:encoded>` HTML in `public/rss.xml` by `scripts/enrich_rss.py` during `make build`. Full-text search indexes (`static/search-index.en.json` and `static/search-index.es.json`, gitignored) are generated by `scripts/generate_search_index.py` during `make build` and `make watch`. "Read next" recommendations live in `data/related.json` (`make generate-related`).

**Library data is bilingual in place.** `data/*.toml` keeps one file per medium; every `description`, group-heading `title`, `category` and `label` has a `*_es` sibling on the next line (`description_es`, `title_es`, ...). Item titles are names of works and stay in the original. Templates show `x_es | default(value = x)` in Spanish but always compute anchor ids from the English field. `data/explore-map.toml` is generated: change its source, not the file.

**The check.** `scripts/check_translations.py` runs in `make check` (so on every push). It fails on structural drift between a Spanish page and its original, em dashes, tú/vosotros forms, a missing `source_hash`, and any data field without its `*_es` sibling. It warns about every page without a Spanish version and every Spanish page whose original changed since translation (re-translate, then `make stamp-translations FILES=...`).

## Navbar Order

Federico Carrone (brand, links home) — About — Work — Articles — Series — Talks — Press — Library — Explore — Complex Systems (the degree) — Search

Library groups: Art, Anime & Animation, Movies, Series, Games, Reading, Music, YouTube & Podcasts, Sources, Quotes

## Design System

All styling lives in `static/style/main.css` as plain CSS with nesting. There is no framework and no build step beyond minification (`make build-css`). The look is "cinema": a near-black shell with full-bleed photography, and a light paper surface for reading.

**Two grounds, one set of tokens.** `:root` defines the dark palette; `.paper` redefines the same tokens (`--color-light`, `--color-dark`, `--color-accent`, ...) for the light reading surface. Components only ever use tokens, so they work on either ground. Article and episode bodies sit in `.reading.paper`; everything else is dark. There is no theme toggle.

**Type.** Three self-hosted faces in `static/fonts/`: Gloock for display (`--font-display`, page titles, card titles; SIL OFL), TeX Gyre Pagella, a Palatino clone, for reading (`--font-text`, body text everywhere; GUST Font License, copy in `static/fonts/`), Hanken Grotesk for interface text (`--font-ui`, labels, meta, nav; SIL OFL). Uppercase labels use `.eyebrow`. Every `.reading.paper` surface (articles, episodes, series overviews, About, talks, Explore, data pages) is set in Pagella at 17px on white, after nathan.rs, with display type switched to Pagella too, by the "Reading surface" block at the end of `main.css`; it uses `html:root` selectors so it overrides the earlier passes. Hero titles are Pagella as well.

**Links are ink, not blue.** Links in running text take the colour of the surrounding text with a thin underline that darkens on hover; names set in the display face (project and company names, card titles) carry no underline until hovered. `--color-accent` survives only as the keyboard focus ring. Decorative rules use `--color-rule`; non-interactive marks use `--color-ornament`.

**No justification, no hyphenation.** Prose is set ragged right with normal wrapping; justification opened word gaps and hyphenation broke too many words. Headings inside articles are Palatino at regular weight; Gloock stays for page titles, cards and listings elsewhere.

**CSS is served minified.** Pages load `static/style/min/main.css`. After editing `main.css`, run `make build-css`, and restart `zola serve`, which computes the cachebust hash only at startup.

**Shared pieces.** `.page-hero` (full-bleed hero, used by articles, episodes, series, and the homepage) plus `.hero-caption` (the caption strip), `.section-head`, `.card-grid` / `.card`, `.tile-grid` / `.tile` (series), `.listing-head` and `.year-group` (listings), `.shelf` (Library). Pages with a hero set `{% block body_class %} has-hero{% endblock %}` so the header overlays the photo.

## Templates

Shared markup lives in `templates/macros/`:

- **`image.html`** — every `<img>` on the site goes through `image::img`, which emits `srcset` variants via Zola's `resize_image`. Never hand-write an `<img>` tag; pass `sizes` describing the box the image actually occupies. WebP and JPEG sources get WebP variants at quality 78 (ensure any new JPEG is RGB, not grayscale); PNG/GIF/ICO keep their source format; SVG sources skip resizing entirely. When a source image is narrower than every requested width, `srcset` and `sizes` are omitted. Zola names resized variants after the source path and the resize settings, not the contents, so replacing an image under the same name keeps its old variants: delete `static/processed_images/<stem>.*` locally (the deploy drops the variants of every image changed since its cached build, and `make test-built` fails on a variant whose shape differs from its `<img>`).
- **`media.html`** — `screens_item` and `backlog_item`, the one definition of a Library card. The anchor `id` and any legacy aliases are passed in by the caller, because each medium has its own anchor scheme and old deep links must keep resolving.
- **`series.html`** — `series::tile`, the image tile used on the homepage, `/series/`, and "Other series"; `series::row` is the older text row, kept for reuse.
- **`article.html`** — `hero` (full-bleed hero plus caption strip), `card`, `archive_row`, `river_item`, `metadata`, `table_of_content`, `related_articles` (the "Read next" cards), `colophon`.

**Never use `self::` to call one macro from another.** Tera resolves it against whichever macro file the *calling template* imported first, so adding an import above an existing one silently breaks unrelated pages, and importing a file into itself to get a namespace overflows the stack. Duplicate the few lines, or pass the values in.

When changing a template that renders anchor ids, verify them: build, then diff `grep -o 'id="[^"]*"'` across `public/` against the previous commit (a git worktree at the old revision works well). Deep links into the Library pages depend on those ids exactly.
