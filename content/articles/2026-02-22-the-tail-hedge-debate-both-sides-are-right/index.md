+++
title = "The Tail Hedge Debate: Spitznagel Is Right, AQR Is Answering the Wrong Question"
date = "2026-02-22"
description = "AQR says tail hedging via puts is a waste of money. Universa says it enhances compounding. We tested both claims with 17 years of real SPY options data. AQR is formally correct about a strategy nobody runs. Spitznagel's actual strategy — leveraged deep OTM puts — wins on every metric."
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

There's a debate in quantitative finance that's been going on for over a decade: **should you buy deep out-of-the-money puts to protect your equity portfolio?**

On one side, AQR Capital Management — one of the largest hedge funds in the world — published ["Chasing Your Own Tail (Risk)"](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf) arguing that tail hedging via options **systematically costs more than it saves**. On the other side, Mark Spitznagel at Universa Investments — Nassim Taleb's fund — claims a small allocation to deep OTM puts **improves long-term compounding** and has delivered 3,612% returns in a single month (March 2020).

We tested both claims empirically. Using [our open-source options backtester](https://github.com/lambdaclass/options_backtester) with **17 years of real SPY options data (2008–2025)**, covering three major crashes (GFC, COVID, 2022 bear market), we ran both strategies.

**The result: Spitznagel is right. AQR is debating a strategy that nobody actually runs.**

<!-- more -->

## The Variance Risk Premium

Before getting into the debate, you need to understand one concept. The **Variance Risk Premium (VRP)** is the difference between implied and realized variance:

$$\text{VRP} = \sigma^2\_{\text{implied}} - \sigma^2\_{\text{realized}}$$

[Carr & Wu (2009)](https://academic.oup.com/rfs/article-abstract/22/3/1311/1581057) showed that implied volatility consistently exceeds realized volatility. This means **option sellers collect a premium on average**, like insurance companies. And option buyers systematically overpay, like policyholders.

This is why [Roni Israelov (2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) titled his paper *"Pathetic Protection: The Elusive Benefits of Protective Puts"* — buying puts is paying insurance that almost never pays off enough to cover its cost.

AQR stops here. Puts lose money on average. Case closed. But this misses the entire point.

## The Geometric Return Argument

Spitznagel's insight is deeper. The geometric (compound) return is approximately:

$$G \approx \mu - \frac{\sigma^2}{2}$$

The $\frac{\sigma^2}{2}$ term is the **variance drain** — the cost of volatility on compounding. If you invest 100, gain 50% one year, and lose 50% the next, your arithmetic mean return is 0%. But you end up with 75. You **lost 25%** despite "average" zero returns.

On actual SPY data (2008–2025):
- Arithmetic mean return: **12.50%/yr**
- Geometric mean return: **11.07%/yr**
- Variance drain: **1.43%/yr**

During the 2008 financial crisis, the rolling variance drain peaked at **10.5%/yr**. That's how much volatility was costing in compounding terms.

Spitznagel's argument: if deep OTM puts reduce the severity of crashes enough to lower $\sigma^2$ significantly, the compounding benefit exceeds the put premium cost. Not by a little — by a lot.

## AQR Is Debating a Straw Man

This is where the debate falls apart. **AQR and Spitznagel aren't testing the same strategy.**

### What AQR tests

AQR tests portfolios where you take money *out* of equities to buy puts:

$$R\_{\text{portfolio}} = (1-w) \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

With $w = 1\%$: you hold 99% SPY + 1% in puts. Stocks + puts = 100%.

This is a straw man. **Nobody runs this.** You're replacing a high-return asset with a negative expected value hedge. Of course it loses.

### What Spitznagel actually proposes

Spitznagel keeps **100% in equities** and adds a small deep OTM put overlay on top. Total exposure exceeds 100% — this is leverage, but not normal leverage:

$$R\_{\text{portfolio}} = 1.0 \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

The crucial difference: normal leverage (say, 1.03x SPY) amplifies both gains *and* losses. Your drawdowns get worse. But deep OTM puts provide **convex leverage** — during calm markets, you bleed a tiny premium. During crashes, the puts explode in value. Your max drawdown is *better* despite having more than 100% exposure.

This is the asymmetry AQR completely misses. The leverage isn't a risk — it's the whole point.

## The Evidence

We tested both framings with deep OTM puts (delta -0.10 to -0.02, DTE 90–180 days) on real SPY options data.

### AQR framing (no leverage): puts always lose

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| SPY only | +11.11% | — | -51.9% |
| 99.9% SPY + 0.1% deep OTM | +10.27% | **-0.78%** | -52.1% |
| 99.5% SPY + 0.5% deep OTM | +7.07% | **-3.98%** | -51.7% |
| 99% SPY + 1% deep OTM | +3.15% | **-7.90%** | -50.8% |
| 96.7% SPY + 3.3% deep OTM | -14.63% | **-25.68%** | -94.2% |

Every configuration underperforms. AQR is formally correct — **about a strategy nobody uses**.

### Spitznagel framing (leveraged): every configuration wins

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY (baseline) | +11.11% | — | -51.9% |
| 100% SPY + 0.05% deep OTM | +11.37% | **+0.32%** | -51.6% |
| 100% SPY + 0.1% deep OTM | +11.63% | **+0.58%** | -51.4% |
| 100% SPY + 0.2% deep OTM | +12.14% | **+1.09%** | -50.7% |
| 100% SPY + 0.5% deep OTM | +13.79% | **+2.75%** | -48.1% |
| 100% SPY + 1.0% deep OTM | +16.46% | **+5.41%** | -45.0% |
| 100% SPY + 2.0% deep OTM | +21.78% | **+10.74%** | -38.5% |
| 100% SPY + 3.3% deep OTM | +28.78% | **+17.74%** | -31.9% |

**Every configuration outperforms.** Higher returns *and* lower drawdowns at every budget level. This is not what normal leverage looks like — normal leverage would make drawdowns worse.

### The convexity is real

The leverage is tiny. 100% SPY + 0.5% puts = 1.005x total exposure. That's not meaningful linear leverage. But the excess return is +2.75%/yr and max drawdown improves by 3.8 percentage points. A 0.5% budget produces outsized results because deep OTM puts have enormous convexity — their delta approaches 1.0 during crashes.

With standard OTM puts (delta -0.25 to -0.10) the leveraged framing also works:

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY + 0.1% std OTM | +12.11% | **+1.07%** | -50.9% |
| 100% SPY + 0.5% std OTM | +16.16% | **+5.11%** | -47.0% |
| 100% SPY + 1.0% std OTM | +21.35% | **+10.31%** | -41.9% |

Deep OTM puts are more capital-efficient per dollar spent, but both flavors work in the leveraged framing.

## Why the Leverage Isn't Dangerous

This is the key point AQR misses entirely.

Normal leverage amplifies everything: you go from -51.9% to something worse. But put-based leverage has a bounded downside. If you spend 0.5% of your portfolio on puts and those puts expire worthless, you lose 0.5%. That's it. The downside is the premium. The upside during a crash is 10x, 50x, or more.

The data shows this clearly. At every budget level:
- **Returns improve** — because crash payoffs more than compensate for premium bleed
- **Max drawdown improves** — because puts pay off exactly when you're losing the most
- **You don't get margin called** — because the puts are fully paid for

This is not a hidden risk. It's a convex payoff profile funded by a small, known, bounded cost. The worst case is that you bleed 0.5%/yr of premium during a long calm stretch. The best case is that a crash turns a -50% drawdown into a -30% drawdown while your puts return 20x.

## The Real-World Edge

Our backtester uses monthly rebalancing with a simple rule: buy the cheapest deep OTM put available in the delta/DTE range. Universa's actual implementation is far more sophisticated:

1. **Active roll management**: they roll puts to maintain optimal convexity, not just on a monthly schedule
2. **Crash reinvestment**: they reinvest put profits at crash lows, buying equities when they're cheapest. This compounds the advantage — the put payoff isn't just protection, it's dry powder for buying the dip
3. **Cross-asset diversification**: not just SPY puts, but a portfolio of tail hedges across markets

Our results are a floor, not a ceiling, for what Spitznagel's strategy actually delivers.

## Other Findings

Beyond the tail hedge debate, we tested 10 options overlay strategies against academic paper claims:

- **Selling options works**: covered calls, put-writing, and short strangles harvest the VRP and outperform on a risk-adjusted basis. Confirmed by [Whaley (2002)](https://jod.iijournals.com/content/10/2/35) and [Neuberger Berman](https://www.nb.com/documents/public/global/wp_index_option_writing_strategy_benchmarks.pdf).
- **OTM calls add modest alpha**: buying OTM calls in a trending market captures momentum. ~0.8–1.4%/yr excess return.
- **Macro signals don't help**: VIX, Buffett Indicator, and Tobin's Q rolling median filters don't improve put timing.
- **Collars have hidden costs**: [Israelov & Klein (2015)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2704518) were right — collars reduce equity premium capture.

## The Code

Everything is open source. The backtester, all 11 notebooks with executed results, sweep scripts, and the full academic reference list:

**[github.com/lambdaclass/options_backtester](https://github.com/lambdaclass/options_backtester)**

Key notebooks:
- [spitznagel_case.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/spitznagel_case.ipynb) — the full Spitznagel analysis with both framings
- [paper_comparison.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/paper_comparison.ipynb) — 10 strategies vs academic claims
- [tail_hedge_debate.ipynb](https://github.com/lambdaclass/options_backtester/blob/master/notebooks/tail_hedge_debate.ipynb) — AQR vs Universa side by side

## References

- Carr, P. & Wu, L. (2009). *Variance Risk Premiums*. Review of Financial Studies, 22(3).
- Ilmanen, A. & Israelov, R. (2018). *Chasing Your Own Tail (Risk)*. AQR White Paper.
- Israelov, R. (2017). *Pathetic Protection: The Elusive Benefits of Protective Puts*. J. Alternative Investments.
- Spitznagel, M. (2021). *Safe Haven: Investing for Financial Storms*. Wiley.
- Whaley, R. (2002). *Return and Risk of CBOE Buy Write Monthly Index*. J. Derivatives.
- See [REFERENCES.md](https://github.com/lambdaclass/options_backtester/blob/master/REFERENCES.md) for 25+ more papers.
