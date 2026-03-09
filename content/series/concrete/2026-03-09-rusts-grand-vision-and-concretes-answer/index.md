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

Yoshua Wuyts recently wrote about his ["grand vision" for Rust](https://blog.yoshuawuyts.com/a-grand-vision-for-rust/), outlining three directions he thinks the language should pursue: effects, stronger substructural types, and refinement types. The [Hacker News thread](https://news.ycombinator.com/item?id=47256376) that followed split predictably. One camp saw a safer, more principled systems language taking shape. The other saw Scala, C++, and a language that becomes harder to read than the software it is meant to clarify.

Both camps are seeing something real, and I think the tension between them cannot be resolved by continuing to add more features to Rust. That is where [Concrete](https://github.com/lambdaclass/concrete) comes in.

<!-- more -->

## The Diagnosis Is Correct

The strongest part of Wuyts's post is not the specific Rust syntax he proposes. It is the problem he identifies.

Rust already has a growing collection of "function colors": `async`, `const`, fallibility, generators, and many other properties that low-level software wants to track. The more of these pile up, the more the language feels like a collection of special cases rather than a single model of what functions can and cannot do.

Systems code needs to express things like:

- this function cannot do I/O
- this function cannot unwind
- this function cannot allocate
- this function cannot call into the host
- this function is deterministic

These are not academic curiosities. They matter for embedded code, kernels, runtimes, critical infrastructure, formal verification, and any codebase where audits are part of the job.

Wuyts is right about all of this. Where I disagree is with the solution. The fix is not to keep adding more "colors" to functions inside Rust. The fix is to design a language where effects are built in from the start.

To make that more concrete, imagine a low-level function that parses input, allocates a buffer, and writes to a file. In Rust, the relevant properties end up spread across different mechanisms: `async` if it yields, `Result` if it fails, allocator behavior in the implementation, I/O permissions in convention rather than in the type, and possibly more markers later if the language grows in that direction. In Concrete, the same question is stated in one place: this function is pure unless declared otherwise, and if it allocates and writes a file its signature says `with(Alloc, File)`. The point is not the exact syntax. The point is that effect tracking should be one model, not a pile of special cases.

The language gets simpler when the effect model is consistent from the start.

## The Complexity Objection Is Also Correct

The skeptics on Hacker News are right about something important: languages do not become complex just because they have powerful ideas. They become complex because those ideas pile up, and the interactions between them multiply in ways nobody planned for.

Effects interact with async. Async interacts with traits. Traits interact with generics. Generics interact with inference. Inference interacts with macros. Macros interact with diagnostics. Each feature makes sense on its own, but together they can make a language exhausting to read.

The comment that stuck with me was not "I don't want safety." It was something closer to: I want to read business logic without feeling that every line is a proof obligation. That is a real objection, because a language can become "safer" in one technical sense while becoming harder to understand in practice.

I take this concern as a design constraint for Concrete. If a feature makes the language bigger without making ordinary code easier to read, it should not ship. This is why Concrete says no to things that mainstream languages keep around for convenience:

- no hidden control flow
- no implicit destruction
- no hidden allocation
- no exceptions
- no closures
- no trait objects
- no operator overloading
- no user-defined effects
- no general attribute system

This is not minimalism for its own sake. The common pattern behind that list is simple: each item either hides work from the reader, creates more than one way to express the same behavior, or forces the compiler and tooling to reason about more implicit interactions. Concrete is trying to remove those pressures at the language boundary, not manage them after the fact. It is a bet that stronger guarantees and readability can coexist, but only if the language stays small.

## Effects and Ownership: Yes

Concrete agrees with Wuyts on two of his three axes.

On effects, the question is not whether they belong in a systems language. The question is whether they should be designed as one system from the start or grow as a bag of special cases over time. Rust will eventually need a real solution here if it keeps moving in this direction, and this kind of thing is much easier to get right in a new language than in one with a large installed base and a large library ecosystem. What matters is not "more effects" but one effect model that handles all of them.

On ownership, Rust is affine: values can be used at most once. That prevents use-after-free in safe code, but it still allows you to forget about values entirely. Concrete goes further. Owned values are linear by default, meaning they must be used exactly once. If you want to prevent resource leaks at compile time instead of hoping for the best at runtime, "at most once" is not enough. In Concrete, the compiler does not silently drop resources for you. Cleanup is explicit with `destroy` and `defer`, and if a linear value is not consumed, the program does not compile. This is stricter than Rust, and closer in spirit to Austral. It also costs more. Programmers have to write cleanup paths more explicitly, APIs have less room to paper over ownership decisions, and some common patterns become more ceremonial. I think that is an acceptable price, but it is a real price.

## Refinement Types: No

The main disagreement is refinement types, and this is where I side with the skeptics.

Refinement types are powerful. Pattern types and view types are clever. They can remove runtime checks, express partial knowledge, and make more borrows legal. All true. But they push the language from "the compiler checks resource and effect rules" toward "the compiler expects programmers to encode facts about their programs into types." That is a very different kind of language from what Concrete is trying to be.

To be precise, I mean Concrete should not put this machinery in the core language. That is different from saying refinement techniques are useless. They may still belong in external proof tooling, verification-oriented libraries, or generated obligations that sit above the language proper. But they do not belong in the center of a language whose main job is to stay small, explicit, and reviewable.

There are three reasons Concrete does not put them in the core language.

First, refinement types dramatically increase what the type checker has to prove. It is not just another feature. It changes the nature of what the compiler is expected to verify, and that change affects the whole language.

Second, it makes code harder to read. Every constraint embedded in a type signature competes for attention with what the code actually does. The issue is not that programmers cannot handle refinement types. The issue is that attention is limited, and type signatures should help you understand a function, not become puzzles on their own.

Third, it works against one of Concrete's goals: being friendly to machine generation and machine review. Refinement systems are where generated code, human review, and proof tooling start pulling in different directions.

So the breakdown is:

- explicit effects: yes
- stronger ownership: yes
- refinement types in the core language: no

Refinement types are not bad. They are expensive, and I do not think that cost belongs in the core of a language built around the idea that readability and formal reasoning should help each other instead of competing.

## Smaller, Not Smarter

If you read Wuyts's post and think "this is Rust becoming more academic," Concrete might look like it goes even further. It is written in Lean, it talks about kernels and soundness and linearity, and it uses formal language on purpose.

But Concrete is not trying to be Rust with more features. It is trying to be a smaller language with stricter rules. That difference matters. A language becomes hard to read not only when its theory gets deeper, but when there are too many ways to write the same thing, too many implicit behaviors, and too many styles that are all technically valid.

Concrete gets stronger guarantees by taking away options instead of adding them:

- one effect model
- one ownership model
- no invisible work
- a small kernel
- a grammar simple enough to parse with one token of lookahead

If Concrete fails, it will fail for other reasons. Turning into C++ through feature creep is the failure mode the language is built to avoid.

## The Dividing Line

The real disagreement behind this whole debate is not "type theory versus pragmatism." It is more specific than that: should a systems language get stronger guarantees by becoming more expressive, or by becoming narrower and more explicit?

Rust tries to stay expressive while adding more guarantees. That makes sense for a mainstream language with a large ecosystem. Concrete takes the other path. If a guarantee needs more hidden machinery, more feature interactions, or more inference, I would rather skip it. If a guarantee comes from making the language more explicit, more uniform, and smaller, then I want it.

Systems programming needs better tools for tracking effects and managing resources. The skeptics are right that language complexity is a risk too, and that type-system features become counterproductive when they make the language harder to hold in your head. Concrete accepts the first point and treats the second as a hard constraint.

If Rust is asking how to become safer without becoming unreadable, my view is that this gets much easier when the language is willing to say no to more things. Concrete is not trying to out-express Rust. It is trying to out-constrain it. That is the bet behind Concrete.
