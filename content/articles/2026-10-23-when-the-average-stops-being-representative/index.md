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

## What averaging can and cannot remove

Imagine observing many assets over many years. Each asset gets its own random shocks, but all of them share an underlying level of volatility. For this thought experiment, that level is chosen once and never changes. Another realization of the same model could have a different level. I will call each realization a world, and the collection of possible worlds the **ensemble**.

In a quiet world, you mostly observe small moves. In a volatile world, large moves are common. Collecting more observations lets you estimate the volatility of your world more accurately. It does not make you visit the other worlds.

That distinction is the argument of this essay: **more data can remove the uncertainty within a world while leaving the uncertainty between worlds intact.** It connects three concepts that concern different ways of looking at the same system.

**Look across possible worlds.** Suppose most have moderate volatility, but a few have enormous volatility. With a suitable distribution of those scales, combining their observations produces power-law tails, even though observations within each fixed world are Gaussian. An extreme observation in the combined data can be an ordinary observation from an unusually volatile world. This is the connection to fat tails.

**Follow one world through time.** Its observed variance approaches its own permanent volatility level, which generally differs from the average variance across worlds. Waiting improves the estimate of the world you occupy; it never averages over the worlds you did not enter. This is the connection to nonergodicity.

**Add more assets within that world.** Their individual shocks begin to cancel, but the common scale remains. A million assets can identify the shared volatility very precisely without removing the randomness of that volatility across worlds. This is a failure of self-averaging for the average of squared returns.

The qualification about squared returns matters. Positive and negative returns still cancel in this model: their signed average approaches zero. Their squares measure the size of the moves, and that average retains the shared volatility. Whether an average becomes representative depends on what you measure.

## The mechanisms are connected, but separable

The model gives all three phenomena a common source, yet a small change can remove one while leaving the others.

Let volatility change independently each day. Now a long enough history samples different volatility levels, so its average squared return recovers the ensemble value. The heavy-tailed distribution can remain unchanged. Fat tails do not, by themselves, prevent time averages from working.

Instead, give every asset its own independent, permanent volatility. Adding assets now samples different worlds, while following one asset for longer still leaves you inside its particular world. What matters is whether the new observations explore the uncertainty you want to understand.

Finally, allow only two possible volatility levels, both moderate, and keep one shared level fixed forever. Persistent differences between worlds and the failure of squared returns to self-average remain. Power-law tails disappear.

The three ingredients do different jobs. The distribution of volatility determines the tails. Its persistence determines what time can average away. Its sharing across assets determines what adding dimensions can average away. There is no general implication from one property to the other two.

## Rare outcomes create a second obstacle

Even when a process explores its distribution properly, an average can demand more than the data can provide. An ergodic process can have an undefined mean. It can also have a finite mean whose estimation is unusually sensitive to rare observations.

Compounding provides another example of this sensitivity. Start with a hundred dollars and repeatedly make a fair bet that either increases wealth by half or cuts it in half. Expected wealth stays at a hundred dollars. After forty rounds, median wealth is about thirty-two cents. Increasingly rare winning histories carry the expectation while almost every history eventually approaches zero.

Here the individual bets are bounded and their log increments are ergodic. The problem is that taking an average before a long-time limit gives a different result from taking the limit first. The proof below identifies the missing condition: uniform integrability, which controls how much expectation can escape into increasingly extreme outcomes.

So a representative average needs two kinds of justification. We must establish that the observations explore the relevant possibilities, and that the observable’s extremes are controlled well enough for the averaging operation we intend to use. More time and more components can help with these tasks, but neither is a substitute for checking them.

The rest of the essay makes that argument precise. We first define the averaging theorem, then construct the shared-volatility model and derive its tails, persistent time averages, and aggregate uncertainty. After the compounding example, a separate mathematical extension shows how multiplication with replenishment connects growth rates to a stationary tail exponent.

## The mathematics: what a time average converges to

A probability distribution assigns weight to possible states. Dynamics determine which states a trajectory visits. An observable specifies what we measure in each state: wealth, squared returns, temperature, or whether a threshold was crossed.

These are separate choices. A tail belongs to the distribution of an observable. Ergodicity belongs to dynamics together with an invariant probability measure. Dimension counts coordinates; dependence determines how much independent variation those coordinates contain.

To state ergodicity precisely, write a trajectory as a sequence $X_0,X_1,X_2,\dots$ and let the shift move it one step forward in time, turning $(X_0,X_1,\dots)$ into $(X_1,X_2,\dots)$. The process is stationary when the shifted sequence has the same joint distribution as the original. An event is invariant when shifting the trajectory cannot change whether it occurred. "The long-run average of $X_t^2$ exists and is below one" is an invariant event: discarding the first observation, or the first million, does not change a limit. The process is ergodic when every invariant event has probability zero or one.

Here $\mathbb E$ denotes expectation, and $\mathbb E[Y\mid S]$ means the average of $Y$ while holding the value of $S$ fixed. An observable is integrable when $\mathbb E|f(X_0)|<\infty$. “Almost surely” means with probability one under the model; it permits exceptional trajectories of probability zero.

For a stationary process and an integrable observable $f$, the general ergodic theorem gives

$$\frac1T\sum_{t=1}^{T}f(X_t)
\longrightarrow \mathbb{E}[f(X_0)\mid\mathcal I]
\qquad\text{almost surely}.$$

Here $\mathcal I$ is the collection of invariant events, and $\mathbb{E}[f(X_0)\mid\mathcal I]$ is the conditional average of $f(X_0)$ given what the trajectory carries forever. It captures distinctions the dynamics never erase. In an ergodic process this information is trivial, since every invariant event is certain or impossible, so the limit is the ordinary expectation $\mathbb{E}[f(X_0)]$. In a nonergodic process the limit can depend on the component your trajectory occupies. Some observables can still have the same average in every component. [Shalizi’s notes](https://www.stat.cmu.edu/~cshalizi/754/2006/notes/lecture-25.pdf) explain the theorem and its assumptions.

Taking expectations of the limit gives back $\mathbb{E}[f(X_0)]$, because the average of conditional expectations is the unconditional expectation. Across many independent trajectories, time averages are right on average. The theorem is about whether they are right for the one trajectory you have.

This is already a substantial correction to the claim that enough time reveals the population average. Enough time reveals the average accessible to that trajectory. Whether it equals the population average is a mathematical question.

## One model that connects all three

We can now write the world described in the opening as a model. Each observation is an individual shock multiplied by the same permanent volatility scale:

$$X_{t,i}=S Z_{t,i}.$$

The index $t$ labels dates and $i$ labels assets. Later, $T$ will count dates and $N$ will count assets. All the $Z_{t,i}$ are independent standard Gaussian variables, each with mean zero and variance one. The positive random variable $S$ is independent of them, chosen once, and shared across every date and every asset. It represents the volatility of the world we happened to enter.

Conditional on $S$, everything is simple: independent Gaussian observations with variance $S^2$. Across possible worlds, volatility varies. The model deliberately freezes that scale forever. It is a way to isolate persistence and shared exposure, not a claim that real volatility never changes.

Choose the distribution of $S$ by writing

$$S=\sqrt{\frac{\nu}{U}},\qquad U\sim\chi^2_\nu,\qquad \nu>2.$$

Equivalently, $S^2$ is inverse-gamma with shape and scale $\nu/2$, because $U$ is a gamma variable with shape $\nu/2$ and rate $1/2$, and $\nu$ divided by such a variable is inverse-gamma. Each individual $X_{t,i}$ then has a Student’s $t$ distribution with $\nu$ degrees of freedom. This is the standard Gaussian scale-mixture construction, described in the [Stan documentation](https://mc-stan.org/docs/2_26/stan-users-guide/reparameterization-section.html).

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

The same latent scale produces heavy tails across worlds, persistent differences between histories, and aggregate randomness that survives an increasing number of components. These conclusions follow by conditioning on $S$ and applying the ordinary law of large numbers. The next sections derive each of them, because the derivations show exactly where each assumption enters.

## Where the power law comes from

The claim to establish is that mixing Gaussian worlds can produce a power law. We average their conditional densities over the distribution of volatility, then examine how the resulting density behaves far from zero.

Write $V=S^2$ for the variance of the world. Here $\Gamma(a)=\int_0^\infty u^{a-1}e^{-u}\,du$ is the gamma function, which extends the factorial: $\Gamma(n)=(n-1)!$ for positive integers $n$. Its role below is to evaluate one integral. The inverse-gamma density of $V$ is

$$p(v)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,v^{-\nu/2-1}e^{-\nu/(2v)},\qquad v>0.$$

Given $V=v$, an observation is Gaussian with variance $v$. Its unconditional density is the Gaussian density averaged over worlds:

$$f(x)=\int_0^\infty\frac{e^{-x^2/(2v)}}{\sqrt{2\pi v}}\,p(v)\,dv
=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)\sqrt{2\pi}}\int_0^\infty v^{-\frac{\nu+1}{2}-1}\exp\!\left(-\frac{\nu+x^2}{2v}\right)dv.$$

The two exponentials combine because both have the form $e^{-c/v}$, and the powers of $v$ add. What remains is a gamma integral in disguise. Substituting $w=c/v$ turns it into the integral that defines the gamma function, so for any $a,c>0$

$$\int_0^\infty v^{-a-1}e^{-c/v}\,dv=\Gamma(a)\,c^{-a}.$$

With $a=(\nu+1)/2$ and $c=(\nu+x^2)/2$, and after collecting constants,

$$f(x)=\frac{\Gamma\!\left(\frac{\nu+1}{2}\right)}{\Gamma\!\left(\frac{\nu}{2}\right)\sqrt{\nu\pi}}\left(1+\frac{x^2}{\nu}\right)^{-(\nu+1)/2},$$

which is the Student density with $\nu$ degrees of freedom.

It helps to ask which worlds produce a given large value. As a function of $v$, the integrand peaks at $v=(\nu+x^2)/(\nu+3)$, roughly $x^2/(\nu+3)$. An observation of size $x$ most likely comes from a world whose standard deviation is itself of order $x$, rather than from a five-sigma accident in a calm world. The Gaussian factor punishes a large $x$ exponentially. The inverse-gamma density punishes a large $v$ only polynomially, as $v^{-\nu/2-1}$. Mixing lets the polynomial win.

For large $|x|$ the bracket behaves like $(x^2/\nu)^{-(\nu+1)/2}$, so

$$f(x)\sim C_\nu\,|x|^{-(\nu+1)},\qquad C_\nu=\frac{\Gamma\!\left(\frac{\nu+1}{2}\right)\nu^{\nu/2}}{\Gamma\!\left(\frac{\nu}{2}\right)\sqrt{\pi}},$$

where $\sim$ means that the ratio of the two sides tends to one. The probability of exceeding $x$ in absolute value integrates this density over both tails:

$$\mathbb P(|X|>x)=2\int_x^\infty f(y)\,dy\sim\frac{2C_\nu}{\nu}\,x^{-\nu}.$$

The density decays with exponent $\nu+1$ and the survival probability with exponent $\nu$, because integrating a power from $x$ to infinity lowers its exponent by one. Both get called "the tail exponent", so it is worth checking which one a source means. Here it is always the survival exponent, since that one decides which nonnegative-order moments exist: $\mathbb{E}|X|^p=\int|x|^pf(x)\,dx$ converges at infinity exactly when $p-(\nu+1)<-1$, that is, when $p<\nu$. The mixture gives the same answer. $\mathbb{E}|X|^p=\mathbb{E}[S^p]\,\mathbb{E}|Z|^p$, and the inverse-gamma variable $S^2$ has a finite moment of order $p/2$ only when $p/2<\nu/2$.

Within a fixed world with $S=s$, the tail decays like $e^{-x^2/(2s^2)}$ and every moment is finite. The power law appears only after averaging over worlds.

## The invariant event that time never resolves

Fix one asset and write $X_t=X_{t,1}=SZ_t$. The process is stationary because the $Z_t$ are independent and identically distributed and $S$ does not depend on $t$. It is not ergodic, and one invariant event is enough to prove it.

Start with the conditional law of large numbers. Given $S=s$, the squares $X_t^2=s^2Z_t^2$ are independent with mean $s^2$, since $\mathbb{E}[Z_t^2]=1$. The strong law, applied under this conditional distribution, says the time average converges to $s^2$ with conditional probability one. This holds for every $s$, so averaging over $s$ keeps the probability at one:

$$\mathbb P\!\left(\frac1T\sum_{t=1}^{T}X_t^2\to S^2\right)=\mathbb E\!\left[\mathbb P\!\left(\frac1T\sum_{t=1}^{T}X_t^2\to S^2\mid S\right)\right]=1.$$

Now fix $c>0$ and let $A_c$ be the event that this long-run average exists and is at most $c$. Shifting the trajectory one step replaces $\sum_{t=1}^{T}X_t^2$ by $\sum_{t=2}^{T+1}X_t^2$. After dividing by $T$, the two differ by $(X_{T+1}^2-X_1^2)/T$, which tends to zero on every trajectory whose average converges. So the shift cannot change whether $A_c$ occurs. The event is invariant, and by the previous display

$$\mathbb P(A_c)=\mathbb P(S^2\le c)=\mathbb P\!\left(U\ge\frac{\nu}{c}\right).$$

Since $U$ has a positive density on the whole half-line, this probability lies strictly between zero and one for every $c>0$. Ergodicity requires every invariant event to be certain or impossible, so the process is not ergodic.

The numbers are not small. Take $\nu=6$, so the ensemble variance is $\mathbb{E}[S^2]=1.5$. A chi-squared variable with six degrees of freedom exceeds $u$ with probability $e^{-u/2}(1+u/2+u^2/8)$. About 42% of worlds then have a long-run variance of at most one, two thirds of the ensemble value, and about 8% have a long-run variance above three, twice the ensemble value. A trajectory in either group reports its own number with growing confidence, forever.

The ergodic theorem also names the limit. Conditional on $S$ the sequence is independent and identically distributed, so, up to events of probability zero, the invariant information is exactly the information in $S$. The long-run average of squares is $\mathbb{E}[X_0^2\mid\mathcal I]=S^2$. For the signed observable,

$$\mathbb{E}[X_0\mid\mathcal I]=S\,\mathbb{E}[Z_0]=0,$$

because the invariant information reveals the scale and nothing about the shock $Z_0$. The time average of the signed values converges to zero in every world, which is also the ensemble mean. One stationary process gives a representative time average for $X_t$ and an unrepresentative one for $X_t^2$. Nonergodicity is a property of the process. Whether it matters depends on the observable.

## Zero correlation can hide a shared world

Shared volatility does not force signed returns to move in the same direction. It makes their magnitudes tend to be large together. Comparing covariance of returns with covariance of their squares distinguishes these two kinds of dependence.

For distinct coordinates at the same date, the independence of $S$, $Z_{t,i}$ and $Z_{t,j}$ lets the expectation factor, and both means are zero:

$$\operatorname{Cov}(X_{t,i},X_{t,j})=\mathbb E[S^2]\,\mathbb E[Z_{t,i}]\,\mathbb E[Z_{t,j}]=0.$$

Their Gaussian shocks are independent and centered. Nevertheless, the coordinates are dependent: a large shared scale makes large absolute observations more likely throughout the system. Knowing one magnitude tells us something about the scale affecting the others.

For squares, the same factorization gives $\mathbb{E}[X_{t,i}^2X_{t,j}^2]=\mathbb{E}[S^4]$, while $\mathbb{E}[X_{t,i}^2]=\mathbb{E}[S^2]$. Therefore, for $\nu>4$,

$$\operatorname{Cov}(X_{t,i}^2,X_{t,j}^2)
=\mathbb E[S^4]-\mathbb E[S^2]^2=\operatorname{Var}(S^2)>0.$$

The moments of the scale come from the same gamma integral as before: $\mathbb{E}[S^{2k}]=(\nu/2)^k\,\Gamma(\nu/2-k)/\Gamma(\nu/2)$ whenever $k<\nu/2$. In particular,

$$\mathbb E[S^2]=\frac{\nu}{\nu-2},\qquad \mathbb E[S^4]=\frac{\nu^2}{(\nu-2)(\nu-4)},\qquad \operatorname{Var}(S^2)=\frac{2\nu^2}{(\nu-2)^2(\nu-4)}.$$

A Gaussian has $\mathbb{E}[Z^4]=3$, so a single square has variance $\operatorname{Var}(X^2)=3\,\mathbb{E}[S^4]-\mathbb{E}[S^2]^2$, and the correlation between two squares simplifies to

$$\operatorname{Corr}(X_{t,i}^2,X_{t,j}^2)=\frac{1}{\nu-1}.$$

With $\nu=6$ the returns are uncorrelated and their squares have correlation 0.2. That sounds mild. The next section shows what it does to a large average.

For $2<\nu\leq4$, the fourth moment is infinite, so that covariance is not a finite diagnostic. The dependence remains.

The distinction matters for a portfolio or a network. Counting components and measuring their linear correlations need not reveal how strongly their magnitudes share a common environment. The multivariate Student distribution and its associated copula make this distinction explicit; see [Demarta and McNeil](https://onlinelibrary.wiley.com/doi/10.1111/j.1751-5823.2005.tb00254.x).

## How much a large cross section actually averages

We now quantify what adding assets accomplishes. The calculation separates uncertainty from individual shocks, which shrinks with the number of assets, from uncertainty about the shared world, which survives.

Fix a date and let

$$Q_N=\frac1N\sum_{i=1}^{N}X_{t,i}^2$$

be the cross-sectional average of squares. Since conditional returns have mean zero, it estimates $S^2$, their common within-world variance. It is not the variance of the equal-weight portfolio return; that is the signed-average calculation below. The law of total variance splits its variance into the average variance within a world plus the variance, across worlds, of the within-world mean:

$$\operatorname{Var}(Q_N)=\mathbb E[\operatorname{Var}(Q_N\mid S)]+\operatorname{Var}(\mathbb E[Q_N\mid S]).$$

Given $S$, $Q_N$ is $S^2$ times the average of $N$ independent variables $Z_{t,i}^2$, each with mean one and variance two. So $\mathbb{E}[Q_N\mid S]=S^2$ and $\operatorname{Var}(Q_N\mid S)=2S^4/N$. Substituting,

$$\operatorname{Var}(Q_N)=\frac{2\,\mathbb E[S^4]}{N}+\operatorname{Var}(S^2),\qquad\nu>4.$$

The first term is noise from the individual shocks, and it falls like $1/N$. The second is uncertainty about which world we are in, and $N$ does not appear in it. Counting pairs gives the same answer: $N$ diagonal terms with variance $\operatorname{Var}(X^2)$ and $N(N-1)$ off-diagonal terms with covariance $\operatorname{Var}(S^2)$, all divided by $N^2$.

With $\nu=6$, the moments above give $\mathbb{E}[S^4]=4.5$ and $\operatorname{Var}(S^2)=2.25$, so

$$\operatorname{Var}(Q_N)=\frac{9}{N}+2.25.$$

A thousand assets give a standard deviation of about 1.503 around a mean of 1.5. A million give about 1.500. If the squares were independent with the same marginal variance $\operatorname{Var}(X^2)=11.25$, the variance would be $11.25/N$. Equating the two defines an effective number of independent assets, $N_{\text{eff}}=11.25/(9/N+2.25)$, which rises toward five as $N$ grows. In general the limit is $\operatorname{Var}(X^2)/\operatorname{Var}(S^2)=\nu-1$, the reciprocal of the correlation of squares. For estimating the ensemble second moment with this statistic, a million such assets are worth fewer than five independent ones in this variance comparison. This is not a general equivalence between the information in the two datasets.

### Estimating this world versus the ensemble

The same $Q_N$ is an excellent estimate of something else. Its conditional variance $2S^4/N$ goes to zero, so it pins down $S^2$, the variance of the world we are in. Averaging over both dates and assets replaces $N$ by $TN$ in the first term and leaves the second untouched. For $2<\nu\le4$ these variances are infinite, but the conditional law of large numbers still gives $Q_N\to S^2$ almost surely, so the conclusion does not rest on the variance calculation.

The observable matters here too. For the signed average $M_N=\frac1N\sum_{i=1}^{N}X_{t,i}$, the conditional mean is zero in every world and the conditional variance is $S^2/N$, so the second term of the decomposition vanishes:

$$\operatorname{Var}(M_N)=\frac{\mathbb E[S^2]}{N}=\frac{\nu}{(\nu-2)N}\longrightarrow0.$$

The signed average self-averages and the average of squares does not. A system can self-average for one measurement and fail to do so for another.

### A shrinking error need not become Gaussian

The shape of the error holds one more surprise. Given $S$, $M_N$ is Gaussian with variance $S^2/N$, so $\sqrt N M_N$ has the distribution of $SZ'$ for a standard Gaussian $Z'$ independent of $S$:

$$\sqrt N\,M_N\overset{d}{=}S\,Z'\qquad\text{for every }N.$$

The right side is a single Student variable with $\nu$ degrees of freedom. The error shrinks at the familiar $1/\sqrt N$ rate, but its distribution never becomes Gaussian. A thousand-asset average has the same Student tail as one asset, rescaled. The classical independent-sample central limit theorem does not apply: zero correlation does not supply independence. There are central limit theorems for dependent data, but this shared-scale model does not have a deterministic Gaussian limit.

## Change one assumption and the connection separates

If we redraw an independent scale $S_t$ every date, keeping it shared across assets on that date, the marginal Student distribution is unchanged. The scale and the vector of shocks at each date are now independent of every other date, and an independent, identically distributed sequence is ergodic: an invariant event cannot depend on any finite stretch of the record, so Kolmogorov’s zero-one law gives it probability zero or one. Temporal averages of $X_{t,1}^2=S_t^2Z_{t,1}^2$ are averages of independent terms with mean $\mathbb{E}[S^2]$, and they converge to it. At each date, a growing cross section still converges to the random $S_t^2$, because every asset on that date shares it.

If instead every asset receives its own independently drawn scale $S_i$, fixed through time, then at a fixed date the squares $S_i^2Z_{t,i}^2$ are independent across assets with mean $\mathbb{E}[S^2]$, and cross-sectional averages of squares converge to that deterministic expectation. Each asset’s temporal average still retains its own scale $S_i^2$.

If the single shared, permanent $S$ takes only the values one and two, each with probability one half, then $\mathbb P(|X|>x)=\tfrac12\mathbb P(|Z|>x)+\tfrac12\mathbb P(|Z|>x/2)$, which decays like $e^{-x^2/8}$, and every moment is finite. The event that the long-run variance equals one is invariant and has probability one half, and a cross section converges to one or to four. The persistent regime and the failure of self-averaging remain, but the marginal distribution is a light-tailed mixture of two Gaussians. Power-law tails disappear.

These changes isolate the mechanisms. Persistence matters for time averages. Sharing matters for cross-sectional averages. The distribution of the scale matters for tails. None of the three properties implies the other two.

## What survives is the component you occupy

The shared scale is a concrete instance of a more general structure: a stationary population can contain different persistent components. The ensemble averages across them; a trajectory can remain inside one.

Under standard assumptions, a stationary probability measure can be decomposed into ergodic components:

$$\mu=\int\mu_\theta\,\pi(d\theta).$$

The ensemble averages over the component label $\theta$. A trajectory in a component samples $\mu_\theta$. In our model, the label is $S$; conditional on it, the process is independent and ergodic. The unconditional process mixes those permanent possibilities. This is an example of [ergodic decomposition](https://www.mat.univie.ac.at/~kschmidt/Publications/decomposition.pdf).

For an integrable $f$, the time average along a trajectory in component $\theta$ converges to $\int f\,d\mu_\theta$, and the ensemble average is the average of these component averages:

$$\int f\,d\mu=\int\left(\int f\,d\mu_\theta\right)\pi(d\theta).$$

This is the identity $\mathbb{E}[f(X_0)]=\mathbb{E}\big[\mathbb{E}[f(X_0)\mid\mathcal I]\big]$ written component by component. The time average of $f$ equals the ensemble average along almost every trajectory exactly when $\theta\mapsto\int f\,d\mu_\theta$ is constant for $\pi$-almost every $\theta$. The variance of that function, $\operatorname{Var}(\mathbb{E}[f(X_0)\mid\mathcal I])$, measures how much nonergodicity matters for this particular $f$. It is the term $\operatorname{Var}(S^2)$ that survived the cross-sectional calculation.

In the model, the component with label $s$ is the law of an independent Gaussian sequence with standard deviation $s$. For $f(x)=x$ the component average is zero for every $s$. For $f(x)=x^2$ it is $s^2$. For the indicator of a move larger than one unit it is $\mathbb P(|Z|>1/s)$, which also varies with $s$. The probability of a large move, the number a risk manager cares about, is as component-specific as the variance.

Averaging removes the individual shocks while identifying the component more accurately. It never samples the other components. More data within a world and more independent worlds are different resources.

Real regimes need not be permanent. A stationary, irreducible, aperiodic finite-state regime process is ergodic. If it switches very slowly, a short record may resemble a frozen world, and a short calculation says how short is short. Let a regime $R_t$ equal $+1$ or $-1$ and switch with probability $p$ at each date, with $0<p<1$, started from its stationary distribution, which gives both states equal weight. Its correlation at lag $k$ is $(1-2p)^k$. Summing the correlations gives, for large $T$,

$$\operatorname{Var}\!\left(\frac1T\sum_{t=1}^{T}R_t\right)\approx\frac1T\left(1+2\sum_{k=1}^{\infty}(1-2p)^k\right)=\frac{1-p}{p\,T}.$$

Independent observations would give $1/T$, so the record is worth about $pT/(1-p)$ independent observations, roughly the number of switches it contains. With one switch per thousand days on average, ten years of daily data are worth two or three independent draws of the regime. Waiting can eventually resolve slow switching; it cannot resolve a permanently fixed component. Calling both cases nonergodicity obscures that distinction.

## Even an ergodic process can ask too much of an average

Exploration is only part of the problem. We also need control over the observable’s extremes.

Take independent Pareto observations with $\mathbb P(X>x)=x^{-3/2}$ for $x\ge1$, so the tail exponent is $1.5$. For a positive variable the mean is the integral of the survival function, which gives $\mathbb{E}[X]=1+\int_1^\infty x^{-3/2}\,dx=3$. The second moment is $\int_0^\infty 2x\,\mathbb P(X>x)\,dx$, and that integrand behaves like $2x^{-1/2}$, which is not integrable. The sequence is independent and identically distributed, hence ergodic, and Kolmogorov’s strong law needs only a finite mean, so the sample mean converges almost surely to 3. Infinite variance invalidates the familiar variance-based error estimate, not the law of large numbers for the mean. What it changes is the speed. By the generalized central limit theorem, the error of the sample mean shrinks like $N^{-1/3}$ instead of $N^{-1/2}$. Halving a Gaussian error takes four times the data; here it takes eight.

Independent Cauchy observations are also ergodic, but their ordinary mean is undefined, and one computation shows how completely averaging fails. A standard Cauchy variable has characteristic function $\mathbb{E}[e^{iuX}]=e^{-|u|}$, so the mean $M_N$ of $N$ independent copies has

$$\mathbb E\!\left[e^{iuM_N}\right]=\left(e^{-|u|/N}\right)^{N}=e^{-|u|}.$$

The average of a million observations has exactly the distribution of a single one. The ergodic theorem for integrable observables cannot supply a finite mean that does not exist. It still applies to bounded measurements, such as the indicator that an observation is positive, whose average converges to one half.

### Convergence of distributions does not control every average

More generally, convergence of distributions alone does not guarantee convergence of expectations of unbounded observables. Let $Y_n$ equal $n$ with probability $1/n$ and zero otherwise, so its law is

$$\mu_n=\left(1-\frac1n\right)\delta_0+\frac1n\delta_n.$$

For every bounded continuous function $g$,

$$\mathbb E[g(Y_n)]=\left(1-\frac1n\right)g(0)+\frac{g(n)}{n}\longrightarrow g(0),$$

because $|g(n)/n|$ is at most $\sup|g|/n$. That is what it means for $\mu_n$ to converge weakly to a point mass at zero. Yet $\mathbb{E}[Y_n]=n\cdot\frac1n=1$ for every $n$. The function $g(x)=x$ is unbounded, so weak convergence says nothing about it. A vanishing probability at a growing magnitude carries the entire expectation.

### The extra condition that controls extremes

Uniform integrability controls this escape into extremes. It requires that the contribution from sufficiently large values becomes small uniformly across the family of variables under consideration. Writing $\mathbf 1(\cdot)$ for the indicator that equals one when its condition holds and zero otherwise, a family $Y_\alpha$ is uniformly integrable when

$$\lim_{K\to\infty}\,\sup_\alpha\,\mathbb E\!\left[|Y_\alpha|\,\mathbf 1(|Y_\alpha|>K)\right]=0.$$

For example, the supremum asks us to control every horizon at once, rather than choosing a separate cutoff for each one.

Vitali’s convergence theorem says that if $Y_n\to Y$ in probability and the $Y_n$ are uniformly integrable, then $Y$ is integrable and $\mathbb{E}[Y_n]\to\mathbb{E}[Y]$. For nonnegative variables there is a converse: if $Y_n\to Y$ in probability and $\mathbb{E}[Y_n]\to\mathbb{E}[Y]<\infty$, the family is uniformly integrable. In the example, $\mathbb{E}[Y_n\mathbf 1(Y_n>K)]=1$ for every $n>K$, so the supremum equals one whatever $K$ is. The variables converge to zero in probability, since $\mathbb P(Y_n\ne0)=1/n$, while their means stay at one.

## Compounding makes this failure concrete

Start with a hundred dollars. Independently each round, a fair coin multiplies wealth by either $1.5$ or $0.5$:

$$W_T=100\prod_{t=1}^{T}M_t.$$

Each multiplier has mean $\tfrac12(1.5)+\tfrac12(0.5)=1$, and the expectation of a product of independent factors is the product of their expectations. Since $\mathbb{E}[M_t]=1$, expected wealth remains a hundred dollars at every finite horizon. The logarithm turns the product into a sum, $\ln(W_T/100)=\sum_{t}\ln M_t$, and the strong law applies to the sum:

$$\frac1T\ln\frac{W_T}{100}
\longrightarrow\frac12\ln(0.75)<0.$$

The limit is $\mathbb{E}[\ln M]=\tfrac12\ln1.5+\tfrac12\ln0.5$, about $-0.144$. Almost surely, wealth approaches zero, shrinking roughly like $100e^{-0.144T}$. It never reaches zero at a finite date.

After forty rounds with $h$ heads, wealth is $100\cdot1.5^h\,0.5^{40-h}=100\cdot3^h/2^{40}$. The median history has twenty heads and ends at $100\cdot0.75^{20}$, about thirty-two cents. Histories with thirty or more heads have only about 0.11% probability but supply about 58% of expected wealth.

![Exact probability of each number of heads in forty fair tosses, compared with its contribution to expected wealth. The probability peaks at twenty heads; the wealth contribution peaks at thirty.](/images/charts/average-histories-en.svg)

*Both curves sum to one. The blue curve weights histories by probability; the orange curve weights them by their contribution to expected wealth. These are exact binomial calculations.*

The orange curve is itself a familiar distribution. Multiplying the probability $\binom{40}{h}2^{-40}$ by the relative wealth $3^h/2^{40}$ gives $\binom{40}{h}(3/4)^h(1/4)^{40-h}$, the distribution of heads for a coin that lands heads three times out of four. Weighting histories by wealth is the same as replacing the fair coin with this biased one. Under the biased coin the expected log multiplier is $\tfrac34\ln1.5+\tfrac14\ln0.5$, about $+0.131$. The histories that carry the expectation are histories in which wealth grows.

Here

$$\mathbb{E}\!\left[\lim_{T\to\infty}W_T\right]=0,
\qquad\lim_{T\to\infty}\mathbb{E}[W_T]=100.$$

The wealth variables are not uniformly integrable, and the proof takes three lines. Fix $K>0$. Because $\mathbb{E}[W_T]=100$,

$$\mathbb E[W_T\,\mathbf 1(W_T>K)]=100-\mathbb E[W_T\,\mathbf 1(W_T\le K)].$$

The variable $W_T\mathbf 1(W_T\le K)$ lies between zero and $K$ and tends to zero almost surely, because $W_T$ does. The bounded convergence theorem sends its expectation to zero, so

$$\lim_{T\to\infty}\mathbb E[W_T\,\mathbf 1(W_T>K)]=100\qquad\text{for every }K>0.$$

However high the threshold, in the limit all of expected wealth sits above it. Increasingly rare, increasingly large outcomes sustain the expectation. In the language of the biased coin, $\mathbb{E}[W_T\mathbf 1(W_T>K)]$ is a hundred times the biased coin’s probability that wealth exceeds $K$, and under the biased coin wealth grows without bound.

The individual bets are bounded. Their log increments are independent, stationary, and ergodic. Accumulated wealth is a nonstationary process built from an expanding history. Its discrepancy between typical and expected outcomes is not evidence that those increments lost ergodicity. [Jensen’s inequality](@/series/leptokurtic/2026-03-01-at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/index.md) explains the gap between expected log growth and the log of the expected multiplier; uniform integrability explains why the limiting operations above cannot be exchanged.

## The conditions behind a representative average

The broad connection has two parts. First, does the empirical distribution approach a reproducible measure, across time or across components? Second, is that convergence strong enough to control the observable we care about?

Persistent invariant information can keep the first limit dependent on the world we occupy. Shared factors can keep aggregate randomness alive as dimension grows. Extremes can make the second step fail, or make a finite sample a poor guide, even when the process is ergodic.

The calculations above put each failure in a specific place. Nonergodicity showed up as an invariant event with probability strictly between zero and one. Failed self-averaging showed up as a variance term, $\operatorname{Var}(S^2)$, with no $N$ in it. The escape into extremes showed up as a tail contribution, $\mathbb{E}[W_T\mathbf 1(W_T>K)]$, that does not shrink as $K$ grows. Each can be checked separately, and each can be present while the others are absent.

There is no theorem saying that fat tails, nonergodicity, and many dimensions are the same phenomenon. Their useful common language is the relation between a probability measure, the dynamics that sample it, and the observables whose averages we want to trust.

Before treating a larger dataset as greater certainty, I want to know which uncertainty it removes. More observations may estimate a shared regime with extraordinary precision while leaving us no closer to knowing what happens outside it.

## Mathematical extension: multiplication and moment growth

The shared-scale model established the main argument. This extension asks a narrower question: how can repeated multiplication generate a stationary power-law tail even when the process is ergodic? Its central object is a function that records the growth of different moments. It provides another concrete connection without making the three concepts equivalent.

For independent, identically distributed positive multipliers $A_t$, write $L=\ln A$ and define, wherever finite,

$$\psi(q)=\ln\mathbb{E}[A^q].$$

This is the cumulant generating function of the log multiplier, $\ln\mathbb{E}[e^{qL}]$, and $\psi(0)=0$. Independence lets the expectation of a product split into a product of expectations:

$$\mathbb E\!\left[\left(\prod_{t=1}^{T}A_t\right)^{q}\right]=\prod_{t=1}^{T}\mathbb E[A_t^q]=e^{T\psi(q)}.$$

So for the pure product, $\psi(q)$ is the exponential growth rate of its $q$th moment. Typical growth is a different quantity. Assuming $\mathbb{E}|L|<\infty$, the strong law gives $\frac1T\ln\prod_tA_t\to\mathbb{E}[L]$ almost surely.

Differentiating $\psi$, which is allowed where it is finite on a neighbourhood, introduces a tilted distribution $\mathbb P_q$ that reweights each outcome by $A^q/\mathbb{E}[A^q]$. Writing $\mathbb{E}_q$ and $\operatorname{Var}_q$ for its mean and variance,

$$\psi'(q)=\frac{\mathbb E[L\,e^{qL}]}{\mathbb E[e^{qL}]}=\mathbb E_q[L],\qquad \psi''(q)=\mathbb E_q[L^2]-\mathbb E_q[L]^2=\operatorname{Var}_q(L)\ge0.$$

The slope of $\psi$ is the mean log multiplier under the tilted law, and its curvature is the variance. So $\psi$ is convex, strictly unless $A$ is constant. At $q=0$ the tilt does nothing and $\psi'(0)=\mathbb{E}[\ln A]$ is the typical logarithmic growth rate, while $\psi(1)=\ln\mathbb{E}[A]$ controls expected growth. Assuming $\psi$ is finite on an open interval containing $[0,1]$, Taylor’s theorem with integral remainder measures the gap between them exactly:

$$\psi(1)-\psi'(0)=\int_0^1(1-r)\,\operatorname{Var}_r(L)\,dr.$$

The curvature records their separation. The log of the expected multiplier exceeds the expected log multiplier by a weighted average of tilted variances, which is Jensen’s inequality with the slack written out.

For the coin, $\psi(q)=\ln\big((1.5^q+0.5^q)/2\big)$, so $\psi(1)=0$ and $\psi'(0)$ is about $-0.144$. The tilted law $\mathbb P_1$ multiplies the probability of heads by $1.5$ and of tails by $0.5$, which is exactly the three-to-one coin of the previous section, and $\psi'(1)$, about $+0.131$, is the growth rate of the histories that carry the mean. For orders $q$ in the interior of the domain where $\psi$ is finite, exponential tilting extends this reading: the $q$th moment of the product is dominated by histories whose log growth rate is close to $\psi'(q)$. Orders near zero emphasize nearly typical growth. Larger positive orders emphasize histories with higher growth.

## Kesten’s exponent, as heuristic and as theorem

The previous section follows a pure product, which can shrink toward zero. A positive deposit changes the question: can a stationary distribution persist, and how heavy is its tail? Now add replenishment:

$$Y_{t+1}=A_tY_t+B_t.$$

Unrolling the recursion backward gives

$$Y_t=B_{t-1}+A_{t-1}B_{t-2}+A_{t-1}A_{t-2}B_{t-3}+\cdots$$

For independent, identically distributed pairs with $A>0$, $\mathbb{E}|\ln A|<\infty$, $\mathbb{E}[\ln A]<0$, and $\mathbb{E}[\ln^+|B|]<\infty$, the products shrink exponentially along almost every history while the $B$ terms grow more slowly than any exponential, so the series converges. Its sum is the stationary causal solution. It is a fixed function of an independent, identically distributed input sequence, shifted along with time, and it inherits ergodicity from those inputs. The heavy tails below are tails of an ergodic process.

### Which moments remain finite

In the simplest case the moments can be settled in a few lines. Take $A_t>0$, a constant $B_t=b>0$, and moment orders $q>0$. Every term of the series is positive, so $Y_t$ is at least its term with $k$ factors, $b\,A_{t-1}\cdots A_{t-k}$, and by the factorization above

$$\mathbb E[Y_t^q]\ge b^q\,e^{k\psi(q)}\qquad\text{for every }k.$$

If $\psi(q)>0$, letting $k$ grow shows that the $q$th moment is infinite. If $\psi(q)<0$, it is finite. For $0<q\le1$, the $q$th power of a sum of positive terms is at most the sum of their $q$th powers, so $\mathbb{E}[Y_t^q]\le b^q\sum_k e^{k\psi(q)}$. For $q>1$, Minkowski’s inequality gives $\big(\mathbb{E}[Y_t^q]\big)^{1/q}\le b\sum_k e^{k\psi(q)/q}$. Both are convergent geometric series. Because $\psi$ is convex, starts at zero, and has negative slope $\mathbb{E}[\ln A]$ there, it is negative between zero and its positive root $\kappa$ and positive beyond it. That root exists when amplification is possible, $\mathbb P(A>1)>0$, and $\mathbb{E}[A^q]$ is finite for all $q$: then some level $a>1$ has $\mathbb P(A>a)>0$, and $\mathbb{E}[A^q]\ge a^q\,\mathbb P(A>a)$ grows without bound. So the moments of $Y$ below order $\kappa$ are finite and those above it are infinite.

### Recovering the exponent is not proving the tail

The theorem says more: the tail is asymptotic to a power law with a positive constant. A heuristic recovers the exponent, and it is worth seeing because of what it skips. Suppose $\mathbb P(Y>y)\approx c\,y^{-\kappa}$ for large $y$. In stationarity $Y$ has the same distribution as $AY+B$, with $(A,B)$ independent of $Y$. For large $y$, ignore $B$ and condition on $A$:

$$\mathbb P(AY>y)=\mathbb E\!\left[\mathbb P\!\left(Y>\frac yA\mid A\right)\right]\approx\mathbb E\!\left[c\left(\frac yA\right)^{-\kappa}\right]=c\,y^{-\kappa}\,\mathbb E[A^\kappa].$$

Matching this with $c\,y^{-\kappa}$ forces $\mathbb{E}[A^\kappa]=1$, that is, $\psi(\kappa)=0$. The argument assumes the power law it should produce, discards $B$, and moves an asymptotic approximation inside an expectation, which is the kind of exchange uniform integrability exists to police. The rare, very large values of $A$ are where the approximation is least trustworthy. The exponent comes out right, but the argument is not a proof.

Kesten’s theorem, in the scalar form developed by Goldie, supplies the missing justification.

For the positive case used here, a sufficient set of assumptions is $A>0$, $B>0$, $\mathbb{E}|\ln A|<\infty$, $\mathbb{E}[\ln A]<0$, and a root $\kappa>0$ with $\mathbb{E}[A^\kappa]=1$, $\mathbb{E}[A^\kappa\ln^+A]<\infty$, and $\mathbb{E}[B^\kappa]<\infty$. Here $\ln^+x=\max(\ln x,0)$. We also require that $\ln A$ is not supported on $h\mathbb Z$ for any $h>0$, and that $\mathbb P(Ac+B=c)<1$ for every real $c$, excluding a deterministic fixed point. Then $\mathbb P(Y>y)\sim C y^{-\kappa}$ for some $C>0$. The nonarithmetic condition matters: if $\ln A$ takes only integer multiples of one step, $y^\kappa\mathbb P(Y>y)$ can retain oscillations rather than converge to a constant. [Kevei’s treatment of the arithmetic case](https://arxiv.org/abs/1609.07339) explains this distinction.

The coin fits. Add a fixed deposit each round, $Y_{t+1}=M_tY_t+b$. The multiplier has $\mathbb{E}[\ln M]<0$, the ratio $\ln1.5/\ln0.5$ is irrational so there is no lattice, and $\mathbb{E}[M]=1$, so $\kappa=1$. Stationary wealth has a tail with exponent one and an infinite mean, consistent with the stationary identity $\mathbb{E}[Y]=\mathbb{E}[M]\,\mathbb{E}[Y]+b$, which no finite $\mathbb{E}[Y]$ can satisfy.

One function then connects typical contraction, moment growth, and a stationary tail exponent. The stationary causal solution can be ergodic, and in the independent case above it is. This is a connection between multiplication and heavy tails, not a proof of nonergodicity. [Buraczewski and colleagues](https://arxiv.org/abs/1307.6677) examine these stationary recurrences and their extremes.

### A numerical example

For instance, if $\ln A$ is Gaussian with mean $m<0$ and variance $s^2>0$, then $\mathbb{E}[e^{qL}]=e^{qm+q^2s^2/2}$ and $\psi(q)=mq+s^2q^2/2$. Tilting by $A^q$ shifts the Gaussian’s mean to $m+qs^2$ and leaves its variance at $s^2$, so the curvature is constant and the gap $\psi(1)-\psi'(0)$ is $s^2/2$, the familiar volatility drag. A lognormal multiplier does not live on a lattice and has every moment, so with a positive constant replenishment all the conditions hold and the tail exponent is $\kappa=-2m/s^2$. With $m=-0.03$ and $s=0.2$, $\kappa=1.5$, the same exponent as the Pareto example. Then $\psi(1)=-0.01<0$, so the mean is finite, and taking expectations in the stationary recursion gives $\mathbb{E}[Y]=b/(1-e^{-0.01})$, about $100.5\,b$. But $\psi(2)=0.02>0$, so the variance is infinite. Halving the volatility to $s=0.1$ raises $\kappa$ to six. Typical contraction and occasional amplification are encoded by different parts of the same curve: the slope at zero gives the first, the positive root gives the tail.

## Calculation notes

The shared-scale results above follow from conditional laws of large numbers. The assumption $\nu>2$ ensures finite second moments; the covariance of squares and the variance of $Q_N$ additionally require $\nu>4$. The moments of $S^2$ come from multiplying the inverse-gamma density by $v^k$ and using the gamma integral from the tail section. The chi-squared probabilities for $\nu=6$ use the closed form available for an even number of degrees of freedom.

The $N^{-1/3}$ fluctuation scale for the Pareto mean is a generalized central limit result used without proof; it describes fixed-quantile errors asymptotically, not a pathwise error bound. The Kesten–Goldie tail asymptotics are a cited result, not derived here. The moment boundary for constant replenishment is proved in full above, and the Kesten heuristic is labelled as a heuristic.

In the coin chart, the probability of $h$ heads is $\binom{40}{h}2^{-40}$. Its share of expected wealth is $\binom{40}{h}(3/4)^h(1/4)^{40-h}$. The plotting script evaluates those expressions directly, without simulation.
