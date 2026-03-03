# Bugs To Solve

## Spitznagel Post Review

File: `content/series/leptokurtic/2026-02-26-the-tail-hedge-debate-spitznagel-is-right/index.md`

### 1. Overlay benchmark is inconsistent

- The Spitznagel framing compares `100% SPY + puts on top` against plain `100% SPY` and labels the gap as `excess vs SPY`.
- Later, the article correctly states that the fair benchmark is `SPY + the same external capital source without the puts`.
- This means the article mixes raw overlay outperformance with matched-capital strategy excess.

Affected lines:
- 214
- 239
- 283
- 432

Fix:
- Distinguish between raw outperformance vs plain SPY and true excess vs a matched-capital benchmark.

### 2. 2015 sentence misattributes full-strategy excess to the put sleeve

- The sentence says: `the put allocation gained +6.60% excess`.
- That `+6.60%` is the total strategy's excess over SPY in 2015, not the isolated return contribution of the put sleeve.

Affected line:
- 184

Fix:
- Rewrite it to say the strategy outperformed SPY by `+6.60%` in 2015, without attributing the full amount directly to the put sleeve.

### 3. "Lower bound" claim about Universa is too strong

- The article says the backtest is `a lower bound on the performance of the actual strategy`.
- That is not defensible from the evidence shown. Real implementation could be better or worse.

Affected line:
- 436

Fix:
- Replace `lower bound` with softer wording such as `may understate some implementation advantages`, if kept at all.

### 4. ATM puts described as having the "lowest convexity"

- The article says ATM puts have `the highest theta decay and the lowest convexity`.
- In standard options language, that is not correct as written; near-ATM options generally have the highest gamma.

Affected line:
- 41

Fix:
- Replace with wording like `less efficient tail convexity per dollar of premium` or `worse tail hedge efficiency`.

### 5. Delta is treated as direct probability

- The article says a put with delta `-0.02` has `roughly a 2% chance of ending up profitable`.
- Delta is not literally terminal probability of finishing ITM; at best it is a rough heuristic under specific assumptions.

Affected line:
- 148

Fix:
- Soften to a heuristic statement, e.g. `very roughly corresponds to a very low probability of finishing ITM`.

### 6. 0.5% recommendation overstates variance reduction

- The article says `0.5%` is the sweet spot where variance reduction exceeds variance added by put payoffs.
- But in the calm-period table, the `0.5%` overlay has higher volatility and worse max drawdown than SPY.
- What improved was risk-adjusted return, not plain volatility or drawdown in that subperiod.

Affected lines:
- 158
- 279

Fix:
- Reframe the recommendation around risk-adjusted performance and robustness, not blanket variance reduction.

## Notes

- These are precision and defensibility issues, not a full rejection of the article's core thesis.
- If revisiting this post later, check these before publishing or expanding the series.
