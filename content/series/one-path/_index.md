+++
title = "One Path"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = false
in_search_index = false
weight = 1
insert_anchor_links = "left"
# Unpublished until the episodes leave draft: then remove render and in_search_index, and set generate_feeds = true.
render = false
description = "You live one path through time, not the average across all of them. Short essays on ergodicity, volatility drag and the Kelly criterion, with the mathematics proved in Lean."
[extra]
complete = false
header_image = "/images/photos/wilson-cloud-chamber-1912.webp"
header_image_caption = "Tracks of electrons knocked loose by X-rays in C. T. R. Wilson's cloud chamber, published in the Proceedings of the Royal Society, 1912. Public domain, via Wikimedia Commons."
header_image_note = "Each streak is one particle's path, made visible by the droplets it left behind. The chamber never shows you the average particle, only the paths, which is the point of this series."
header_image_alt = "White, wandering, beaded tracks scattered across a black background, some long and thin, some short and clumped"
header_image_uncropped = true
+++

Most of the mistakes I see in how people think about money, risk and companies come from one confusion. The average outcome across many people is treated as if it were the outcome one person should expect. When things add, that works. When things compound, it does not, and almost everything that matters compounds.

These essays explain that idea in short pieces, each with a worked example and a simulation you can play with:

1. **Ergodicity, explained.** Why the average player of a coin game gets rich while almost every player goes broke.
2. **Volatility drag.** Why your average return overstates your wealth, and by roughly how much.

The mathematics behind them is proved in Lean 4, in [lean-ergodicity](https://github.com/unbalancedparentheses/lean-ergodicity): Jensen's inequality for the logarithm, the time average along one trajectory, volatility drag with an explicit error bound, and the Kelly criterion.

The long versions live in [Leptokurtic](/series/leptokurtic/), especially [Finance Is Geometry](/series/leptokurtic/at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/).
