+++
title = "It's All Jensen's Inequality at the End of the Day"
date = "2026-02-28"
description = "Why tail hedging works: A 400-year journey from Napier's logarithms to Kelly's criterion, Peters' ergodicity economics, and the concave geometry of wealth."
[taxonomies]
keywords=["Jensen's inequality", "Kelly criterion", "ergodicity economics", "tail hedging", "logarithms", "Spitznagel", "Taleb", "Peters"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/paintings/the-astronomer.webp"
header_image_caption = "<em>The Astronomer</em>, Johannes Vermeer, 1668"
header_image_alt = "A scholar in a dark room reaches toward a celestial globe on a table covered with a rich tapestry"
+++

Never cross a river that is on average four feet deep. This is Nassim Taleb's warning about the difference between arithmetic averages and the reality of survival. If the river is eight feet deep in the middle and dry on the sides, the average tells you nothing about whether you will drown. You will drown in the middle, or you won't. There is no averaging across parallel universes where you both survive and die.

This observation is not just a heuristic. It is a mathematical fact about the geometry of multiplicative processes, processes where wealth compounds, where growth feeds on itself, and where a loss of 50% requires a gain of 100% just to break even. The mathematics that governs survival in these environments was invented 400 years ago to help astronomers multiply large numbers, rediscovered 70 years ago to optimize telephone signal transmission, and ignored by economists for 250 years until a physicist at the Santa Fe Institute proved that the entire foundation of expected utility theory rests on a mistake about time.

This is the story of Jensen's inequality, the concave geometry of logarithms, and why reducing variance can be more valuable than increasing returns.

<!-- more -->

## I. The Invention of Linearization (1614)

In the early 17th century, astronomers were drowning in calculation. Johannes Kepler had just published his laws of planetary motion, and navigators were trying to compute positions using spherical trigonometry. A single problem might require multiplying two seven-digit numbers, a process that took skilled calculators half an hour and was prone to error.

John Napier, a Scottish laird and amateur mathematician, spent 20 years searching for a way to simplify this. His insight: if you could convert multiplication into addition, calculations would become trivial. He invented "logarithms" (from Greek *logos* = ratio, *arithmos* = number), a table that mapped every number to its "ratio-representative."

The crucial property: $\log(ab) = \log(a) + \log(b)$. Multiplication becomes addition. Division becomes subtraction. Exponentiation becomes multiplication.

But Napier's invention was more than a computational trick. He had discovered the mathematical tool for linearizing multiplicative processes. Four hundred years later, this same tool would reveal why volatility destroys wealth and why tail hedging works.

## II. The Number That Grows Continuously (1685)

In 1685, Jacob Bernoulli investigated a financial puzzle: if you lend money at 100% annual interest, what happens if you compound it more frequently?

- Annually: $(1 + 1)^1 = 2$
- Monthly: $(1 + 1/12)^{12} \approx 2.61$
- Daily: $(1 + 1/365)^{365} \approx 2.71$

Bernoulli discovered that as the compounding interval shrinks toward zero, the result approaches a limit:

$$e = \lim_{n \to \infty} \left(1 + \frac{1}{n}\right)^n \approx 2.71828$$

The number $e$ emerges naturally from continuous compound growth. It is the base of the logarithm that measures growth rates, the "natural" logarithm $\ln(x)$. Where Napier gave us the tool to linearize multiplication, Bernoulli gave us the base that emerges when growth becomes continuous.

Together, Napier and Bernoulli provided the mathematical foundation: wealth grows multiplicatively, and logarithms convert this multiplicative growth into additive increments.

## III. Jensen's Inequality: The Geometry of Concavity

A function is **concave** if it bends downward. If you draw a straight line between two points on the curve, that line sits below the curve itself. The logarithm is concave. That simple geometric fact turns out to matter enormously in finance, because wealth compounds.

![A simple picture of Jensen's inequality on the logarithm curve](/images/articles/jensen-concavity.svg)

*The logarithm bends downward. That means the average point on the straight line sits below the point on the curve evaluated at the average outcome.*

**Jensen's Inequality** states that for a concave function $\varphi$:

$$\mathbb{E}[\varphi(X)] \leq \varphi(\mathbb{E}[X])$$

In plain English: if the function bends downward, then taking the average first gives you a better result than applying the function first and then averaging. The gap between those two quantities is the **Jensen gap**. It is the price you pay for variability when the function is concave.

Here is the simplest possible example. Suppose your wealth factor is either $1.5$ or $0.5$ with equal probability. In other words, you either gain 50% or lose 50%.

- The arithmetic average wealth factor is $(1.5 + 0.5)/2 = 1.0$
- The log of that average is $\ln(1.0) = 0$
- But the average log is $\frac{\ln(1.5) + \ln(0.5)}{2} \approx -0.144$

So the average outcome looks flat, but the expected log-growth is negative. That is Jensen's inequality in action.

Apply this to log-wealth:

$$\mathbb{E}[\ln(1+R)] \leq \ln(1 + \mathbb{E}[R])$$

The left side is the expected log-return, which determines long-run wealth growth. The right side is the log of one plus the expected return. The inequality is strict whenever returns vary. If returns were perfectly constant, the two sides would be the same. Variability is what creates the gap.

That distinction matters. The Jensen gap is the general geometric fact. **Variance drag** is the local approximation you get when returns are not too large.

To estimate the size of the gap, expand $\ln(1+R)$ in a Taylor series around the mean $\mu$:

$$\ln(1+R) \approx \ln(1+\mu) + \frac{R-\mu}{1+\mu} - \frac{(R-\mu)^2}{2(1+\mu)^2} + ...$$

Taking expectations, the linear term vanishes, leaving:

$$\mathbb{E}[\ln(1+R)] \approx \ln(1+\mu) - \frac{\sigma^2}{2(1+\mu)^2}$$

For small returns, this simplifies to:

$$G \approx \mu - \frac{\sigma^2}{2}$$

The geometric growth rate $G$ is approximately equal to the arithmetic mean $\mu$ minus half the variance. **Variance drag is not a metaphor. It is the second-order term in the Taylor expansion of a concave function.**

This is Jensen's inequality showing up in a form that is easy to compute. Because the logarithm is concave, variance lowers expected log-return. A portfolio with $\mu = 10\%$ and $\sigma = 20\%$ has geometric growth of approximately $8\%$, which means a 2% annual drag from volatility alone.

## IV. Kelly's Criterion: Optimization Under Concavity

In 1956, John Larry Kelly Jr., a researcher at Bell Labs, derived the optimal betting strategy for a gambler with a private wire giving him noisy information about horse races. His derivation came from Claude Shannon's information theory, the mathematics of signal transmission through noisy channels.

Kelly maximized the expected **logarithm** of wealth. Not because he liked logarithms, but because wealth compounds multiplicatively, and the logarithm converts this into additive growth rates that can be averaged over time.

The Kelly criterion maximizes:

$$G = \mathbb{E}[\ln(W_t/W_{t-1})]$$

For a simple bet with probability $p$ of winning, odds $b$, and probability $q=1-p$ of losing, the optimal fraction $f^*$ of wealth to bet is:

$$f^* = \frac{pb - q}{b} = \frac{p(b+1) - 1}{b}$$

For continuous returns with mean $\mu$ and variance $\sigma^2$, the Kelly fraction becomes:

$$f^* = \frac{\mu - r}{\sigma^2}$$

**Notice what appears in the denominator: variance.** Kelly's formula explicitly shows that optimal position size depends on the ratio of edge to variance. A strategy with twice the edge but four times the variance gets the same allocation as the original. Variance is not just a measure of "risk." It is a direct divisor of optimal exposure.

Kelly betting grows wealth faster than any other strategy in the long run. It dominates all other strategies with probability approaching 1 as time goes to infinity.

### Fractional Kelly

Practitioners rarely use full Kelly. The optimal fraction maximizes growth rate but produces extreme volatility, and drawdowns of 50% or more are common. Instead, they use half-Kelly or quarter-Kelly:

$$f_{half} = \frac{f^*}{2}$$

This reduces growth rate by 25% but cuts volatility in half. It also provides a safety margin against estimation error. If your estimate of $\mu$ or $\sigma$ is wrong, full Kelly can be catastrophic. Fractional Kelly is the recognition that maximizing geometric growth is the goal, but estimation uncertainty requires humility.

## V. Ergodicity Economics: Time vs. Ensemble

In 2019, physicist Ole Peters published a paper in *Nature Physics* that should have ended 250 years of economic confusion. He showed that expected utility theory, the foundation of modern economics, rests on the implicit assumption of **ergodicity**.

A process is ergodic if the time average equals the ensemble average. If 100 people flip a coin once, the average outcome equals one person flipping a coin 100 times. In ergodic systems, you can replace time with parallel trials.

**Wealth growth is not ergodic.** If 100 people each bet their entire net worth on a fair coin flip, about 50 will be wiped out. If one person bets their entire net worth 100 times, they will be wiped out with certainty. The ensemble average (50% survive) looks fine. The time average (certain ruin) is catastrophic.

Peters' insight: economists since Bernoulli (1738) have maximized expected *utility*, an ensemble average across parallel states of the world. But individual investors experience *time* averages. They cannot access parallel universes where they both survived and went bankrupt.

The correction is simple: maximize the time-average growth rate. This is exactly Kelly's criterion. The logarithmic utility that Daniel Bernoulli invented to solve the St. Petersburg paradox in 1738 was correct, but economists forgot *why*: it emerges naturally from the non-ergodicity of multiplicative growth.

## VI. Absorbing Barriers and the River

Taleb's river analogy makes the mathematics visceral:

> Never cross a river that is on average four feet deep.

If the river is eight feet deep in the middle and dry on the sides:
- **Arithmetic mean:** $(0 + 8)/2 = 4$ feet, which seems safe
- **Actual constraint:** if you are shorter than eight feet, the deep section still kills you

The river's average depth is irrelevant. What matters is whether any point along the path is deep enough to kill you. The same logic applies to multiplicative wealth: a single ruinous outcome matters more than an average taken across hypothetical parallel paths.

Mathematically, zero is an **absorbing barrier**. If wealth hits zero, the process stops. You cannot recover. The arithmetic mean ignores this because it averages across paths where you survived and paths where you died. The geometric mean, via the logarithm, assigns infinite negative utility to zero: $\ln(0) = -\infty$.

This is why the Kelly criterion never bets the entire bankroll on any positive-expected-value bet, no matter how good the odds. The logarithm's concavity makes ruin infinitely worse than any potential gain can compensate for.

## VII. Fat Tails and Higher Moments

The Taylor expansion of $\ln(1+R)$ assumes returns are approximately normal. But financial returns live in **Extremistan** (Taleb's term for domains governed by fat-tailed distributions), where extreme events are far more likely than the normal distribution predicts.

When returns are fat-tailed, higher moments matter. The expansion becomes:

$$\mathbb{E}[\ln(1+R)] \approx \mu - \frac{\sigma^2}{2} + \frac{\gamma_3}{3}\sigma^3 - \frac{\kappa}{4}\sigma^4 + ...$$

Where $\gamma_3$ is skewness and $\kappa$ is kurtosis (not excess kurtosis). For a normal distribution, $\gamma_3 = 0$ and $\kappa = 3$. For symmetric distributions, the odd moments vanish. But **negative skewness** (large losses more likely than large gains) and **high kurtosis** (fat tails) both reduce the expected log-return.

Standard option pricing models (Black-Scholes) assume log-normal returns with thin tails. This systematically underestimates the probability of extreme moves. Deep out-of-the-money puts are priced as if 30% crashes are 3-sigma events (probability ~0.1%). In reality, they occur roughly once every 10 to 20 years in a fat-tailed world (probability ~5-10%).

**Taleb's barbell strategy**, 100% safe assets plus a small allocation to extreme convexity, creates positive skewness. The puts have bounded downside (premium paid) and unbounded upside (10x-50x payoffs in crashes). This positive skewness adds to the expected log-return through the third moment term.

## VIII. The Put Strategy as Jensen-Optimal

Spitznagel's tail hedge, 100% SPY plus deep OTM puts, is not just "insurance." It is a position-sizing strategy that exploits Jensen's inequality.

Even in the simplest second-order approximation, the mechanism is clear. Recall the Kelly growth rate:

$$G \approx \mu - \frac{\sigma^2}{2}$$

The put strategy works by reducing $\sigma^2$ more than it reduces $\mu$:
- **The cost:** Puts have negative expected return (they expire worthless ~95% of the time). This reduces $\mu$ by the premium paid, say 0.5% annually.
- **The benefit:** In a crash, puts pay off 10x-50x, truncating the left tail. This reduces $\sigma^2$, the variance of the portfolio, by cutting off the worst outcomes.

Because the variance drain is quadratic ($\sigma^2/2$), a modest reduction in tail risk can outweigh the linear cost of the premium. Backtests show that spending 0.5% annually on puts increases geometric growth by ~5% annually, which implies a 10:1 return on hedging cost.

This is the geometry of the concave log function at work. The put strategy engineers a return distribution where Jensen's inequality operates in your favor: reduced variance moves you *up* the log curve more than the reduced mean moves you *down*.

## IX. Beyond Equities: Where Convexity is Cheaper

The SPY put strategy works, but it may not be optimal. The same Jensen-Kelly logic applies wherever there is reliable asymmetry between calm and crisis:

**Rates:** Central banks have a reaction function. They always cut in crises. The Fed dropped rates 500bps in 2008 and 150bps in two weeks during COVID. Rate options may underprice these panic-cut scenarios because models assume mean-reversion to stable levels. The trade: earn the risk-free rate, buy OTM calls on SOFR futures.

**FX Carry:** Currencies like AUD/JPY offer 3-5% annual carry. In stable times, you collect the differential. When risk-off hits, carry trades unwind violently. AUD/JPY dropped 40% in weeks during 2008. The carry itself can fund OTM puts on the high-yielder, creating a self-financing hedge.

**Credit:** Investment-grade bonds earn spread, but credit events cluster. CDS protection pays off exponentially when spreads blow out (IG: 50→250bps, HY: 300→2000bps in 2008). The barbell here is: earn IG spread, buy HY CDS protection.

**Commodities:** Oil exhibits extreme asymmetry. It grinds in a $60-80 range, then spikes to $140 (supply shock) or crashes to $20 (demand shock). Deep OTM strangles on crude capture both tails.

The Universa insight is to scan across these markets for wherever tail convexity is cheapest *right now*. Sometimes that's equity vol (2007), sometimes credit (2006), sometimes rates (2019).

## X. The Unifying Mathematics

Four centuries of mathematics converge on a single insight:

1. **Napier (1614):** Logarithms linearize multiplicative processes, so $\log(ab) = \log(a) + \log(b)$

2. **Bernoulli (1685):** Continuous growth yields $e$, the base of natural logarithms

3. **Kelly (1956):** Maximize $\mathbb{E}[\ln(W)]$ for optimal geometric growth, with $f^* = \frac{\mu - r}{\sigma^2}$

4. **Peters (2019):** Time averages differ from ensemble averages when processes are non-ergodic, so you cannot average across parallel universes where you went bust

5. **Taleb:** Fat tails mean higher moments matter; convex instruments (puts) create positive skewness that the log utility rewards

The chain is: **Wealth compounds multiplicatively → Logarithms make this additive → Jensen's inequality penalizes variance → Kelly tells us to minimize variance relative to edge → Ergodicity constraints make this a survival necessity → Tail hedging is the implementation.**

## Conclusion: The Geometry of Survival

Jensen's inequality is not just a mathematical curiosity. It is the geometry of survival in a multiplicative world. The concavity of the logarithm means that volatility is not just unpleasant. It is geometrically destructive, a quadratic drag on compound growth that compounds over time.

The 250-year mistake in economics was maximizing the wrong average. The arithmetic mean looks at what happens across a population of investors in parallel. The geometric mean looks at what happens to you through time. For a single investor compounding over decades, only the time average matters.

Tail hedging works because it respects this geometry. It accepts a small, certain reduction in arithmetic return (the put premium) in exchange for a large reduction in variance (the crash protection). Because the penalty for variance is quadratic, the trade is favorable.

The logarithm was invented to help astronomers multiply. Four hundred years later, it reveals why you should buy insurance on your stock portfolio, and why, in a world of compounding returns, survival comes before growth.

## References

- Bernoulli, J. (1685). *Ars Conjectandi* (posthumous, 1713)
- Kelly, J. L. (1956). "A New Interpretation of Information Rate." *Bell System Technical Journal*, 35(4).
- Napier, J. (1614). *Mirifici Logarithmorum Canonis Descriptio*
- Peters, O. (2019). "The Ergodicity Problem in Economics." *Nature Physics*, 15.
- Peters, O. & Gell-Mann, M. (2016). "Evaluating Gambles Using Dynamics." *Chaos*, 26(2).
- Shannon, C. E. (1948). "A Mathematical Theory of Communication." *Bell System Technical Journal*, 27.
- Spitznagel, M. (2021). *Safe Haven: Investing for Financial Storms*. Wiley.
- Taleb, N. N. (2007). *The Black Swan: The Impact of the Highly Improbable*. Random House.
- Taleb, N. N. (2012). *Antifragile: Things That Gain from Disorder*. Random House.
- Thorp, E. O. (1997). "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market."
