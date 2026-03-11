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
header_image_alt = "A dark workshop illuminated by the glow of red-hot iron being forged, with a blacksmith and his family gathered around the anvil"
+++

Edgar Luque recently wrote about how [AI creates a new adoption barrier for programming languages](https://edgl.dev/blog/ai-language-adoption/). His claim is that AI coding assistants need training data, training data only exists for popular languages, and so new languages get bad AI support, which prevents adoption, which in turn prevents training data from accumulating. A self-reinforcing loop that locks in whatever is already dominant.

I think he is mostly right. But there is a blind spot in the argument, and I have been thinking about it since I read his post.

<!-- more -->

## The Argument Is Correct for Most Languages

If you are building a new general-purpose language that competes with Python, Go, or Rust on roughly the same terms, Luque's analysis is devastating. Your language has fewer libraries, fewer tutorials, fewer Stack Overflow answers, and now on top of all that the AI assistant your users rely on every day will hallucinate APIs, suggest wrong idioms, and generate code that looks right but fails to compile.

What makes this different from previous adoption barriers is control. A motivated community could always write the missing libraries and documentation. But the AI training pipelines belong to a handful of companies, and those companies will always prioritize the languages where the most data already exists. You cannot community-effort your way out of that.

The circular dependency is real, and for the general case I think Luque is right that it will slow down language adoption significantly.

## The Blind Spot: Languages Built for Machines

The part that has been stuck in my head is an assumption that runs through Luque's entire argument: that languages are passive consumers of AI support. A language exists, people write code in it, that code becomes training data, and then AI tools either work well with it or they fail. The language itself has no say.

But what if a language is designed so that machines can reason about it *better* than they reason about established languages? What if the training data bottleneck shrinks because the language is simple and explicit enough that an LLM can work from the specification alone, instead of needing to absorb a million idioms from a million repositories?

I think there is something deeper going on here. Established languages carry enormous amounts of tacit knowledge: idioms, conventions, workarounds, and unwritten rules that "everyone knows" but that live only in the collective practice of millions of developers. Think about Python's `for/else` and the fact that most experienced developers avoid it entirely, or Go's error handling conventions that are nowhere in the language spec, or the subtle difference in Rust between when you should use `unwrap` and when you should propagate with `?`. The features themselves are documented, but knowing when to reach for them and when to avoid them lives in the corpus. An LLM needs that massive corpus precisely because it needs to soak up all of this unwritten knowledge through sheer exposure.

As I wrote in [Legibility Kills What It Measures](/series/les-circuits-longs/legibility-kills-what-it-measures/), Michael Polanyi called this the tacit dimension: "we know more than we can tell." Programming languages have their own tacit dimension, and the bigger it gets, the more training data you need before an AI can navigate it.

A language that eliminates tacit knowledge by design changes things. When everything that matters is already in the grammar, the types, and the effect signatures, there is nothing left to absorb through osmosis. The specification *is* the knowledge, rather than a pale summary of what the real knowledge looks like in the wild.

That is the bet behind [Concrete](https://github.com/unbalancedparentheses/concrete2).

## Why Concrete Inverts the Relationship

The edgl.dev post mentions machine-readable language specifications as one potential solution, but Concrete goes further than a spec document. I tried to make every design choice point in the same direction: minimize ambiguity, maximize what a tool can figure out just by reading the code.

**LL(1) grammar.** The entire language parses with one token of lookahead. There are no ambiguous constructs, no context-dependent parsing rules. Any tool can understand the structure without having to memorize thousands of special cases accumulated over decades of language evolution. This sounds like a minor technical detail, but in practice it means that the syntactic surface of the language is genuinely small.

**Explicit control flow.** What you read is what executes. There are no implicit destructors running at scope exit, no exception unwinding through invisible paths, no operator overloading quietly changing what `+` does. An LLM reading Concrete can trace the execution path by going top to bottom, while in Python or C++ it would have to guess what the runtime is doing behind the scenes at every step.

**Explicit capabilities.** If a function reads a file, allocates memory, or touches the network, the signature says so: `with(File)`, `with(Network)`, `with(Alloc)`. You do not need to trace the call graph to know what a function might do. The information is right there.

**Linear types.** Owned values must be consumed exactly once. The compiler rejects code that forgets to clean up a resource or uses one after it was moved. This is the kind of bug that LLMs are particularly bad at catching, because it requires tracking state across an entire function body. I would rather have the compiler handle that than hope the LLM gets lucky.

**One way to do things.** There are no closures and lambdas competing for the same job, no exceptions and result types overlapping, no five different iteration styles. When the code is being generated rather than hand-written, less surface area means fewer opportunities to pick the wrong approach.

**Explicit errors.** `Result<T, E>` with `?` propagation, and no invisible exception paths. The error flow is always visible.

I want to be honest about something: I did not design these features specifically for AI. I designed them because I think they make a better language for humans. Explicit is better than implicit, simple is better than complex, and one obvious way to do something is better than five clever ways. But it turns out that the same properties that make a language easier for a human to audit also make it easier for a machine to generate correctly. That convergence is what makes me think Concrete is on the right side of this particular shift.

This extends to tooling too. Luque mentions the Language Server Protocol as a partial workaround for the training data gap, and he is right that LSP helps, but he treats it generically. For a language like Concrete, with an LL(1) grammar and a fully explicit type system, the language server can provide AI tools with far richer information than any LSP implementation for Python or C++ can manage. The simpler the language, the better the tooling, and better tooling closes the training data gap further.

## The Real Bottleneck Shifts

Luque frames the bottleneck as the amount of training data that exists for a given language. That is the right frame for languages where the LLM works by recombining patterns. When it generates Python, it is mostly replaying idioms it has seen across millions of files, and it needs that exposure to do it well.

A language with explicit control flow, explicit effects, and a grammar that fits in a few pages asks something different from the model. It asks for reasoning instead of recall. And my sense is that LLMs are getting better at reasoning faster than they are getting better at memorizing idioms. Chain-of-thought, tool use, long-context models, all of these push in the direction of reasoning over pattern-matching.

So the bottleneck moves from "how much code exists in this language" to "how well does the language design match what the machine is actually good at." Competing on corpus size is a game that new languages will always lose. Competing on how naturally the language maps to the machine's strengths is a different game, and I think it is one where a new language can win.

Luque also proposes synthetic training data as a workaround, generating idiomatic code from grammars, but then rightly notes that synthetic code is "not the same as real-world code." For Python, that objection holds because there are ten valid ways to write the same thing and synthetic samples will teach the wrong style half the time. For Concrete, I think the objection dissolves. When there is one way to do things, one error model, and one effect system, synthetic code samples end up looking almost identical to what a programmer would write. The gap between "generated from the grammar" and "written by hand" shrinks when the language leaves little room for stylistic variation.

## The Compiler as Safety Net

The LLM will get things wrong. That part is not going to change anytime soon. The question that matters is what happens when it does.

In Python or JavaScript, wrong code runs silently. The LLM generates a function that forgets to close a file handle, or swallows an exception, or mutates shared state in a way that only breaks under concurrency. The code passes tests and ships. The bug surfaces in production, and nobody connects it back to the generated code.

In Concrete, the compiler catches it. Forgot to consume a linear value? Compile error. Called a function that does I/O inside a pure context? Compile error. Used a value after it was moved? Compile error. The error messages point at the problem because the language tracks these properties in the type system, and they tell the LLM exactly what to fix.

What this means in practice is that the right question stops being "how often does the LLM get it right on the first try" and becomes "how fast does the generate-check-fix loop converge." A language with precise compiler errors makes that loop tight. A language with silent failures and vague runtime errors lets mistakes sail through.

## Verifiability Is the Next Frontier

As AI generates more and more code, verifying that code is going to become the central problem. Today, most generated code is checked by tests and human review. Tests only cover the cases someone thought to write. Human review does not scale. Both will fall further behind as the volume of generated code grows.

Formal verification is the way out. If a compiler can prove that code satisfies its specification, it does not matter who or what wrote it. The proof stands on its own.

I think tools like Lean 4 and languages built around formal reasoning are going to become something like 100x more important in the next decade. That might sound extreme, but think about the trajectory: the volume of machine-generated code is going to grow enormously, manual review is already struggling to keep up, and mechanical verification is the only approach that actually scales with the volume. The demand for verifiable software will grow in direct proportion to how much code machines produce.

Concrete is written in Lean 4 and its core calculus is formalized and proven sound. I think of this as infrastructure for a world where most code is machine-generated and mechanical verification is the only reliable way to trust what ships.

## The General Case and the Exception

Luque is right about the general case. Most new languages will struggle against the AI training data loop. If you try to compete with Python on convenience or with Rust on ecosystem, you will lose, because the incumbents have better AI support and that advantage compounds.

But I think the barrier breaks down for languages built for machine generation and machine verification. A grammar simple enough that the LLM reasons about structure instead of memorizing patterns. A type system strict enough that the compiler catches what the LLM misses. A formal foundation strong enough that correctness can be proven mechanically.

Luque suggests that new languages can survive by retreating to niches where AI matters less, like embedded systems or formal verification. I think Concrete's position is the opposite. The goal is to target a world where AI matters *more*, where most code is machine-generated, and to build the language so it works with that reality instead of hiding from it. That is an offensive move into the center of where software is heading, not a retreat into a quiet corner.

The AI adoption barrier is real. For most new languages, it is a wall. For languages designed so that machines can write them, read them, and verify them, it is a door. I am building Concrete to walk through it.
