# Source of federicocarrone.com 

This is the source code of the [federicocarrone.com] website.

This site is built with [Zola] and a Nix dev shell:

```sh
$ make watch
```

or directly:

```sh
$ nix develop --extra-experimental-features 'nix-command flakes' --command zola serve
```

The Makefile routes build tooling through `nix develop`.

Checks:

```sh
$ make check
```

## Organisations

* `content` contains the… content (no kidding) of the site, be `articles` and
  `series`,
* `static` contains “static files” like the images or the CSS stylesheets.
* `templates` contains the templates that puts everything together to make this
  beautiful website.

## License

Copyright to Federico Carrone, with a BSD-3-Clause, see the `LICENSE.md` file to
learn more.


[federicocarrone.com]: https://federicocarrone.com
[Zola]: https://www.getzola.org/
