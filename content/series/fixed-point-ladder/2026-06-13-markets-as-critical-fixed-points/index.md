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
header_image = "/images/photos/wall-street-crash-crowd-1929.webp"
header_image_caption = "A crowd massing on Wall Street outside the New York Stock Exchange during the crash, October 1929. Photo: Associated Press, public domain, via Wikimedia Commons."
header_image_alt = "A dense black-and-white crowd of people filling Wall Street outside the stock exchange during the 1929 market panic"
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

This is where the first two essays pay off. A reflexive fixed point is not automatically an attractor. The logistic fixed point $x^\star=1-1/r$ keeps existing past $r=3$, but it stops attracting: nearby states orbit it instead of settling into it. The market's belief-fixed-point behaves the same way. Leverage, crowding, and the speed of feedback play the role of the parameter $r$, and past a threshold the fixed point loses stability. Prices then do not converge to it. They cycle around it, and the accumulating instabilities are the financial analog of the period-doubling cascade. A bubble is the system spiralling away from an unstable fixed point; a crash is the fold that throws it back into a bounded region. Criticality is not an extra assumption bolted onto markets. It is what a reflexive fixed point looks like once it has lost stability while the dynamics stay bounded.

A minimal reflexive model has two state variables: price $p_t$ and belief $b_t$.

$$p_{t+1}=F(p_t,b_t),$$

$$b_{t+1}=G(b_t,p_{t+1}).$$

A non-reflexive model would treat beliefs as external or fixed. A reflexive model lets beliefs and prices update each other. A local equilibrium is a fixed point:

$$p^\star=F(p^\star,b^\star),\qquad b^\star=G(b^\star,p^\star).$$

Stability is then a Jacobian question. Linearize the two-dimensional map around $(p^\star,b^\star)$. If the eigenvalues stay inside the unit circle, perturbations decay. If an eigenvalue crosses the unit circle, the market can move into oscillation, trend amplification, or regime change. This is the same local-stability logic as the logistic map, but the state now includes beliefs about the state.

### Simulation: Reflexive Feedback

{{ fixed_point_sim(name="market-reflexivity", caption="Increase reflexive feedback. Weak feedback damps price-belief deviations; strong feedback turns small shocks into persistent swings.") }}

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

## The Same Skeleton

The domains are different, but the pattern repeats:

1. choose a space,
2. choose a transformation,
3. apply it repeatedly or let it act on itself,
4. find what remains invariant,
5. study whether that invariant object is stable.

| Domain | Space | Transformation | Fixed or invariant object | What can go wrong |
| --- | --- | --- | --- | --- |
| Banach contraction | Metric space | $x\mapsto f(x)$ | Unique fixed point $x^\star$ | No completeness, no contraction, multiple limits |
| Attractors | State space | Time evolution | Point, cycle, or strange attractor | Basin boundaries, unstable fixed points |
| Logistic map | Interval $[0,1]$ | $x\mapsto rx(1-x)$ | Stable fixed point, then periodic orbit | Bifurcation and loss of stability |
| Feigenbaum universality | Space of maps | Renormalization $\mathcal{R}$ | Fixed function $\mathcal{R}(g)=g$ | Accumulation of bifurcations into chaos |
| Strange attractors | Phase space | Stretch and fold | Fractal invariant set | Sensitive dependence on initial conditions |
| Power laws | Distributions | Rescaling $x\mapsto \lambda x$ | Scale-invariant tail $x^{-\alpha}$ | Infinite variance or infinite mean |
| Ergodicity economics | Wealth paths | Multiplication through time | Time-average growth rate | Ensemble average differs from lived trajectory |
| KAM theory | Phase space tori | Perturbed Hamiltonian flow | Surviving quasi-periodic torus | Resonance, small denominators |
| Gödel/Turing | Syntax encoded as numbers | Diagonal self-application | Self-referential sentence or program | Incompleteness, undecidability |
| Recursive types | Category of types | Functor $F$ | $\mu F$ or $\nu F$ | Nontermination, infinite unfolding |
| Lawvere | Category with representation | Abstract diagonal | Fixed point of every endomap | Paradox when self-reference is too strong |
| Life | Organism state plus genome | Dissipative dynamics plus self-reproduction | Double fixed point: attractor plus quine-like reproductive loop | Death, loss of canalization, runaway instability |
| Markets | Prices plus strategy ecosystem | Reflexive coarse-graining | Critical or Nash-like fixed point of beliefs, strategies, and prices | Crashes, hysteresis, forced liquidation, ruin |

The table is the series in compressed form. The details matter, but the high-level move is stable: a rule acts on a space, and some object becomes special because the rule cannot move past it. Sometimes the object is stable and useful. Sometimes it is unstable and dangerous. Sometimes it is impossible, and that impossibility becomes a theorem.

## The Whole Ladder

If I compress the whole series into one sentence:

**Repeated transformations create fixed points. Fixed points become attractors. Attractors change under parameters. Those changes can create chaos. Chaos can leave fractal invariant sets. Fractal or renormalized invariance can create power laws. Power laws can make time averages diverge from ensemble averages. Arithmetic governs recurrence and resonance. Once arithmetic can encode syntax, self-reference produces a second fixed-point engine in logic, computation, and category theory. Biology and markets are where the two engines meet: systems that survive in attractor basins while carrying internal descriptions that help reproduce or price the system itself.**

That is the ladder.

Everything else, Feigenbaum, KAM, Gödel, Turing, Zipf, Mandelbrot, Lawvere, Waddington, Kauffman, Soros, Mantegna, Stanley, Kelly, is a different place where the same skeleton becomes visible.

## References And Further Reading

This series is a guided synthesis, not a replacement for the original sources. The references below are the places I would send someone who wants to make each rung precise.

For dynamical systems and chaos:

1. Steven Strogatz, [*Nonlinear Dynamics and Chaos*](https://www.routledge.com/Nonlinear-Dynamics-and-Chaos-With-Applications-to-Physics-Biology-Chemistry-and-Engineering/Strogatz/p/book/9780367026509). The best first book for fixed points, stability, bifurcations, and the logistic map.
2. Robert May, [*Simple mathematical models with very complicated dynamics*](https://doi.org/10.1038/261459a0) (1976). The classic short paper that made the logistic map famous outside pure dynamics.
3. Mitchell Feigenbaum, [*Quantitative universality for a class of nonlinear transformations*](https://doi.org/10.1007/BF01020332) (1978). The period-doubling universality paper.
4. Robert Devaney, [*An Introduction to Chaotic Dynamical Systems*](https://www.routledge.com/An-Introduction-to-Chaotic-Dynamical-Systems/Devaney/p/book/9780367235994). A more mathematical route into chaos, symbolic dynamics, and fractals.
5. Tien-Yien Li and James Yorke, [*Period three implies chaos*](https://doi.org/10.1080/00029890.1975.11994008) (1975). The famous theorem behind the slogan.
6. Stephen Smale, [*Differentiable dynamical systems*](https://doi.org/10.1090/S0002-9904-1967-11798-1) (1967). A foundational paper for modern dynamical systems.
7. Heinz-Otto Peitgen and Peter Richter, [*The Beauty of Fractals*](https://en.wikipedia.org/wiki/The_Beauty_of_Fractals). A good route into Newton fractals and visual complex dynamics.

For fractals, scaling, and power laws:

1. Benoit Mandelbrot, [*The Fractal Geometry of Nature*](https://en.wikipedia.org/wiki/The_Fractal_Geometry_of_Nature). The source for the modern fractal worldview.
2. Per Bak, Chao Tang, and Kurt Wiesenfeld, [*Self-organized criticality*](https://doi.org/10.1103/PhysRevLett.59.381) (1987). The sandpile paper behind many later power-law stories.
3. Mark Newman, [*Power laws, Pareto distributions and Zipf's law*](https://arxiv.org/abs/cond-mat/0412004) (2005). A clear survey of where power laws appear and how to reason about them.
4. Aaron Clauset, Cosma Shalizi, and Mark Newman, [*Power-law distributions in empirical data*](https://arxiv.org/abs/0706.1062) (2009). Important because it explains how easy it is to fool yourself when fitting power laws.
5. Kenneth Wilson, [*The renormalization group and critical phenomena*](https://doi.org/10.1103/RevModPhys.55.583) (1983 Nobel lecture). The clean conceptual source for renormalization and critical exponents.
6. Herbert Simon, [*On a class of skew distribution functions*](https://doi.org/10.1093/biomet/42.3-4.425) (1955). The Yule-Simon preferential-attachment mechanism.
7. Albert-Laszlo Barabasi and Reka Albert, [*Emergence of scaling in random networks*](https://doi.org/10.1126/science.286.5439.509) (1999). The modern network version of rich-get-richer scaling.

For ergodicity and multiplicative dynamics:

1. Ole Peters, [*The ergodicity problem in economics*](https://doi.org/10.1038/s41567-019-0732-0) (2019). The cleanest entry point into the time-average versus ensemble-average distinction.
2. Nassim Nicholas Taleb, [*The Black Swan*](https://en.wikipedia.org/wiki/The_Black_Swan_(Taleb_book)) and [*Statistical Consequences of Fat Tails*](https://arxiv.org/abs/2001.10488). Useful for the Extremistan intuition and for the dangers of thin-tailed thinking.
3. John Kelly, [*A new interpretation of information rate*](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) (1956). The original Kelly criterion paper, where logarithmic growth becomes operational.
4. George Birkhoff, [*Proof of the ergodic theorem*](https://doi.org/10.1073/pnas.17.2.656) (1931). The theorem behind time averages equaling space averages.
5. Lasota and Mackey, [*Chaos, Fractals, and Noise*](https://doi.org/10.1007/978-1-4612-4286-4). A useful source for invariant densities and Perron-Frobenius operators.

For number theory inside dynamics:

1. Vladimir Arnold, [*Mathematical Methods of Classical Mechanics*](https://en.wikipedia.org/wiki/Mathematical_Methods_of_Classical_Mechanics). The canonical route into Hamiltonian mechanics and action-angle variables.
2. Jurgen Moser, [*Stable and Random Motions in Dynamical Systems*](https://en.wikipedia.org/wiki/J%C3%BCrgen_Moser). A classic treatment of KAM ideas.
3. Hendrik Broer and Floris Takens, [*Dynamical Systems and Chaos*](https://doi.org/10.1007/978-1-4419-6870-8). Useful for connecting invariant tori, bifurcations, and resonance.

For logic, computation, and self-reference:

1. Kurt Gödel, [*On formally undecidable propositions of Principia Mathematica and related systems*](https://doi.org/10.1007/BF01700692) (1931). The incompleteness paper.
2. Alan Turing, [*On computable numbers, with an application to the Entscheidungsproblem*](https://doi.org/10.1112/plms/s2-42.1.230) (1936). The halting problem and the modern idea of computation.
3. Douglas Hofstadter, [*Gödel, Escher, Bach*](https://en.wikipedia.org/wiki/G%C3%B6del,_Escher,_Bach). Not the most formal source, but still one of the best ways to feel why self-reference matters.
4. Raymond Smullyan, [*Gödel's Incompleteness Theorems*](https://en.wikipedia.org/wiki/Raymond_Smullyan). A gentler logical path into diagonalization.
5. Haskell Curry and Robert Feys, [*Combinatory Logic*](https://en.wikipedia.org/wiki/Combinatory_logic). A classical source for fixed-point combinators.
6. Henk Barendregt, [*The Lambda Calculus*](https://en.wikipedia.org/wiki/Lambda_calculus). The standard reference for lambda calculus and the Y combinator.

For category theory and fixed points:

1. F. William Lawvere, [*Diagonal arguments and cartesian closed categories*](http://www.tac.mta.ca/tac/reprints/articles/15/tr15abs.html) (1969). The categorical abstraction of diagonalization.
2. Joachim Lambek, [*A fixpoint theorem for complete categories*](https://doi.org/10.1007/BF01110627) (1968). The source of the algebraic view of recursive types.
3. Steve Awodey, [*Category Theory*](https://global.oup.com/academic/product/category-theory-9780199237180). A clean modern introduction.
4. Benjamin Pierce, [*Basic Category Theory for Computer Scientists*](https://en.wikipedia.org/wiki/Benjamin_C._Pierce). Short, practical, and good for programmers.
5. Bart Jacobs, [*Introduction to Coalgebra*](https://doi.org/10.1017/CBO9781316823187). A route from coalgebras to state-based systems and infinite behavior.
6. Alfred Tarski, [*A lattice-theoretical fixpoint theorem and its applications*](https://doi.org/10.2140/pjm.1955.5.285) (1955). The order-theoretic fixed-point theorem behind many least/greatest fixed-point constructions.
7. Stephen Kleene, [*Introduction to Metamathematics*](https://en.wikipedia.org/wiki/Stephen_Cole_Kleene). A classical source for computability and iterative least fixed points.
8. L. E. J. Brouwer, [*Uber Abbildung von Mannigfaltigkeiten*](https://doi.org/10.1007/BF01456931) (1911), and Shizuo Kakutani, [*A generalization of Brouwer's fixed point theorem*](https://doi.org/10.1215/S0012-7094-41-00838-4) (1941). The topological and set-valued fixed-point theorems behind equilibrium arguments.

For biology, criticality, and self-reproduction:

1. C. H. Waddington, [*The Strategy of the Genes*](https://en.wikipedia.org/wiki/Conrad_Hal_Waddington). The source of the developmental landscape metaphor.
2. Stuart Kauffman, [*The Origins of Order*](https://en.wikipedia.org/wiki/Stuart_Kauffman). Attractors, Boolean networks, autocatalysis, and self-organization in biology.
3. John Beggs and Dietmar Plenz, [*Neuronal avalanches in neocortical circuits*](https://doi.org/10.1523/JNEUROSCI.23-35-11167.2003) (2003). The neural criticality reference.
4. William Bialek et al., [*Statistical mechanics for natural flocks of birds*](https://doi.org/10.1073/pnas.1118633109) (2012). Scale-free correlations in collective behavior.
5. Christopher Langton, [*Computation at the edge of chaos*](https://doi.org/10.1016/0167-2789(90)90064-V) (1990). The cellular-automata version of critical computation.
6. John von Neumann, [*Theory of Self-Reproducing Automata*](https://en.wikipedia.org/wiki/Theory_of_Self-Reproducing_Automata). The computational ancestor of the genome-as-description story.

For markets, reflexivity, and financial criticality:

1. George Soros, [*The Alchemy of Finance*](https://en.wikipedia.org/wiki/The_Alchemy_of_Finance). The canonical reflexivity text.
2. Rosario Mantegna and H. Eugene Stanley, [*Scaling behaviour in the dynamics of an economic index*](https://doi.org/10.1038/376046a0) (1995). The early empirical scaling paper for market returns.
3. Rama Cont and Jean-Philippe Bouchaud, [*Herd behavior and aggregate fluctuations in financial markets*](https://doi.org/10.1017/S1365100500015029) (2000). A clean route from imitation to fat tails.
4. Jean-Philippe Bouchaud, [*Crises and collective socio-economic phenomena*](https://doi.org/10.1007/s10955-013-0795-8) (2013). Markets as collective critical systems.
5. John Maynard Keynes, [*The General Theory of Employment, Interest and Money*](https://en.wikipedia.org/wiki/The_General_Theory_of_Employment,_Interest_and_Money), chapter 12. The beauty-contest passage.
6. Xavier Gabaix et al., [*Institutional investors and stock market volatility*](https://doi.org/10.1162/qjec.2006.121.2.461) (2006), and Xavier Gabaix and Ralph Koijen, [*In search of the origins of financial fluctuations*](https://www.nber.org/papers/w28967) (2021). The large-flow and inelastic-market view.
7. Didier Sornette, [*Why Stock Markets Crash*](https://press.princeton.edu/books/paperback/9780691175959/why-stock-markets-crash). The log-periodic and critical-phenomena route into crashes.
8. Ole Peters and Alexander Adamou, [*The ergodicity solution of the cooperation puzzle*](https://doi.org/10.1098/rsta.2020.0425) (2022). A modern entry into ergodicity economics.
