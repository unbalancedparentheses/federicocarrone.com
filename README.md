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

## Leptokurtic Series: Future Articles

1. **Kelly Sizing on Real Data** — Simulate full Kelly vs half-Kelly vs quarter-Kelly on actual SPY returns over decades. Show the drawdown paths, convergence speed, and estimation error problem. The missing link between the theory (article 4) and the portfolio (article 3).

2. **The Volatility Risk Premium Paradox** — If puts are underpriced (buying them boosts geometric growth), why does selling vol consistently make money? The answer involves the difference between ATM vol (overpriced, mean-reverting) and deep OTM vol (underpriced, fat-tailed). Addresses the strongest counterargument to the tail hedging thesis.

3. **Cross-Asset Convexity: Where Is It Cheapest?** — Test the rates, FX carry, credit, and commodities sketches from the Jensen article with real data. Pick two or three markets and run backtests analogous to the SPY put overlay.

4. **Minsky Cycles in the Data** — Test stability-breeds-fragility empirically. Measure whether periods of low realized vol, tight credit spreads, and compressed VIX predict subsequent crash severity. Connects Minsky (article 4) to the crash detection toolkit (article 2).

5. **Ergodicity Simulations: Seeing the Divergence** — Simulate 1,000 agents compounding over 50 years under identical return distributions. Show the ensemble average (looks fine) vs the median path (catastrophic) vs the Kelly-sized path. Make the core claim of the series visual and undeniable.

## License

Copyright to Federico Carrone, with a BSD-3-Clause, see the `LICENSE.md` file to
learn more.


[federicocarrone.com]: https://federicocarrone.com
[Zola]: https://www.getzola.org/
