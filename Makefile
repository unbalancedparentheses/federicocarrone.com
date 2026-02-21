.PHONY: all build build-css watch check test-scripts check-python check-js check-shell check-site add-video fetch-posters optimize-images

NIX_RUN = nix develop --extra-experimental-features 'nix-command flakes' --command

all: build-css build

build:
	$(NIX_RUN) zola build

build-css:
	$(NIX_RUN) lightningcss static/style/*.css --minify --output-dir static/style/min/

watch: build-css
	$(NIX_RUN) zola serve

check: check-python check-js check-shell check-site

test-scripts: check-python check-shell

check-python:
	$(NIX_RUN) python3 -m py_compile scripts/*.py

check-js:
	$(NIX_RUN) sh -c 'for f in static/js/*.js; do node --check "$$f"; done'

check-shell:
	$(NIX_RUN) bash -n scripts/*.sh

check-site:
	$(NIX_RUN) zola check --skip-external-links

add-video:
	$(NIX_RUN) python3 scripts/add-video.py "$(URL)"

fetch-posters:
	$(NIX_RUN) python3 scripts/fetch_posters.py

optimize-images:
	$(NIX_RUN) bash -c 'find static/images -name "*.jpg" -exec jpegoptim --strip-all --max=85 {} + && find static/images -name "*.png" -exec oxipng -o2 --strip safe {} +'
