+++
title = "The Tail Hedge Debate: Spitznagel Is Right, AQR Is Answering the Wrong Question"
slug = "the-tail-hedge-debate-spitznagel-is-right"
date = "2026-02-26"
updated = "2026-06-07"
description = "We tested Spitznagel's tail hedging strategy and AQR's critique with 17 years of real SPY options data. In the allocation-reducing framing AQR uses — selling SPY to fund puts — deep OTM puts lose at every budget. In the externally funded overlay Spitznagel actually proposes (100% SPY + put budget on top) deep OTM puts beat SPY, with the Sharpe ratio peaking near 0.5%-1.0% annual premium before reversing. Macro signals are useless for timing."
[taxonomies]
keywords=["options", "tail hedging", "Spitznagel", "AQR", "volatility", "SPY", "backtesting"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/paintings/turner-snow-storm.webp"
header_image_caption = "<em>Snow Storm: Steam-Boat off a Harbour's Mouth</em>, J. M. W. Turner, 1842. Tate Britain, London (public domain)."
header_image_alt = "A steamship is engulfed by spiraling currents of snow and seawater under a churning grey sky"
+++

[Stock markets crash](/series/leptokurtic/detecting-crashes-with-fat-tail-statistics/). The S&P 500 price index fell about 57% from October 9, 2007 to March 9, 2009, and about 34% from February 19, 2020 to March 23, 2020.[^sp500_2007_2009][^sp500_2020] A **put option** is a contract that pays you when the market falls below a certain price (the "strike"). If you hold stocks and also hold puts, the puts can offset some of your losses during a crash. The question is whether the cost of buying puts is worth the protection they provide.

There are two sides. AQR Capital Management published ["Chasing Your Own Tail (Risk)"](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf) ([Berger, Nielsen, and Villalon, 2011](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf)). They argue that buying puts systematically costs more than it saves. On the other side, Mark Spitznagel at Universa Investments, where Nassim Taleb is scientific advisor, argues that a small put allocation improves long-term returns ([Spitznagel, 2021](https://www.wiley.com/en-us/Safe+Haven%3A+Investing+for+Financial+Storms-p-9781119401797)). Universa reported a 3,612% gain in March 2020 (via an investor letter, as reported by Bloomberg).[^universa_2020]

We tested both claims with [our open-source options backtester](https://github.com/lambdaclass/options_portfolio_backtester) on 17 years of real SPY options data (2008 to 2025), covering three crashes: the 2008 financial crisis, COVID, and the 2022 bear market.

The version of the trade that survives the data is narrow but real: **cheap convexity, sized small**. AQR's published critique tests neither half of that. They use near-ATM puts (the most expensive form of crash protection per dollar of notional) inside the allocation-reducing framing (selling SPY to fund the puts, surrendering the equity premium that funds everything else). In that configuration deep OTM puts still lose against SPY. Spitznagel's externally funded overlay flips both choices: deep OTM puts, kept cheap, layered on top of full SPY exposure, sized small. At a 0.5%-1.0% annual premium the trade compounds. Past that budget the bleed dominates, the rate of convexity falls, and the strategy degrades — there is a sweet spot, not a monotonic dial.

All headline numbers below are gross of transaction costs, slippage, and taxes. Execution drag at the deep-OTM strikes — Israelov's strongest surviving objection — is on top of these gross numbers; we return to it in the limitations section.

<!-- more -->

## Why puts are expensive

To understand this debate, we need to start with how options are priced.

An option's price depends heavily on **implied volatility** (IV): the market's estimate of how much the stock price will move in the future. Higher expected movement means the option is worth more, because there's a greater chance it will end up profitable.

In practice, implied volatility is consistently higher than what actually materializes (**realized volatility**). This gap is called the **Variance Risk Premium** (VRP):

$$\text{VRP} = \sigma^2\_{\text{implied}} - \sigma^2\_{\text{realized}}$$

Think of it this way: $\sigma^2\_{\text{implied}}$ is what the market *expects* the variance to be. $\sigma^2\_{\text{realized}}$ is what *actually happens*. The difference is the premium that option buyers pay over fair value.

[Carr and Wu (2009)](https://academic.oup.com/rfs/article-abstract/22/3/1311/1581057) documented that this spread is persistently positive. Put buyers pay more than fair value on average. The reason is that investors are willing to overpay for crash protection, the same way homeowners overpay for fire insurance relative to the expected loss from fire. [Bollerslev, Tauchen, and Zhou (2009)](https://scholars.duke.edu/publication/732839) went further: they showed that the VRP is not just a cost: it *predicts* future stock returns. When the gap between implied and realized variance is wide, future equity returns tend to be higher. The same force that makes puts expensive (fear of crashes) also drives the equity premium that the stock portion of the portfolio earns.

[Israelov (2019)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) confirmed the negative average return of puts and titled his paper "Pathetic Protection: The Elusive Benefits of Protective Puts." The [CBOE S&P 500 Put Protection Index (PPUT)](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_SP_500_Put_Protection_Indices_Methodology.pdf) formalizes this as a benchmark: it holds the S&P 500 and buys monthly at-the-money (ATM) puts. It has underperformed the unhedged index over most periods. But ATM puts are the most expensive possible hedge: they have the highest theta decay and the lowest convexity. Testing ATM puts and concluding "puts don't work" is like testing a sedan on a racetrack and concluding "cars are slow." The deep OTM puts Spitznagel uses cost a fraction of ATM puts and have far more convexity.

AQR's argument stops here. Puts lose money on average. Therefore they hurt portfolio performance.

This reasoning is incomplete. It looks only at the average return of the put (the **first statistical moment**, the mean). It ignores what the put does to the volatility of the portfolio (the **second moment**, the variance). Compounding depends on both.

## How volatility destroys compounding

If you invest money and earn the same return every year, your wealth compounds smoothly. But if returns fluctuate, even with the same *average*, you end up with less. This is called [**variance drain**](/series/leptokurtic/at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/), and it's the key to understanding why Spitznagel's strategy works.

The geometric (compound) growth rate of a portfolio is approximately (for returns that are small relative to 1, under lognormal assumptions):

$$G \approx \mu - \frac{\sigma^2}{2}$$

Here $\mu$ is the arithmetic mean return (the simple average of all yearly returns) and $\sigma$ is the standard deviation of those returns (a measure of how much they fluctuate). The term $\frac{\sigma^2}{2}$ is the variance drain: the penalty that volatility imposes on compounding.

A simple example shows why this happens. Start with 100 dollars. Gain 50% one year, lose 50% the next.

- After year 1: $100 \times 1.5 = 150$
- After year 2: $150 \times 0.5 = 75$

The arithmetic average return is $\frac{+50\% + (-50\%)}{2} = 0\%$. But you do not end up with 100 dollars. You end up with 75 dollars. You lost 25% despite an average return of zero. The gain and loss were symmetric in percentage terms, but the loss applied to a larger base (150 dollars), so it took away more than the gain added. That is variance drain.

The drain is **quadratic** in volatility, meaning it grows with the *square* of the fluctuations:

| Portfolio volatility ($\sigma$) | Variance drain ($\frac{\sigma^2}{2}$) |
|:-------------------------------:|:-------------------------------------:|
| 10% | 0.5%/yr |
| 20% | 2.0%/yr |
| 40% | 8.0%/yr |

Doubling volatility quadruples the drain. This means that large drawdowns are disproportionately costly to long-run wealth. A single 50% crash costs more in compounding terms than ten 5% corrections, even if the total percentage lost is the same.

On SPY (2008 to 2025):
- Arithmetic mean ($\mu$): 12.14%/yr
- Geometric mean ($G$): 10.65%/yr
- Variance drain ($\frac{\sigma^2}{2}$): 1.47%/yr
- Peak rolling drain during the 2008 crisis: 10.5%/yr

**Spitznagel's thesis is about this second term.** If puts reduce portfolio variance by cutting off the worst drawdowns, the reduction in $\frac{\sigma^2}{2}$ can exceed the premium paid. A put costs money on average (it hurts $\mu$, the first moment). But by truncating the worst losses, it reduces the quadratic drag on the portfolio (it helps $\frac{\sigma^2}{2}$, the second moment). The net effect on compound growth $G$ can be positive because the variance drain grows with the *square* of the loss. Preventing a few large drawdowns saves more in compounding terms than the cumulative premium costs.

## Fat tails and put mispricing

Taleb makes a related but distinct argument in [*The Black Swan*](https://en.wikipedia.org/wiki/The_Black_Swan:_The_Impact_of_the_Highly_Improbable) and [*Statistical Consequences of Fat Tails*](https://arxiv.org/abs/2001.10488).

Standard option pricing models (like [Black-Scholes](https://en.wikipedia.org/wiki/Black%E2%80%93Scholes_model)) assume returns follow something close to a **normal (Gaussian) distribution**. In a normal distribution, events far from the average are extraordinarily rare. A crash on the scale of 2008 or 2020 sits far enough into the tails that Gaussian models treat it as effectively negligible for ordinary portfolio construction.

In reality, over the 2008 to 2025 sample we study here, SPY experienced multiple drawdowns of roughly 30% or worse, including 2008-09 and 2020, with 2022 close behind. Real markets have **fat tails**: [extreme events are far more frequent than Gaussian models predict](/series/leptokurtic/twenty-centuries-of-financial-data/). The probability of a large crash is not astronomically small. It is orders of magnitude higher than a thin-tailed model would suggest.

This has a direct consequence for put pricing. Option markets do price skew: deep OTM puts trade at higher implied volatility than ATM options, reflecting some awareness of tail risk. But even after skew is priced, **deep OTM puts may still be cheap relative to the realized frequency of crashes**. The VRP shows that puts are expensive relative to realized volatility in normal times. But the relevant comparison for deep OTM puts is not average realized volatility; it is the actual frequency and magnitude of extreme drawdowns. The observed frequency of large drawdowns in our sample is far higher than a Gaussian baseline would imply.

Taleb calls this the difference between **Mediocristan** (where Gaussian statistics work, like human height) and **Extremistan** (where they do not, like financial returns). The S&P 500 lives in Extremistan.

The variance drain argument (puts reduce $\frac{\sigma^2}{2}$) and the mispricing argument (puts are cheap relative to true tail probabilities) are independent. Either one alone could justify the strategy. Together they explain why the results are as strong as they are.

## Theoretical foundations

The variance drain argument and the fat-tail mispricing argument have deeper roots than the Spitznagel-AQR debate suggests.

**Ole Peters and ergodicity economics.** The variance drain formula $G \approx \mu - \frac{\sigma^2}{2}$ is a special case of a broader insight. [Peters (2019)](https://www.nature.com/articles/s41567-019-0732-0) argues that classical expected-value reasoning fails for multiplicative processes like portfolio growth. The ensemble average (what happens across many parallel investors) diverges from the time average (what happens to one investor over many periods). For a single investor compounding over decades, the time average is what matters, and it is always lower than the ensemble average when returns fluctuate. Spitznagel's strategy works because it improves the time-average growth rate, even though it reduces the ensemble-average return (by paying premium). Most of finance optimizes for the wrong average.

**Bouchaud on fat tails and hedging.** [Bouchaud, Iori, and Sornette (1996)](https://www.cfm.com/wp-content/uploads/2022/12/237-1994-real-world-options-smile-and-residual-risk.pdf) showed that in fat-tailed markets, Black-Scholes delta hedging leaves large residual risk. The standard model assumes continuous rebalancing in a Gaussian world; real markets have jumps and heavy tails that make perfect hedging impossible. This means option sellers bear more risk than their models suggest, and option buyers (like tail hedgers) get more protection than the models price in. This is the theoretical basis for why deep OTM puts may be systematically cheap relative to true tail risk.

**Sornette on endogenous crashes.** [Sornette (2003)](https://press.princeton.edu/books/paperback/9780691175959/why-stock-markets-crash) argues that large crashes are not exogenous shocks but endogenous instabilities, the result of self-reinforcing feedback loops (herding, leverage, procyclical risk management) that build up over months or years before releasing suddenly. His [Log-Periodic Power Law Singularity (LPPLS)](https://en.wikipedia.org/wiki/Didier_Sornette) model attempts to detect these signatures. This is relevant to our macro-signal finding: standard indicators (VIX, yield curve, credit spreads) measure risk levels but not the endogenous buildup that precedes crashes. Sornette's approach is structurally different (it looks for acceleration patterns in price itself), though its real-time track record remains debated.

**Rare disaster models.** [Barro (2006)](https://academic.oup.com/qje/article-abstract/121/3/823/1917876) formalized the idea that the equity premium itself may be compensation for rare catastrophic events. If investors demand higher average returns because crashes happen, then the equity premium and the tail-hedge premium are two sides of the same coin. [Kelly and Jiang (2014)](https://academic.oup.com/rfs/article/27/10/2841/1607080) showed that time-varying tail risk is priced in equity cross-sections. [Bollerslev, Tauchen, and Zhou (2009)](https://scholars.duke.edu/publication/732839) demonstrated that the variance risk premium predicts future stock returns. The same VRP that makes puts expensive also signals future equity returns.

**Bhansali on offensive risk management.** [Bhansali (2008)](https://www.pm-research.com/content/iijpormgmt/34/4/68) laid out tail hedging as a systematic program before the crisis blew up: which instruments to use (deep OTM puts, payer swaptions), how to size them, and how to budget the cost of carry. Bhansali and Davis (2010) then made the harder argument: the hedge's real value is not insurance against the drop, it is cash exactly when other assets are forced-seller cheap. Monetize the hedge, redeploy into beaten-down risk, and the crash turns from a forced "sell low" into a funded "buy low." Convexity is offensive, not just defensive. Bhansali, Chang, Holdom, and Rappaport (2020) sharpened this with the March 2020 case: most tail programs fail not because the payoff does not come, but because holders freeze and never monetize at the right moment. The discipline is rules-based — harvest at defined multiples or drawdown thresholds, redeploy into risk, then re-establish the hedge. This is also the strongest direct rebuttal to [Israelov's](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) "just hold less equity" alternative: holding cash gives you a smaller drawdown, but it does not give you a force multiplier at the bottom when you most want to be a buyer.

## The core disagreement

This is where the debate breaks down. The two sides are not testing the same portfolio.

### What AQR tests

AQR tests portfolios where you **sell some of your stocks** to buy puts:

$$R\_{\text{portfolio}} = (1-w) \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

At $w = 1\%$: you hold 99% in stocks, 1% in puts. Total portfolio: 100%.

AQR's argument seems intuitive: you are taking money out of your best asset (stocks, which go up on average) and putting it into an asset with negative expected return (puts, which expire worthless most of the time). But there is a second, less obvious difference: AQR's published tests use **near-the-money puts** (roughly 5% out of the money, delta around $-0.35$). These puts are expensive per dollar of notional protection because they have high theta decay and low convexity. [Israelov (2019)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538) confirmed this: his "Pathetic Protection" paper tests puts in exactly this delta range and finds negative returns.

When we run the no-leverage framing with **deep OTM puts** (delta $-0.10$ to $-0.02$, the strikes Spitznagel actually uses), the results reverse: every configuration beats SPY, as shown in the results below. The framing matters, but **put selection matters more**.

### What Spitznagel actually does

Spitznagel keeps **100% in stocks** and buys puts with a small separate budget on top:

$$R\_{\text{portfolio}} = 1.0 \cdot R\_{\text{SPY}} + w \cdot R\_{\text{puts}}$$

The strategy requires a small amount of capital beyond the core equity position to fund the put premium. Some might call this leverage. But it is fundamentally different from ordinary leverage.

Ordinary leverage means borrowing money to buy more stocks. If you borrow to hold 130% in stocks, your gains are 30% bigger but your losses are also 30% bigger. Drawdowns get worse in proportion to the leverage. The payoff is symmetric: leverage amplifies both good and bad outcomes equally.

A put overlay works differently. It is **asymmetric**:
- In calm markets, you bleed a small, known premium (the cost of the puts).
- In a crash, the puts pay off at 10x to 50x the premium paid.

This asymmetry happens because a deep OTM put's sensitivity to the market (its **delta**, $\Delta$) increases as prices fall. Delta measures how much the put's price changes per 1-dollar change in the stock. A deep OTM put starts with a delta near zero (barely reacts to market moves). As the market drops and the put moves closer to being "in the money," delta approaches $-1.0$ (moves dollar-for-dollar with the stock). A small position becomes a large hedge exactly when you need it.

AQR's published analysis differs from Spitznagel's on two dimensions: the framing (no-leverage vs leveraged overlay) and the put selection (near-ATM vs deep OTM). As we show below, both differences matter, but the put selection is the larger driver. Even in the no-leverage framing, deep OTM puts beat SPY in our sample.

![Schematic payoff curves for three strategies that each deploy 1% of capital. Linear leverage moves symmetrically with the market. Near-ATM puts give a linear cushion below their strike. Deep OTM puts stay nearly flat through normal moves and explode in value below their strike, illustrating the convexity advantage.](/images/charts/spitznagel-1-convexity-payoff.png)

The public debate has been contentious. [Taleb and Asness clashed publicly in May 2020](https://www.bloomberg.com/news/articles/2020-05-21/taleb-spars-with-asness-on-twitter-over-tail-risk-hedges) over whether Universa's March 2020 returns proved the strategy works. [Aaron Brown (ex-AQR) wrote in Bloomberg](https://www.bloomberg.com/opinion/articles/2023-04-06/universa-s-3-126-black-swan-return-is-legit-but-with-an-asterisk) that Universa's percentage returns are "legit but with an asterisk": the 3,612% is on the put allocation, not the total portfolio. [CalPERS' then-CIO Ben Meng argued](https://www.bloomberg.com/news/articles/2020-04-17/calpers-cio-says-his-hedges-worked-better-than-tail-risk-funds) that their alternative hedges outperformed tail-risk funds. These disagreements often reduce to framing: what denominator you use, and whether you funded the puts by selling stocks. AQR's follow-up work ([Israelov (2019)](https://www.aqr.com/Insights/Research/White-Papers/Pathetic-Protection-The-Elusive-Benefits-of-Protective-Puts) and [Hurst, Ooi, and Pedersen (2017)](https://www.aqr.com/insights/research/white-papers/tail-risk-hedging-contrasting-put-and-trend-strategies)) continues to test ATM or near-the-money puts in the sell-stocks-to-fund-puts framing. Neither paper tests the deep OTM overlay that Spitznagel actually runs.

## Results

All tests use deep OTM puts (delta $-0.10$ to $-0.02$, 90 to 180 days to expiration, monthly roll) on real SPY options data.

A note on terminology: **"deep OTM"** means the put's strike price is far below the current market price. A put with delta $-0.02$ has roughly a 2% chance of ending up profitable. These puts are very cheap, but when the market crashes, they can multiply in value 10x to 50x.

### The calm-period test: 2012-2018

Before showing 17 years of data that include three major crashes, we start with the hardest test for the strategy: the **calmest 7-year stretch in our sample**. From 2012 to 2018, no correction exceeded -19.3%. There was no GFC, no COVID. The question is whether the strategy bleeds itself dry without a tail event.

**Spitznagel framing** (100% stocks, puts on top) during 2012-2018:

| Config | Annual Return | vs SPY | Max Drawdown | Vol | Sharpe |
|--------|:------------:|:------:|:------------:|:---:|:------:|
| 100% SPY (baseline) | +12.35% | | -19.3% | 12.9% | 0.961 |
| + 0.5% deep OTM puts | +12.46% | +0.11% | -15.8% | 11.1% | 1.127 |
| + 1.0% deep OTM puts | +12.56% | +0.21% | -12.9% | 10.1% | 1.240 |
| + 3.3% deep OTM puts | +13.04% | +0.69% | -28.1% | 15.8% | 0.824 |

Year-by-year for the 0.5% Spitznagel configuration:

| Year | SPY | Strategy | Excess |
|------|:---:|:--------:|:------:|
| 2012 | +14.27% | +14.06% | -0.21% |
| 2013 | +29.20% | +28.85% | -0.36% |
| 2014 | +14.66% | +14.62% | -0.04% |
| 2015 | +1.31% | +1.18% | -0.14% |
| 2016 | +13.76% | +13.38% | -0.38% |
| 2017 | +21.11% | +20.86% | -0.24% |
| 2018 | -5.27% | -4.68% | +0.59% |

This is the honest insurance picture. In a tail-light period, the 0.5% Spitznagel overlay essentially **tracks** SPY: the premium drag in calm years is matched, almost exactly, by small put payoffs during garden-variety corrections. The strategy loses 0.04% to 0.38% per year in the six pure-uptrend years and gains 0.59% in 2018 when the late-year drawdown reached -19%. Net excess over the seven calm years: +0.11% per year, basically zero. Risk-adjusted, the strategy still improves on SPY — Sharpe rises from 0.961 to 1.127 because the same return comes with less downside volatility — but the raw return story is "you paid premium and got something close to your money back."

That is exactly what insurance looks like: a small steady premium that returns nothing in calm years and pays off in crisis years. The strategy does not invent alpha in flat markets. What it does is keep its options open. When the crash comes, the convex payoff is sitting there to monetize. When it doesn't, you have paid the premium for nothing — which over a calm decade adds up to a few percent of cumulative drag.

The danger at high budgets is even clearer here than in the full sample. At 3.3% in the Spitznagel framing the strategy's max drawdown reaches -28% — worse than any actual market decline in the period. The premium bleed alone (3.3% per year, 23% cumulative over seven years) drags the strategy through a deep self-inflicted drawdown that the small 2018 correction is too small to repair.

![Two panels of real equity curves from the backtester, 2008 to 2025. Left panel, AQR framing: reducing equity to fund puts pulls the deep-OTM-put configurations beneath plain SPY, dragging more as the budget grows. Right panel, Spitznagel framing: keeping full SPY exposure and adding deep OTM puts on top pushes the overlay portfolios well above SPY, with the gap widening at each crash. GFC, COVID, and 2022 bear periods shaded on both panels.](/images/charts/spitznagel-2-equity-curves.png)

### Allocation-reducing framing: sell stocks to fund puts (2008-2025)

The full 17-year sample includes the 2008 GFC, the 2020 COVID crash, and the 2022 bear market. With deep OTM puts (delta $-0.10$ to $-0.02$):

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| SPY only | +10.65% | | -51.9% |
| 99.9% SPY + 0.1% deep OTM | +10.25% | -0.40% | -51.7% |
| 99.5% SPY + 0.5% deep OTM | +8.53% | -2.12% | -50.9% |
| 99% SPY + 1% deep OTM | +6.30% | -4.35% | -49.9% |
| 96.7% SPY + 3.3% deep OTM | -4.27% | -14.92% | -64.1% |

In this framing AQR is right. When you sell SPY to fund puts, even deep OTM puts lose at every budget. The premium drag plus the lost equity exposure exceed the crash protection. At a 3.3% premium budget, the strategy compounds to *negative* annual return over 17 years and the max drawdown actually deepens to -64% as the put-bleed compounds against you in calm years.

The mistake in AQR's published critique is not that the conclusion is wrong inside this framing — it is that the framing itself does not match what Spitznagel and Universa do. AQR also chose **near-ATM puts** (roughly 5% OTM, delta $\approx -0.35$), which have the highest theta decay and the lowest convexity per dollar; deep OTM puts cost a fraction as much for the same notional tail exposure. Both choices stack against the strategy. The framing question is the larger of the two, and we test it next.

### Spitznagel framing: 100% stocks plus puts on top (2008-2025)

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY (baseline) | +10.65% | | -51.9% |
| 100% SPY + 0.05% deep OTM | +11.07% | +0.42% | -50.5% |
| 100% SPY + 0.1% deep OTM | +11.33% | +0.68% | -50.2% |
| 100% SPY + 0.2% deep OTM | +11.82% | +1.17% | -49.8% |
| 100% SPY + 0.5% deep OTM | +13.54% | +2.89% | -46.4% |
| 100% SPY + 1.0% deep OTM | +16.29% | +5.64% | -44.4% |
| 100% SPY + 2.0% deep OTM | +21.34% | +10.69% | -64.1% |
| 100% SPY + 3.3% deep OTM | +27.23% | +16.57% | -75.4% |

Inside the 0.05% to 1.0% range, every configuration beats SPY on both annual return and max drawdown. At 0.5% budget — the level we recommend below — the strategy delivers +2.89% annual excess and improves the max drawdown from -51.9% to -46.4%, with the total committed capital being just the put premium itself.

Past 1.0% the picture changes. The annual return keeps growing, but the max drawdown reverses and gets dramatically worse — to -64% at 2.0% budget and -75% at 3.3%. The put bleed dominates in calm years and the strategy gives back a large fraction of its own prior gains before the next crash pays off. The "more budget is always better" reading of the table is wrong; the strategy has a sweet spot.

Standard OTM puts (closer to the money, delta $-0.25$ to $-0.10$) in the same framing:

| Config | Annual Return | Excess vs SPY | Max Drawdown |
|--------|:------------:|:-------------:|:------------:|
| 100% SPY + 0.1% std OTM | +11.30% | +0.65% | -50.4% |
| 100% SPY + 0.5% std OTM | +13.35% | +2.70% | -47.1% |
| 100% SPY + 1.0% std OTM | +15.96% | +5.31% | -44.9% |

Both types of puts work in the same range. Deep OTM puts produce slightly more hedge per dollar spent because their delta increases more dramatically during a crash (they have more **convexity**, meaning their payoff accelerates as the market falls further). The difference is small at the budgets that actually make sense to run.

### Convexity breakdown

The following table shows the full picture. **Sharpe ratio** measures risk-adjusted return: $\text{Sharpe} = \frac{R\_\text{portfolio}}{\sigma\_\text{portfolio}}$. A higher Sharpe means more return per unit of risk. All Sharpe ratios use a risk-free rate of 0%.

| Strategy | Premium %/yr | Annual % | Excess % | Return per 1% Premium | Max DD % | Vol % | Sharpe |
|----------|:----------:|:--------:|:--------:|:-------------------:|:--------:|:-----:|:------:|
| 100% SPY (baseline) | 0.00 | 10.65 | +0.00 | | -51.9 | 20.0 | 0.533 |
| + 0.05% deep OTM | 0.05 | 11.07 | +0.42 | 8.4 | -50.5 | 19.4 | 0.571 |
| + 0.1% deep OTM | 0.10 | 11.33 | +0.68 | 6.8 | -50.2 | 18.9 | 0.601 |
| + 0.2% deep OTM | 0.20 | 11.82 | +1.17 | 5.9 | -49.8 | 18.4 | 0.644 |
| + 0.5% deep OTM | 0.50 | 13.54 | +2.89 | 5.8 | -46.4 | 18.8 | 0.721 |
| + 1.0% deep OTM | 1.00 | 16.29 | +5.64 | 5.6 | -44.4 | 23.0 | 0.708 |
| + 2.0% deep OTM | 2.00 | 21.34 | +10.69 | 5.3 | -64.1 | 33.7 | 0.633 |
| + 3.3% deep OTM | 3.30 | 27.23 | +16.57 | 5.0 | -75.4 | 46.1 | 0.591 |

![Two panels plotting put budget on a log axis. Left panel: excess return per 1% of premium declines from about 8.4x at the smallest budget down to about 5.0x at the largest — each extra dollar of premium buys less convexity than the dollar before it. Right panel: max drawdown improves with budget up to about 1%, then reverses sharply, falling to -75% at 3.3%; Sharpe overlaid in green peaks near 0.5%-1.0% budget then declines below the smaller-budget configurations.](/images/charts/spitznagel-4-budget-curves.png)

Two things stand out.

First, the return per 1% of annual put premium declines from about 8.4x at the smallest tested budget to 5.0x at the largest. Each additional dollar of premium buys less convexity than the dollar before it. The first cheap puts you add to a portfolio are the most efficient; the marginal hedge erodes as the position scales. The convex payoff is real, but its rate diminishes.

Second, the Sharpe ratio peaks in a window. It climbs from 0.533 (SPY alone) to 0.721 at the 0.5% budget, holds at 0.708 at 1.0%, then falls to 0.591 at 3.3%. Risk-adjusted return improves only up to a point, and degrades past it. The same is true of max drawdown: it improves through 1.0% budget, then reverses badly. The strategy has a sweet spot near 0.5%-1.0% premium and gets worse on either side.

### Beyond Sharpe: downside-focused metrics

Sharpe treats upside and downside volatility equally. But upside volatility is welcome: you don't mind large positive returns. Downside-focused metrics give a clearer picture of how the puts reshape the return distribution:

| Strategy | Sharpe | Sortino | Calmar | Max DD % | Max DD Days | Skew | Kurtosis | Pos Months % |
|----------|:------:|:-------:|:------:|:--------:|:-----------:|:----:|:--------:|:------------:|
| 100% SPY | 0.533 | 0.648 | 0.205 | -51.9 | 834 | -0.06 | 17.2 | 66.5 |
| + 0.5% deep OTM | 0.721 | 0.902 | 0.292 | -46.4 | 566 | 0.15 | 31.0 | 68.5 |
| + 1.0% deep OTM | 0.708 | 0.886 | 0.367 | -44.4 | 488 | 2.54 | 137 | 68.5 |
| + 2.0% deep OTM | 0.633 | 0.863 | 0.333 | -64.1 | 1200 | 7.83 | 276 | 71.9 |
| + 3.3% deep OTM | 0.591 | 0.889 | 0.361 | -75.4 | 1200 | 10.4 | 305 | 72.9 |

**Sortino ratio** (return divided by downside deviation only) improves more than Sharpe at the recommended budgets, because the puts reduce *downside* volatility while the crash payoffs add *upside* volatility. At 0.5% budget, Sortino rises from 0.648 to 0.902 (a 39% improvement) while Sharpe rises from 0.533 to 0.721 (a 35% improvement). The puts do disproportionately reshape the downside.

**Calmar ratio** (return divided by max drawdown) improves modestly inside the sweet-spot range and then degrades. SPY's Calmar of 0.205 rises to 0.367 at 1.0% budget (a 1.8x improvement) before falling back. At 2.0% budget the max drawdown has reversed to -64%, dragging Calmar back down.

**Max drawdown duration** improves up to 1.0% budget — from 834 trading days for SPY to 488 days — and then sharply reverses. At 2.0% and 3.3% budget the strategy spends the full 1,200 trading days under water, because the premium bleed in calm years digs a long, slow drawdown that no single crash payoff is large enough to reverse.

**Skewness** shifts hard to the right as budget grows: from -0.06 (SPY) to +0.15 at 0.5%, +2.54 at 1.0%, +7.83 at 2.0%, +10.4 at 3.3%. The crash payoffs add an increasingly heavy right tail. The distributional signature of convexity is real and growing in magnitude — but the same payoff structure that produces positive skew also makes the distribution extraordinarily fat-tailed.

![Side-by-side histograms of daily returns from the real backtest. Left panel, SPY buy-and-hold: skew -0.06, kurtosis 14.2, roughly symmetric fat-tailed distribution. Right panel, SPY plus a 0.5% deep OTM put overlay: skew +0.36, kurtosis 18.3 — the put payoffs extend the right tail with large positive days while the left tail remains. The signature is shifted, not eliminated.](/images/charts/spitznagel-3-distribution-shift.png)

**Kurtosis** does the opposite of what one might expect. It does **not** stay flat. SPY kurtosis is 17.2; at 0.5% budget it climbs to 31; at 1.0% to 137; at 2.0% to 276; at 3.3% to 305. The put overlay does not flatten the distribution — it adds a fat right tail on top of the existing fat left tail. Past the sweet spot, the put position itself becomes the dominant source of tail risk in the portfolio. This is the deepest reason the strategy degrades at high budgets even when realized crashes pay off: the variance the puts add eventually overwhelms the variance the puts cut.

### The diminishing returns of higher budgets

More put budget is decisively not always better. At low levels, puts reduce portfolio variance by truncating the left tail: vol drops from 20.0% (SPY alone) to 18.8% at 0.5% budget. But the variance reduction has a ceiling, and past 1.0% budget the puts themselves become the dominant source of variance. At 2.0% the annualized vol climbs to 33.7%; at 3.3% it climbs to 46.1%, more than twice unhedged SPY. The payoff structure that gives the strategy its convexity also makes the put position itself enormously volatile once it scales up.

The Sharpe ratio reflects this directly. It rises from 0.533 (SPY alone) to 0.721 at 0.5% budget, holds at 0.708 at 1.0%, then falls — to 0.633 at 2.0% and 0.591 at 3.3%. Past the sweet spot, the strategy underperforms its lower-budget cousins on every risk-adjusted measure. Max drawdown reverses in the same range, climbing from -44.4% at 1.0% budget to -75.4% at 3.3%. The premium bleed in calm years digs a long, slow drawdown that no single crash payoff is large enough to repair.

This is why we recommend a 0.5% budget as the practical default. It sits at the peak of the Sharpe curve, gives the largest drawdown improvement per dollar of premium spent, and the annual cost is small enough to outperform even in the calmest markets. The 1.0% budget is a defensible alternative if you weight raw excess return more heavily than risk-adjusted return — it gives more absolute alpha (+5.64% vs +2.89%) at very similar Sharpe (0.708 vs 0.721). Past 1.0% the trade-off worsens fast.

## Why it works: convexity, not leverage

The word "leverage" is misleading here. The put premium is not the same as notional exposure. When you spend 0.5% of portfolio value on deep OTM puts, you are not adding 0.5% of equity exposure. You are buying contingent downside convexity: a payoff that is near zero most of the time and very large during crashes. If you instead spent 0.5% borrowing to buy more stocks, the excess return would be about 0.05%/yr (0.5% of the equity premium). Instead, we observe +2.89%/yr in the full sample. The actual excess is roughly **58 times** what linear leverage would produce. The extra return is not coming from additional market exposure. It is coming from the put's convexity — and the multiplier is bounded by how cheap the convexity is in the market: the same 0.5% premium would buy far less excess in an environment where deep-OTM skew is rich.

This distinction matters because ordinary leverage and a put overlay have opposite effects on the two quantities that determine compound growth:

$$G \approx \mu - \frac{\sigma^2}{2}$$

**Ordinary leverage** (borrowing to buy more stocks) scales both terms proportionally. If you use 1.5x leverage, $\mu$ increases by 50% but $\sigma$ also increases by 50%, so $\sigma^2$ increases by 125%. The variance drain grows faster than the return. This is why leveraged ETFs [underperform their stated multiple](https://www.investopedia.com/articles/financial-advisors/082515/why-leveraged-etfs-are-not-longterm-bet.asp) over long periods: they win on the first moment and lose on the second.

**A put overlay** works on each moment independently. The premium is a small, linear cost to $\mu$ (the first moment). But the put's payoff during a crash truncates the left tail of the return distribution, which disproportionately reduces $\sigma^2$ (the second moment). Because the drain is quadratic in volatility, even a modest reduction in tail losses saves more in compounding terms than the premium costs.

A concrete example: suppose SPY drops 50% in a year. Without puts, that single year's contribution to variance drain is roughly $0.50^2 / 2 = 12.5\%$. With puts that offset 10% of the decline (reducing the loss to 40%), the drain contribution drops to $0.40^2 / 2 = 8.0\%$, a savings of 4.5 percentage points, from a put position that cost 0.5% of the portfolio.

Taleb describes this structure as a **barbell** in [*Antifragile*](https://en.wikipedia.org/wiki/Antifragile_(book)): combine a large, safe position with a small, highly convex one, and avoid the middle. The Spitznagel portfolio is a barbell. The bulk (100%) is in a broad equity index. A small sliver (0.1% to 1%) is in deep OTM puts.

The bulk earns the market return. The sliver has **bounded downside** (you can only lose the premium) and **convex upside** (the puts can return 10x to 50x during a crash). A "medium risk" portfolio with 80% stocks and 20% bonds reduces your exposure to crashes but also reduces your exposure to the equity premium. The barbell keeps full exposure to the equity premium while adding crash protection through a completely different mechanism.

As described above, this asymmetry comes from the put's delta shifting from near zero to near $-1.0$ as the market crashes. A tiny position becomes a large hedge exactly when you need it. Borrowing cannot replicate this. Borrowing amplifies gains and losses symmetrically. Puts amplify only the crash payoff.

**Ordinary leverage can wipe you out.** If you borrow to hold 150% in stocks and the market drops 50%, you lose 75% of your equity. A margin call forces you to sell at the bottom.

**A put overlay cannot do this.** If you spend 0.5% of your portfolio on puts and those puts expire worthless, you lose 0.5%. That is the worst outcome. The maximum loss is the premium paid, which you know at purchase. There is no margin call.

Comparing a 50% market decline:
- **100% SPY + 0.5% in puts**: roughly a 47% loss (puts pay off during the decline)
- **100.5% SPY via margin**: a 50.25% loss (leverage amplifies the decline)

The put overlay reduces the drawdown. The margin position amplifies it. Similar total capital committed, opposite outcomes.

## Sensitivity and robustness

A strategy that only works with one specific set of parameters is likely overfitted to the data. We tested this concern from multiple angles.

### Parameter sensitivity

We ran a 24-combination grid search across **DTE** (days to expiration: how far out the put expires), **delta** (how far out of the money), **exit timing** (when to close the position), and **budget** (how much to spend annually). The top 10 configurations by Sharpe ratio (SPY Sharpe: 0.533):

| DTE | Delta | Exit DTE | Budget % | Annual % | Excess % | Max DD % | Vol % | Sharpe |
|-----|:-----:|:--------:|:--------:|:--------:|:--------:|:--------:|:-----:|:------:|
| 90-180 | (-0.15, -0.05) | 14 | 1.0 | 20.97 | +10.32 | -30.9 | 19.6 | 1.072 |
| 120-240 | (-0.15, -0.05) | 14 | 1.0 | 18.20 | +7.55 | -36.4 | 18.3 | 0.994 |
| 90-180 | (-0.15, -0.05) | 14 | 0.5 | 16.02 | +5.37 | -36.6 | 17.2 | 0.930 |
| 90-180 | (-0.15, -0.05) | 30 | 1.0 | 13.11 | +2.46 | -35.2 | 14.2 | 0.923 |
| 90-180 | (-0.15, -0.05) | 60 | 1.0 | 13.60 | +2.95 | -44.0 | 15.2 | 0.894 |
| 120-240 | (-0.15, -0.05) | 14 | 0.5 | 14.60 | +3.95 | -39.1 | 17.4 | 0.837 |
| 90-180 | (-0.10, -0.02) | 60 | 1.0 | 13.16 | +2.51 | -46.5 | 16.2 | 0.812 |
| 120-240 | (-0.10, -0.02) | 60 | 1.0 | 13.64 | +2.99 | -45.9 | 17.7 | 0.772 |
| 120-240 | (-0.15, -0.05) | 60 | 1.0 | 12.26 | +1.61 | -48.7 | 16.2 | 0.755 |
| 90-180 | (-0.10, -0.02) | 30 | 1.0 | 13.92 | +3.27 | -43.6 | 18.7 | 0.743 |

Three patterns stand out. First, the **shallower delta band (-0.15 to -0.05) dominates the deeper one (-0.10 to -0.02)** for risk-adjusted return across nearly every other parameter. The deepest OTM strikes are not the optimum here; they cost less in premium but pay off less reliably on moderate drawdowns. The article uses the deeper band as default because Spitznagel and Universa describe it that way, but the grid puts the practical sweet spot one band closer to the money.

Second, **shorter DTE windows (90-180) beat longer (120-240)** in 7 of the top 10 by Sharpe and on most max-drawdown comparisons. Longer-dated puts cost more per unit of convexity in this sample.

Third, **early exit (DTE 14) plus the 1.0% budget plus the shallower delta** is the best single configuration we found: +10.32% excess over SPY, max drawdown improved to -30.9%, Sharpe 1.07. The configuration the article uses as default (DTE 90-180, delta -0.10 to -0.02, exit DTE 14, 0.5% budget) gives a Sharpe of 0.72 — meaningfully worse than the grid's best, but still a clear beat over SPY's 0.53.

**All 24 parameter combinations beat SPY on Sharpe.** The worst configuration we tested (120-240 / (-0.15,-0.05) / x30 / 0.5%) gives a Sharpe of 0.64, still above SPY's 0.53. Inside the recommended budget range the result does not depend on threading a parameter needle. What it depends on is the framing (externally funded), not the framing-internal knobs.

A reader purely optimizing on Sharpe would run the (-0.15, -0.05) delta band, not the (-0.10, -0.02) band this article uses as the default everywhere else. We keep the deeper band because it is the configuration Spitznagel and Universa describe in print, and the article's purpose is to test whether a *published* strategy works — not to grid-search the parameter space for an unrelated maximum. A practitioner who cares about Sharpe more than fidelity to the source has the grid in front of them and can pick a different band; the article-default and the grid-best both belong to the same family of "cheap convexity, sized small," they just sit a band apart on the delta dimension.

### Rebalance frequency

**Rebalancing** means closing existing put positions and buying new ones. All prior results use monthly rebalancing. Testing different frequencies at the 0.5% Spitznagel budget:

| Frequency | Annual % | Excess % | Max DD % | Vol % | Sharpe |
|-----------|:--------:|:--------:|:--------:|:-----:|:------:|
| Monthly | 13.54 | +2.89 | -46.4 | 18.8 | 0.721 |
| Biweekly | 11.35 | +0.70 | -49.1 | 19.0 | 0.597 |
| Weekly | 11.67 | +1.02 | -48.7 | 18.7 | 0.624 |

Monthly rebalancing is the best of the three. More frequent rolling does **not** improve the strategy — it actually degrades it. The reason is that each roll is a round-trip transaction that crystallizes the put's current value into a new contract. When you roll more often you crystallize more time decay before the convex payoff has a chance to accumulate; you also pay more bid/ask spread per year. The article that this section initially summarized had inverted this result; the corrected backtester reverses it.

The practical conclusion is unchanged from the simplest reading: roll monthly, hold the puts past their initial premium-bleed window, and let the convex payoff arrive on its own schedule. Quarterly and semi-annual rebalancing eliminate the benefit by leaving the portfolio unhedged for extended periods; weekly and biweekly degrade returns through over-trading. Monthly is the sweet spot, and the gap is small enough that transaction costs matter at the margin.

### Profit targets

We tested profit target exits at 3x, 5x, 10x, and 20x the premium paid (e.g., a put bought for 100 dollars is sold when it reaches 300 dollars at 3x). Results at the 0.5% Spitznagel budget:

| Profit target | Annual % | Max DD % | Sharpe |
|---------------|:--------:|:--------:|:------:|
| no target (hold) | 13.54 | -46.4 | 0.721 |
| 20x premium | 14.31 | -46.4 | 0.760 |
| 10x premium | 14.31 | -46.4 | 0.760 |
| 5x premium | 14.87 | -46.4 | 0.787 |
| 3x premium | 14.86 | -46.7 | 0.786 |

Profit targets help, and modest targets help most. Exiting at 3x or 5x premium adds roughly 1.3 percentage points of annual return and lifts Sharpe from 0.72 to ~0.79. The mechanism is straightforward: when a put runs from $100 to $300 inside a crash window, the option's price is sitting on a brief spike in implied volatility that often retraces partway before expiry. Capturing the spike and rolling into a fresh contract beats holding the same paper exposure as the vol spike dies. Once the target gets large (10x, 20x) the gain shrinks because the rare 30x+ payoffs that drive the tail get clipped on the way up. Three-to-five times premium sits in the sweet spot — enough to harvest the typical crash payoff, not so tight that you cap the genuinely extreme one.

### Macro signal timing

We tested whether macro indicators could improve put timing: buy more puts when a crash seems likely, fewer when it doesn't. Signals tested include VIX (the market's "fear gauge"), GDP growth, high-yield credit spreads, the yield curve (10Y-2Y treasury spread, which [inverts before recessions](https://www.newyorkfed.org/research/capital_markets/ycfaq.html)), non-financial corporate equity, the dollar index, the [Buffett Indicator](https://en.wikipedia.org/wiki/Buffett_indicator) (market cap/GDP), and Tobin's Q.

None of them improve put timing. The unconditional strategy (fixed budget, no signal) outperforms every signal-conditioned variant. The reason is that crash timing is inherently unpredictable. The VIX was low before both the 2008 crisis and COVID. The Buffett Indicator has been elevated for decades. Credit spreads were tight in early 2020. These signals contain information about risk levels but not about timing. The put strategy works precisely because it does not try to time crashes. It pays a small, steady cost for permanent protection.

### Out-of-sample validation

A fair objection: 17 years with three crashes may overstate the long-run crash frequency. A 20-year period with no crashes would bleed premium with no payoff. We tested this directly by splitting the data in half and running the same default configuration (0.5% budget, DTE 90 to 180, delta -0.10 to -0.02) on both periods without re-optimizing:

| Period | Strategy | SPY B&H | Excess | Max DD |
|--------|:--------:|:-------:|:------:|:------:|
| 2008 to 2016 | 12.50% | 6.59% | +5.91% | -46.4% |
| 2016 to 2025 | 14.65% | 14.59% | +0.06% | -24.4% |
| Full period | 13.54% | 10.65% | +2.89% | -46.4% |

The strategy beats SPY in both halves, but the **edge is heavily concentrated in the first half**. The 2008-2016 window contains the GFC, the largest single drawdown in the sample, and the strategy adds roughly +5.91%/yr there. The 2016-2025 window includes COVID and the 2022 bear, but both crashes were faster and shallower (in compound terms) than the GFC; over that nine-year span the strategy basically *ties* SPY — +0.06%/yr excess.

This is the honest story about tail hedging. **It is a crash-conditional trade.** When the market hands you a deep, prolonged drawdown, the strategy pays for years of premium in a single quarter. When it doesn't, you tread water against a buy-and-hold. The calm-period test above shows the same thing inside a smaller window: in 2012-2018 the 0.5% overlay essentially matched SPY. A reasonable reader should expect future excess to look more like the 2016-2025 number than the 2008-2016 number if the next decade is similarly tail-light, and more like 2008-2016 if it is not. The strategy is insurance, not alpha; it pays off only when there is something to insure against.

What we can say is that the strategy is robust to parameter choice inside the sweet-spot budget range, survives the split without re-optimization, and does not blow up in tail-light periods — it just stops adding value during them. That is the right shape for a hedge.

## Limitations and open questions

**Capacity and execution.** Deep OTM puts have limited liquidity, especially during stress. Bid-ask spreads on SPY puts with delta below $-0.05$ can exceed 20% of the mid price. During the March 2020 crash, some deep OTM strikes had no bids at all for hours. A strategy that works at \$10M may not scale to \$10B. Universa manages this by trading across multiple markets and maintaining dealer relationships, but capacity constraints are real.

**Financing source.** Where the put budget comes from matters. Our backtest treats it as an external cost. In practice, the premium could come from reducing equity exposure (no-leverage framing), from a separate cash allocation, or from an institutional budget line. The choice affects both the portfolio math and the behavioral likelihood of maintaining the strategy through long bleed periods.

**Tax and turnover.** Monthly rolling generates 12 short-term capital loss events per year. In taxable accounts, the interaction between put losses, put gains during crashes, and equity capital gains creates complex tax consequences. This drag is absent from our backtest.

**Regime dependence of skew pricing.** The volatility skew (how much more expensive OTM puts are relative to ATM options) varies over time. After 2008, skew steepened dramatically, and deep OTM puts became more expensive. If the market "learns" to price tail risk more accurately, the edge may compress. Conversely, long calm periods tend to flatten skew, making puts cheaper again.

**Comparison with other tail hedges.** We only test put-based strategies. [Hurst, Ooi, and Pedersen (2017)](https://www.aqr.com/insights/research/white-papers/tail-risk-hedging-contrasting-put-and-trend-strategies) at AQR argue that trend-following (managed futures) provides crash protection more cheaply than puts because trend strategies *earn* a positive premium on average rather than bleeding one. A fair comparison would test both approaches on the same data. Our backtester currently does not support trend-following overlays.

## Future work: Beyond equities

The SPY put strategy works, but it may not be the optimal application of Spitznagel's structure. The same logic (steady carry plus cheap convexity on extreme moves) applies wherever there is a reliable asymmetry between calm periods and crises. The best market depends on the regime. In a classic disinflationary recession, rates options may be superior. For portfolios already earning carry, FX may be the most natural fit. For institutions with access to OTC markets, credit can offer very strong crisis convexity. VIX is the most direct panic hedge, but often the hardest to own cheaply enough. Several markets exhibit structural tail properties that can be as strong as, or stronger than, equities:

**Rates and rate futures.** Central banks tend to cut rates aggressively in crises. The Fed dropped rates from 5.25% to 0.25% during the 2008 crisis, and from 1.5% to 0% in two weeks during COVID. These moves are 10x to 20x larger than normal monthly rate changes. Rate options may underprice these panic-cut scenarios because standard models assume mean-reversion around stable levels. The trade would be: earn the risk-free rate (or hold short-term Treasuries), buy OTM calls on SOFR futures that pay off when rates collapse. The counterexample is stagflation: if inflation is high during a recession, central banks may not cut, and rate-based tail hedges would fail. This makes rates a conditional hedge rather than a universal one.

**FX carry trades.** Currencies like AUD/JPY and MXN/JPY offer interest rate differentials of 3 to 5% annually. In stable times, carry traders collect this premium. When risk sentiment shifts, these positions unwind violently. The 2008 crisis saw AUD/JPY drop 40% in weeks. OTM puts on the high-yield currency may be systematically cheap relative to the crash risk because Gaussian models treat carry-trade unwinds as low-probability events. The carry itself could fund the protection.

**Credit and CDS.** Investment-grade bonds earn a spread over Treasuries, but credit events are rare and clustered. The barbell structure here is: hold IG bonds for the spread, buy OTM protection on HY or IG CDS indices. The protection bleeds a small annual premium in calm markets. When credit stress hits, the payoff is convex: the 2008 crisis took IG CDS from 50bps to 250bps (5x) and HY CDS from 300bps to 2000bps (6.7x). CDS has a natural asymmetry similar to puts: bounded cost (the annual premium), unbounded upside in a credit crisis.

**Volatility products.** Buying calls on the VIX is the most direct tail hedge. These options can be extremely convex: when volatility explodes, short-dated VIX calls can reprice very quickly. That is why they are so attractive during panics. But high convexity does not automatically mean a good trade. The key distinction is between **convexity** (how fast the payoff accelerates in a selloff) and **efficiency** (how much convexity you get for the premium you pay).

The VIX itself trades around 12 to 15 in calm markets and can spike to 80+ during crashes (it hit 82.69 on March 16, 2020). At first glance, that makes VIX calls look like the perfect hedge. The confusion is that VIX options are not priced on spot VIX. They are priced on **VIX futures**. So even if spot VIX jumps from 15 to 80 intraday, the option payoff depends on how much the relevant VIX future moves, which is usually much less. This means the eye-catching spot spike overstates the actual option payout.

Short-dated ATM or slightly OTM VIX calls can still have very strong convexity because they are sensitive to sharp near-term changes in implied volatility. But that convexity is usually expensive because it is obvious and heavily demanded by investors looking for crash insurance. On top of that, the VIX futures curve is often in **contango** in calm markets, which means forward volatility is already priced above spot. That carry drag makes long VIX exposure expensive to hold over time.

So VIX calls are not weak for lack of convexity; they are often less efficient because the convexity is expensive, the payoff is filtered through the futures curve rather than spot VIX, and volatility mean-reverts quickly after the panic. Whether the remaining edge is still worth paying for is an empirical question.

**Commodities.** Oil crashes during demand shocks, which tend to coincide with equity crashes: crude fell from \$145 to \$30 in 2008 and briefly went negative in April 2020. OTM puts on crude oil futures would pay off in exactly these scenarios. The directional thesis is weaker than rates or credit because supply shocks push oil the other way (up during crises like the 1973 embargo or 2022 Ukraine war). This makes crude a noisier hedge than the other markets listed here.

**Cross-market diversification.** The strongest argument for testing multiple markets is not finding the single best hedge but combining several. Crises are correlated: when equities crash, rates get cut, carry trades unwind, credit spreads blow out, and the VIX spikes. The crash payoffs across markets are positively correlated, but the bleed costs are largely independent (rate option decay has nothing to do with FX option decay). A portfolio that spreads 0.5% of annual premium across four markets would bleed roughly the same total amount as concentrating in one, but the probability of at least one leg paying off in any given crisis is higher. This diversification of bleed with correlation of payoff is the multi-market version of Spitznagel's variance drain argument.

If the question is "what is better than SPY puts?", the useful answer is to match the hedge to the portfolio and the regime:

- If your core risk is an equity book and you want the simplest implementation, SPY puts remain the clean default.
- If your main concern is a deflationary recession with aggressive central-bank cuts, rates options may be better.
- If the portfolio already earns carry, FX options on carry trades may be the most natural extension because the carry can help fund the hedge.
- If you are an institution with OTC access and real size, credit hedges may offer the best crisis convexity.
- If you want the purest panic exposure and can tolerate rich pricing, VIX calls are the cleanest but often the least efficient.

So the practical conclusion is not that one asset dominates, but that the "best" tail hedge depends on what you already own, what kind of crash you fear, and which markets you can actually trade cheaply and consistently. For most allocators, the strongest implementation is likely to start with equity puts, then diversify a small convexity budget across rates, FX, or credit only when the portfolio, regime, and execution capability justify it.

Testing these alternatives requires different data (CME futures and options, CDS term structures, FX options, VIX futures and options) and modifications to the backtester. This is ongoing work.

## The honest one-line version

The trade is **cheap convexity, sized small**. Buy protection only when it is cheap enough relative to the protection it buys, and only in a size that keeps the premium drag survivable across long calm stretches. Inside that constraint — deep OTM strikes when the skew is reasonable, ~0.5% of portfolio per year, kept on top of a fully invested equity book — the strategy improves compound growth, raises the Sharpe ratio, and shortens the worst drawdowns by about a third. Outside that constraint — near-ATM puts, allocation-reducing funding, or budgets above 1% — the trade breaks. Spitznagel is right about the configuration he actually proposes; AQR and Israelov are right about the configurations they actually test.

The deeper reason this works is geometric, not statistical. Wealth compounds multiplicatively, the logarithm is concave, and Jensen's inequality says variance is a tax on long-run growth. A small payment that disproportionately truncates the left tail buys back some of that tax. The math is developed in the closing essay of this series — [Finance is geometry, and it all comes back to Jensen's inequality](/series/leptokurtic/at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/) — and it gives the principle a name beyond the SPY put trade. The trade is one instance of a much larger pattern: anywhere convexity is cheap relative to the realized fat-tailed behavior of the underlying, a small convex position can improve the compound path of a multiplicative process. Equity puts are one venue. Rates, FX, credit, and volatility products are others. The constraint on all of them is the same — pay only when the protection is cheap, and stay small enough that the premium drag in normal years is recoverable.

## Implementation

Our backtester uses monthly rebalancing: buy the lowest-premium deep OTM put available within the target delta and expiration range. This is a simple, mechanical strategy.

**Funding assumption**: the put budget is treated as an external, fixed annual premium (e.g., 0.5% of portfolio value) rather than being funded by selling SPY. This is the key distinction from AQR's setup. The fair benchmark is not plain SPY alone but SPY plus the same external capital source without the puts (e.g., SPY + 0.5% in cash). Since the premium is small and cash earns the risk-free rate, the benchmark difference is minor (roughly 0.02% per year at 0.5% budget and a 4% cash rate), but the framing matters: the outperformance comes from the convexity of the puts, not from deploying more total capital. If you instead fund the put budget by reducing SPY, you recover the allocation-reducing framing, where the equity given up to fund the puts exceeds what the puts save — that is the configuration AQR actually tests, and it loses against SPY.

**Methodology note**: no attempt is made to optimize timing; the strategy is purely rules-based. Real-world frictions (bid/ask spreads, slippage, and taxes) would reduce headline returns but should not remove the convexity effect.

Universa's actual implementation is more sophisticated. They manage rolls continuously to maintain their desired exposure profile. They reinvest put profits into stocks at crash lows, buying when prices are depressed. They hedge across multiple markets, not just the S&P 500. Our backtest results are a lower bound on the performance of the actual strategy.

## Code

The backtester and the reproduction script are both open source:

- [github.com/lambdaclass/options_portfolio_backtester](https://github.com/lambdaclass/options_portfolio_backtester) — the engine (Python + Rust core via PyO3 and Polars, ~10-50x speedups on hot paths)
- [github.com/unbalancedparentheses/finance_research/tree/main/research/spitznagel_spy](https://github.com/unbalancedparentheses/finance_research/tree/main/research/spitznagel_spy) — the reproduction script (`run.py`) that produces every table and chart in this article
- [github.com/unbalancedparentheses/finance_research/blob/main/scripts/verify_blog_numbers.py](https://github.com/unbalancedparentheses/finance_research/blob/main/scripts/verify_blog_numbers.py) — regression test for the article's headline numbers against the current engine
- [github.com/unbalancedparentheses/finance_research/blob/main/research/spitznagel_spy/FRAMINGS.md](https://github.com/unbalancedparentheses/finance_research/blob/main/research/spitznagel_spy/FRAMINGS.md) — the AQR-vs-Spitznagel framing distinction with both tables side by side

To reproduce: clone both repos, follow the install steps in the backtester's README to fetch SPY data, then run `python research/spitznagel_spy/run.py` from inside `finance_research`. Charts land in `research/spitznagel_spy/charts/`. Every table here is pinned by `tests/test_article_reproduction.py` in the backtester, with tolerance 0.5pp on annual return and 0.05 on Sharpe.

## Disclaimer

This article is research and educational material only. It is not financial advice, investment advice, or a recommendation to buy or sell any security or derivative. Past performance, whether backtested or live, does not guarantee future results. Options trading involves substantial risk of loss. The backtest results presented here are gross of transaction costs, taxes, and slippage, and may not be replicable in live trading. Consult a qualified financial advisor before making any investment decisions.

## References

- Barro, R. (2006). [*Rare Disasters and Asset Markets in the Twentieth Century*](https://academic.oup.com/qje/article-abstract/121/3/823/1917876). Quarterly J. Economics, 121(3).
- Bhansali, V. (2008). [*Tail Risk Management*](https://www.pm-research.com/content/iijpormgmt/34/4/68). Journal of Portfolio Management, 34(4).
- Bhansali, V. (2014). *Tail Risk Hedging: Creating Robust Portfolios for Volatile Markets*. McGraw-Hill.
- Bhansali, V. and Davis, J. (2010). *Offensive Risk Management: Can Tail Risk Hedging Be Profitable?* Working paper.
- Bhansali, V., Chang, P., Holdom, J., and Rappaport, M. (2020). *Monetization Matters: Active Tail Risk Management and the Great Virus Crisis*. Working paper.
- Bollerslev, T., Tauchen, G., and Zhou, H. (2009). [*Expected Stock Returns and Variance Risk Premia*](https://scholars.duke.edu/publication/732839). Review of Financial Studies, 22(11).
- Bouchaud, J.-P., Iori, G., and Sornette, D. (1996). [*Real-World Options: Smile and Residual Risk*](https://www.cfm.com/wp-content/uploads/2022/12/237-1994-real-world-options-smile-and-residual-risk.pdf). Risk, 9(3).
- Carr, P. and Wu, L. (2009). [*Variance Risk Premiums*](https://academic.oup.com/rfs/article-abstract/22/3/1311/1581057). Review of Financial Studies, 22(3).
- Hurst, B., Ooi, Y. H., and Pedersen, L. H. (2017). [*Tail Risk Hedging: Contrasting Put and Trend Strategies*](https://www.aqr.com/insights/research/white-papers/tail-risk-hedging-contrasting-put-and-trend-strategies). AQR White Paper.
- Israelov, R. (2019). [*Pathetic Protection: The Elusive Benefits of Protective Puts*](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2934538). J. Alternative Investments, 21(3).
- Kelly, B. and Jiang, H. (2014). [*Tail Risk and Asset Prices*](https://academic.oup.com/rfs/article/27/10/2841/1607080). Review of Financial Studies, 27(10).
- Berger, A., Nielsen, L., and Villalon, D. (2011). [*Chasing Your Own Tail (Risk)*](https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Chasing-Your-Own-Tail-Risk.pdf). AQR White Paper.
- Peters, O. (2019). [*The Ergodicity Problem in Economics*](https://www.nature.com/articles/s41567-019-0732-0). Nature Physics, 15.
- Sornette, D. (2003). [*Why Stock Markets Crash*](https://press.princeton.edu/books/paperback/9780691175959/why-stock-markets-crash). Princeton University Press.
- Spitznagel, M. (2021). [*Safe Haven: Investing for Financial Storms*](https://www.wiley.com/en-us/Safe+Haven%3A+Investing+for+Financial+Storms-p-9781119401797). Wiley.
- Taleb, N. N. (2007). [*The Black Swan: The Impact of the Highly Improbable*](https://en.wikipedia.org/wiki/The_Black_Swan:_The_Impact_of_the_Highly_Improbable). Random House.
- Taleb, N. N. (2012). [*Antifragile: Things That Gain from Disorder*](https://en.wikipedia.org/wiki/Antifragile_(book)). Random House.
- Taleb, N. N. (2020). [*Statistical Consequences of Fat Tails*](https://arxiv.org/abs/2001.10488). STEM Academic Press.
- See the [finance_research repo](https://github.com/unbalancedparentheses/finance_research/tree/main/research/spitznagel_spy) for the full list of working notes, sweeps, and supporting analysis.

[^sp500_2007_2009]: The S&P 500 closed at 1,565.15 on October 9, 2007 and 676.53 on March 9, 2009, a 56.8% decline on closing prices. The SOA Research Brief Table 3 reports −59%, likely using intraday highs and lows. See [SOA Research Brief (Apr 16, 2020)](https://www.soa.org/globalassets/assets/files/resources/research-report/2020/2020-covid-19-research-brief-04-16.pdf).
[^sp500_2020]: The same brief notes: "the S&P 500 cratered on March 23, down 34% from its February 19 level." See [SOA Research Brief (Apr 16, 2020)](https://www.soa.org/globalassets/assets/files/resources/research-report/2020/2020-covid-19-research-brief-04-16.pdf).
[^universa_2020]: Bloomberg reports the fund "returned 3,612% in March" and that this came "according to an investor letter ... obtained by Bloomberg." See [Taleb-Advised Universa Tail Fund Returned 3,600% in March](https://www.bloomberg.com/news/articles/2020-04-08/taleb-advised-universa-tail-risk-fund-returned-3-600-in-march).
