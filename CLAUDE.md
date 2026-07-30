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
- `make fetch-posters` — download posters for anime, movies, series, and games pages
- `make optimize-images` — compress JPEGs and PNGs in static/images/

All `make` targets that need zola/lightningcss/python run through `nix develop` automatically.

## Scripts

- **Adding a YouTube video to Listening**: Run `make add-video URL=<youtube-url>` (or `python3 scripts/add-video.py <youtube-url>`) to fetch the title, download the thumbnail, and get the HTML snippet. Then add the snippet to `content/listening/_index.md` at the top of the current year's gallery.
- **Adding a poster**: Add the TMDB poster path to the `POSTERS` dict in `scripts/fetch_posters.py`, then run `make fetch-posters`. The destination directory is `static/images/screens/`.

## Site Structure

- **Articles**: `content/articles/` — standalone blog posts
- **Series**: `content/series/` — multi-part article series (e.g. Ethereum, Concrete)
- **Talks**: `content/talks/` — talks and podcast appearances
- **Anime & Animation**: `content/anime/_index.md` — recommendations only (backlog is a separate page)
- **Movies**: `content/movies/_index.md` — movie recommendations by genre (backlog is a separate page)
- **Series**: `content/tv-series/_index.md` — TV series recommendations (URL is `/tv-series/` to avoid conflict with blog series; backlog is a separate page)
- **Games**: `content/games/_index.md` — game recommendations, sorted by Metacritic rating (backlog is a separate page)
- Movies, Series and Games all render through the generic **`templates/medium.html`**, configured from `[extra]` in each section's `_index.md` (`data`, `rating_source`, `group_headings`, `single_heading`, `backlog_url`, `backlog_label`, `backlog_blurb`). Add a new poster-grid medium by writing a data file and an `_index.md`, not a template. Anime keeps its own template for the Canon/Watched buckets, and Music, Reading, YouTube & Podcasts, and Sources keep theirs because their layouts genuinely differ.
- **Backlogs**: each medium's "want to watch/play/read" list lives on its own page at `content/<medium>/backlog/_index.md` (URL `/<medium>/backlog/`), for anime, movies, tv-series, games, and reading. Data stays in `data/<medium>-backlog.toml` (books use `data/book-backlog.toml`). Rendered by `templates/backlog.html` (the generic one: movies/tv-series/games/reading) or `templates/anime-backlog.html` (anime, which has Priority/Texture tiers and category subheadings). The recommendations page keeps an `id="backlog"` (or `id="want-to-read"`) callout linking to it so old `/<medium>/#backlog` deep links still resolve. Every Library grid card shows a **Recommendations** button, plus a second button pointing at that medium's backlog when it has one (Music points at its in-page `#backlog` section). YouTube & Podcasts and Sources have no backlog and show a single button; the actions row is always present so the card grid keeps its rhythm.
- **YouTube & Podcasts**: `content/listening/_index.md` — YouTube podcasts and videos grouped by year (newest first within each year). When a new year starts, add a new `## YYYY` heading and `<div class="listening-gallery">` section above the previous year.
- **Reading**: `content/reading/_index.md` — book recommendations grouped by theme plus book backlog
- **About**: `content/about/_index.md`

## Thumbnails

Every article and series episode **must** have a `header_image` in its `[extra]` frontmatter. Two styles are allowed:

- A **painting** stored in `static/images/paintings/` (caption gives title, artist, year, and source).
- A **Palladium Magazine-style photograph** stored in `static/images/photos/`: evocative, cinematic, often natural, architectural, or atmospheric (murmurations, dunes, storms, structures, the cosmos). Use public-domain or Creative Commons images and **always credit the photographer, license, and source in the caption**.

Each header image **must be unique** — never reuse the same painting or photo across two articles or series episodes. Talks use a `thumbnail` field instead (stored in `static/images/talks/`). These images are displayed on the homepage hero, the `/articles/` listing, and the `/series/` listing.

Header images are cropped to a single editorial ratio (16:9 on desktop, 4:3 below 600px) with `object-fit: cover`, so every article has the same shape and the opening paragraph is always above the fold. Three optional `[extra]` keys tune this per article:

- `header_image_position = "center 25%"` — moves the focal point when the default centre crop cuts the subject.
- `header_image_ratio = "4 / 3"` — opts one image out of 16:9 while still cropping.
- `header_image_uncropped = true` — shows the whole picture, sized by height instead of width. Use this for vertical or square compositions that no landscape crop survives: a Dürer engraving loses the knight's head and the skull, Holbein's *Ambassadors* loses the anamorphic skull the painting exists for. The result is a smaller, centred image, and the fold guarantee still holds.

Check a new header image at a normal window height. Roughly: landscape sources (ratio above ~1.3) are fine on the default, and anything portrait or square wants `header_image_uncropped`.

Example article/series episode frontmatter (painting):
```toml
[extra]
header_image = "/images/paintings/nighthawks.webp"
header_image_caption = "<em>Nighthawks</em>, Edward Hopper, 1942"
header_image_alt = "Description of the painting"
```

Example with a Palladium-style photo:
```toml
[extra]
header_image = "/images/photos/shelf-cloud.webp"
header_image_caption = "A shelf cloud advancing over a calm beach, 2019. Photo: Marek Wikipedista, CC BY-SA 4.0, via Wikimedia Commons."
header_image_alt = "A long arched shelf cloud rolling in over a beach where people still stand on the calm shoreline"
```

Example talk frontmatter:
```toml
[extra]
thumbnail = "talk-name.jpg"
```

## Navbar Order

Home — Articles — Series — Talks — Library — About

Library groups: Anime & Animation, Movies, Series, Games, Music, YouTube & Podcasts, Reading, Sources

## Design System

All styling lives in `static/style/main.css` as plain CSS with nesting. There is no framework and no build step beyond minification (`make build-css`). Four rules hold the design together:

**Accent colour means interactive.** `--color-accent` is for links, buttons, hover, and focus, and nothing else. Decorative rules and left bars use `--color-rule`; non-interactive marks, status badges, and quiet emphasis use `--color-ornament`. Drop caps inherit `currentColor`. When a label can be either a link or plain text (the hero and river labels), the plain version is `--color-ornament` and only the `a.` version takes the accent. The ghost theme redefines all four tokens, so this holds in both themes.

**One type scale.** `--text-size` plus `--size-h1` / `--size-h2` / `--size-h3` / `--size-label`, a 1.25 ratio in em. Do not hardcode heading sizes. A page's `h1` should stay the largest thing on it: `.hero-title` is deliberately `--size-h2` so the latest article does not outrank the site owner's name on the homepage.

**Justification is for article prose only.** The rule is scoped to `.article` / `.series-episode` and gated above 600px. Never justify card, listing, or footer copy: the short measure opens word rivers. This was a global `p` rule once and it leaked into every Library card.

**Listings are rows, not posters.** `.archive` / `.archive-item` for articles and topic pages, `.series-row` for the series listing, `.episode-row` for a series overview, `.river-item` for the one or two featured entries that still lead with their painting. Media thumbnail bands (`.library-thumbs`) size by a fixed height rather than aspect ratio so cards of different media line up.

## Templates

Shared markup lives in `templates/macros/`:

- **`image.html`** — every `<img>` on the site goes through `image::img`, which emits `srcset` variants via Zola's `resize_image`. Never hand-write an `<img>` tag; pass `sizes` describing the box the image actually occupies. Variants keep the source format on purpose: forcing WebP aborts the build on a grayscale JPEG (one exists in `static/images`), and SVG sources skip resizing entirely.
- **`media.html`** — `screens_item` and `backlog_item`, the one definition of a Library card. The anchor `id` and any legacy aliases are passed in by the caller, because each medium has its own anchor scheme and old deep links must keep resolving.
- **`series.html`** — `series::row`, used by both `/series/` and the "Other series" block.
- **`article.html`** — `archive_row`, `river_item`, `metadata`, `table_of_content`, `related_articles`, `colophon`.

**Never use `self::` to call one macro from another.** Tera resolves it against whichever macro file the *calling template* imported first, so adding an import above an existing one silently breaks unrelated pages, and importing a file into itself to get a namespace overflows the stack. Duplicate the few lines, or pass the values in.

When changing a template that renders anchor ids, verify them: build, then diff `grep -o 'id="[^"]*"'` across `public/` against the previous commit (a git worktree at the old revision works well). Deep links into the Library pages depend on those ids exactly.
