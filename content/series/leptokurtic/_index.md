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
complete = false
header_image = "/images/photos/rogue-wave-biscay.webp"
header_image_caption = "A merchant ship labouring in heavy seas as a huge wave looms ahead, Bay of Biscay, c. 1940. Photo: NOAA, public domain, via Wikimedia Commons."
header_image_note = "For decades, ocean models built on the normal distribution said waves this size almost never happen, and sailors kept meeting them. Fat tails in finance are the same story: the extreme event is rarer than the ordinary one but far more common than the bell curve allows."
header_image_alt = "A black-and-white photograph taken from the deck of a tanker as a towering dark wall of water rises across the horizon ahead of its bow"
+++

Black Monday should not have happened. Under the Gaussian model finance was built on, a twenty-something-sigma day is closer to never than to once-per-universe. It happened anyway. So did 2008, the 2010 flash crash, March 2020, and a long catalogue of others the textbook curve insists do not exist.

The textbook is wrong. Returns are leptokurtic (fat-tailed), and the rare events the normal distribution wants to round to zero are where most long-run wealth is actually made or destroyed. The series builds the empirical case first, then closes with the geometry that ties it together.

1. **Twenty centuries of data.** Forex, gold, silver, debt, and GDP from 240 countries, assembled back to 1 CE. Fat tails are universal. Pegged currencies are the worst place to be. Every currency eventually loses to gold.
2. **Detecting crashes.** A Rust and Python toolkit running fifteen methods (LPPLS, DFA, Hill, GSADF, momentum, others) against 96 historical drawdowns, scored with honest precision and recall. The methods that survive transfer to revenue and profit data, which is where this turns practical.
3. **The tail-hedge debate.** Spitznagel and AQR are arguing past each other. With seventeen years of real SPY options data, deep out-of-the-money puts beat the index. An externally funded overlay wins by the widest margin. Macro signals are useless for timing.
4. **Jensen's inequality.** Logarithms, Kelly, ergodicity, and tail risk are all the same piece of geometry. Wealth compounds multiplicatively. The log is concave. Variability has a cost you can write down.

Mandelbrot, Taleb, Spitznagel, and Bouchaud are circling the same observation from different sides. The point of the series is to put receipts under it: fat tails are not a footnote on finance, they are most of what finance actually is.
