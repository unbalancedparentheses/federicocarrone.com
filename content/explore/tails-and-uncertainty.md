+++
title = "Tails and Uncertainty"
weight = 3
description = "What you can and cannot know from data: recognizing power-law tails, when sample averaging stops converging, time versus ensemble averages and ergodicity, the Hill tail-index estimator, critical slowing down, and faster-than-exponential LPPLS bubble shape."
[extra]
meta_description = "Interactive simulations of fat tails and ergodicity: power laws, averages that never converge, time vs ensemble averages, the Hill estimator, LPPLS."
demos = [
  "power-law|Recognizing a fat tail",
  "sampling|When averaging stops working",
  "ergodicity|Time versus ensemble averages",
  "volatility-drag|Volatility drag",
  "kelly-growth|The Kelly criterion",
  "insurance|Insurance as a win-win",
  "tail-estimator|Estimating the tail index",
  "slowing|Critical slowing down",
  "lppls|Faster-than-exponential shape",
]
+++

Nine simulations about the limits of inference. The first six show what fat
tails and compounding do to the ordinary tools: the average, the sample, the
expectation, the growth rate, the size of a bet and the price of insurance. The last three are attempts to detect something before it happens, and each comes
with a specific reason the detection is harder than it looks.

Two warnings that apply to this page in particular. The tail estimator generates
its own synthetic samples and does not accept your data. The last demo draws a
faster-than-exponential curve from parameters you set and does not fit market
prices. Neither is a detector, and the second is easy to mistake for one.

## Recognizing a fat tail {#power-law}

**How would you know a distribution is fat-tailed by looking at it?**

{{ fixed_point_sim(name="power-law", caption="On log-log axes, a power law is a straight line. Thin-tailed distributions bend downward because their large events vanish much faster.") }}

*Try this.* Switch between the two and watch the right-hand end. Straightness on
log-log axes is the signature; the downward bend is a thin tail running out of
large events.

*Assumptions and limits.* Straight on log-log is suggestive, not conclusive.
Lognormals look straight over a range, and the tail is exactly where you have
fewest observations, so the eye is being asked to judge the noisiest part.

[Essay: Power Laws, Extremistan, and Non-Ergodicity](/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## When averaging stops working {#sampling}

**How many observations does it take before the mean means something?**

{{ fixed_point_sim(name="sampling", caption="The Gaussian running mean settles. The Pareto running mean keeps being rewritten by new extremes.") }}

*Try this.* Run both far enough that the Gaussian mean is visibly flat. The
Pareto mean will still be jumping — and each jump is a single new observation
rewriting the entire history.

*Assumptions and limits.* With a tail index below two the variance is infinite
and the sample mean has no fixed target to converge to. That is a property of
the generator here; establishing it for real data is the hard problem the next
demo is about.

[Essay: Power Laws, Extremistan, and Non-Ergodicity](/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## Time versus ensemble averages {#ergodicity}

**Is the average outcome the outcome you should expect?**

{{ fixed_point_sim(name="ergodicity", caption="The ensemble mean can rise while the median lived path stagnates. Time averages and ensemble averages are different objects.") }}

*Try this.* Watch the two lines separate. The ensemble mean climbs on the
strength of a few paths, while the path a typical participant actually lives
goes nowhere. Both numbers are correct; they answer different questions.

*Assumptions and limits.* A specific multiplicative process with no ruin
barrier. The gap between time and ensemble averages is a property of
multiplicative dynamics, not a universal fact about averages.

[Essay: Power Laws, Extremistan, and Non-Ergodicity](/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## Volatility drag {#volatility-drag}

**Why does an investment that averages 10% a year compound at less?**

{{ fixed_point_sim(name="volatility-drag", caption="Four hundred investors with the same average return. Raise the volatility and watch the median investor fall below the average compounded, close to what μ − σ²/2 predicts.") }}

*Try this.* Leave the average return at 10% and move the volatility from 0% to 40%. At 0% every path is the red line. At 20% the median investor compounds near 8%, at 40% near 2%. The average return never changed.

*Assumptions and limits.* Yearly returns are drawn from a normal distribution and floored at −95%, independently each year. Real returns have fat tails and skew, which move the drag away from σ²/2 in both directions; the essay checks the formula against forty real currencies.

[Essay: Volatility Drag](/series/one-path/volatility-drag/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## The Kelly criterion {#kelly-growth}

**How much of your wealth should you bet when the odds are in your favour?**

{{ fixed_point_sim(name="kelly-growth", caption="Growth per round against the fraction bet on the 1.5 / 0.6 coin. The curve peaks at 25%, crosses zero at exactly 50%, and is deeply negative at 100%.") }}

*Try this.* Start at 25% and count the players ahead after a hundred rounds. Move to 50%: the growth rate is exactly zero, and the paths spread wide with nothing to show for it. At 100%, almost every player ends far below where they started, on a bet with positive expected value.

*Assumptions and limits.* One known coin, fair tosses, independent rounds, and no other income. Kelly is optimal only when you know the odds; with an estimated edge, betting a fraction of Kelly is safer than betting more.

[Essay: The Kelly Criterion](/series/one-path/kelly-criterion/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## Insurance as a win-win {#insurance}

**Can a contract that one side loses on average make both sides richer?**

{{ fixed_point_sim(name="insurance", caption="Change in growth rate for the owner and the insurer as the fee varies. The green band is the set of fees that make both grow faster. It widens as the insurer gets richer and closes when the insurer is poorer than about three quarters of the owner.") }}

*Try this.* Start with the insurer at 10. Every fee in the green band is above the expected loss of 0.5, so the insurer profits on average, and the owner still grows faster. Raise the insurer's wealth and the band slides toward 0.5. Lower it below about 1.5 and the band disappears.

*Assumptions and limits.* One owner with wealth 2 facing a loss of 1 with probability one half, one insurer, one policy, one period. Real insurers pool many independent policies, which only widens the band.

[Essay: Why Insurance Makes Both Sides Richer](/series/one-path/insurance/) · [Source](https://federicocarrone.com/js/fixed-point-sims.js)

## Estimating the tail index {#tail-estimator}

**How precisely can you pin down how fat a tail is?**

{{ tail_estimator() }}

*Try this.* Move the threshold across its whole range and watch the estimate
move with it. There is no threshold at which the answer stops depending on the
threshold — that is the finding, not a flaw in the demo.

*Assumptions and limits.* **This generates 500 synthetic Pareto draws with a
known tail index; it does not read data you supply.** The Hill estimator assumes
the tail is exactly Pareto above the cutoff, and trades bias against variance:
a low threshold contaminates the estimate with the body, a high one leaves too
few points. Here the true answer is known, which is the one luxury real data
never gives you.

[Essay: The Limits of Knowing](/series/edge-of-chaos/the-limits-of-knowing/) · [Source](https://federicocarrone.com/js/tail-estimator.js)

## Critical slowing down {#slowing}

**Does a system warn you before it tips?**

{{ slowing() }}

*Try this.* Flatten the valley in stages. The disturbances are unchanged
throughout; what changes is how long recovery takes, how far the state wanders,
and how strongly each moment resembles the last.

*Assumptions and limits.* Critical slowing down is a real signature of
approaching a bifurcation, and a weak detector in practice. It also appears
without any transition following, it needs long clean records to measure, and a
system can tip from a shock large enough not to care how stable the valley was.

[Essay: Why the Calm Is Dangerous](/series/edge-of-chaos/why-the-calm-is-dangerous/) · [Source](https://federicocarrone.com/js/slowing.js)

## Faster-than-exponential shape {#lppls}

**What does a bubble look like, and is the shape enough to act on?**

{{ lppls() }}

*Try this.* Raise the feedback exponent until growth outpaces exponential, then
watch the oscillations compress toward the critical time. Now move the critical
time itself: the curve accommodates almost any value you choose, which is the
weakness of the whole approach.

*Assumptions and limits.* **This draws a curve from parameters you set. It does
not fit market data.** In the words of the source file: the critical-time marker
is a fragile model parameter, not a claim that real crashes can be timed from
the curve. Fitted on real prices, LPPLS critical times are notoriously unstable
across windows — refits move the predicted date, and a moving prediction is not
a prediction.

[Essay: Faster Than Exponential](/series/edge-of-chaos/faster-than-exponential-can-you-see-a-crash-coming/) · [Source](https://federicocarrone.com/js/lppls.js)
