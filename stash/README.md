# Stash

Files kept in the repository but **not published**. Nothing here is copied into
`public/` by the Zola build, because only `static/` is.

## `paintings/`

Header-image candidates that no article or series episode currently references.
`make test` reports unreferenced files under `static/images/paintings/` as
warnings, and these 18 were the standing set — 4.9 MB that deployed on every
build while being reachable from no page.

They are kept rather than deleted because CLAUDE.md requires every header image
to be unique, so an unused painting is plausibly the one reserved for the next
essay rather than dead weight.

To use one, move it back:

    git mv stash/paintings/<name>.webp static/images/paintings/<name>.webp

and reference it from the article's `[extra] header_image`.
