+++
title = "Markets as Critical Fixed Points"
slug = "markets-as-critical-fixed-points"
date = "2026-06-13"
description = "Markets are not merely noisy aggregators of information. They are systems where beliefs about prices help determine prices, which makes reflexivity a fixed-point problem with fat tails, non-ergodicity, and hysteresis."
draft = true
insert_anchor_links = "left"
[taxonomies]
keywords = ["markets", "reflexivity", "criticality", "power laws", "ergodicity", "Soros", "Mantegna", "Stanley", "Kelly"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/nyse-trading-floor.webp"
header_image_caption = "The New York Stock Exchange trading floor. Photo: Thomas Hawk, CC BY-NC 2.0."
header_image_alt = "A crowded stock exchange trading floor with screens, desks, and traders"
+++

Markets are the cleanest laboratory for self-referential criticality.

Prices are not determined by beliefs alone. Cash flows, constraints, inventories, regulation, leverage, and flows all matter. But beliefs about prices become trades, trades become prices, and prices update beliefs.

That loop is the object.

Biology reaches criticality through selection over evolutionary time. Markets can reach it much faster, because the feedback loop is explicit. Participants model the market while participating in the market. Their models are not external descriptions. They are part of the thing being described.

## The Minimum Vocabulary

**Reflexivity** means the description of the system affects the system being described. In markets, a belief about prices can become an order, and the order can move prices.

**Liquidity** means the ability to trade without moving the price too much. Low liquidity makes feedback stronger because a given flow moves the state more.

**Leverage** means controlling a position larger than one's own capital. It amplifies gains, losses, forced selling, and contagion.

**Coarse-graining** means replacing fine detail with larger-scale summaries. In markets, that can mean aggregating trades over longer time windows.

A **tail exponent** describes how quickly rare large events disappear. For a survival tail:

$$P(|R|>x)\sim Cx^{-\alpha},$$

smaller $\alpha$ means a heavier tail.

**Hysteresis** means the path matters. A system can move from one regime to another and fail to return along the same route when the original parameter is reversed.

## Reflexivity As A Fixed-Point Problem

Participants model the market. Their models generate trades. The aggregate of trades sets prices. Realized prices update the models.

At the level of the strategy ecosystem:

$$\text{distribution of models}=F(\text{distribution of models}).$$

This is Keynes' beauty contest in fixed-point language. The market is not only asking what an asset is worth. It is asking what others believe others will believe it is worth.

Soros called this reflexivity. In the language of this series, reflexivity is representational closure made institutional. A market is a system where descriptions of the system feed back into the system's state.

This does not mean markets are irrational noise. It means the object being priced is partly shaped by the act of pricing. That is why the fixed point can be unstable, non-unique, or unreachable by simple dynamics.

The mechanism is concrete:

1. participants model the market,
2. models generate trades,
3. trades move prices,
4. prices update the models,
5. profitable models attract capital,
6. capital changes the market that made the models profitable.

At that point the meta-level is financialized. There is not only a market in assets; there is a market in models of the market. Hedge funds, factor portfolios, risk models, execution algorithms, and passive rules all compete to become the dominant description. The distribution of models is determined by outcomes, and outcomes are determined by the distribution of models.

That is why the fixed-point equation belongs at the level of the strategy ecosystem:

$$\text{distribution of strategies}=F(\text{distribution of strategies}).$$

In equilibrium language, this is related to Nash. In Keynes' language, it is the beauty contest. In Soros' language, it is reflexivity. In the language of the previous essay, it is representational closure: the system contains models of itself that help produce itself.

A minimal reflexive model has two state variables: price $p_t$ and belief $b_t$.

$$p_{t+1}=F(p_t,b_t),$$

$$b_{t+1}=G(b_t,p_{t+1}).$$

A non-reflexive model would treat beliefs as external or fixed. A reflexive model lets beliefs and prices update each other. A local equilibrium is a fixed point:

$$p^\star=F(p^\star,b^\star),\qquad b^\star=G(b^\star,p^\star).$$

Stability is then a Jacobian question. Linearize the two-dimensional map around $(p^\star,b^\star)$. If the eigenvalues stay inside the unit circle, perturbations decay. If an eigenvalue crosses the unit circle, the market can move into oscillation, trend amplification, or regime change. This is the same local-stability logic as the logistic map, but the state now includes beliefs about the state.

## Scale-Free Statistics

Financial systems show repeated signatures of criticality:

- fat-tailed returns,
- volatility clustering,
- power-law order sizes,
- drawdowns at many scales,
- correlations that jump during crises.

The inverse-cubic law for equity returns is often summarized as:

$$P(|R|>x)\sim x^{-3}.$$

Precision matters: $\alpha\approx 3$ implies finite variance in the ideal tail-index convention. Equity returns are far from Gaussian, but they are not automatically in the infinite-variance Lévy-stable regime Mandelbrot first emphasized.

The important claim is not "variance never exists." The important claim is that the Gaussian picture fails badly in the region that matters most: large deviations, clustered volatility, drawdowns, leverage cascades, and the sudden alignment of correlations during crises.

This is why the $\alpha\approx 3$ caveat matters. The inverse-cubic law is fat-tailed but not the same as the Lévy-stable infinite-variance case with $\alpha<2$. A precise article should not claim infinite variance for liquid equity returns as a blanket fact. The stronger and more defensible statement is that return tails are far too heavy for Gaussian risk models, and the dynamics that create the tails also create volatility clustering and crisis correlations.

## Coarse-Graining And Universality

Aggregate trades over one minute, one hour, one day, one month. If the statistical shape persists after rescaling, the market is near a fixed point of a coarse-graining operator.

That is the renormalization-group viewpoint:

$$T(P)=P.$$

Different markets can share tail exponents because they sit in the same basin of attraction. Mantegna and Stanley's work on scaling in financial time series belongs here.

This is the finance version of renormalization. Details differ across venues, countries, regulations, participants, and technologies, but some exponents and scaling patterns recur. When details change and exponents persist, universality is the right suspicion.

The same caution applies as in physics: universality does not mean all mechanisms are identical. It means the large-scale statistics are governed by a smaller set of relevant variables than the microscopic complexity suggests.

The coarse-graining operation can be written schematically. Let $R_{\Delta t}$ be returns measured over interval $\Delta t$. Aggregating time means replacing many short returns with a longer return:

$$R_{k\Delta t}=\sum_{i=1}^k R_{\Delta t,i}$$

for log returns. A Gaussian world has a familiar scaling:

$$R_{k\Delta t}\sim \sqrt{k}R_{\Delta t}.$$

A critical or fat-tailed world can show slower convergence, tail persistence, volatility clustering, and scaling that is only approximate across finite ranges. The important question is not whether markets are perfectly scale invariant. They are not. The question is why approximate scaling survives across enough time scales to matter for risk.

This is where the connection to Lawvere should be handled carefully. A financial market is not literally a category satisfying Lawvere's theorem. But it has the same structural problem Lawvere isolates: representation and evaluation live inside the system. Participants represent possible market maps; their actions evaluate those representations against the market; the result changes the object being represented.

That is why markets self-tune faster than many physical systems. A magnet needs an external temperature knob. A market has an internal reflexive knob: leverage, imitation, risk limits, model adoption, and capital flows move in response to the market's own state.

## Non-Ergodicity

For wealth:

$$W_{t+1}=W_t(1+r_t),$$

the ensemble average depends on $\mathbb{E}[r]$, but the lived path depends on:

$$\mathbb{E}[\log(1+r)].$$

A strategy can have positive expected return and still destroy a typical investor through time. Kelly is the ergodicity-corrected response: optimize long-run growth, not ensemble expectation.

This is why finance makes non-ergodicity emotionally obvious. In biology, failed trajectories are extinct lineages. In finance, they are bankrupt funds, forced sellers, margin calls, and investors who cannot stay in the game long enough for the ensemble average to matter.

No investor is the ensemble. Each investor follows one path.

This is also why positive expected return is not enough. If the downside path can force liquidation, then the strategy is not evaluated by its ensemble mean. It is evaluated by survival through time. The Kelly criterion is not merely a betting trick; it is the fixed-point ladder's ergodicity correction in portfolio form.

The smallest example is enough. Suppose each period has a 50 percent chance of gaining 50 percent and a 50 percent chance of losing 40 percent.

The ensemble arithmetic return is:

$$\frac{1}{2}(0.50)+\frac{1}{2}(-0.40)=0.05.$$

Positive five percent.

But the time-average log growth is:

$$\frac{1}{2}\log(1.5)+\frac{1}{2}\log(0.6)=\frac{1}{2}\log(0.9)<0.$$

The average wealth across many parallel copies can rise while the typical compounded path decays. That is the whole ergodicity problem in one line.

## Hysteresis

Crises are not rewinds. The pre-crisis attractor gives way to another attractor: higher volatility, wider spreads, forced deleveraging, broken institutions, changed regulation, changed models.

The path back is not the path down. That is hysteresis.

Markets add a special fact biology hides: the self-reference is explicit. Strategies model the market; strategies are traded; successful models reshape the environment that made them successful.

After 2008, the market did not simply return to its previous basin. Balance sheets changed. Regulation changed. Central banks changed their role. Risk models changed. Passive investing accelerated. The post-crisis attractor was structurally different from the pre-crisis attractor.

That is the same mathematics as ecological regime shifts and climate tipping points: once the basin changes, reversing the parameter does not necessarily restore the old state.

The pre-crisis attractor was low volatility, tight spreads, rising leverage, and low perceived correlation. The crisis attractor was high volatility, forced deleveraging, wide spreads, and correlations jumping toward one. The post-crisis attractor was not the original state restored; it was a new basin with central-bank dominance, altered regulation, changed balance sheets, and a different ecology of strategies.

This is the market version of a multi-attractor system. Let $L$ represent leverage, $V$ volatility, $S$ spread width, and $C$ cross-asset correlation. The pre-crisis regime has roughly:

$$L \uparrow,\quad V \downarrow,\quad S \downarrow,\quad C \downarrow.$$

The crisis regime flips the signs:

$$L \downarrow\ \text{forcibly},\quad V \uparrow,\quad S \uparrow,\quad C \uparrow.$$

Those arrows are not independent variables moving separately. They reinforce each other. Forced deleveraging raises volatility; higher volatility tightens risk limits; tighter risk limits force more selling; more selling widens spreads and raises correlations. The system changes basin through feedback.

## The Single Statement

Living systems and financial systems are critical for related mathematical reasons, but they get there differently.

Biology reaches criticality through dissipation, feedback, selection, and self-reproduction.

Markets reach criticality through reflexivity, leverage, imitation, constraints, and the trading of models that model the market.

In both cases, the system is not a passive object described from outside. It is a system whose internal dynamics help determine the object being described. That is why the fixed-point ladder matters. Engine A drives systems onto attractors. Engine B makes self-description unavoidable once a system can represent enough of itself. Where both engines run together, the result is a system that survives in basins, adapts near criticality, produces power-law statistics, and changes regimes hysteretically.

## Further Reading

1. George Soros, *The Alchemy of Finance*. The canonical reflexivity text.
2. Rosario Mantegna and H. Eugene Stanley, "Scaling behaviour in the dynamics of an economic index" (1995). The early empirical scaling paper for market returns.
3. Rama Cont and Jean-Philippe Bouchaud, "Herd behavior and aggregate fluctuations in financial markets" (2000). A clean route from imitation to fat tails.
4. Jean-Philippe Bouchaud, "Crises and collective socio-economic phenomena" (2013). Markets as collective critical systems.
5. John Maynard Keynes, *The General Theory of Employment, Interest and Money*, chapter 12. The beauty-contest passage.
6. Ole Peters and Alexander Adamou, "The ergodicity solution of the cooperation puzzle" (2022). A modern entry into ergodicity economics.
