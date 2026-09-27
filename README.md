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

## Crypto/Institutions

6. **Stablecoins as the Real Product** — Stablecoins are the first crypto institution that passed the ergodicity test: they survive because they solve a real problem (dollar access) in places where the local currency doesn't compound. USDT/USDC move more value than most national payment systems.

7. **MEV and the Microstructure of Decentralized Markets** — MEV is the crypto equivalent of front-running and order-flow toxicity. Connects Bouchaud's market microstructure critique (Leptokurtic) to on-chain markets. How does extraction affect the fat tails of DeFi?

## Technology/AI

8. **The Bitter Lesson Keeps Getting Bitterer** — Rich Sutton's bitter lesson (general methods + compute beat hand-engineered approaches) keeps proving true. The second-order implication: if general methods win, domain expertise becomes an input to prompts rather than a career.

9. **Why Formal Verification Still Hasn't Won** — Despite decades of progress, formal methods remain niche. Diagnose why (tooling, culture, incentives) and argue where the tipping point might be (AI-generated proofs, regulatory pressure, LLMs that can write Lean/Coq).

10. **The Elixir Thesis: Why the BEAM Still Matters** — The BEAM's model (lightweight processes, fault tolerance, hot code reloading) may be more relevant than ever in a world of distributed AI agents that need to be fault-tolerant and observable.

## Philosophy/Culture

11. **Legibility Kills What It Measures** — James Scott's *Seeing Like a State* argued that legibility destroys tacit knowledge. AI makes everything legible: code, taste, relationships, strategy. What happens to the things that only worked because they were illegible?

12. **The Competence Crisis Is a Selection Crisis** — Institutions select for compliance and credential rather than competence. AI accelerates this by making mediocre output "good enough." But the tail risk of incompetence is fat-tailed. Connects ergodicity/fat-tails thinking to institutional decay.

## Bridging Multiple Threads

13. **Ergodicity Beyond Finance** — Ergodicity applies to careers (one bad year can end you), to institutions (one crisis reveals fragility), to AI strategy (one misalignment event). The same Jensen's inequality logic applies wherever outcomes compound and ruin is absorbing.

14. **Antifragile Software** — Most software is fragile or at best robust. What would genuinely antifragile software look like? Erlang/BEAM's "let it crash," chaos engineering, property-based testing, and formal verification are all partial answers. Unify them under the same concavity/convexity framework from the Leptokurtic series.

## License

The site's code (templates, stylesheets, scripts, build tooling) is BSD-3-Clause,
Copyright Ivan Enderlin and Federico Carrone. See the `LICENSE` file.

The written content is not covered by that licence, and the paintings and
photographs used as header images carry their own licensing, credited in each
article's caption.


[federicocarrone.com]: https://federicocarrone.com
[Zola]: https://www.getzola.org/
