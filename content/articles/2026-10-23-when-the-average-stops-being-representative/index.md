+++
title = "When the Average Stops Being Representative"
slug = "when-the-average-stops-being-representative"
date = 2026-10-23
draft = true
description = "What survives averaging? A shared-volatility model connects fat tails, nonergodicity, and high-dimensional dependence, while showing why they remain distinct."
[taxonomies]
keywords = ["ergodicity", "fat tails", "finance"]
[extra]
math = true
header_image = "/images/photos/aleutian-vortices-2002.webp"
header_image_caption = "Von Kármán vortices over Alaska’s Aleutian Islands, 4 July 2002. Landsat 7 image, NASA/USGS, public domain."
header_image_note = "The cloud field contains many visible swirls, but they belong to a shared flow. Counting structures is not the same as counting independent observations. This is an illustration of dependence, not evidence that these clouds obey the financial models below."
header_image_alt = "Satellite image of spiral cloud patterns in turquoise and ochre over the ocean near the Aleutian Islands"
header_image_position = "center 50%"
+++

A thousand assets. Forty years of observations. Millions of transactions. Each sounds like a reason to trust an average. Each leaves a question unanswered: what, exactly, have we averaged over?

A thousand assets can share one funding source. Forty years can belong to one persistent regime. Millions of transactions can tell us a great deal about ordinary conditions while telling us little about the events that dominate losses.

Fat tails, nonergodicity, and high-dimensional dependence meet at this question. They describe different ways in which more observations can fail to deliver the kind of certainty we expected. Their connection becomes precise when we ask which randomness averaging removes, which randomness survives, and whether extreme outcomes remain under control.

<!-- more -->

## A distribution, a dynamics, and something to measure

A probability distribution assigns weight to possible states. Dynamics determine which states a trajectory visits. An observable specifies what we measure in each state: wealth, squared returns, temperature, or whether a threshold was crossed.

These are separate choices. A tail belongs to the distribution of an observable. Ergodicity belongs to dynamics together with an invariant probability measure. Dimension counts coordinates; dependence determines how much independent variation those coordinates contain.

For a stationary process and an integrable observable $f$, the general ergodic theorem gives

$$\frac1T\sum_{t=1}^{T}f(X_t)
\longrightarrow \mathbb{E}[f(X_0)\mid\mathcal I]
\qquad\text{almost surely}.$$

Here $\mathcal I$ is the invariant information: events that do not change when we shift the trajectory through time. It captures distinctions the dynamics never erase. In an ergodic process this information is trivial, so the limit is the ordinary expectation. In a nonergodic process the limit can depend on the component your trajectory occupies. Some observables can still have the same average in every component. [Shalizi’s notes](https://www.stat.cmu.edu/~cshalizi/754/2006/notes/lecture-25.pdf) explain the theorem and its assumptions.

This is already a substantial correction to the claim that enough time reveals the population average. Enough time reveals the average accessible to that trajectory. Whether it equals the population average is a mathematical question.

## One model that connects all three

Imagine many assets observed over many dates. Let

$$X_{t,i}=S Z_{t,i},$$

where all the $Z_{t,i}$ are independent standard Gaussian variables. The positive random variable $S$ is independent of them, chosen once, and shared across every date and every asset. It represents the volatility of the world we happened to enter.

Conditional on $S$, everything is simple: independent Gaussian observations with variance $S^2$. Across possible worlds, volatility varies.

Choose the distribution of $S$ by writing

$$S=\sqrt{\frac{\nu}{U}},\qquad U\sim\chi^2_\nu,\qquad \nu>2.$$

Equivalently, $S^2$ is inverse-gamma with shape and scale $\nu/2$. Each individual $X_{t,i}$ then has a Student’s $t$ distribution with $\nu$ degrees of freedom. Its two-sided tail probability decays as a constant times $x^{-\nu}$. This is the standard Gaussian scale-mixture construction, described in the [Stan documentation](https://mc-stan.org/docs/2_26/stan-users-guide/reparameterization-section.html).

The choice $\nu>2$ gives us a finite second moment, so the following comparison is not an artifact of an undefined variance.

Across worlds, we see **fat tails**. Most worlds have moderate volatility; a few have very large volatility. Mixing their Gaussian distributions creates power-law tails. Within any one fixed world, the conditional distribution is Gaussian.

Across time, we see **nonergodicity**. Conditional on the chosen $S$, the law of large numbers gives

$$\frac1T\sum_{t=1}^{T}X_{t,1}^2\longrightarrow S^2.$$

But across worlds,

$$\mathbb{E}[X_{t,1}^2]=\mathbb{E}[S^2]=\frac{\nu}{\nu-2}.$$

The long-run observed variance keeps the randomly chosen scale. This stationary process does not forget which world it occupies. Its sample mean still converges to zero, so looking only at that observable would miss the nonergodicity.

Across dimensions, we see **failure of self-averaging**. At a fixed date,

$$\frac1N\sum_{i=1}^{N}X_{t,i}^2\longrightarrow S^2.$$

An arbitrarily large cross section estimates its own world’s volatility very accurately. It does not turn that volatility into the average across worlds. Even averaging squares over both dates and assets leaves $S^2$ in the limit.

The same latent scale produces heavy tails across worlds, persistent differences between histories, and aggregate randomness that survives an increasing number of components. These conclusions follow by conditioning on $S$ and applying the ordinary law of large numbers.

## Zero correlation can hide a shared world

For distinct coordinates in this model,

$$\operatorname{Cov}(X_{t,i},X_{t,j})=0.$$

Their Gaussian shocks are independent and centered. Nevertheless, the coordinates are dependent: a large shared scale makes large absolute observations more likely throughout the system. Knowing one magnitude tells us something about the scale affecting the others.

For $\nu>4$, this becomes visible in a finite covariance of squared observations:

$$\operatorname{Cov}(X_{t,i}^2,X_{t,j}^2)
=\operatorname{Var}(S^2)>0.$$

For $2<\nu\leq4$, the fourth moment is infinite, so that covariance is not a finite diagnostic. The dependence remains.

The distinction matters for a portfolio or a network. Counting components and measuring their linear correlations need not reveal how strongly their magnitudes share a common environment. The multivariate Student distribution and its associated copula make this distinction explicit; see [Demarta and McNeil](https://onlinelibrary.wiley.com/doi/10.1111/j.1751-5823.2005.tb00254.x).

The observable matters here too. The average of the signed $X_{t,i}$ converges to zero across dimensions. The average of their squares retains the random scale. A system can self-average for one measurement and fail to do so for another.

## Change one assumption and the connection separates

If we redraw an independent scale $S_t$ every date, keeping it shared across assets on that date, the marginal Student distribution is unchanged. The vectors are now independent through time, and temporal averages of squares converge to $\mathbb{E}[S^2]$. The process is ergodic. At each date, a growing cross section still converges to the random $S_t^2$.

If instead every asset receives its own independently drawn scale $S_i$, fixed through time, cross-sectional averages of squares converge to the deterministic expectation. Each asset’s temporal average still retains its own scale.

If the single shared, permanent $S$ takes only the values one and two, the persistent regime and failure of self-averaging remain, but the marginal distribution is a light-tailed mixture of two Gaussians. Power-law tails disappear.

These changes isolate the mechanisms. Persistence matters for time averages. Sharing matters for cross-sectional averages. The distribution of the scale matters for tails. None of the three properties implies the other two.

## What survives is the component you occupy

Under standard assumptions, a stationary probability measure can be decomposed into ergodic components:

$$\mu=\int\mu_\theta\,\pi(d\theta).$$

The ensemble averages over the component label $\theta$. A trajectory in a component samples $\mu_\theta$. In our model, the label is $S$; conditional on it, the process is independent and ergodic. The unconditional process mixes those permanent possibilities. This is an example of [ergodic decomposition](https://www.mat.univie.ac.at/~kschmidt/Publications/decomposition.pdf).

Averaging removes the individual shocks while identifying the component more accurately. It never samples the other components. More data within a world and more independent worlds are different resources.

Real regimes need not be permanent. A stationary, irreducible, aperiodic finite-state regime process is ergodic. If it switches very slowly, a short record may resemble a frozen world. Waiting can eventually resolve slow switching; it cannot resolve a permanently fixed component. Calling both cases nonergodicity obscures that distinction.

## Even an ergodic process can ask too much of an average

Exploration is only part of the problem. We also need control over the observable’s extremes.

Independent Pareto observations with tail exponent $1.5$ are ergodic. They have finite mean and infinite variance, and their sample mean converges almost surely to the population mean. Infinite variance invalidates the familiar variance-based error estimate, not the law of large numbers for the mean.

Independent Cauchy observations are also ergodic, but their ordinary mean is undefined. The ergodic theorem for integrable observables cannot supply a finite mean that does not exist. It still applies to bounded measurements, such as the indicator that an observation is positive.

More generally, convergence of distributions alone does not guarantee convergence of expectations of unbounded observables. For example,

$$\mu_n=\left(1-\frac1n\right)\delta_0+\frac1n\delta_n$$

converges weakly to a point mass at zero, while its mean stays one. A vanishing probability at a growing magnitude carries the entire expectation.

Uniform integrability controls this escape into extremes. It requires that the contribution from sufficiently large values becomes small uniformly across the family of variables under consideration. Together with appropriate convergence, it permits exchanging limits and expectations.

## Compounding makes this failure concrete

Start with a hundred dollars. Independently each round, a fair coin multiplies wealth by either $1.5$ or $0.5$:

$$W_T=100\prod_{t=1}^{T}M_t.$$

Since $\mathbb{E}[M_t]=1$, expected wealth remains a hundred dollars at every finite horizon. But

$$\frac1T\ln\frac{W_T}{100}
\longrightarrow\frac12\ln(0.75)<0.$$

Almost surely, wealth approaches zero. It never reaches zero at a finite date. After forty rounds, median wealth is about thirty-two cents. Histories with thirty or more heads have only about 0.11% probability but supply about 58% of expected wealth.

![Exact probability of each number of heads in forty fair tosses, compared with its contribution to expected wealth. The probability peaks at twenty heads; the wealth contribution peaks at thirty.](/images/charts/average-histories-en.svg)

*Both curves sum to one. The blue curve weights histories by probability; the orange curve weights them by their contribution to expected wealth. These are exact binomial calculations.*

Here

$$\mathbb{E}\!\left[\lim_{T\to\infty}W_T\right]=0,
\qquad\lim_{T\to\infty}\mathbb{E}[W_T]=100.$$

The wealth variables are not uniformly integrable. Increasingly rare, increasingly large outcomes sustain their expectation.

The individual bets are bounded. Their log increments are independent, stationary, and ergodic. Accumulated wealth is a nonstationary process built from an expanding history. Its discrepancy between typical and expected outcomes is not evidence that those increments lost ergodicity. [Jensen’s inequality](@/series/leptokurtic/2026-03-01-at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/index.md) explains the gap between expected log growth and the log of the expected multiplier; uniform integrability explains why the limiting operations above cannot be exchanged.

## A second bridge: multiplication and the spectrum of moments

Shared scales are one mechanism, not a universal explanation. Multiplicative dynamics give another precise connection.

For independent, identically distributed positive multipliers $A_t$, define, wherever finite,

$$\psi(q)=\ln\mathbb{E}[A^q].$$

For the pure product, $\psi(q)$ is the exponential growth rate of its $q$th moment. Under the relevant integrability and differentiability assumptions, $\psi'(0)=\mathbb{E}[\ln A]$ is the typical logarithmic growth rate, while $\psi(1)=\ln\mathbb{E}[A]$ controls expected growth. The curvature records their separation.

Now add replenishment:

$$Y_{t+1}=A_tY_t+B_t.$$

For independent, identically distributed pairs $(A_t,B_t)$, under Kesten–Goldie conditions including contraction in expected log scale, a positive probability of amplification $\mathbb{P}(A>1)>0$, and suitable moment, regularity, and nondegeneracy assumptions, a stationary solution has a positive power-law tail exponent $\kappa>0$ satisfying

$$\psi(\kappa)=0.$$

One function then connects typical contraction, moment growth, and a stationary tail exponent. The stationary causal solution can be ergodic. This is a connection between multiplication and heavy tails, not a proof of nonergodicity. [Buraczewski and colleagues](https://arxiv.org/abs/1307.6677) examine these stationary recurrences and their extremes.

For instance, if $\ln A$ is Gaussian with mean $m<0$ and variance $s^2>0$, then $\psi(q)=mq+s^2q^2/2$. With a positive constant replenishment, the tail exponent is $\kappa=-2m/s^2$. Typical contraction and occasional amplification are encoded by different parts of the same curve.

## The conditions behind a representative average

The broad connection has two parts. First, does the empirical distribution approach a reproducible measure, across time or across components? Second, is that convergence strong enough to control the observable we care about?

Persistent invariant information can keep the first limit dependent on the world we occupy. Shared factors can keep aggregate randomness alive as dimension grows. Extremes can make the second step fail, or make a finite sample a poor guide, even when the process is ergodic.

There is no theorem saying that fat tails, nonergodicity, and many dimensions are the same phenomenon. Their useful common language is the relation between a probability measure, the dynamics that sample it, and the observables whose averages we want to trust.

Before treating a larger dataset as greater certainty, I want to know which uncertainty it removes. More observations may estimate a shared regime with extraordinary precision while leaving us no closer to knowing what happens outside it.

## Calculation notes

The shared-scale results above follow from conditional laws of large numbers. The assumption $\nu>2$ ensures finite second moments; the covariance of squares additionally requires $\nu>4$.

In the coin chart, the probability of $h$ heads is $\binom{40}{h}2^{-40}$. Its share of expected wealth is $\binom{40}{h}(3/4)^h(1/4)^{40-h}$. The plotting script evaluates those expressions directly, without simulation.
