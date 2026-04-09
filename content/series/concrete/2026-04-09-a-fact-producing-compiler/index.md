+++
title = "A Fact-Producing Compiler"
slug = "a-fact-producing-compiler"
date = "2026-04-09"
description = "Concrete is becoming a fact-producing compiler: a compiler that emits queryable facts about authority, allocation, recursion, loop boundedness, predictability, trust, fingerprints, and proof evidence."
[taxonomies]
keywords=["concrete", "compilers", "ai", "llm", "formal-verification", "programming-languages"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/portrait-of-luca-pacioli.webp"
header_image_caption = "<em>Portrait of Luca Pacioli</em>, attributed to Jacopo de' Barbari, c. 1495"
header_image_alt = "A mathematician in Franciscan robes demonstrates a geometric theorem at a table covered with instruments, a crystal polyhedron suspended beside him"
+++

> Series note: this article continues the argument from [When the Compiler Is the Oracle](/series/concrete/when-the-compiler-is-the-oracle/).
> It also responds to Dmitri Sotnikov's article [Giving LLMs a Formal Reasoning Engine for Code Analysis](https://yogthos.net/posts/2026-04-08-neurosymbolic-mcp.html). For the foundation of Concrete, start with [Why Concrete Exists](/series/concrete/the-concrete-programming-language-systems-programming-for-formal-reasoning/).

Yesterday I read Dmitri Sotnikov's article about giving LLMs a symbolic reasoning engine for code analysis. His tool, [Chiasmus](https://github.com/yogthos/chiasmus), parses source code with tree-sitter, turns definitions and calls into logic facts, and lets an LLM ask formal graph questions instead of searching source files one by one.

I think this is the right direction. If an agent asks "can user input reach this SQL query?", the answer is a graph property, not a line of text. If it asks "what changes if I touch this function?", the answer is reverse reachability over the call graph. These are structural facts about a program.

Reading the post made me realize I have been using the wrong phrase for part of Concrete. Concrete is not only a language with reports. Concrete is becoming a **fact-producing compiler**.

<!-- more -->

## From syntax to semantics

Chiasmus recovers structure from existing languages with tree-sitter. That works, and it works for languages that were never designed for this. But there is a ceiling. Tree-sitter sees syntax: `foo` calls `bar`. The Concrete compiler sees that `bar` requires `Network` authority, that `foo` carries that authority in its signature, and that the path crosses a trusted FFI boundary. Those are checked facts, not textual ones.

Today the compiler exposes this as a human report. An authority report on our JSON parser shows where allocation comes from:

```
capability Alloc (13 functions):
  pub store  <- store -> vec_push
      parse_string  <- parse_string -> store
  pub parse_value  <- parse_value -> parse_string
      parse_array  <- parse_array -> vec_push
```

The compiler tracks capabilities (`File`, `Network`, `Alloc`, etc.) in function signatures and enforces them transitively. It detects recursion and mutual call cycles. It classifies loop boundedness. `--check predictable` rejects unbounded loops, recursion, allocation, FFI, and blocking. It tracks evidence levels (reported, enforced, proved, trusted assumption), proof identity with body fingerprints, and proof staleness. Selected functions connect to Lean proofs.

The question is what happens when you make all of this queryable.

## What querying looks like

A reviewer opens a PR that bumps a dependency. The new version reads environment variables three layers deep in a helper. In Rust, nothing in the function signatures changes. In Concrete, the function that calls into that dependency either declared `Env` authority or the build breaks.

That is one checked fact. Now imagine an agent that can query all of them.

"Can the packet parser core touch the network?"

```json
{
  "reachable": false,
  "from": "main.decode_header",
  "to_capability": "Network",
  "evidence": "compiler-checked call graph and capability facts"
}
```

"Why is main not predictable?"

```json
{
  "violations": [
    {
      "gate": "no_blocking",
      "capability": "File",
      "path": ["main.main", "std.fs.read_to_string"]
    }
  ]
}
```

"Which dependency widened authority since yesterday?" The compiler can answer that too, because it tracks the full authority chain for every function. The answer is not a guess. It is a path.

The LLM writes the explanation. The compiler supplies the facts.

## What we have and what comes next

**Working now:** explicit capabilities and enforcement, authority/allocation/unsafe/effects reports, recursion and call-cycle detection, loop-boundedness classification, `--check predictable`, evidence levels, qualified proof identity with body fingerprint matching, stale-proof reporting, Lean proof slices connected to report evidence.

**Next:** source locations in reports, Elm-like errors for predictable-profile and proof failures, machine-readable fact output, query CLI, semantic diff and trust drift, module policy gates, MCP or equivalent agent interface.

The order matters. The fact artifact comes first. Everything else, query CLI, MCP, agent integration, is a thin client over the same checked facts.

## The compiler should say what is true

**A compiler should say what is true about the program.** Not only "type check passed."

What can this function touch? Is it recursive? Are its loops bounded? Does it cross FFI? Is the proof current? Which path explains the authority?

Those are program facts. Concrete produces some, enforces some, and proves some. The goal is to make all of them queryable.

The compiler says what it knows.
