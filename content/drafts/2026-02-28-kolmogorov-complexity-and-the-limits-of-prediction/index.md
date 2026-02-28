+++
title = "Kolmogorov Complexity and the Limits of Prediction"
date = "2026-02-28"
description = "Why the shortest description of reality is often longer than our models allow — and what algorithmic information theory reveals about overfitting, compression, and trading strategies that survive."
draft = true
[taxonomies]
keywords=["Kolmogorov complexity", "algorithmic information theory", "compression", "overfitting", "randomness", "Occam's razor", "MDL"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
+++

[ARTICLE OUTLINE - WORK IN PROGRESS]

## Opening: The Shortest Program

What is the smallest amount of information needed to describe something?

This question, posed by Andrey Kolmogorov in the 1960s, seems abstract. But it strikes at the heart of every model we build, every prediction we make, every trade we place. When we say a market is "random," what do we mean? When we claim a pattern exists, how do we know it's real and not noise dressed in a compelling story?

Kolmogorov's answer: the complexity of an object is the length of the shortest program that produces it. A string of a million zeros is simple — print "0" one million times. A string of a million random digits is complex — you must specify each digit. The first contains pattern. The second contains only itself.

This distinction changes how we think about financial markets, trading strategies, and the limits of what can be known.

## I. The Definition

For a string $x$, the Kolmogorov complexity $K(x)$ is:

$$K(x) = \min_p \{|p| : U(p) = x\}$$

Where:
- $p$ is a program
- $|p|$ is the length of the program in bits
- $U$ is a universal Turing machine (a formal model of computation)
- $U(p) = x$ means program $p$ outputs $x$ and halts

**Key insight**: The choice of universal machine matters only by an additive constant. If $U_1$ and $U_2$ are two universal machines, then $|K_{U_1}(x) - K_{U_2}(x)| \leq c$ for some constant $c$ independent of $x$. This makes Kolmogorov complexity well-defined.

## II. The Fundamental Results

### Incompressibility

Most strings are incompressible. For any length $n$, at most $2^n / 2^k$ strings of length $n$ can be compressed by $k$ bits. The fraction of compressible strings vanishes exponentially.

**Implication**: If you find a pattern, it might be real — but it might also be the inevitable structure that appears when you look at enough random noise.

### Uncomputability

There is no algorithm that computes $K(x)$ for arbitrary $x$. This is not a practical limitation. It is a mathematical fact: determining the shortest description is itself undecidable.

**Implication**: We can never know for certain whether we've found the true model or merely a good approximation. All model selection is provisional.

### Randomness Defined

A string is **algorithmically random** if $K(x) \approx |x|$. It has no shorter description than itself.

This connects to statistical randomness but is stronger. A pseudorandom sequence from a good generator passes all statistical tests, yet has low Kolmogorov complexity (the seed + the generator code).

## III. Connection to Information Theory

Shannon entropy $H(X)$ asks: what is the minimum average bits needed to communicate a message from a distribution?

Kolmogorov complexity $K(x)$ asks: what is the minimum bits needed to describe this specific instance?

| | Shannon | Kolmogorov |
|---|---|---|
| Unit | Distribution $P(X)$ | Individual string $x$ |
| Question | Average description length | Minimal description length |
| Randomness | High entropy | High complexity |
| Compressibility | Source coding theorem | Shortest program |

The bridge: for a distribution $P$, the expected Kolmogorov complexity of strings drawn from $P$ is approximately the Shannon entropy: $\mathbb{E}_P[K(x)] \approx H(P) + O(1)$.

## IV. Minimum Description Length (MDL)

In practice, we cannot compute $K(x)$. But we can approximate it. The MDL principle states: the best model is the one that minimizes

$$L(\text{model}) + L(\text{data} \mid \text{model})$$

Where:
- $L(\text{model})$ is the description length of the model itself (complexity penalty)
- $L(\text{data} \mid \text{model})$ is the description length of the data given the model (fit)

**This is Occam's Razor formalized**. A more complex model can fit better, but it must pay for its own description. A simpler model that fits adequately is preferred.

## V. Application to Trading Strategies

### The Overfitting Problem

A trading strategy with $n$ free parameters can be tuned to fit any historical curve. But each parameter carries a description cost. A strategy that requires 1,000 bits to specify is less likely to generalize than one that requires 100 bits, given equal historical performance.

**Kolmogorov's warning**: If your strategy's description is as long as the profit sequence it generates, you haven't found a pattern. You've just memorized noise.

### Strategy Complexity and Survivability

Consider two strategies:

**Strategy A**: "Buy when RSI < 30, sell when RSI > 70"
- Description: ~100 bits
- Kolmogorov complexity: Low

**Strategy B**: "Buy on the 3rd Tuesday of months with full moons, unless the VIX term structure is inverted and the yen carry trade is unwinding, in which case..."
- Description: ~10,000 bits
- Kolmogorov complexity: High

Strategy B can be backtested to show spectacular returns. But its complexity makes it fragile. It has overfit to historical accidents that won't repeat.

### Market Randomness Revisited

When Taleb says markets are "fat-tailed," he means the generating process has structure that simple models miss. But this doesn't mean the structure is simple enough to exploit. The true Kolmogorov complexity of market returns may be:

- Lower than a random walk (there is structure: feedback, herding, reflexivity)
- Higher than any practical model can capture (the structure is irreducibly complex)

This is the hard middle ground where trading lives.

## VI. The Universal Prior

Solomonoff induction assigns prior probability to hypotheses based on their Kolmogorov complexity:

$$P(x) \propto 2^{-K(x)}$$

Simpler hypotheses (shorter programs) are exponentially more likely.

This is theoretically optimal for prediction. In practice, it's uncomputable. But it sets the standard: the best predictor weighs simplicity against fit, with simplicity measured in bits.

## VII. Connection to the Previous Articles

Recall the tail hedge debate. The put strategy works because it respects the geometry of compounding. But why is that geometry so hard to see?

Part of the answer: the correct model (log-wealth, Kelly sizing, non-ergodicity) has lower Kolmogorov complexity than the wrong model (mean-variance optimization, ensemble averages, Gaussian assumptions) when you account for:
- The need to explain survival, not just average returns
- The empirical fact of crashes and fat tails
- The multiplicative nature of wealth

The wrong model is more complex because it requires:
- Auxiliary assumptions (ergodicity, thin tails)
- Epicycles to explain anomalies (the equity premium puzzle, volatility smile)
- Post-hoc rationalizations for why protection "should" reduce returns

The right model is simpler because it needs fewer moving parts to explain the same phenomena.

## VIII. The Limits

### What We Cannot Know

Because $K(x)$ is uncomputable, we can never be certain we've found the optimal strategy. We can only:
- Bound complexity from above (find a short program)
- Approximate using compression algorithms (gzip, LZ77)
- Compare relative complexity of competing models

### Godelian Constraints

There is a deep connection to incompleteness. In any sufficiently powerful formal system, there are truths that cannot be proven. Similarly, there are patterns whose existence cannot be verified.

A market may contain exploitable structure that is:
- Real (high Sharpe, repeatable)
- Algorithmically simple (low Kolmogorov complexity)
- Undiscoverable (no systematic procedure finds it)

This is the ultimate humility: even if an edge exists, you may not be able to prove it exists, even after finding it.

## Conclusion: Compression and Survival

Kolmogorov complexity teaches that the shortest description is often the truest. In markets, this means:

1. **Simple strategies generalize**: They compress well because they capture real structure, not historical accidents.

2. **Overfitting is invisible compression**: A complex strategy that fits the past has merely compressed noise by memorizing it.

3. **Survival is simpler than optimization**: The Kelly criterion maximizes log-wealth with a short, elegant formula. Mean-variance optimization requires more parameters and fails in fat-tailed worlds.

4. **Randomness is not patternlessness**: A truly random string is one with no shorter description. Markets may be random in this sense even when they appear structured to statistical tests.

The logarithm was invented to simplify multiplication. Kolmogorov complexity was invented to measure simplicity itself. Both reveal the same truth: in a world of compounding returns, compression — of ideas, of strategies, of descriptions — is the geometry of survival.

---

## References (to be expanded)

- Kolmogorov, A. N. (1963). "On Tables of Random Numbers." *Sankhyā*.
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference."
- Chaitin, G. J. (1966). "On the Length of Programs for Computing Finite Binary Sequences."
- Rissanen, J. (1978). "Modeling by Shortest Data Description."
- Li, M. & Vitányi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*.
- Hutter, M. (2007). *Universal Artificial Intelligence*.
