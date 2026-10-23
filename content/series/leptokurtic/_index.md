+++
title = "Leptokurtic"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 3
insert_anchor_links = "left"
description = "Financial returns have fat tails. Crashes that Gaussian models call impossible happen regularly. This series assembles twenty centuries of financial data, builds a crash-detection toolkit from 17 methods, tests tail hedging with real options data, and then explains the geometric logic tying the whole picture together."
[extra]
subtitle = "Fat tails, convexity, and financial risk"
meta_description = "Fat tails in financial returns: twenty centuries of data, a crash-detection toolkit, a tail hedging backtest on real options, and the geometry behind it."
complete = false
header_image = "/images/photos/galton-board-matemateca.webp"
header_image_caption = "Two Galton boards, before and after a run, in the Matemateca collection of the Institute of Mathematics and Statistics, University of São Paulo, 2017. Exhibit by Estes Objethos Atelier. Photo: Rodrigo Tetsuo Argenton, CC BY-SA 4.0, via Wikimedia Commons."
header_image_note = "Each bead bounces left or right at every pin, each bounce independent of the last, and the sum of those small coin flips piles up into a bell curve. That independence is the assumption finance borrowed and the one markets break: when shocks cluster and feed on each other, the tails grow far fatter than the board allows."
header_image_alt = "Two wooden-framed Galton boards against a black background: on the left the metal beads rest in the reservoir, on the right they have fallen through rows of pins into narrow columns that rise to a bell-shaped peak in the middle"
header_image_uncropped = true
+++

Black Monday should not have happened. Under the Gaussian model finance was built on, a twenty-something-sigma day is closer to never than to once-per-universe. It happened anyway. So did 2008, the 2010 flash crash, March 2020, and a long catalogue of others the textbook curve insists do not exist.

The textbook is wrong. Returns are leptokurtic (fat-tailed), and the rare events the normal distribution wants to round to zero are where most long-run wealth is actually made or destroyed. The series builds the empirical case first, then closes with the geometry that ties it together.

1. **Twenty centuries of data.** Forex, gold, silver, debt, and GDP from 240 countries, assembled back to 1 CE. Fat tails are universal. Pegged currencies are the worst place to be. Every currency eventually loses to gold.
2. **Detecting crashes.** A Rust and Python toolkit running fifteen methods (LPPLS, DFA, Hill, GSADF, momentum, others) against 96 historical drawdowns, scored with honest precision and recall. The methods that survive transfer to revenue and profit data, which is where this turns practical.
3. **The tail-hedge debate.** Spitznagel and AQR are arguing past each other. With seventeen years of real SPY options data, deep out-of-the-money puts beat the index. An externally funded overlay wins by the widest margin. Macro signals are useless for timing.
4. **Jensen's inequality.** Logarithms, Kelly, ergodicity, and tail risk are all the same piece of geometry. Wealth compounds multiplicatively. The log is concave. Variability has a cost you can write down.

Mandelbrot, Taleb, Spitznagel, and Bouchaud are circling the same observation from different sides. The point of the series is to put receipts under it: fat tails are not a footnote on finance, they are most of what finance actually is.
