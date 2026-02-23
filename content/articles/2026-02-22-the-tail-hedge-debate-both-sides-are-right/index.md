+++
title = "The Tail Hedge Debate: Spitznagel Is Right, AQR Is Answering the Wrong Question"
date = "2026-02-22"
description = "We tested Spitznagel's tail hedging strategy and AQR's critique with 17 years of real SPY options data. AQR is correct about a strategy nobody runs. Spitznagel's actual strategy, leveraged deep OTM puts, wins on every metric."
[taxonomies]
keywords=["options", "tail hedging", "Spitznagel", "AQR", "volatility", "SPY", "backtesting"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/paintings/storm-on-the-sea-of-galilee.webp"
header_image_caption = "<em>The Storm on the Sea of Galilee</em>, Rembrandt, 1633"
header_image_alt = "A ship caught in a violent storm with the disciples struggling against the wind and waves"
+++

Should you buy deep out-of-the-money puts to protect an equity portfolio?

AQR says no. In ["Chasing Your Own Tail (Risk)"](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf), they argue that protective puts systematically cost more than they save. Spitznagel at Universa says yes — that a small OTM put allocation improves long-term geometric growth. Universa returned 3,612% in March 2020.

We tested both claims with [our open-source options backtester](https://github.com/lambdaclass/options_backtester) on 17 years of SPY options data (2008–2025), spanning the GFC, COVID, and the 2022 bear market.

Spitznagel is right. AQR is testing a different strategy.

<!-- more -->

## Variance risk premium

The VRP is the spread between implied and realized variance:

$$\text{VRP} = \sigma^2\_{\text{implied}} - \sigma^2\_{\text{realized}}$$

[Carr and Wu (2009)](https://academic.oup.com/rfs/article-abstract/22/3/1311/1581057) documented that this spread is persistently positive. Put buyers pay more than fair value on average. [Israelov (2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) confirmed this — he called protective puts "pathetic protection."

AQR's analysis stops at the first moment. Puts have negative expected return. Therefore they reduce portfolio performance. QED.

This reasoning is incomplete. Expected return is a first-moment property. Compounding is a second-moment phenomenon.

## Variance drain and log-wealth

The geometric growth rate is:

$$G \approx \mu - \frac{\sigma^2}{2}$$

The $\frac{\sigma^2}{2}$ term is the variance drain. It is the price you pay for volatility in compounding terms. A portfolio with arithmetic mean 0% and volatility 50% does not stay flat — it decays. Gain 50%, lose 50%: you have 75 on a base of 100. The drain is quadratic in $\sigma$, so large drawdowns are disproportionately costly to long-run wealth.

On SPY (2008–2025):
- Arithmetic mean: 12.50%/yr
- Geometric mean: 11.07%/yr
- Variance drain: 1.43%/yr
- Peak rolling drain (GFC): 10.5%/yr

Spitznagel's thesis operates at the second moment. If puts reduce portfolio variance by truncating left-tail returns, the reduction in $\frac{\sigma^2}{2}$ can exceed the premium paid. The put has negative first-moment contribution but positive second-moment contribution. Whether the net effect on $G$ is positive is an empirical question.

## The framing problem

AQR and Spitznagel test different portfolios.

AQR sells equity to fund puts:

$$R\_{\text{portfolio}} = (1-w) \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

At $w = 1\%$: 99% SPY, 1% puts. Total notional: 100%.

This is a capital allocation trade-off. You are substituting a positive-drift asset for a negative-drift instrument. It always underperforms in expectation, and it underperforms empirically across all horizons in our data. AQR is correct about this formulation.

Spitznagel's formulation is different. Keep 100% equity, add puts from a separate budget:

$$R\_{\text{portfolio}} = 1.0 \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

Total notional exceeds 100%. This is leverage. But it is not standard leverage. Borrowing to buy 1.03x SPY amplifies returns linearly in both directions — gains and losses scale by the same factor, and max drawdown worsens proportionally.

Puts provide convex leverage. The position's delta to SPY increases as the market falls: a deep OTM put at delta -0.05 moves toward delta -1.0 during a crash. In calm markets the premium bleed is small and approximately linear. In a crash the payoff is nonlinear. The leverage ratio of the position is path-dependent and negatively correlated with the market.

AQR's analysis does not address this formulation.

## Results

All tests use deep OTM puts: delta -0.10 to -0.02, DTE 90–180 days, monthly roll.

### AQR framing: capital reallocation

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| SPY only | +11.11% | — | -51.9% |
| 99.9% SPY + 0.1% deep OTM | +10.27% | -0.78% | -52.1% |
| 99.5% SPY + 0.5% deep OTM | +7.07% | -3.98% | -51.7% |
| 99% SPY + 1% deep OTM | +3.15% | -7.90% | -50.8% |
| 96.7% SPY + 3.3% deep OTM | -14.63% | -25.68% | -94.2% |

Every configuration underperforms SPY. As the put allocation increases, performance degrades monotonically. At 3.3%, the strategy loses 14.63%/yr and suffers a 94.2% max drawdown — worse than unhedged equity. AQR is right about this portfolio construction. But nobody, including Spitznagel, proposes this.

### Spitznagel framing: 100% equity plus put overlay

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY (baseline) | +11.11% | — | -51.9% |
| 100% SPY + 0.05% deep OTM | +11.37% | +0.32% | -51.6% |
| 100% SPY + 0.1% deep OTM | +11.63% | +0.58% | -51.4% |
| 100% SPY + 0.2% deep OTM | +12.14% | +1.09% | -50.7% |
| 100% SPY + 0.5% deep OTM | +13.79% | +2.75% | -48.1% |
| 100% SPY + 1.0% deep OTM | +16.46% | +5.41% | -45.0% |
| 100% SPY + 2.0% deep OTM | +21.78% | +10.74% | -38.5% |
| 100% SPY + 3.3% deep OTM | +28.78% | +17.74% | -31.9% |

Every configuration outperforms SPY. Both annual return and max drawdown improve monotonically with budget size. At 0.5% budget — total notional 100.5% — excess return is +2.75%/yr and max drawdown improves by 3.8pp. The 0.5% of linear leverage does not explain +2.75% of excess return. The explanation is gamma: as SPY falls, put delta increases, so the hedge position grows into the drawdown.

Standard OTM puts (delta -0.25 to -0.10) in the same framing:

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY + 0.1% std OTM | +12.11% | +1.07% | -50.9% |
| 100% SPY + 0.5% std OTM | +16.16% | +5.11% | -47.0% |
| 100% SPY + 1.0% std OTM | +21.35% | +10.31% | -41.9% |

Deep OTM puts are more capital-efficient on a per-dollar basis. Both classes of puts produce positive excess return in the leveraged framing.

## Risk profile

The risk profile of this leverage is fundamentally different from margin.

Margin: borrow to buy 1.5x SPY. A 50% decline costs 75% of equity. Margin call possible.

Put overlay: 100% SPY + 0.5% in puts. A 50% decline costs roughly 48% of equity — the puts pay off during the decline. No margin call. The maximum loss per put position is the premium paid, which is known at entry.

In our data, returns and drawdowns both improve at every budget level. The reason is that the premium bleed is linear and small (first moment cost), while the variance reduction from truncated left tails is quadratic (second moment benefit). On this sample, three crashes in 17 years generate enough convex payoff to dominate the premium.

A fair objection: 17 years with three crashes may overstate the long-run crash frequency. A 20-year calm stretch would bleed premium without payoff. The counter-argument is that the premium is very small (0.1%–0.5%/yr), so the break-even crash frequency is low.

## Implementation notes

Our backtester uses monthly rebalancing: buy the cheapest deep OTM put available in the delta/DTE range. Universa's implementation is more sophisticated — continuous roll management to maintain gamma exposure, reinvestment of put profits into equities at crash lows, and cross-asset tail hedges. Our results are a lower bound on the actual strategy's performance.

## Code

The backtester and all notebooks are open source:

[github.com/lambdaclass/options_backtester](https://github.com/lambdaclass/options_backtester)

- [spitznagel_case.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/spitznagel_case.ipynb) — full analysis with both framings
- [paper_comparison.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/paper_comparison.ipynb) — 10 strategies vs academic claims
- [tail_hedge_debate.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/tail_hedge_debate.ipynb) — AQR vs Universa side by side

## References

- Carr, P. and Wu, L. (2009). *Variance Risk Premiums*. Review of Financial Studies, 22(3).
- Ilmanen, A. and Israelov, R. (2018). *Chasing Your Own Tail (Risk)*. AQR White Paper.
- Israelov, R. (2017). *Pathetic Protection: The Elusive Benefits of Protective Puts*. J. Alternative Investments.
- Spitznagel, M. (2021). *Safe Haven: Investing for Financial Storms*. Wiley.
- Whaley, R. (2002). *Return and Risk of CBOE Buy Write Monthly Index*. J. Derivatives.
- See [REFERENCES.md](https://github.com/lambdaclass/options_backtester/blob/master/REFERENCES.md) for the full list.
