+++
title = "The Rust Effects Debate and Concrete's Case for a Smaller Language"
slug = "rusts-grand-vision-and-concretes-answer"
date = "2026-03-09"
description = "Wuyts is right about effects and ownership. The Hacker News skeptics are right about complexity. Concrete accepts both and says no to refinement types."
[taxonomies]
keywords=["programming-languages", "formal-verification", "rust", "type systems", "lean"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/carceri-gothic-arch.webp"
header_image_caption = "<em>The Gothic Arch</em>, Giovanni Battista Piranesi, 1761"
header_image_alt = "A vast imaginary prison interior with towering stone arches, staircases, and walkways receding into shadow"
+++

Yoshua Wuyts recently wrote about his ["grand vision" for Rust](https://blog.yoshuawuyts.com/a-grand-vision-for-rust/). Three directions: effects, stronger substructural types, and refinement types. The [Hacker News thread](https://news.ycombinator.com/item?id=47256376) split predictably. One camp saw a safer, more principled systems language on the horizon. The other saw Scala, C++, and a language that becomes harder to read than the software it is meant to clarify.

Both camps are seeing something real.

<!-- more -->

## The Diagnosis Is Correct

The strongest part of Wuyts's post is not the specific Rust syntax. It is the diagnosis.

Rust already has a growing collection of "function colors": `async`, `const`, fallibility, generators, and a long tail of properties that low-level software increasingly wants to track. The more of these accumulate, the more the language feels like a pile of special cases rather than a coherent model of effects.

Systems code genuinely needs to express things like:

- this function cannot do I/O
- this function cannot unwind
- this function cannot allocate
- this function cannot call into the host
- this function is deterministic

These are not academic curiosities. They matter for embedded code, kernels, runtimes, critical infrastructure, formal verification, and any codebase where audits are part of the job.

Wuyts is right about all of this. Where I disagree is with the solution.

The fix is not to gradually add more "colors" to functions. The fix is to make effects first-class from the start.

In Concrete, a function is pure unless it declares capabilities explicitly. File I/O says `with(File)`. Allocation says `with(Alloc)`. Network says `with(Network)`. Crossing an unsafe boundary says `with(Unsafe)`.

Once effects are a real part of the type-and-effect system, the language stops treating them as special cases. "Can this function do X?" becomes a question the compiler answers uniformly.

The language gets simpler, not more complicated, when the effect model becomes less ad hoc.

## The Complexity Objection Is Also Correct

The skeptics on Hacker News are right about something important: languages do not become complex only because they have powerful ideas. They become complex because those ideas accumulate, and the interactions multiply.

Effects interact with async. Async interacts with traits. Traits interact with generics. Generics interact with inference. Inference interacts with macros. Macros interact with diagnostics. Every feature defensible in isolation, exhausting in composition.

The comment that resonated most with me was not "I don't want safety." It was closer to: I want to read business logic without feeling that every line is a proof obligation.

That is a serious objection. A language can become "safer" in one sense while becoming harder to reason about in practice.

I take this concern as a design constraint.

If a feature increases the surface area of the language without making ordinary code more legible, it should not ship. This is why Concrete says no to things that mainstream languages keep around for convenience:

- no hidden control flow
- no implicit destruction
- no hidden allocation
- no exceptions
- no closures
- no trait objects
- no operator overloading
- no user-defined effects
- no general attribute system

This is not aesthetic minimalism. It is a bet that stronger guarantees and readability can coexist, but only if the language stays small.

## Effects and Ownership: Yes

Concrete is aligned with Wuyts on two of his three axes.

On effects, the question is not whether they belong in the language. The question is whether they should be modeled uniformly or as an expanding bag of special cases. Rust will eventually need a real abstraction here if it keeps growing in this direction. This is precisely the sort of thing that is easier to get right in a new language than in a mature one with a large installed base.

The important point is not "more effects." One coherent effect model.

On ownership, Rust is affine: values may be used at most once. That rules out use-after-free in safe code. But it still permits forgetting values. Concrete goes further. Ordinary owned values are linear by default: use exactly once.

This is one of Concrete's central bets. If you want to prevent leaks as a static property, "at most once" is not enough. Resources are not implicitly dropped by the compiler. Cleanup is explicit with `destroy` and `defer`. If a linear value is not consumed, the program is rejected.

Stricter than Rust, closer in spirit to Austral.

## Refinement Types: No

The main divergence is refinement types, and this is where I side with the skeptics.

Refinement types are powerful. Pattern types and view types are clever. They can eliminate runtime checks, express partial knowledge, make more borrows legal. All true.

But they threaten to move the language from "the compiler checks resource and effect discipline" to "the compiler expects programmers to encode semantic facts about programs into types." That is a very different world.

Three reasons Concrete does not go there.

First, refinement machinery expands the proof burden dramatically. It is not just another feature. It changes what kinds of facts the type checker is expected to discharge.

Second, it makes code harder to read. Every extra theorem embedded in a type signature competes with the operational meaning of the code. The issue is not that programmers are too stupid for it. The issue is attentional cost.

Third, it cuts against being friendly to machine generation and machine review. Rich refinement systems are precisely where generated code, human review, and proof ergonomics start pulling in different directions.

So:

- explicit effects: yes
- stronger ownership discipline: yes
- broad refinement machinery in the core language: no

Refinement types are not bad. They are expensive, and that expense does not belong in a language whose thesis is legibility plus formal reasoning.

## Smaller, Not Smarter

If you read Wuyts's post and think "this is Rust becoming more academic," Concrete might look at first glance like it goes even further in that direction. Implemented in Lean. Talks about kernels, preservation, soundness, linearity. Uses type-theoretic language on purpose.

But Concrete is not trying to be Rust with a larger menu of advanced features. It is trying to be a smaller language with stricter invariants.

A language becomes unreadable not only when its theory gets deeper, but when its surface grows large enough that ordinary code can be written in too many styles, too many implicit ways.

Concrete buys stronger guarantees by reducing degrees of freedom:

- one explicit effect model
- one explicit ownership model
- no invisible work
- a small kernel
- a grammar simple enough to parse deterministically

If Concrete fails, it will fail for other reasons. Feature accretion is precisely the failure mode the language is designed to prevent.

## The Dividing Line

The real disagreement is not "type theory versus pragmatism."

It is this: should a systems language seek stronger guarantees by becoming more expressive, or by becoming narrower and more explicit?

Rust tries to preserve expressiveness while extending the guarantee surface. That makes sense for a mainstream language with a large ecosystem.

Concrete chooses the other path. If a guarantee requires more implicit machinery, more feature interaction, more inference complexity, or more hidden semantics, I would rather not have the feature at all. If a guarantee can be bought by making the language more explicit, more uniform, and smaller, I am interested.

Systems programming needs a more principled story for effects and stronger resource guarantees. The skeptics are also right that language complexity is itself a risk. Concrete accepts the first point and treats the second as a hard constraint.

If Rust is asking how to become safer without becoming unreadable, my take is that this gets much easier when the language is allowed to say no to more things.

That is the bet.
