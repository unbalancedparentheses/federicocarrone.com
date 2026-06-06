+++
title = "Crashes Without a Cause: Markets as Phase Transitions"
slug = "crashes-without-a-cause-markets-as-phase-transitions"
date = "2026-06-06"
description = "Big market moves often show up with no news to explain them. A hundred-year-old model of magnets shows why. When people copy each other strongly enough, a market can hold two moods at once, and the smallest nudge tips it from one to the other. We build the model from scratch, with pictures, then turn it on markets."
[taxonomies]
keywords=["phase transitions", "Ising model", "herding", "discrete choice", "self-organized criticality", "Bouchaud", "crashes", "fat tails", "excess volatility"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/paintings/church-cotopaxi.webp"
header_image_caption = "<em>Cotopaxi</em>, Frederic Edwin Church, 1862. Detroit Institute of Arts (public domain)."
header_image_alt = "A volcano erupts a dark plume across a smoke-reddened sky, the sun glaring through the haze above a wide valley and a waterfall"
+++

On October 19, 1987, the S&P 500 fell more than 20 percent in a single day. Afterward, economists went looking for the news that did it. They never found it. There was no war, no failed bank, no announcement big enough to move a market that far. The worst day in the history of the American stock market had no obvious cause.

That is not a one-off. When Jean-Philippe Bouchaud and his colleagues went through years of large jumps in individual stocks, they found that most of the big moves line up with no news anyone can point to. Prices move because prices are moving. The market is doing it to itself.

Standard finance has no room for this. If prices track fundamentals, a big move needs big news, so the missing news gets filed under "we must have missed it." There is another way to read these events, and it comes from an odd place: the physics of magnets. Before we go near a price, we build that model from scratch. No physics needed.

<!-- more -->

## I. A grid of people who copy their neighbors

Picture a giant checkerboard. In every square sits one person. Each person holds a simple opinion, yes or no, and you can think of it as a color: red for yes, blue for no. That is the whole cast. The board is the famous Ising model, invented in the 1920s to study magnets, where each square was an atom and the opinion was which way the atom pointed.

Two forces act on each person.

The first is **copying**. Everyone looks at their four neighbors, up, down, left, right, and feels a pull to match them. If the people around you are red, you lean red. This is peer pressure, and nothing more.

The second is **noise**. People are not robots. Now and then someone flips for their own private reasons, ignoring the neighbors entirely. We bundle all of that stubborn independence into one number and call it the temperature. Hot means lots of random flipping. Cold means people mostly do what their neighbors do.

So the board has one knob: how strong the copying is compared to the noise. Turn the knob and watch what the whole board does. There are three things it can do, and the picture below shows all three.

![Three square grids of red and blue cells. Left, almost all blue with a few stray red dots. Middle, large irregular red and blue regions of many different sizes mixed together. Right, a fine red and blue speckle with no large regions.](/images/charts/ising-0-lattice.png)

*The same board of neighbor-copying people at three settings. Cold on the left, the critical point in the middle, hot on the right.*

**Cold board, on the left.** Copying wins. Almost everyone agrees. One color floods the whole board, with only a few lonely holdouts. The crowd has locked into a single opinion, and it took no leader and no announcement to make that happen. Local copying did it on its own.

**Hot board, on the right.** Noise wins. Everyone is flipping so much that no agreement can form. The board is a fine static of red and blue, like television snow. Ask "what does the crowd think?" and the honest answer is nothing in particular.

**The middle board.** This is the interesting one, and it sits at one exact setting of the knob that physicists call the **critical point**. Here copying and noise are perfectly balanced, and you get neither flood nor static. Instead you get blobs of agreement at every size. Small patches, medium patches, and a few enormous ones, all at once. This is the setting where the board is most alive and most twitchy, and it is where everything interesting happens.

## II. Why the middle setting is special

Forget magnets for a second and think about water. Cool it and nothing dramatic happens for a long time. Then around zero degrees it does something violent and sudden: it turns to ice. A tiny change in temperature can flip the substance into a completely different state. That kind of regime change is called a **phase transition**. Freezing is the abrupt kind, where the substance snaps cleanly from one state to the other. The critical point is the rarer, knife-edge case, where the system is poised exactly between two states instead of snapping between them.

The Ising board has the same kind of moment. Turn the knob slowly through the critical point and the board stops behaving like a noisy scatter of independent opinions and starts behaving like one collective object. In the ideal infinite model, the shared mood turns on continuously; in a real finite board, the visible change can look abrupt because the whole board has to choose a side. The middle picture above is the board caught at the edge where that choice is most unstable.

Right at that edge, two odd things become true, and both will matter once we get to markets.

First, a tiny push can move the whole crowd. Away from the critical point, nudging one person barely matters, because their neighbors hold them in place. At the edge the board is balanced so finely that one flip can flip a neighbor, then another, and the change races across the whole board. Small cause, huge effect.

Second, big swings need no big trigger. Those large blobs in the middle picture form and break apart on their own, purely from people copying each other. Nothing outside ordered them. The board generates its own large moves.

Those two facts are the whole reason any of this matters for money.

For readers who like an equation, here is the simplest version of the model boiled down to one line. Let $m$ be how lopsided the crowd is overall, from $-1$ (all blue) to $+1$ (all red). Let $J$ be the strength of copying, $h$ a thumb on the scale pushing one way, and $T$ the temperature, with $\beta = 1/T$. Then the average mood settles wherever

$$ m = \tanh\!\big(\beta (J m + h)\big). $$

You do not need to solve it. All it says is that the crowd's mood has to be consistent with itself: the mood everyone reacts to has to be the same mood their reactions produce. The grid pictures keep the local-neighbor version of the story; the later curves use this average-crowd version because it makes the folds and tipping points visible on one page. If equations are not your thing, skip it. The pictures carry the argument.

## III. Why a magnet model fits markets so well

Now the harder question. Why would a toy built for atoms tell us anything about the stock market? This is not a loose metaphor. The model has become a real tool in quantitative finance, and there are a few solid reasons for that.

Start with the obvious one. A magnet is many simple parts pulling on each other, and so is a market: millions of traders, each watching the price and each other. Swap the four neighbors for everyone you can see and the copying force turns into the most ordinary thing in finance. Fear and greed are contagious. People buy because others are buying and sell because others are selling.

Traders are not pure sheep either. They have private information, private models, and their own reasons to bet against the crowd, and all of that independence is the noise. So a market already comes with both forces the board needs, and nothing has to be bolted on.

The deepest reason is stranger, and physicists call it universality. Near a critical point, systems that look nothing alike up close end up behaving the same way at large scale. Here is the classic example. A magnet losing its magnetism as it heats up, and a liquid boiling into gas, are about as different as two things can be. Yet measured near their critical points, both follow the very same curve, with the very same numbers, and you cannot tell them apart from the shape alone. The small details simply stop mattering. If that is true of markets as well, then you do not need a correct theory of human psychology to say something useful about a market near its tipping point. You only need a big crowd of people who copy each other and sometimes do not, and the crowd supplies the rest.

The last reason is the one that should win over a skeptic. A model is only worth something if it matches reality, and this one reproduces the facts the bell curve gets wrong: fat tails, long calm spells broken by bursts of violent volatility, bubbles, crashes, and prices that swing far more than the news can justify. The rest of this post walks through those facts, and each one comes straight out of the same simple board.

## IV. From a board to a market

Here is the same board with finance labels. The math does not change, only the words.

- Each person is a trader. Red means bullish, betting up. Blue means bearish, betting down.
- The lopsidedness of the crowd, $m$, is now net demand. More red than blue means more buyers than sellers, which pushes the price up.
- The copying strength $J$ is herding. How much traders move with the crowd.
- The thumb on the scale $h$ is real news and fundamentals.
- The temperature is the amount of independent, against-the-grain trading that pulls people off the herd.

With that dictionary, the question from the magnet board becomes a question about markets. Can copying alone, with no news, produce a strong, one-sided mood? We already saw the answer on the cold board. Yes. And we saw on the middle board that when the market sits near its tipping point, small news can move it enormously, and large swings can form with no trigger at all. Those are not bugs in the model; they are its headline features.

## V. Two moods at once

Turn the copying up past the tipping point and something new appears that has no equivalent in calm markets. For the same piece of news, the market can hold two different moods.

The picture below plots the crowd's mood against the news, in the calm case and the herding case.

![Two plots of crowd mood against news. Left, a single smooth S-shaped curve rising from pessimism to optimism. Right, the curve folds back on itself into a sideways S, with a top branch, a bottom branch, and a dashed middle branch connecting them.](/images/charts/ising-1-tipping.png)

*With weak herding (left) there is exactly one mood for each level of news. With strong herding (right) the curve folds over. For the same news the market can sit on the optimistic top branch or the pessimistic bottom branch. The dashed middle is a knife-edge it can never rest on.*

On the left, weak herding, life is simple. Better news, slightly more bullish. Worse news, slightly more bearish. One mood per headline. This is the orderly world standard finance assumes, and in this regime that world is correct.

On the right, strong herding, the curve folds back on itself. Over a whole range of news, there are two stable moods the market could be in, optimistic or pessimistic, with an unstable mood in between that it tips away from. The remarkable part is that none of the news has to be dramatic to create this. The herding did it. Once a crowd copies strongly enough, holding two possible moods is baked into the structure of the crowd, not into the information.

## VI. Why regimes jump instead of slide

That fold has a famous side effect. Where the market sits depends not only on today's news but on the path it took to get there. Physicists call this hysteresis. You already know it from a light switch: it clicks on and off at slightly different pressures, so it tends to stay where it is until you push hard enough.

![A loop. As news improves, the market climbs a lower path and then jumps up sharply. As news worsens, it follows an upper path and then drops sharply. The rising and falling paths do not coincide, enclosing a loop, and both transitions are sudden vertical jumps.](/images/charts/ising-2-hysteresis.png)

*The same small piece of news leaves you in a different market depending on which branch you are riding, and the switch between branches is a jump, not a slide. The crash here is set off by a change in news no bigger than dozens before it that did nothing.*

Start pessimistic and let the news slowly improve. The market grinds up the lower branch, reluctant, and it keeps grinding even past the point where a brighter mood becomes possible, because it is sitting in a stable state and small steps cannot dislodge it. Then the lower branch simply ends. There is nowhere left to stand, and the market jumps up to the optimistic branch. A boom.

Now run it backward. From the optimistic mood, let the news drift down. The market eases along the top branch, comfortable, until that branch runs out and it drops, all at once, to the pessimistic branch. A crash.

This is what the 1987 detectives were missing. The crash did not need a cause its own size. The market had been walking a branch that was quietly about to end, and the last small step had nothing beneath it. The cause was the shape of the ground, not the size of the trigger. The model itself is symmetric, so it can produce jumps in both directions; real markets add leverage, liquidity stress, and forced selling, which is why the downward jump is usually the one people remember.

## VII. Why prices move more than the news

The most important setting is the tipping point itself, the same critical point from the magnet board. As the market approaches it, its sensitivity to news runs off toward infinity. A vanishingly small headline moves the whole mood by a lot.

![Two curves plotted against the amount of noise. One curve, the strength of the shared mood, rises smoothly from zero as noise falls below the critical level. The other curve, the market's sensitivity to news, is flat and low everywhere except for a tall narrow spike right at the critical point.](/images/charts/ising-3-criticality.png)

*A shared mood appears once independent trading drops below the critical level, and the market's sensitivity to news spikes right at the edge. Tiny shocks turn into big moves exactly where the crowd is balanced between its two moods.*

Economists since Robert Shiller have had a name for this: excess volatility. Prices move far more than any honest measure of fundamentals can justify, and for decades that has been treated as a puzzle. In this picture there is no puzzle. A market sitting near its tipping point is supposed to overreact, because near the edge the size of the move compared to the size of the news blows up.

So why would a market park itself at this twitchy edge instead of somewhere calm and safe? This is the idea of self-organized criticality, which the next post in this series takes apart on its own. The proposed story is that nothing tunes the market to the edge from outside, it drifts there on its own: competition wears down the independent judgment that keeps traders apart, and the hunt for an edge makes everyone watch everyone else, which turns the copying up and the independence down. That is a plausible mechanism rather than a measured law, so treat it as the hypothesis it is. What has been measured is the symptom. Treating trades as a chain reaction where each trade can set off others, Bouchaud's group found that the share of trading driven by other trades, rather than by outside information, sits close to the level where the chain reaction would run away, and stays there across samples from 1998 to 2011. As a matter of measurement, markets often operate near that edge.

## VIII. Fat tails, made from the inside

Run the model as a real crowd of traders instead of a single average, keep it near the edge, and feed it nothing but small, slow nudges. The result looks a lot like a real market.

![Two panels. Left, a wiggly line showing market sentiment over time. It sits in one mood for long stretches, then flips suddenly to the other, while a faint line showing the news only wiggles gently. Right, a histogram of the day-to-day moves on a logarithmic scale, with the real moves sitting well above a smooth bell curve out at the extreme ends.](/images/charts/ising-4-simulation.png)

*A simulated crowd of traders copying each other near the edge (left), and the spread of its daily moves (right). The big swings come from inside, with no big news to blame, and the extreme moves are far more common than a bell curve would ever allow.*

This is the part I care about most. Fat tails are not an exotic add-on or a flaw in the data. A crowd of ordinary people copying their neighbors, with nothing fat-tailed going in anywhere, manufactures fat tails on its own. The leptokurtic, heavy shape of real market returns is simply what a near-critical crowd looks like from the outside.

## IX. Why the calm is the dangerous part

There is one more twist, and it is the most useful one for anyone with money on the line. A system heading toward a tipping point gives off warning signs, but they are not the ones you would guess. The danger does not show up as drama and rising volatility. It often hides inside the calm.

The reason is simple. Far from the edge, poke the system and it springs back quickly, because the crowd's pull holds everyone in place. Close to the edge, that pull weakens, so after a poke the system drifts back slowly, if at all. Watch the wandering and two things give it away. The system recovers more and more sluggishly, so each moment looks a lot like the one before it, which statisticians measure as rising autocorrelation. And it strays further from where it usually sits, which shows up as rising variance. Slower recovery and wider swings, arriving together, are the fingerprint of a system nearing a transition. The name for it is critical slowing down.

![Two panels. Left, two wandering lines: a calm one with small fast wiggles, and a near-critical one with slow wide excursions. Right, two curves climbing as the system approaches its tipping point, one for the variance of the mood and one for its one-step autocorrelation.](/images/charts/ising-5-warning.png)

*The same model walked toward its tipping point. Far from the edge (left, blue) the mood makes small, quick wiggles and snaps back. Near the edge (left, red) it makes slow, wide excursions. Measured across the approach (right), both the variance and the one-step autocorrelation of the mood climb as the system nears the critical point.*

This did not start as a market idea. It comes from ecology. Marten Scheffer and his colleagues showed that shallow lakes can flip, often suddenly, from clear water to a green, algae-choked state, and that the flip is announced in advance by exactly this signature: the lake recovers more slowly from disturbances, and its measurements grow more autocorrelated and more variable in the run-up. The same warning signs turn up across systems that have nothing else in common. Regional climate shifts. Collapses of fish and wildlife populations. Even transitions in the body, like the onset of an asthma attack or an epileptic seizure, where the signal shows up in breathing or in brain activity before the event. Different machinery, same statistical tell, which is the universality from earlier doing its work again.

People have gone looking for the same fingerprint before market crashes, and it is sometimes there: correlations across stocks rising, prices mean-reverting more slowly, swings widening during the quiet stretch before the break. This is the measurable, falsifiable cousin of Sornette's bubble signatures and Bouchaud's self-organized criticality. It is also why a market where everyone agrees and nothing much seems to move can be the most dangerous one of all.

It explains a paradox traders know in their bones, and that Hyman Minsky put in one line decades ago: stability is destabilizing. A long calm makes people lever up and reach for risk precisely because it feels safe, and that quiet build-up of leverage is what carries the market toward the edge. The calm does not just come before the storm. It helps build it.

One warning, though. Do not oversell this. The signals are noisy, they cry wolf, and they are often only clean once you already know the crash happened. Measuring how close a market sits to its tipping point is exactly the kind of unstable, tail-sensitive estimate that should make you nervous. Treat critical slowing down as a yellow light, not a clock. It tells you the ground is getting soft, not the hour it will give way.

## X. What this is worth, and what it is not

A model of magnets is not a trading signal. Here is what it actually gives you.

It takes the embarrassment out of the missing news. You stop hunting for a hidden cause behind every large move, because some large moves genuinely come from inside the crowd, and forcing a story onto them just dresses up noise.

It moves your attention from the shock to the setting. The useful question is not "how big is the news," it is "how close is the market to a tipping point." A few signs say the crowd is near the edge: correlations rising, opinions bunching together, fewer genuine skeptics left, liquidity thinning. Those tell you more about danger than the headlines do. When everyone is watching everyone else, the market is primed to lurch, and the trigger barely matters.

Booms and crashes end up under one roof too. They are the same fold crossed in opposite directions, which is why one builds slowly and the other happens fast.

The model also carries a built-in humility, and the rest of this series leans on it. To use the model you would have to measure how close the market is to its tipping point, and that number is exactly the kind of unstable, tail-sensitive quantity that Nassim Taleb has spent a career warning against trusting. Knowing that crashes are phase transitions does not hand you the date of the next one. It tells you what kind of ground you are standing on, and that it can give way without a push. That alone is reason enough to carry insurance you do not think you need, and to treat a market where everyone agrees as far more fragile than one where people are still arguing.

## Further reading

On big moves arriving without news:

- Cutler, D. M., Poterba, J. M., and Summers, L. H. (1989). [*What Moves Stock Prices?*](https://www.nber.org/papers/w2538). Journal of Portfolio Management, 15(3).
- Joulin, A., Lefèvre, A., Grunberg, D., and Bouchaud, J.-P. (2008). [*Stock Price Jumps: News and Volume Play a Minor Role*](https://arxiv.org/abs/0803.1769). arXiv:0803.1769.

On excess volatility:

- Shiller, R. J. (1981). [*Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends?*](https://www.aeaweb.org/aer/top20/71.3.421-436.pdf). American Economic Review, 71(3).

On the Ising and discrete-choice models of herding:

- Brock, W. A., and Durlauf, S. N. (2001). [*Discrete Choice with Social Interactions*](https://doi.org/10.1111/1467-937X.00168). Review of Economic Studies, 68(2).
- Kirman, A. (1993). [*Ants, Rationality, and Recruitment*](https://doi.org/10.2307/2118337). Quarterly Journal of Economics, 108(1).

On crashes, criticality, and reflexivity:

- Johansen, A., Ledoit, O., and Sornette, D. (2000). [*Crashes as Critical Points*](https://arxiv.org/abs/cond-mat/9810071). International Journal of Theoretical and Applied Finance, 3(2).
- Hardiman, S. J., Bercot, N., and Bouchaud, J.-P. (2013). [*Critical Reflexivity in Financial Markets: a Hawkes Process Analysis*](https://arxiv.org/abs/1302.1405). European Physical Journal B, 86.
- Bouchaud, J.-P. (2024). [*The Self-Organized Criticality Paradigm in Economics and Finance*](https://arxiv.org/abs/2407.10284). arXiv:2407.10284.

On early-warning signals and critical slowing down:

- Scheffer, M., Bascompte, J., Brock, W. A., et al. (2009). [*Early-warning Signals for Critical Transitions*](https://doi.org/10.1038/nature08227). Nature, 461.

On phase transitions and universality, for the curious:

- Sethna, J. P. (2006). [*Statistical Mechanics: Entropy, Order Parameters, and Complexity*](https://sethna.lab.cornell.edu/StatMech/). Oxford University Press (freely available online).
