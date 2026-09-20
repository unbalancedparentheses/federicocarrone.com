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
- **Backlogs**: each medium's "want to watch/play/read" list lives on its own page at `content/<medium>/backlog/_index.md` (URL `/<medium>/backlog/`), for anime, movies, tv-series, games, and reading. Data stays in `data/<medium>-backlog.toml` (books use `data/book-backlog.toml`). Rendered by `templates/backlog.html` (the generic one: movies/tv-series/games/reading) or `templates/anime-backlog.html` (anime, which has Priority/Texture tiers and category subheadings). The recommendations page keeps an `id="backlog"` (or `id="want-to-read"`) callout linking to it so old `/<medium>/#backlog` deep links still resolve. The Library grid card for each of these media shows paired **Recommendations** / **Backlog** buttons (`.library-btn`). Music's backlog is effectively empty, so it stays a plain single card.
- **YouTube & Podcasts**: `content/listening/_index.md` — YouTube podcasts and videos grouped by year (newest first within each year). When a new year starts, add a new `## YYYY` heading and `<div class="listening-gallery">` section above the previous year.
- **Reading**: `content/reading/_index.md` — book recommendations grouped by theme plus book backlog
- **Explore**: `content/explore/` — standalone entry points to the interactive simulations that live inside the essays. Three pages grouped by subject; each demo is an `<h2>` with a stable anchor, listed in the page's `[extra].demos` as `"anchor|Title"` pairs, which is what `templates/explore.html` and the on-page jump list read. Adding a simulation means adding the section *and* its `demos` entry. Each entry states a question, embeds the existing shortcode, gives a guided experiment, and states assumptions and limits — the demos are models that generate their own data, never fits to real market data, and the pages have to say so.
- **About**: `content/about/_index.md`

## Thumbnails

Every article and series episode **must** have a `header_image` in its `[extra]` frontmatter. Two styles are allowed:

- A **painting** stored in `static/images/paintings/` (caption gives title, artist, year, and source).
- A **Palladium Magazine-style photograph** stored in `static/images/photos/`: evocative, cinematic, often natural, architectural, or atmospheric (murmurations, dunes, storms, structures, the cosmos). Use public-domain or Creative Commons images and **always credit the photographer, license, and source in the caption**.

Each header image **must be unique** — never reuse the same painting or photo across two articles or series episodes. Talks use a `thumbnail` field instead (stored in `static/images/talks/`). These images are displayed on the homepage timeline, `/articles/` listing, and `/series/` listing.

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

Home — Articles — Series — Talks — Explore — Library — About

Library groups: Anime & Animation, Movies, Series, Games, Music, YouTube & Podcasts, Reading, Sources
