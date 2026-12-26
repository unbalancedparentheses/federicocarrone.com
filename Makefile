.PHONY: uba uba-todo check-translations stamp-translations all build build-css watch check test test-scripts test-site test-built machine-readable check-python check-js check-site check-generated check-links check-ai generate-collections generate-explore-map generate-ideas generate-related generate-search-index generate-worklog new-article new-episode add-video add-art fetch-posters fetch-backlog-posters fetch-backlog-logos optimize-images lighthouse figures

NIX_RUN = nix develop --extra-experimental-features 'nix-command flakes' --command

all: build-css build

build: generate-collections generate-search-index
	$(NIX_RUN) zola build
	$(NIX_RUN) python3 scripts/add_image_dimensions.py
	$(NIX_RUN) python3 scripts/export_markdown.py
	$(NIX_RUN) python3 scripts/enrich_rss.py
	$(NIX_RUN) python3 scripts/sitemap_lastmod.py
	$(NIX_RUN) python3 scripts/prune_processed_images.py

build-css:
	$(NIX_RUN) lightningcss static/style/*.css --minify --output-dir static/style/min/

watch: build-css generate-collections generate-search-index
	$(NIX_RUN) zola serve

check: check-python check-js check-site check-generated check-translations

test: check-python check-js check-site test-site

machine-readable: test-site

test-scripts: check-python

test-site:
	$(NIX_RUN) python3 scripts/test_site.py

test-built:
	$(NIX_RUN) python3 scripts/test_site.py --public
	$(NIX_RUN) python3 scripts/test_seo.py public

check-generated:
	$(NIX_RUN) python3 scripts/generate_collections.py --check
	$(NIX_RUN) python3 scripts/generate_explore_map.py --check
	$(NIX_RUN) python3 scripts/generate_ideas.py --check
	$(NIX_RUN) python3 scripts/generate_related.py --check

generate-explore-map:
	$(NIX_RUN) python3 scripts/generate_explore_map.py

generate-ideas:
	$(NIX_RUN) python3 scripts/generate_ideas.py

generate-related:
	$(NIX_RUN) python3 scripts/generate_related.py

# The Work page's GitHub calendar (CI refreshes it on every deploy and daily).
generate-worklog:
	$(NIX_RUN) python3 scripts/generate_worklog.py

generate-search-index:
	$(NIX_RUN) python3 scripts/generate_search_index.py

new-article:
	@test -n "$(SLUG)" && test -n "$(TITLE)" || { echo 'Usage: make new-article SLUG=my-slug TITLE="My Title"'; exit 1; }
	$(NIX_RUN) python3 scripts/new_post.py article "$(SLUG)" "$(TITLE)"

new-episode:
	@test -n "$(SERIES)" && test -n "$(SLUG)" && test -n "$(TITLE)" || { echo 'Usage: make new-episode SERIES=leptokurtic SLUG=my-slug TITLE="My Title"'; exit 1; }
	$(NIX_RUN) python3 scripts/new_post.py episode "$(SERIES)" "$(SLUG)" "$(TITLE)"

check-python:
	$(NIX_RUN) python3 -m py_compile scripts/*.py uba/scripts/*.py

UBA_RUN = nix shell --extra-experimental-features 'nix-command flakes' nixpkgs\#pandoc nixpkgs\#typst nixpkgs\#python3 --command

uba:
	$(UBA_RUN) python3 uba/scripts/run.py

uba-todo:
	$(UBA_RUN) python3 uba/scripts/run.py --todo

check-js:
	$(NIX_RUN) sh -c 'for f in static/js/*.js; do node --check "$$f"; done'

# Spanish pages against their English originals (structure, voseo, staleness).
check-translations:
	$(NIX_RUN) python3 scripts/check_translations.py

# After translating or re-translating a page, record the English it came from.
stamp-translations:
	$(NIX_RUN) python3 scripts/check_translations.py --stamp $(FILES)

check-site:
	$(NIX_RUN) zola check --skip-external-links

# Not part of `make check`: it hits the network, so it is slow and fails on
# whatever happens to be down. Run it now and then, and before a release.
check-links:
	$(NIX_RUN) python3 scripts/check_links.py

check-ai:
	@test -n "$(FILE)" || { echo "Usage: make check-ai FILE=content/articles/<article>/index.md"; exit 1; }
	$(NIX_RUN) python3 pangram.py $(FILE)

add-video:
	$(NIX_RUN) python3 scripts/add-video.py "$(URL)"

# A Magic card from Scryfall: make add-art CARD="Force of Will" [SET=all]
# Any image:                   make add-art URL=https://... ID=my-slug
add-art:
	$(NIX_RUN) python3 scripts/add_art.py $(if $(CARD),--card "$(CARD)") $(if $(SET),--set "$(SET)") $(if $(URL),--url "$(URL)") $(if $(ID),--id "$(ID)")

fetch-posters:
	$(NIX_RUN) python3 scripts/fetch_posters.py

fetch-backlog-posters:
	$(NIX_RUN) python3 scripts/fetch_backlog_posters.py

fetch-backlog-logos:
	$(NIX_RUN) python3 scripts/fetch_backlog_logos.py

generate-collections:
	$(NIX_RUN) python3 scripts/generate_collections.py

figures:
	$(NIX_RUN) python3 scripts/generate_ising_figures.py
	$(NIX_RUN) python3 scripts/generate_soc_figures.py
	$(NIX_RUN) python3 scripts/generate_fte_figures.py
	$(NIX_RUN) python3 scripts/generate_reflexivity_figures.py
	$(NIX_RUN) python3 scripts/generate_warning_figures.py
	$(NIX_RUN) python3 scripts/generate_limits_figures.py
	$(NIX_RUN) python3 scripts/generate_spitznagel_figures.py
	$(NIX_RUN) python3 scripts/generate_realdata_figures.py
	$(NIX_RUN) python3 scripts/generate_inelastic_risk_figures.py
	$(NIX_RUN) python3 scripts/generate_one_path_figures.py

lighthouse:
	$(NIX_RUN) bash -c '\
		if [ -z "$$CHROME_PATH" ]; then \
			for p in \
				"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
				"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
				"$$(command -v chromium 2>/dev/null)" \
				"$$(command -v chromium-browser 2>/dev/null)" \
				"$$(command -v google-chrome-stable 2>/dev/null)"; do \
				if [ -x "$$p" ]; then export CHROME_PATH="$$p"; break; fi; \
			done; \
		fi; \
		if [ -z "$$CHROME_PATH" ]; then echo "No Chrome/Chromium found. Install Chrome, Brave, or chromium."; exit 1; fi; \
		echo "Using browser: $$CHROME_PATH"; \
		zola build && \
		python3 -m http.server 8765 -d public &>/dev/null & \
		SERVER_PID=$$!; \
		sleep 1; \
		npx lighthouse http://localhost:8765 \
			--output=html \
			--output-path=lighthouse-report.html \
			--chrome-flags="--headless --no-sandbox"; \
		kill $$SERVER_PID 2>/dev/null; \
		echo "Report saved to lighthouse-report.html"'

optimize-images:
	$(NIX_RUN) bash -c '\
		find static/images -type f \( -name "*.jpg" -o -name "*.jpeg" -o -name "*.png" -o -name "*.webp" \) -print0 | \
		while IFS= read -r -d "" f; do \
			mime=$$(file --mime-type -b "$$f"); \
			case "$$mime" in \
				image/jpeg) \
					jpegoptim --strip-all --max=85 "$$f" ;; \
				image/png) \
					oxipng -o2 --strip safe "$$f" ;; \
				image/webp) \
					if command -v cwebp >/dev/null 2>&1; then \
						tmp="$${f}.tmp.webp"; \
						cwebp -quiet -q 80 "$$f" -o "$$tmp" && mv "$$tmp" "$$f"; \
					else \
						echo "Skipping $$f: cwebp not available"; \
					fi ;; \
				*) \
					echo "Skipping $$f: unsupported mime type $$mime" ;; \
			esac; \
		done'
