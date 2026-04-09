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

Yesterday I read Dmitri Sotnikov's article about giving LLMs a symbolic reasoning engine for code analysis. His tool, [Chiasmus](https://github.com/yogthos/chiasmus), parses source code with tree-sitter, turns definitions and calls into logic facts, and lets an LLM ask formal graph questions instead of searching source files one by one. I liked the framing because it moves the agent out of the grep loop. If an agent asks "can user input reach this SQL query?", you want reachability, not text matches. If it asks "what changes if I touch this function?", you want reverse reachability over the call graph. In both cases the agent is asking about program structure, and structure deserves a structural interface.

Reading the post gave me a better phrase for part of Concrete: a **fact-producing compiler**.

<!-- more -->

## From syntax to semantics

Chiasmus recovers structure from existing languages with tree-sitter. For languages that were never designed to expose program facts, syntax is the practical layer to start from. Concrete has a different starting point. Tree-sitter can see that `foo` calls `bar`, but the Concrete compiler sees that `bar` requires `Network` authority, that `foo` carries that authority in its signature, and that the path crosses a trusted FFI boundary. Those facts come from type checking and capability checking, not from parsing.

Today the compiler exposes this as a human report. An authority report on our JSON parser shows where allocation comes from:

```
capability Alloc (13 functions):
  pub store  <- store -> vec_push
      parse_string  <- parse_string -> store
  pub parse_value  <- parse_value -> parse_string
      parse_array  <- parse_array -> vec_push
```

The compiler tracks capabilities (`File`, `Network`, `Alloc`, etc.) in function signatures, enforces them transitively, and can report the path that explains why a function needs some authority. It also tracks execution shape: direct recursion, mutual call cycles, and loop boundedness, with `--check predictable` rejecting unbounded loops, recursion, allocation, FFI, and blocking. On the proof side, evidence levels distinguish reported, enforced, proved, and trusted-assumption claims, and proof evidence is attached by qualified identity and body fingerprint so that changed code cannot silently keep stale proofs. Selected functions already connect back to Lean proofs. Now we need to make all of this queryable.

## What querying looks like

Consider a routine scenario. A reviewer opens a PR that bumps a dependency. The new version reads environment variables three layers deep in a helper. In Rust, nothing in the function signatures changes and the reviewer has to diff the dependency source or hope the changelog mentions it. In Concrete, the function that calls into that dependency either declared `Env` authority or the build breaks. I want the same kind of interface for every compiler fact, not just capabilities.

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

"Which dependency widened authority since yesterday?" Because the compiler tracks the full authority chain for every function, it can return the path. The LLM writes the explanation, the compiler supplies the facts.

## What we have and what comes next

**Working now:** authority, allocation, unsafe, effects, and evidence reports. Recursion, call-cycle, and loop-boundedness classification. Predictable-profile checking. Proof identity with body fingerprints, stale-proof reporting, and selected Lean proof evidence.

**Next:** source locations and Elm-like diagnostics for report failures. Machine-readable fact output and a query CLI. Semantic diff, trust drift, and module policy gates. MCP or equivalent agent interface over the same facts.

The fact artifact comes first. Query CLI, MCP, CI checks, review tools, and agent integration should all be thin clients that read the same checked facts.

## The compiler should say what is true

A compiler should say what is true about the program, not only "type check passed." What can this function touch? Is it recursive? Are its loops bounded? Does it cross FFI? Is the proof current? Which path explains the authority? Those are program facts, and Concrete produces some, enforces some, and proves some. Now we are making them queryable.
