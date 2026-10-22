+++
title = "Concrete"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "Concrete is a systems language built so the compiler can say more than pass or fail. Linear types, explicit capabilities, visible cleanup, source contracts, and Lean-checked proof evidence turn hidden program behavior into facts the compiler can expose."
[extra]
meta_description = "Concrete is a systems programming language whose compiler reports facts, not just pass or fail: linear types, capabilities, contracts, Lean proofs."
complete = false
core_problem = "Systems languages can enforce safety while still hiding too much of what code actually does. Allocation, authority, cleanup, and trust boundaries often remain scattered across implementation details, conventions, and tooling."
existing_failures = "Mainstream languages usually solve this by adding more machinery or by relying on ecosystem norms. That helps in some dimensions and hurts in others: more hidden behavior, more feature interaction, and less compiler-legible structure."
our_approach = "Concrete takes the opposite path: a smaller language with explicit capabilities, linear ownership, visible cleanup, and a compiler designed to expose semantic facts directly enough for auditing, proof, and automated improvement."
header_image = "/images/photos/hoover-dam-concrete-pour.webp"
header_image_caption = "Placing concrete in a block at the mid-section of Hoover Dam, Black Canyon, Nevada-Arizona, July 1933. Photo: unknown U.S. Bureau of Reclamation photographer, public domain, via Wikimedia Commons (National Archives 293921)."
header_image_note = "Hoover Dam was poured one bounded block at a time, each form sized so the engineers could know how every section would cure and carry load. Concrete the language takes the same approach to code: small, explicit units whose behavior the compiler can state."
header_image_alt = "Workers in hard hats spread wet concrete inside a timber form while an eight-cubic-yard bucket hangs from a cableway above, with the canyon rock wall behind them"
+++

Mainstream systems languages have grown enormous, but the compiler still mostly says one of two things: it compiles, or it does not. Allocation paths, authority, cleanup, lifetimes, trust boundaries: most of what the program actually does sits just outside what the compiler is allowed to tell you.

Concrete is built the other way around. A smaller surface language. Linear types. Region-scoped borrowing. Explicit capabilities. Visible cleanup. Source contracts and Lean-checked evidence. Each constraint is there to make something visible, so the compiler can answer questions other compilers usually leave to code review.

The series is the case for that bet. Eight essays, each attacking it from a different angle:

1. [**Why Concrete exists.**](@/series/concrete/2025-12-26-the-concrete-programming-language-systems-programming-for-formal-reasoning/index.md) What is missing from the languages we already have, and why making one smaller is the move.
2. [**Rust's grand vision, Concrete's answer.**](@/series/concrete/2026-03-09-rusts-grand-vision-and-concretes-answer/index.md) What the Rust effects debate gets right, and where a smaller language ends up with cleaner answers.
3. [**The AI training-data trap.**](@/series/concrete/2026-03-11-ai-wont-save-your-language-unless-you-design-for-it/index.md) Why language ecosystems are getting locked in by the data they leave behind, and how Concrete is designed to escape that.
4. [**Proving Concrete programs in Lean.**](@/series/concrete/2026-03-12-proving-systems-code-in-lean/index.md) The original proof-roadmap entry, now updated with what landed: source contracts, proof status, stale detection, and Lean-checked examples.
5. [**When the compiler is the oracle.**](@/series/concrete/2026-03-20-when-the-compiler-is-the-oracle/index.md) The most direct demonstration in the series: a compiler that answers semantic questions, not just syntactic ones.
6. [**What Concrete makes worse.**](@/series/concrete/2026-03-24-what-concrete-makes-worse/index.md) The honest list of trade-offs. Smaller languages cost something.
7. [**A fact-producing compiler.**](@/series/concrete/2026-04-09-a-fact-producing-compiler/index.md) Where this is going: compilers that emit machine-readable facts about authority, proof evidence, trust, and runtime risk, not just binaries.
8. [**Nutrition labels for trust.**](@/series/concrete/2026-06-13-nutrition-labels-for-trust/index.md) Vitalik Buterin wants software to ship a list of its trust dependencies; this is how a fact-producing compiler already builds the machine-and-math half of that label.

If you want the thesis, start with one. If you want the bet made concrete, jump to five and circle back: the compiler-as-oracle essay is where the whole thing becomes legible at once.
