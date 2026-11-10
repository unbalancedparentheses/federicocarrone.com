+++
title = "One Path"
sort_by = "weight"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "You live one path through time, not the average across all of them. Short essays on ergodicity, volatility drag and the Kelly criterion, with the mathematics proved in Lean."
[extra]
meta_description = "You live one path through time, not the average of all of them. Short essays on ergodicity, volatility drag and Kelly, with the math proved in Lean."
subtitle = "Ergodicity, compounding, and survival"
complete = false
header_image = "/images/photos/perseverance-tracks-2022.webp"
header_image_caption = "NASA's Perseverance rover looks back at its own wheel tracks in Jezero Crater, Mars, 17 March 2022. Photo: NASA/JPL-Caltech, public domain."
header_image_note = "The rover has one history, the tracks behind it. No average over the routes it could have taken tells you where it is now, which is the point of this series."
header_image_alt = "Two winding wheel tracks run back across a reddish-brown Martian plain toward low hills, with the rover's deck and mast in the foreground"
header_image_position = "center 55%"
+++

Most of the mistakes I see in how people think about money, risk and companies come from one confusion. The average outcome across many people is treated as if it were the outcome one person should expect. When things add, that works. When things compound, it does not, and almost everything that matters compounds.

These essays explain that idea in short pieces, each with a worked example and a simulation you can play with:

1. **Ergodicity, explained.** Why the average player of a coin game gets rich while almost every player goes broke.
2. **Volatility drag.** Why your average return overstates your wealth, and by roughly how much, checked against forty currencies.
3. **The Kelly criterion.** How much to bet when you have an edge, and why betting twice Kelly earns nothing.
4. **Insurance.** Why a contract that one side loses on average can make both sides grow faster.

The mathematics behind them is proved in Lean 4, in [lean-ergodicity](https://github.com/unbalancedparentheses/lean-ergodicity): Jensen's inequality for the logarithm, the time average along one trajectory, volatility drag with an explicit error bound, and the Kelly criterion.

The long versions live in [Leptokurtic](/series/leptokurtic/), especially [Finance Is Geometry](/series/leptokurtic/at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/).
