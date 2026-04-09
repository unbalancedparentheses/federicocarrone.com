+++
title = "Concrete"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "Concrete is a systems programming language designed for safe and predictable code, with semantics defined by a small core calculus formalized and proven sound in Lean. It combines linear types, static capability tracking, and region-scoped borrowing."
[extra]
complete = false
core_problem = "Systems languages can enforce safety while still hiding too much of what code actually does. Allocation, authority, cleanup, and trust boundaries often remain scattered across implementation details, conventions, and tooling."
existing_failures = "Mainstream languages usually solve this by adding more machinery or by relying on ecosystem norms. That helps in some dimensions and hurts in others: more hidden behavior, more feature interaction, and less compiler-legible structure."
our_approach = "Concrete takes the opposite path: a smaller language with explicit capabilities, linear ownership, visible cleanup, and a compiler designed to expose semantic facts directly enough for auditing, proof, and automated improvement."
+++

Concrete is a series about a systems language designed so the compiler can say more than pass or fail.

If you are new to the series, start with [Why Concrete Exists](/series/concrete/the-concrete-programming-language-systems-programming-for-formal-reasoning/). If you want the most practical demonstration first, read [When the Compiler Is the Oracle](/series/concrete/when-the-compiler-is-the-oracle/). If you want the living reference material, use [Concrete Spec](/series/concrete/spec/).

Suggested reading order:

1. [Why Concrete Exists](/series/concrete/the-concrete-programming-language-systems-programming-for-formal-reasoning/)
2. [The Rust Effects Debate and Concrete's Case for a Smaller Language](/series/concrete/rusts-grand-vision-and-concretes-answer/)
3. [The AI Training Data Trap for Programming Languages Has an Exit](/series/concrete/the-ai-training-data-trap-for-programming-languages-has-an-exit/)
4. [Can I prove Concrete programs in Lean?](/series/concrete/proving-systems-code-in-lean/)
5. [When the Compiler Is the Oracle](/series/concrete/when-the-compiler-is-the-oracle/)
6. [What Concrete Makes Worse](/series/concrete/what-concrete-makes-worse/)
7. [A Fact-Producing Compiler](/series/concrete/a-fact-producing-compiler/)
