+++
title = "The AI Training Data Trap for Programming Languages Has an Exit"
slug = "the-ai-training-data-trap-for-programming-languages-has-an-exit"
date = "2026-03-11"
description = "Edgar Luque is right that AI creates a new barrier for programming languages. He is wrong that the barrier is universal. Languages designed for machine generation and machine verification invert the problem entirely."
[taxonomies]
keywords=["programming-languages", "ai", "llm", "concrete"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/an-iron-forge.webp"
header_image_caption = "<em>An Iron Forge</em>, Joseph Wright of Derby, 1772"
header_image_alt = "A dark workshop illuminated by the glow of molten iron, with a blacksmith and his family gathered around the forge"
+++

Edgar Luque recently wrote about how [AI creates a new adoption barrier for programming languages](https://edgl.dev/blog/ai-language-adoption/). His claim is that AI coding assistants need training data, training data only exists for popular languages, and so new languages get bad AI support, which prevents adoption, which in turn prevents training data from accumulating. A self-reinforcing loop that locks in whatever is already dominant.

He is mostly right, but the argument has a blind spot that I think matters quite a bit.

<!-- more -->

## The Argument Is Correct for Most Languages

If you are building a new general-purpose language that competes with Python, Go, or Rust on roughly the same terms, Luque's analysis is devastating. Your language has fewer libraries, fewer tutorials, fewer Stack Overflow answers, and now on top of all that AI assistants will hallucinate your APIs, suggest wrong idioms, and generate code that looks right but fails to compile. Previous adoption barriers were always solvable by a motivated community writing libraries and documentation, but this one sits outside your control because the training pipelines belong to a handful of companies that will always prioritize languages with the most data.

The circular dependency is real, and for the general case I think Luque is right that it will slow down language adoption significantly.

## The Blind Spot: Languages Built for Machines

Luque's argument treats programming languages as passive consumers of AI support. A language exists, people write code in it, that code becomes training data, and then AI tools either work well with it or they fail. The language itself has no influence over how well machines handle it.

But what if a language is designed so that machines can reason about it *better* than they reason about established languages? What if the training data bottleneck shrinks because the language is simple and explicit enough that an LLM can work from the specification alone, instead of memorizing a million idioms from a million repositories?

There is a deeper reason this matters. Established languages carry enormous amounts of tacit knowledge: idioms, conventions, workarounds, and unwritten patterns that "everyone knows" but that exist only in the collective practice of millions of developers. Python's `for/else`, Go's error handling conventions, Rust's borrow checker workarounds, the subtle difference between when to use `unwrap` and when to propagate with `?` in idiomatic Rust. None of this is fully specified in any document. It lives in the corpus, absorbed through osmosis from millions of files. An LLM needs that massive corpus precisely because it needs to absorb all of this tacit knowledge. As I wrote in [Legibility Kills What It Measures](/series/les-circuits-longs/legibility-kills-what-it-measures/), Michael Polanyi called this the tacit dimension: "we know more than we can tell." Programming languages have their own tacit dimension, and the bigger it is, the more training data you need before an AI can navigate it.

A language that eliminates tacit knowledge by design changes the equation entirely. When everything that matters is in the grammar, the types, and the effect signatures, there is nothing left to absorb through osmosis. The language was built to be fully legible from the start, which means the specification *is* the knowledge, rather than a pale summary of what the real knowledge looks like in practice.

That is exactly the bet behind [Concrete](https://github.com/unbalancedparentheses/concrete2).

## Why Concrete Inverts the Relationship

The edgl.dev post mentions machine-readable language specifications as one potential solution, but Concrete goes much further than a spec document. Every design choice in the language is aimed at minimizing ambiguity and maximizing what a tool can determine just by reading the code:

**LL(1) grammar.** The entire language parses with one token of lookahead, which means there are zero ambiguous constructs and zero context-dependent parsing rules. Any tool, LLMs included, can understand the syntactic structure without memorizing thousands of special cases accumulated over decades of language evolution.

**Explicit control flow.** What you read is what executes. There are no implicit destructors running at scope exit, no exception unwinding through invisible paths, and no operator overloading changing what `+` means depending on the types involved. An LLM reading Concrete can trace the execution path by reading the code top to bottom, while in Python or C++ it would have to guess what invisible behaviors the runtime is inserting at every step.

**Explicit capabilities.** If a function does I/O, allocates memory, or accesses the network, the signature says so directly with `with(IO)`, `with(Alloc)`, and so on. The LLM reads the type and knows the side effects immediately, instead of having to trace through the entire call graph to figure out what a function might do behind the scenes.

**Linear types.** Owned values must be consumed exactly once, and the compiler rejects code that forgets to clean up a resource or uses one after it was moved. This is exactly the class of bug that LLMs tend to miss, because tracking resource lifetimes requires following state across the entire function body. The compiler handles that work instead.

**One way to do things.** There are no closures and lambdas competing for the same job, no exceptions and result types overlapping, and no five different ways to iterate over a collection. Less surface area means less room to pick the wrong idiom, which matters a lot when the code is being generated rather than hand-written.

**Explicit errors.** `Result<T, E>` with `?` propagation, and no invisible exception paths anywhere in the language. The error flow is always visible in the code and in the types.

These features exist because they make the language safer, more predictable, and easier to reason about for humans. The interesting side effect is that the same properties make it dramatically easier for machines to generate correct code. What helps a human auditor read and review code also helps an LLM write it well.

This extends to tooling as well. Luque mentions the Language Server Protocol as a partial workaround for the training data gap, and he is right that LSP helps, but he treats it generically. For a language like Concrete, with an LL(1) grammar and a fully explicit type system, the language server can provide AI tools with richer and more precise information than any LSP implementation for Python or C++ ever could. The simpler the language, the better the tooling, and better tooling closes the training data gap further. A language designed for tooling from the start gives AI assistants structured, complete information about every symbol, every effect, and every type relationship in the program.

## The Real Bottleneck Shifts

Luque frames the bottleneck as the amount of training data that exists for a given language, and that is the right frame for languages where the LLM works primarily by recombining patterns it has seen before. When an LLM generates Python, it is mostly replaying idioms it has encountered across millions of files, and it needs that large corpus to do it well.

A language with explicit control flow, explicit effects, and a grammar that fits in a few pages changes the game entirely. It demands less memorization and more reasoning from the model. LLMs are improving at reasoning faster than they are improving at memorizing idioms, and chain-of-thought, tool use, and long-context models all push further in that direction.

So the bottleneck moves from "how much code exists in this language" to "how well does the language design match what machines are actually good at." An explicit, unambiguous, small language gives the LLM less to memorize and more to derive from first principles. Competing on corpus size is one game, and it is a game new languages will always lose. Competing on how naturally the language maps to the machine's reasoning strengths is a different game entirely, and one where a new language can actually win.

Luque also proposes synthetic training data as a workaround, generating large amounts of idiomatic code from grammars, but then rightly notes that synthetic code is "not the same as real-world code." For Python, that objection sticks because there are ten valid ways to write the same thing and synthetic samples will teach the wrong idioms half the time. For Concrete, the objection dissolves. When there is one way to do things, one error model, and one effect system, synthetic code samples look almost identical to real code. The gap between "generated from the grammar" and "written by a programmer" shrinks dramatically when the language leaves little room for stylistic variation.

## The Compiler as Safety Net

The LLM will get things wrong, that is a given. The real question is what happens next.

In Python or JavaScript, wrong code runs silently. The LLM generates a function that forgets to close a file handle, or swallows an exception, or mutates shared state in a way that only breaks under concurrency, and the code passes whatever tests exist and ships. The bug shows up in production.

In Concrete, the compiler rejects the mistake immediately. Forgot to consume a linear value? Compile error. Called a function that does I/O inside a pure context? Compile error. Used a value after it was moved? Compile error. The error messages point straight at the problem because the language tracks these properties in the type system, and they tell the LLM exactly what to fix.

This changes the economics of generated code entirely. What matters in practice is how quickly the LLM can correct itself when the compiler tells it exactly what went wrong, and a language with precise and informative error messages turns the LLM into a generate-check-fix loop that converges fast. A language with silent failures and vague runtime errors just lets mistakes through.

## Verifiability Is the Next Frontier

As AI generates more and more code, verifying that code becomes the central problem of the industry. Today, most generated code is checked by tests and human review, but tests only cover the cases someone thought to write and human review scales poorly. Both are incomplete, and both will fall further behind as the volume of generated code grows.

Formal verification solves this at a deeper level. If a compiler can prove that code satisfies its specification, it makes no difference whether a human or a machine wrote it. The proof is the proof, regardless of authorship.

I think tools like Lean 4 and languages built around formal reasoning are going to become dramatically more important in the next decade, something like 100x more important than they are today. The volume of machine-generated code is going to explode, manual review will fail to keep up, and mechanical verification is the only approach that scales with the volume. The demand for verifiable software will grow in direct proportion to how much code machines produce.

Concrete is written in Lean 4 and its core calculus is formalized and proven sound. This is infrastructure for a future where most code is machine-generated and mechanical verification is the only reliable way to know that what ships is correct.

## The General Case and the Exception

Luque is right about the general case. Most new languages will struggle against the AI training data feedback loop, and a language that competes with Python on convenience or with Rust on ecosystem will lose because incumbents have better AI support and that advantage compounds over time.

But the barrier breaks down for languages built specifically for machine generation and machine verification. These languages need a grammar simple enough that the LLM reasons about structure instead of memorizing patterns, a type system strict enough that the compiler catches what the LLM misses, and a formal foundation strong enough that correctness can be proven mechanically rather than tested manually.

Luque suggests that new languages can survive by retreating to niches where AI matters less, like embedded systems or formal verification. Concrete takes the opposite position. The goal is to target a world where AI matters *more*, where most code is machine-generated, and to design the language so it works *with* that reality instead of hiding from it. That is an offensive move into the center of where software is going, not a defensive retreat into a corner where AI hasn't arrived yet.

The AI adoption barrier is real, and for most new languages it is a wall. But for languages designed so that machines can write them, read them, and verify them, it is a door. Concrete is built to walk through it.
