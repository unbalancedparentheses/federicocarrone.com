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
- **Anime & Animation**: `content/anime/_index.md` — anime and animation recommendations plus backlog
- **Movies**: `content/movies/_index.md` — movie recommendations by genre plus backlog
- **Series**: `content/tv-series/_index.md` — TV series recommendations plus backlog (URL is `/tv-series/` to avoid conflict with blog series)
- **Games**: `content/games/_index.md` — game recommendations plus backlog (sorted by Metacritic rating)
- **YouTube & Podcasts**: `content/listening/_index.md` — YouTube podcasts and videos grouped by year (newest first within each year). When a new year starts, add a new `## YYYY` heading and `<div class="listening-gallery">` section above the previous year.
- **Reading**: `content/reading/_index.md` — book recommendations grouped by theme plus book backlog
- **About**: `content/about/_index.md`

## Thumbnails

Every article and series episode **must** have a `header_image` in its `[extra]` frontmatter (a painting stored in `static/images/paintings/`). Talks use a `thumbnail` field instead (stored in `static/images/talks/`). These images are displayed on the homepage timeline, `/articles/` listing, and `/series/` listing.

Example article/series episode frontmatter:
```toml
[extra]
header_image = "/images/paintings/nighthawks.webp"
header_image_caption = "<em>Nighthawks</em>, Edward Hopper, 1942"
header_image_alt = "Description of the painting"
```

Example talk frontmatter:
```toml
[extra]
thumbnail = "talk-name.jpg"
```

## Navbar Order

Home — Articles — Series — Talks — Library — About

Library groups: Anime & Animation, Movies, Series, Games, Music, YouTube & Podcasts, Reading, Sources
