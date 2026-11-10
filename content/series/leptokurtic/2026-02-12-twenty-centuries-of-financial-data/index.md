+++
title = "Twenty Centuries of Financial Data: What 240 Countries and 2,000 Years Reveal"
slug = "twenty-centuries-of-financial-data"
date = "2026-02-12"
description = "We assembled forex-centuries, an open dataset of exchange rates, gold, silver, interest rates, commodity prices, GDP, sovereign debt, and more, across 27 sources spanning 1 CE to 2026 and covering 240 countries. Fat tails are universal. Pegged currencies are the most dangerous. Every currency loses against gold."
[taxonomies]
keywords=["forex", "exchange rates", "fat tails", "gold", "silver", "interest rates", "commodity prices", "sovereign debt", "volatility", "medieval finance", "currency crisis", "open data"]
[extra]
seo_title = "2,000 Years of Financial Data from 240 Countries"
meta_description = "An open dataset of exchange rates, gold, rates and debt for 240 countries from 1 CE to 2026. Fat tails are universal; every currency loses to gold."
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/silver-coin-hoard.webp"
header_image_caption = "A hoard of English silver coins of Elizabeth I, James I and Charles I, buried in the seventeenth century, at the British Museum, London, 2007. Photo: Hans Hillewaert, CC BY-SA 3.0, via Wikimedia Commons."
header_image_note = "Someone buried these coins because they trusted silver more than the times. A hoard is a record of prices, debasement and fear left in the ground, the same kind of evidence the essay assembles across twenty centuries."
header_image_alt = "A heap of worn silver coins stamped with shields and crosses, overlapping in a dense layer that fills the whole frame"
+++

In 1252, Florence minted the gold florin. Within decades it became the dominant trade currency of medieval Europe. Merchants in Bruges, Venice, and Constantinople quoted prices against it. By the 1400s, the florin's dominance had faded, replaced by the Venetian ducat. Then the Spanish real. Then the Dutch guilder. Then sterling. Then the dollar. Each transition involved devaluations, defaults, and crises that ruined anyone holding the wrong currency at the wrong time.

We have data on all of this. Not estimates. Actual recorded exchange rates, starting from 1106. And not just exchange rates: gold and silver prices from 1257, interest rates from 1311, commodity prices from 1260, GDP per capita from the year 1 CE, sovereign debt ratios from 1800, and crisis indices covering two centuries of banking panics, currency collapses, and sovereign defaults.

I assembled [forex-centuries](https://github.com/unbalancedparentheses/forex-centuries), the most comprehensive open-source collection of long-run financial and economic data available. 27 sources, 1,100+ files, ~240 countries, spanning twenty centuries. Exchange rates, precious metals, interest rates, commodity prices, inflation, GDP, real wages, sovereign debt, regime classifications, and real effective exchange rates, all in one repository with an automated build pipeline and reproducible analysis. A weekly CI job is scheduled to refresh the automated sources; it is currently failing, so the committed data is what the last successful update left. No other free repository combines this breadth of asset classes across this depth of history. The only comparable product is [Global Financial Data](https://globalfinancialdata.com/) (commercial, institutional pricing). The goal: provide the raw material for studying how currencies and financial systems behave over centuries, not decades.

<!-- more -->

{% toolkit(label="Key takeaways") %}
- forex-centuries assembles the most comprehensive open-source long-run financial dataset available: 27 sources, 1,100+ files, about 240 countries, twenty centuries, with exchange rates from 1106 and GDP per capita from the year 1.
- Reserve-currency dominance is always temporary. The baton passed from the florin to the ducat, the real, the guilder, sterling, and the dollar, and every handoff was paid for with devaluations, defaults, and crises.
- Long-run currency returns are wildly fat-tailed, with excess kurtosis in the thousands and many currencies in the infinite-variance regime ($\alpha < 2$), so Gaussian volatility and VaR are the wrong instruments.
- Every currency loses against gold over the long run, and fixed pegs hide risk until they break: calm readings, then a cliff.
- The whole dataset is open source and reproducible, with an automated build pipeline. The weekly refresh job is scheduled but currently failing.
{% end %}

## The dataset

### Exchange rates

| Source | Period | Description |
|--------|--------|-------------|
| [MEMDB Spufford](https://memdb.libraries.rutgers.edu/spufford-currency) | 1106-1500 | 13,197 medieval exchange quotations across 521 places |
| [MEMDB Metz](https://memdb.libraries.rutgers.edu/metz-currency) | 1350-1800 | 50,559 records from the Lower Rhine region |
| [Clio Infra](https://clio-infra.eu/) | 1500-2016 | Exchange rates vs GBP and USD, inflation, bonds, debt, GDP, real wages |
| [CFS Historical Financial Statistics](https://centerforfinancialstability.org/hfs.php) | ~1500-1950 | Official and market exchange rates, interest rates, money supply, central bank balance sheets |
| [MeasuringWorth](https://www.measuringworth.com/datasets/exchangeglobal/) | 1791-2025 | 41 currencies vs USD, gold (5 series), interest rates, CPI |
| [Bank of England](https://www.bankofengland.co.uk/statistics/research-datasets) | 1791-2016 | UK millennium dataset (90+ sheets) |
| [JST Macrohistory](https://www.macrohistory.net/database/) | 1870-2017 | 18 advanced economies, 59 macro variables |
| [Sveriges Riksbank](https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/) | 1900-2026 | 53 SEK bilateral series, 295,000 observations |
| [Penn World Table](https://www.rug.nl/ggdc/productivity/pwt/) | 1950-2023 | 185 countries, exchange rates and PPP |
| [IMF IFS](https://data.imf.org/ifs) | 1955-2025 | 173 currencies, monthly, 158,000 observations |
| [BIS](https://data.bis.org/topics/EER) | 1957-2026 | Bilateral and effective rates, ~190 economies, 2.66 million rows |
| [World Bank FX](https://data.worldbank.org/indicator/PA.NUS.FCRF) | 1960-present | Official rates, all member countries |
| [Bruegel/Darvas REER](https://www.bruegel.org/publications/datasets/real-effective-exchange-rates-for-178-countries-a-new-database) | 1960s-2026 | Real effective exchange rates, 178 countries, monthly |
| [Global Macro Database](https://www.globalmacrodata.com/) | 1960-2024 | 243 countries, USD FX and REER |
| [FRED Daily](https://fred.stlouisfed.org/categories/94) | 1971-2025 | 23 daily currency pairs and 2 USD indices |

### Precious metals

| Source | Period | Description |
|--------|--------|-------------|
| [MeasuringWorth](https://www.measuringworth.com/datasets/gold/) | 1257-2025 | Gold prices (5 series: British official, London, US, New York, gold/silver ratio) |
| [FreeGoldAPI](https://freegoldapi.com/) | 1258-2025 | 768-year gold, silver prices, and gold/silver ratio |
| [LBMA](https://www.lbma.org.uk/prices-and-data/precious-metal-prices) | 1968-2025 | Daily gold and silver in USD, GBP, EUR |
| [DataHub Gold](https://github.com/datasets/gold-prices) | 1833-2025 | Monthly gold prices USD |

### Interest rates

| Source | Period | Description |
|--------|--------|-------------|
| [Schmelzing (BoE)](https://www.bankofengland.co.uk/working-paper/2020/eight-centuries-of-global-real-interest-rates-r-g-and-the-suprasecular-decline-1311-2018) | 1311-2018 | Real interest rates for 8 countries (Italy, UK, Netherlands, Germany, France, Spain, Japan, US) |
| [MeasuringWorth](https://www.measuringworth.com/datasets/) | 1729-2025 | UK and US nominal short and long term rates |

### Commodity prices

| Source | Period | Description |
|--------|--------|-------------|
| [Allen-Unger GCPD](https://doi.org/10.34894/IPVXMW) | 1260-1914 | 973 commodity price series (wheat, rye, silver, coal, spices) across European and Asian cities |
| [World Bank Pink Sheet](https://www.worldbank.org/en/research/commodity-markets) | 1960-present | ~70 commodity prices (oil, metals, agriculture), monthly and annual |

### GDP, inflation, wages, and debt

| Source | Period | Description |
|--------|--------|-------------|
| [Maddison Project](https://www.rug.nl/ggdc/historicaldevelopment/maddison/) | 1 CE-2022 | GDP per capita, 178 countries |
| [Riksbank Historical Monetary Statistics](https://www.riksbank.se/en-gb/statistics/historical-monetary-statistics-of-sweden/) | 1277-2020 | Swedish FX, CPI, wages, GDP, money supply, stocks, bonds (3 volumes, 13 files) |
| [IMF HPDD](https://data.imf.org/) | 1800-2015 | Sovereign debt-to-GDP, 191 countries |
| [Reinhart-Rogoff](https://carmenreinhart.com/data/) | 1800-2016 | Debt/GDP, inflation, crisis indices, gold standard dates, regime classifications |

### Regime classifications and crises

| Source | Period | Description |
|--------|--------|-------------|
| [IRR Regimes](https://www.ilzetzki.com/irr-data) | 1946-2016 | De facto exchange rate regime classifications, ~190 countries |
| [Reinhart-Rogoff](https://carmenreinhart.com/data/) | 1800-2016 | Banking, currency, and debt crisis indices; capital control indicators |

The longest individual exchange rate series is the United States at 526 years (1500-2025, inclusive). The United Kingdom has 237 years of continuous data (1789-2025, inclusive). The medieval data covers exchange quotations across Florence, Bruges, Venice, London, and hundreds of other cities across Europe, Byzantium, and North Africa. For GDP per capita, the Maddison Project traces 178 countries back to 1 CE. For interest rates, Schmelzing's dataset provides 707 years of real rates across eight countries. For commodity prices, the Allen-Unger database contains 973 individual series spanning the period when Europe transitioned from medieval to modern market economies.

All derived exchange rate data uses a consistent quoting convention: foreign currency per 1 USD. The build pipeline normalizes, deduplicates, and cross-validates across sources. Where sources overlap, [MeasuringWorth](https://www.measuringworth.com/datasets/exchangeglobal/) takes priority (carefully curated for continuity), then [Clio Infra](https://clio-infra.eu/), then the [Global Macro Database](https://www.globalmacrodata.com/).

## What fat tails mean

Before diving into the results, a brief primer on the key concepts. If you have read the companion article on [crash detection](@/series/leptokurtic/2026-02-19-detecting-crashes-with-fat-tail-statistics/index.md), you can skip this section.

### Log returns

Throughout this article, all return calculations use **log returns** (also called continuously compounded returns). If $P_t$ is the exchange rate at time $t$ and $P_{t-1}$ is the rate at the previous period, the log return is:

$$r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)$$

Log returns are the standard choice for financial analysis because they are additive over time (you can sum daily log returns to get the yearly return) and symmetric (a +10% followed by a -10% move doesn't leave you back where you started in simple percentage terms, but log returns account for this correctly).

### Excess kurtosis

**Kurtosis** measures how much of a distribution's weight sits in the tails versus near the center. A normal (Gaussian) distribution has a kurtosis of 3. **Excess kurtosis** subtracts that baseline:

$$\text{Excess kurtosis} = \frac{\mathbb{E}\left[(X - \mu)^4\right]}{\left(\mathbb{E}\left[(X - \mu)^2\right]\right)^2} - 3$$

where $\mu$ is the mean and $\mathbb{E}$ denotes the expected value. If excess kurtosis is 0, the distribution has Gaussian-like tails. If it is positive, the tails are heavier: extreme events happen more often than a bell curve predicts. An excess kurtosis of 5 means the extreme observations are far more frequent than normal. An excess kurtosis of 4,110, as we will see for Sri Lanka, means the distribution looks nothing like a Gaussian.

### Tail index and power laws

Many financial distributions follow a **power law** in the tails. The probability of seeing a value larger than $x$ falls as:

$$P(X > x) \sim x^{-\alpha}$$

The exponent $\alpha$ is the **tail index**. It tells you how heavy the tail is:

- $\alpha < 2$: **Infinite variance.** The distribution is so fat-tailed that the variance does not converge no matter how many observations you collect. Computing a standard deviation is meaningless because the number you get depends on your sample size.
- $\alpha$ between 2 and 4: **Finite variance but infinite kurtosis.** Fat tails, but the standard deviation at least converges. This is where many financial assets live.
- $\alpha > 4$: **Moderate tails.** Still fatter than Gaussian, but standard tools become somewhat reasonable.

We estimate $\alpha$ using the **Hill estimator**. Sort the $n$ observations in descending order, take the $k$ largest, and compute:

$$\hat{\alpha} = k \left( \sum_{i=1}^{k} \ln \frac{X_{(i)}}{X_{(k)}} \right)^{-1}$$

where $X_{(1)} \geq X_{(2)} \geq \ldots$ are the order statistics. The choice of $k$ matters: too small and the estimate is noisy; too large and you include observations from the body of the distribution. A Hill plot ($\alpha$ versus $k$) helps find the stable region.

### Annualized volatility

**Annualized volatility** is the standard deviation of returns scaled to one year. If $\sigma_d$ is the standard deviation of daily log returns, the annualized figure is:

$$\sigma_{\text{ann}} = \sigma_d \times \sqrt{252}$$

where 252 is the approximate number of trading days per year. This gives a single number summarizing "how much does this currency move in a typical year." EUR/USD at 10% annualized volatility means a one-standard-deviation annual move is about 10 cents on the dollar. Venezuela at 380% means the currency can lose most of its value in a single year.

### 3-sigma tail ratio

The **3-sigma tail ratio** compares how often extreme events actually occur versus how often a Gaussian would predict. Under a normal distribution, returns beyond 3 standard deviations from the mean should happen about 0.27% of the time. If the actual frequency is 1.08%, the tail ratio is 4x. A ratio above 1 means fatter tails than normal; a ratio below 1 means thinner tails (which can happen in pegged currencies that suppress small moves but concentrate risk in huge jumps).

## Daily data (1971-2025)

The central finding from running [fatcrash](https://github.com/unbalancedparentheses/fatcrash) on this data: **fat tails are universal across all currencies, all time scales, and all centuries.**

Every one of the 23 [FRED](https://fred.stlouisfed.org/categories/94) daily currency pairs has heavier tails than a Gaussian distribution. For most floating pairs, three-sigma events happen about 3 to 6 times more often than a normal distribution predicts. Pegged and tightly managed pairs are a special case: they can show tail ratios below 1 even with extreme kurtosis because daily returns are compressed near zero. Even EUR/USD, the most liquid pair in the world, has excess kurtosis of 2.5 and 4x too many tail events.

The most extreme daily tails:

| Currency | Ann. Vol | Excess Kurtosis | 3-sigma Tail Ratio |
|----------|:--------:|:---------------:|:------------------:|
| LKR/USD | 11.7% | 4,110 | 2.98x |
| CNY/USD | 8.2% | 3,846 | 0.53x |
| VEF/USD | 380.7% | 2,560 | 0.28x |
| THB/USD | 8.7% | 279 | 5.32x |
| HKD/USD | 3.2% | 261 | 5.09x |
| KRW/USD | 10.8% | 140 | 4.37x |

Sri Lanka (LKR) has an excess kurtosis of 4,110. For context, a Gaussian distribution has excess kurtosis of 0. The Student's t-distribution with 3 degrees of freedom, often used as a "fat-tailed alternative" in finance, has excess kurtosis of infinity (undefined). LKR's distribution is empirically closer to the Student's t than to the Gaussian.

Note the paradox in the tail ratio column: CNY and VEF have enormous kurtosis but tail ratios *below* 1. This happens because these currencies are pegged or managed. Their daily returns are almost always exactly zero (the peg holds), so the standard deviation is very small. The rare days when the peg breaks produce moves that are extreme in absolute terms but may not exceed 3 of those tiny standard deviations as often as you would expect, because the distribution is a spike at zero with a few catastrophic outliers rather than a smooth bell curve. The kurtosis captures this shape; the simple tail ratio can miss it.

## Yearly data (1791-2025)

On yearly timescales, the tails are even more extreme. Using [MeasuringWorth](https://www.measuringworth.com/datasets/exchangeglobal/) data:

| Country | Years | Excess Kurtosis | Worst Year |
|---------|:-----:|:---------------:|:----------:|
| Mexico | 234 | 83.7 | -86% |
| Austria | 234 | 49.9 | -100% |
| Israel | 234 | 46.7 | -100% |
| Germany | 234 | 37.8 | -100% |
| Peru | 234 | 36.2 | -100% |
| Argentina | 234 | 19.9 | -100% |
| Brazil | 234 | 13.3 | -100% |
| United Kingdom | 234 | 5.2 | -33% |

Germany's kurtosis of 37.8 reflects a single year: 1923, when the mark lost effectively all its value. But this is exactly the point. A model that treats 1923 as an outlier to be excluded is a model that doesn't understand what kind of distribution it is dealing with. In a fat-tailed distribution, the extreme observation *is* the distribution. Remove it and you are estimating the wrong thing. As [Taleb (2020)](https://arxiv.org/abs/2001.10488) emphasizes, the sample mean and sample variance of a power-law distribution are dominated by the largest observation. That single observation contains more information about the tail than all the other observations combined.

### Five centuries of tail estimates (1500-2013)

Using fatcrash's Hill estimator on the [Clio Infra](https://clio-infra.eu/) data (1500-2013, 138 countries with 50+ years of data):

| Tail regime | Countries | Percentage |
|------------|:---------:|:----------:|
| $\alpha < 2$ (Hill estimate in the infinite-variance regime) | 98 | **71%** |
| $\alpha$ 2-4 (fat tails, finite variance) | 37 | 27% |
| $\alpha > 4$ (moderate tails) | 3 | 2% |

71% of countries land in the Hill-estimated $\alpha < 2$ regime. The median tail index $\alpha$ across all 138 countries is 1.57. For these currencies, variance-based summaries are unstable and can move dramatically as you add observations. In practice, the reported standard deviation depends heavily on sample length and on whether the largest devaluations are present in the window.

This goes far beyond a marginal statistical issue: the foundational assumptions behind Modern Portfolio Theory, CAPM, Black-Scholes-style modeling, and variance-based VaR become highly fragile when the tail is this heavy. For a majority of the currencies in this sample, finite-variance approximations are at best unstable and at worst badly misleading.

## The peg paradox

The most counterintuitive finding: currencies with the lowest daily volatility have some of the highest excess kurtosis.

HKD/USD has 3.2% annualized volatility (barely moves) but excess kurtosis of 261. CNY/USD has 8.2% volatility but excess kurtosis of 3,846. Freely floating currencies like GBP/USD, with 10.1% volatility, have excess kurtosis of 5.4.

A **peg** compresses daily volatility to near zero. The central bank intervenes to keep the rate fixed, absorbing shocks with reserves instead of letting the price adjust. But when the peg breaks --- when the central bank runs out of reserves or loses the political will to defend it --- the move is catastrophic. The distribution is a spike at zero with rare but enormous outliers. This is exactly the kind of distribution that **Value at Risk** (VaR) models fail on. VaR estimates the loss you won't exceed with some high probability (say 99%) on a given day. It says risk is low (because daily moves are tiny). The true risk is high (because the peg can snap at any time, and when it does, the loss is 10 to 50 standard deviations).

The regime data from [Ilzetzki, Reinhart, and Rogoff (2019)](https://www.nber.org/papers/w23134), covering 1946-2016, confirms this pattern:

| Regime | N Countries | Volatility | Excess Kurtosis |
|--------|:-----------:|:----------:|:---------------:|
| Free float | 9 | 10.8% | 0.8 |
| Managed float | 33 | 56.7% | 129.3 |
| Crawling peg | 31 | 53.6% | 139.7 |
| Peg | 37 | 59.5% | 132.9 |
| Freely falling | 12 | 225.1% | 16.0 |

Free-floating currencies have low kurtosis (0.8) because the market absorbs shocks continuously through small daily moves. Pegged and managed currencies suppress daily volatility but accumulate stress that releases in catastrophic jumps, producing kurtosis 160 times higher than free floats.

This is [Taleb's](https://arxiv.org/abs/2001.10488) fragility argument in data. Suppressing volatility does not reduce risk. It concentrates risk into rare, large events. The peg creates an illusion of stability that makes the eventual break more damaging, both financially and psychologically, because nobody is positioned for it. Small, frequent adjustments are antifragile: each one releases pressure and provides information. Rigid pegs are fragile: they hide information until the system snaps.

The "freely falling" category is instructive too. These are currencies in hyperinflation or free-fall collapse. They have the highest volatility (225%) but moderate kurtosis (16.0). When a currency is already collapsing every day, there is no pent-up pressure left. The tails are fat but not as extreme as a peg because the large moves are continuous rather than sudden.

## Every currency loses against gold

Using gold price data from [DataHub](https://datahub.io/core/gold-prices) and [MeasuringWorth](https://www.measuringworth.com/datasets/gold/) cross-referenced with exchange rates, we computed the cumulative gold purchasing power retained by major currencies.

The British pound has data going back to 1257. For roughly 600 years (1257 to the early 1900s), the pound maintained its gold purchasing power relatively well, fluctuating within a band. The **gold standard** enforced discipline: because the pound was defined as a fixed weight of gold, debasement required a deliberate political act (reducing the gold content of coins, or suspending convertibility). Then the 20th century happened: two world wars, the end of the gold standard, and continuous inflation. The pound has lost the vast majority of its gold purchasing power since 1900.

Every other currency follows the same arc, just faster. The dollar has lost most of its gold value since 1789. The yen, rupee, and most Latin American currencies show steeper declines. No currency in the dataset has gained gold purchasing power over its full history.

This should be read as an empirical observation, not an argument for or against the gold standard. Over multi-century timescales, fiat currencies consistently debase against a fixed-supply asset. The rate of debasement varies enormously, but the long-run direction is consistent. [Reinhart and Rogoff (2009)](https://press.princeton.edu/books/paperback/9780691152646/this-time-is-different) document this pattern systematically across eight centuries: governments debase currencies to finance wars, bail out banks, and cover deficits. The mechanism changes (coin clipping in the medieval period, money printing in the modern era), yet the long-run outcome is the same.

The dataset includes monthly gold inflation data for 174 currencies from 1940 to 2025 and yearly data for 243 countries from 1257 to 2025.

## Cross-currency correlations

The daily correlation matrix reveals clear geographic and economic clusters:

- **European cluster**: GBP, CHF, NOK, SEK, DKK, EUR move together, reflecting economic integration and policy coordination.
- **Asian managed currencies**: SGD, MYR, THB form a tight cluster. These currencies are managed with reference to trade-weighted baskets that include each other.
- **Asian pegged**: CNY, HKD, LKR are nearly uncorrelated with everything else. Their pegs decouple them from market forces most of the time.
- **Commodity/Antipodean**: CAD, AUD, NZD cluster together, driven by commodity export exposure.
- **Latin America**: BRL and MXN show some correlation but are more idiosyncratic, driven by country-specific crises.
- **Venezuela**: VEF is essentially uncorrelated with all other currencies. Hyperinflation creates noise that overwhelms any trade or policy signal.

For portfolio construction, the implication is that holding multiple European currencies does not diversify FX risk much. Holding a European and an Asian currency does. But the "low correlation" of pegged currencies is misleading. In a global crisis, correlations spike as all pegs come under simultaneous pressure. The correlations that matter most are the ones you observe in the worst 1% of days, not the average.

## Medieval exchange data

The oldest records in the dataset come from the [Medieval and Early Modern Data Bank](https://memdb.libraries.rutgers.edu/) (MEMDB). [Spufford's](https://memdb.libraries.rutgers.edu/about-spufford-currency) collection contains 13,197 exchange quotations from 521 places across Europe, Byzantium, and North Africa, from 1106 to 1500. [Metz's](https://memdb.libraries.rutgers.edu/metz-currency) collection adds 50,559 records from the Lower Rhine region, from 1350 to 1800, documenting trades in Reichstaler, ducats, marks, and dozens of other coin types.

This data matters for a specific reason. Modern exchange rate theory is built on a sample that starts, at earliest, in 1971 (the end of Bretton Woods). Occasionally researchers go back to 1945 or 1900. That gives us, at best, 125 years of data in a world where currency systems have existed for nearly a millennium. The [Allen-Unger Global Commodity Prices Database](https://doi.org/10.34894/IPVXMW) extends this even further: 973 commodity price series from 1260 to 1914, documenting the prices of wheat, rye, silver, coal, spices, and dozens of other goods across European and Asian cities. Combined with the medieval exchange rates, we can study how commodity prices and exchange rates interacted during the very period when modern financial markets were emerging.

The medieval data shows that the basic patterns we observe today --- fat tails, sudden devaluations, contagion across trading partners --- are not artifacts of modern fiat money or floating exchange rates. The Florentine banking crises of the 1340s, when the Bardi and Peruzzi banks collapsed after England defaulted on war debts, caused exchange rate disruptions across Europe that look structurally similar to modern currency crises despite the very different institutions involved. This tail behavior predates the post-1971 monetary regime; it appears to be a feature of exchange rates as such.

[Denzel (2010)](https://eh.net/book_reviews/handbook-of-world-exchange-rates-1590-1914/) documents this pattern further in his *Handbook of World Exchange Rates, 1590-1914*, showing that the early modern period had its own currency crises, debasements, and contagion episodes. The mechanisms of medieval and early modern exchange rate volatility (coin debasement, sovereign default, banking panic) differ from modern ones (central bank policy, capital flows, speculative attacks), but the statistical signature is the same: power-law tails and clustered extremes.

## Why this data matters

Most financial research operates on 20 to 50 years of data. This is a problem for studying events that happen once every 30 to 80 years. If you have 40 years of data and the event you care about has a 2% annual probability, you might see it once, or not at all. Your sample is too short to estimate the tail.

With 2,000 years of data across 240 countries and 27 sources, we have a much larger sample of extreme events. The [Clio Infra](https://clio-infra.eu/) data alone contains dozens of hyperinflations, currency collapses, and regime transitions. [Reinhart and Rogoff's](https://carmenreinhart.com/data/) crisis indices catalogue two centuries of banking panics, sovereign defaults, and currency crashes. [Schmelzing's](https://www.bankofengland.co.uk/working-paper/2020/eight-centuries-of-global-real-interest-rates-r-g-and-the-suprasecular-decline-1311-2018) interest rate data shows that the secular decline in rates is a 700-year trend, not a 40-year anomaly. Combined with the [FRED](https://fred.stlouisfed.org/categories/94) daily data, we can study the same phenomenon at both high frequency (daily) and long duration (centuries).

Three things become clear with this much data:

1. **Standard risk models underestimate tail risk by orders of magnitude.** When 71% of countries have infinite-variance exchange rate distributions ($\alpha < 2$), any model that assumes finite variance (CAPM, Black-Scholes, mean-variance optimization) is systematically wrong. It does not give conservative estimates. It gives estimates of the wrong quantity. You cannot approximate a distribution with $\alpha = 1.5$ using a Gaussian any more than you can approximate a Cauchy distribution with a Gaussian. The moments do not exist.

2. **Stability is not safety.** Pegged currencies look stable until they are not. Managed currencies look stable until they are not. Low volatility regimes have the highest kurtosis. The absence of small crises is often the precondition for a large one. This pattern --- suppressed volatility leading to explosive tail events --- appears in every subset of the data: daily, yearly, medieval, modern, developed, developing.

3. **Currency debasement is the norm, not the exception.** Over multi-century timescales, every currency in the dataset loses purchasing power against gold. The rate varies enormously (some countries lose 99% in a decade, others take centuries), but the direction is uniform. Any financial plan that assumes a stable currency over a 30-year horizon is making an assumption that contradicts 2,000 years of data.

## Code and data

The full dataset and build pipeline are open source:

[github.com/unbalancedparentheses/forex-centuries](https://github.com/unbalancedparentheses/forex-centuries)

The repository includes:
- Raw data from all 27 sources (1,100+ files), 23 of which are fetched by a weekly CI pipeline that is scheduled but currently failing
- A 12-step ETL pipeline that normalizes, deduplicates, and cross-validates
- Derived datasets:
  - Unified yearly panel (24,656 rows, 243 countries), normalized daily rates (271,228 rows), log returns, rolling volatility
  - Regime classifications, gold inflation for 174 currencies, correlation matrices
  - Momentum analysis: 3/6/12 month momentum and reversals for 23 FRED currencies
  - Sigma event frequencies: observed 2-5$\sigma$ events vs Gaussian expected counts per currency
  - JST asset class returns: real returns on equities, housing, bonds, and bills across 18 countries (1870-2017)
  - 20-year rolling stock-bond correlations from JST data
- 9 charts: fat-tail histograms, QQ-plots, peg paradox scatter, tail ratio bars, rolling volatility, correlation heatmap, gold erosion, regime timeline
- 52 data validation checks with outlier detection and cross-source consistency
- 17 unit tests with synthetic data
- Quickstart scripts (pure Python and pandas versions)
- A Jupyter exploration notebook

The companion crash detection toolkit: [github.com/unbalancedparentheses/fatcrash](https://github.com/unbalancedparentheses/fatcrash)

## References

- Spufford, P. (1986). [*Handbook of Medieval Exchange*](https://books.google.com/books/about/Handbook_of_Medieval_Exchange.html?id=IvgoAAAAYAAJ). Royal Historical Society.
- Metz, R. (1990). [*Geld, Wahrung und Preisentwicklung*](https://memdb.libraries.rutgers.edu/metz-currency). (Rhine region, 1350-1800).
- Denzel, M. (2010). [*Handbook of World Exchange Rates, 1590-1914*](https://eh.net/book_reviews/handbook-of-world-exchange-rates-1590-1914/). Ashgate.
- Reinhart, C. and Rogoff, K. (2009). [*This Time Is Different: Eight Centuries of Financial Folly*](https://press.princeton.edu/books/paperback/9780691152646/this-time-is-different). Princeton University Press.
- Ilzetzki, E., Reinhart, C. and Rogoff, K. (2019). [*Exchange Arrangements Entering the 21st Century: Which Anchor Will Hold?*](https://www.nber.org/papers/w23134) Quarterly Journal of Economics, 134(2).
- Jorda, O., Schularick, M. and Taylor, A. (2017). [*Macrofinancial History and the New Business Cycle Facts*](https://www.macrohistory.net/database/). NBER Macroeconomics Annual.
- Thomas, R. and Dimsdale, N. (2017). [*A Millennium of UK Data*](https://www.bankofengland.co.uk/statistics/research-datasets). Bank of England.
- Officer, L. and Williamson, S. [MeasuringWorth](https://www.measuringworth.com/datasets/exchangeglobal/).
- Schmelzing, P. (2020). [*Eight Centuries of Global Real Interest Rates, R-G, and the 'Suprasecular' Decline, 1311-2018*](https://www.bankofengland.co.uk/working-paper/2020/eight-centuries-of-global-real-interest-rates-r-g-and-the-suprasecular-decline-1311-2018). Bank of England Staff Working Paper No. 845.
- Bolt, J. and van Zanden, J.L. (2024). [*Maddison Project Database 2023*](https://www.rug.nl/ggdc/historicaldevelopment/maddison/). University of Groningen.
- Allen, R.C. and Unger, R.W. [*Global Commodity Prices Database*](https://doi.org/10.34894/IPVXMW). International Institute of Social History.
- Darvas, Z. (2012). [*Real Effective Exchange Rates for 178 Countries: A New Database*](https://www.bruegel.org/publications/datasets/real-effective-exchange-rates-for-178-countries-a-new-database). Bruegel Working Paper 2012/06.
- Edvinsson, R., Jacobson, T. and Waldenström, D. (2010). [*Historical Monetary and Financial Statistics for Sweden*](https://www.riksbank.se/en-gb/statistics/historical-monetary-statistics-of-sweden/). Sveriges Riksbank.
- Mitchener, K.J. and Weidenmier, M.D. (2015). [*Historical Financial Statistics*](https://centerforfinancialstability.org/hfs.php). Center for Financial Stability.
- Jegadeesh, N. and Titman, S. (1993). [*Returns to Buying Winners and Selling Losers*](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x). Journal of Finance, 48(1).
- Jordà, Ò., Schularick, M. and Taylor, A. M. (2019). [*The Rate of Return on Everything, 1870-2015*](https://doi.org/10.1093/qje/qjy004). Quarterly Journal of Economics, 134(3).
- Rattray, S., Granger, N., Harvey, C. R., and Van Hemert, O. (2020). [*Strategic Rebalancing*](https://doi.org/10.3905/jpm.2020.1.131). Journal of Portfolio Management, 46(6).
- Taleb, N. N. (2020). [*Statistical Consequences of Fat Tails*](https://arxiv.org/abs/2001.10488). STEM Academic Press.
