+++
title = "The Tail Hedge Debate: Both Sides Are Right"
date = "2026-02-22"
description = "AQR says tail hedging via puts is a waste of money. Universa says it enhances compounding. We tested both claims with 17 years of real SPY options data. The answer depends entirely on how you frame the portfolio."
[taxonomies]
keywords=["options", "tail hedging", "Spitznagel", "AQR", "volatility", "SPY", "backtesting"]
[extra]
author = "Federico Carrone"
pinned = false
entry_point = "For investors and quants interested in tail risk hedging. Answers: is buying puts a waste of money or a compounding enhancer?"
header_image = "/images/paintings/wanderer.webp"
header_image_caption = "<em>Wanderer above the Sea of Fog</em>, Caspar David Friedrich, 1818"
header_image_alt = "A man standing on a rocky precipice overlooking a foggy landscape"
+++

There's a debate in quantitative finance that's been going on for over a decade: **should you buy deep out-of-the-money puts to protect your equity portfolio?**

On one side, AQR Capital Management — one of the largest hedge funds in the world — published ["Chasing Your Own Tail (Risk)"](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf) arguing that tail hedging via options **systematically costs more than it saves**. On the other side, Mark Spitznagel at Universa Investments — Nassim Taleb's fund — claims a small allocation to deep OTM puts **improves long-term compounding** and has delivered 3,612% returns in a single month (March 2020).

We decided to test both claims empirically. Using [our open-source options backtester](https://github.com/lambdaclass/options_backtester) with **17 years of real SPY options data (2008-2025)**, covering three major crashes (GFC, COVID, 2022 bear market), we ran both strategies.

**The result: both sides are right. They're just testing different things.**

## The Variance Risk Premium

Before getting into the debate, you need to understand one concept. The **Variance Risk Premium (VRP)** is the difference between implied and realized variance:

$$\text{VRP} = \sigma^2\_{\text{implied}} - \sigma^2\_{\text{realized}}$$

[Carr & Wu (2009)](https://academic.oup.com/rfs/article-abstract/22/3/1311/1581057) showed that implied volatility consistently exceeds realized volatility. This means **option sellers collect a premium on average**, like insurance companies. And option buyers systematically overpay, like policyholders.

This is why [Roni Israelov (2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) titled his paper *"Pathetic Protection: The Elusive Benefits of Protective Puts"* — buying puts is paying insurance that almost never pays off enough to cover its cost.

So far, AQR seems right.

## The Geometric Return Argument

But Spitznagel argues there's something deeper going on. The geometric (compound) return is approximately:

$$G \approx \mu - \frac{\sigma^2}{2}$$

The $\frac{\sigma^2}{2}$ term is the **variance drain** — the cost of volatility on compounding. If you invest \$100, gain 50% one year, and lose 50% the next, your arithmetic mean return is 0%. But you end up with \$75. You **lost 25%** despite "average" zero returns.

On actual SPY data (2008-2025):
- Arithmetic mean return: **12.50%/yr**
- Geometric mean return: **11.07%/yr**
- Variance drain: **1.43%/yr**

During the 2008 financial crisis, the rolling variance drain peaked at **10.5%/yr**. That's how much volatility was costing in compounding terms.

Spitznagel's claim: if you can reduce the severity of crashes (and thus $\sigma^2$), the compounding benefit exceeds the put premium cost.

## The Two Framings

This is where the debate falls apart — **AQR and Spitznagel aren't testing the same thing**.

### AQR's framing: reduce equity to fund puts

AQR tests portfolios where you take money *out* of equities to buy puts:

$$R\_{\text{portfolio}} = (1-w) \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

With $w = 1\%$: you hold 99% SPY + 1% in puts. Stocks + puts = 100%.

### Spitznagel's framing: keep full equity, add puts on top

Spitznagel keeps **100% in equities** and adds puts using a separate budget. Total exposure exceeds 100% — this is leverage:

$$R\_{\text{portfolio}} = 1.0 \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

## Our Results

We tested both framings with deep OTM puts (delta -0.10 to -0.02, DTE 90-180 days) on real SPY options data.

### AQR framing (no leverage): puts always lose

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| SPY only | +11.11% | — | -51.9% |
| 99.9% SPY + 0.1% deep OTM | +10.27% | **-0.78%** | -52.1% |
| 99% SPY + 1% deep OTM | +3.15% | **-7.90%** | -50.8% |
| 96.7% SPY + 3.3% deep OTM | -14.63% | **-25.68%** | -94.2% |

Every configuration underperforms. AQR is right: in this framing, puts are a drag.

### Spitznagel framing (leveraged): puts outperform

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY (baseline) | +11.11% | — | -51.9% |
| 100% SPY + 0.1% deep OTM | +11.63% | **+0.58%** | -51.4% |
| 100% SPY + 0.5% deep OTM | +13.79% | **+2.75%** | -48.1% |
| 100% SPY + 1.0% deep OTM | +16.46% | **+5.41%** | -45.0% |
| 100% SPY + 2.0% deep OTM | +21.78% | **+10.74%** | -38.5% |
| 100% SPY + 3.3% deep OTM | +28.78% | **+17.74%** | -31.9% |

Every configuration outperforms. And the drawdown reduction is real: from -51.9% (SPY alone) down to -31.9% with 3.3% deep OTM puts.

## What's Really Going On

The leveraged configs show massive outperformance, but there's an important nuance: **this is partly leverage, not pure alpha**. Adding puts via a budget callable means total portfolio exposure exceeds 100%. The puts create implicit leverage because their payoff amplifies during crashes while the full equity position is maintained.

But here's the thing Spitznagel gets right: **the leverage is asymmetric**. Deep OTM puts provide convex payoff — they don't just add linear leverage. During calm markets, the puts decay slowly (small cost). During crashes, they pay off enormously (large gain). This asymmetry means:

1. **Drawdown reduction is genuine** — from -51.9% to -31.9%
2. **The reduced drawdown allows you to stay invested** — most investors panic-sell during -50% drawdowns
3. **The geometric return benefits from lower variance** — even though you're paying premium

The real-world Universa implementation adds another layer: they actively reinvest put profits at crash lows, buying equities when they're cheapest. Our backtester doesn't capture this reinvestment effect, which would make the results even more favorable to Spitznagel.

## Both Are Right

$$\text{AQR tests: } (1-w) \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}} \quad \text{(always loses)}$$

$$\text{Spitznagel tests: } 1.0 \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}} \quad \text{(leverage + protection)}$$

They're not testing the same thing:

- **AQR is right** that puts have negative expected value. Implied vol > realized vol, always.
- **Spitznagel is right** that leverage + crash protection can improve the geometric growth rate.
- The debate is really about **whether leverage with tail protection is a free lunch or a hidden risk**.

## Other Findings

Beyond the tail hedge debate, we tested 10 options overlay strategies against academic paper claims. Some highlights:

- **Selling options works**: covered calls, put-writing, and short strangles harvest the VRP and outperform on a risk-adjusted basis. Confirmed by [Whaley (2002)](https://jod.iijournals.com/content/10/2/35) and [Neuberger Berman](https://www.nb.com/documents/public/global/wp_index_option_writing_strategy_benchmarks.pdf).
- **OTM calls add modest alpha**: buying OTM calls in a trending market captures momentum. ~0.8-1.4%/yr excess return.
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
