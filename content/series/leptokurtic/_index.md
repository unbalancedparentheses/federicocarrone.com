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
+++

The market does not behave the way undergraduate statistics says it should. Days with no news big enough to blame can take an index apart. Returns the bell curve calls one-in-a-million happen every decade or two. A century of crashes leaves a residue that does not fit the model anyone is trained on.

That residue is what the word leptokurtic picks out. Fat tails. The events the normal distribution wants to round to zero, but which do most of the actual work in long-run wealth.

The series builds the case in four steps:

1. **Twenty centuries of data.** Forex, gold, silver, debt, and GDP from 240 countries, assembled back to 1 CE. Fat tails are everywhere you look. Pegged currencies are the worst place to be. Every currency eventually loses to gold.
2. **Detecting crashes.** A Rust and Python toolkit running fifteen detection methods (LPPLS, DFA, Hill, GSADF, momentum, and others) against 96 historical drawdowns, with honest precision and recall. The methods that survive transfer to revenue and profit data too.
3. **The tail-hedge debate.** Spitznagel and AQR are arguing past each other. With seventeen years of real SPY options data, deep out-of-the-money puts beat the index. An externally funded overlay wins by the widest margin. Macro timing signals do nothing.
4. **Jensen's inequality.** Logarithms, Kelly, ergodicity, and tail risk all collapse into one piece of geometry: wealth compounds multiplicatively, the log is concave, and variability has a cost you can write down.

Read it backwards if you want the math first and the data second. Either way the point is the same: fat tails are not a footnote on finance. They are most of what finance actually is.
