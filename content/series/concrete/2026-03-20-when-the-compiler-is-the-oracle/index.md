+++
title = "When the Compiler Is the Oracle"
slug = "when-the-compiler-is-the-oracle"
date = "2026-03-20"
description = "I ran an autoresearch-style loop on a Concrete program. The compiler told an agent where authority, allocation, and proof surface could improve and confirmed when those properties changed. No profiler, no benchmark noise. This is what happens when your compiler answers questions instead of just saying pass/fail."
[taxonomies]
keywords=["concrete", "programming-languages", "ai", "compilers", "optimization"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/iron-forge.webp"
header_image_caption = "<em>An Iron Forge</em>, Joseph Wright of Derby, 1772"
header_image_alt = "A blacksmith and his family gathered around a glowing piece of iron on an anvil, the forge light illuminating their faces in deep shadow"
+++

I have been building [Concrete](https://github.com/unbalancedparentheses/concrete2) for a while now. The language has a capability system, a three-way trust split, linear ownership, and a set of structured reports the compiler can produce about any program. I built these because I think they make better systems software. But something happened this week that I did not design for, and it might be the most important thing the language does.

I let an AI agent improve a Concrete program using only the compiler's reports as feedback. No profiler. No benchmarks. No flamegraphs. The agent read the reports, tried refactorings, checked if the reports improved, and kept or reverted. It worked remarkably well, and I think the reason it worked says something about what compilers should be.

<!-- more -->

## What Concrete reports look like

Most compilers are gatekeepers. They accept your program or reject it. If they accept it, you get a binary. If they reject it, you get error messages. That is the entire interaction surface.

Concrete's compiler does something else. It answers questions about your program:

- `--report proof` tells you which functions are pure enough to be formally proved. No capabilities, not trusted, no extern calls. These are the functions where you could write a Lean theorem about their behavior.
- `--report alloc` tells you where allocation happens, where cleanup happens, and where defer is used.
- `--report authority` tells you, for each capability (File, Network, Alloc, Console, etc.), which functions require it and through which call chain. Not just "this function allocates" but "this function allocates because it calls `store`, which calls `vec_push`."

These are not lints. They are structured facts derived from the same semantic analysis that type-checks the code. Same code, same report, every time.

Here is what the proof report actually looks like on the JSON parser before any changes:

```
=== Proof Eligibility Report ===

module Types:
  ✓ mk_null
  ✓ mk_bool
  ✓ mk_number
  ✓ mk_string
  ✓ mk_array
  ✓ mk_object
  ✓ mk_error
  ✓ is_error

module StringPool:
  ✗ store  (requires capabilities: Alloc)

module Lex:
  ✓ is_ws
  ✓ is_digit
  ✓ skip_ws
  ✓ match_keyword

module Parser:
  ✓ err
  ✗ parse_string  (requires capabilities: Alloc)
  ✓ parse_number
  ✗ parse_value  (requires capabilities: Alloc)
  ✗ parse_array  (requires capabilities: Alloc)
  ✗ parse_object  (requires capabilities: Alloc)
  ✗ parse_kv  (requires capabilities: Alloc)

Totals: 27 functions, 14 eligible for ProofCore, 13 excluded
```

Every function, a verdict, and a reason. The agent does not need to guess what "proof-eligible" means or parse ambiguous output. It reads the totals line, tries a refactoring, reads it again.

## The experiment

I took Concrete's JSON parser, a 719-line recursive-descent parser that handles objects, arrays, strings, numbers, booleans, and null. Real code that has been pressure-tested against real inputs. The kind of program you would actually write.

The starting point:

```
--report proof: 14/27 functions proof-eligible (51.9%)
```

14 pure functions (constructors, character checks, whitespace skipping, keyword matching, number parsing), 13 that require `Alloc` or `Console` because they build data structures or print output.

The question I wanted to answer: can an agent, using only the compiler's structured reports, systematically improve this program along axes the compiler can see?

## Round 1: extracting pure logic

The agent read the proof report and noticed that several excluded functions had pure decision logic buried inside them.

`parse_string` handles escape sequences. The mapping from `\n` to character code 10, `\"` to 34, `\\` to 92, and so on is pure decision logic. It does not allocate. It does not do I/O. But it was inlined inside an allocating function, so the compiler could not see it as a separate proof target.

The agent extracted it:

```
pub fn map_escape(esc: i32) -> i32 {
    if esc == 34 { return 34; }   // \"
    if esc == 92 { return 92; }   // \\
    if esc == 47 { return 47; }   // \/
    if esc == 110 { return 10; }  // \n
    if esc == 116 { return 9; }   // \t
    if esc == 114 { return 13; }  // \r
    if esc == 98 { return 8; }    // \b
    if esc == 102 { return 12; }  // \f
    return 0 - 1;
}
```

Same pattern for character classification in `parse_value` (is this character the start of a string, number, array, or object?), value comparison in the test harness (does this tag match? does this tag-and-data match?), and trailing-content validation in `parse_json`.

After each extraction, the loop was:

1. Run `--report proof`. Did the count go up?
2. Run the program. Does it still pass?
3. Yes to both? Keep the change.

After this round: **19/32 proof-eligible (59.4%)**. Five new pure functions, all extracted from effectful code without changing behavior. The effectful functions got thinner. More logic lives in the provable subset.

## Round 2: eliminating unnecessary allocation

Then the agent looked at `--report alloc` and found something interesting.

`parse_value` is the recursive core of the parser. Every JSON value passes through it. And every call was heap-allocating three strings:

```
let kw_true: String = "true";
defer drop_string(kw_true);
if match_keyword(s, p, &kw_true) {
    return ParseResult { val: mk_bool(1), pos: p + 4 };
}

let kw_false: String = "false";
defer drop_string(kw_false);
// ...same for "null"
```

Three malloc/free pairs per call to `parse_value`, just to compare characters. On deeply nested JSON, `parse_value` is recursive. An object like `{"a": {"b": {"c": true}}}` calls it four times. That is twelve unnecessary heap allocations for one small document. On a large JSON file with thousands of values, this adds up to thousands of wasted malloc/free cycles.

The fix: match keywords by comparing characters directly, no heap allocation needed.

```
pub fn match_true(s: &String, pos: i32) -> bool {
    let slen: i32 = string_length(s) as i32;
    if pos + 4 > slen { return false; }
    return string_char_at(s, pos as Int) as i32 == 116       // t
        && string_char_at(s, (pos + 1) as Int) as i32 == 114 // r
        && string_char_at(s, (pos + 2) as Int) as i32 == 117 // u
        && string_char_at(s, (pos + 3) as Int) as i32 == 101;// e
}
```

After this change, `parse_value` disappeared from the alloc report entirely. The agent checked:

1. `--report alloc`: `parse_value` gone. Three fewer defer cleanup sites across the program.
2. `--report proof`: count went up again (the new match functions are pure).
3. Run the program: still passes.

Final result: **22/35 proof-eligible (62.9%)**, zero unnecessary allocations in the hot path.

The thing I did not expect: both improvements came from the same refactoring. Extracting pure logic and eliminating unnecessary allocation turned out to be the same move. The allocation-free keyword matchers are also pure functions, so they show up in the proof report too. Better architecture and better performance, confirmed by two different reports, from one structural change. That is not a coincidence. Functions that do less tend to be both faster and more provable.

## Why this is hard in other languages

In Rust, finding unnecessary allocations means profiling. You run benchmarks, fire up a heap profiler, look at flamegraphs, try to figure out which allocations are incidental versus essential, refactor, re-profile, and hope the numbers improved. The compiler itself tells you nothing about allocation patterns. It says pass or fail, and that is it.

An AI agent doing this in Rust would have to:
- Generate benchmark code
- Run benchmarks (noisy, depends on system load, warm-up, measurement method)
- Parse profiler output (tool-specific, often visual)
- Guess which allocations are unnecessary based on heuristics
- Refactor and re-benchmark
- Hope the benchmark noise did not mask the improvement or create a false positive

In Concrete, the agent:
- Read `--report alloc`. Saw three `defer drop_string(...)` sites in `parse_value`.
- Read `--report authority`. Saw `parse_value` needs `Alloc` partly because of keyword strings.
- Replaced keyword matching with allocation-free character comparisons.
- Read `--report alloc` again. `parse_value` gone from the report.
- Done.

No profiler. No benchmark noise. The signal is deterministic: same code, same report. The compiler did not just confirm the program was correct. It told the agent where the allocation waste was and confirmed it was eliminated.

## The feedback signal problem

This gets at something fundamental about automated code optimization.

Andrej Karpathy has been talking about "autoresearch": automated loops where an agent tries changes and uses some signal to decide whether to keep them. The bottleneck is always the fitness function. If your signal is noisy, the loop does not converge reliably. If your signal is expensive to compute, the loop is slow. If your signal is ambiguous, the agent makes wrong decisions.

Benchmark numbers are noisy. A 2% improvement might be measurement error. A 5% regression might be system load. You need statistical rigor, multiple runs, warm-up periods, and even then the signal is probabilistic.

Compiler reports are deterministic. "Is `parse_value` in the alloc report?" is a yes/no question with exactly one answer. "How many functions are proof-eligible?" is a number that does not change between runs. "What is the transitive authority chain for this capability?" is a structured fact that the agent can parse and reason about.

This turns one class of program optimization into a search problem with a reliable fitness function. That is what makes it tractable for automated agents.

## What the reports can optimize

We used three reports. But the same loop works for every report Concrete produces:

**Authority narrowing.** `--report authority` shows which functions need which capabilities and why. An agent can try to restructure code so a function no longer transitively reaches `Network`. If the authority report changes, it worked. "This function only needs File because of one logging call; restructure so the core logic becomes pure" is a well-defined optimization target.

**Proof surface expansion.** `--report proof` shows which functions are pure enough to prove. An agent can systematically extract pure computation from effectful functions, growing the provable subset. We went from 51.9% to 62.9% in the JSON parser. The same technique works anywhere pure logic is mixed with allocation or I/O.

**Trust surface reduction.** `--report unsafe` shows where trust boundaries, extern functions, and unsafe crossings are. An agent can try to reduce the number of trusted functions or move unsafe operations behind narrower interfaces. The report confirms whether the trust surface shrank.

**Allocation minimization.** `--report alloc` shows where allocation and cleanup happen. An agent can try to eliminate allocation sites, replace dynamic allocation with stack allocation, or reduce the number of cleanup paths. The report confirms the change.

Each report is a different optimization axis, and they compose. An agent that simultaneously pushes for fewer allocations, smaller authority sets, and more provable functions, while the compiler verifies that no refactoring accidentally grew the trust surface, is doing something no other tool can offer today.

## Why no other language has this

I looked at what else exists.

SPARK/Ada is the closest. It has proof obligations and can verify absence of runtime errors and bounded resource usage. But its reports are about correctness, not about authority or allocation structure. And the tooling is not designed for the kind of iterative agent loop we ran.

Rust has external tools like Miri and cargo-geiger that analyze unsafe usage. But these are lints, not compiler-integrated semantic facts. Clippy can warn about unnecessary allocations but cannot tell you the transitive authority chain that explains why a function allocates. And Rust has no capability system at all. You cannot ask "which functions can do network I/O?"

Effect systems in languages like Koka track effects in types, which is close to capabilities. But there is no report infrastructure. You can see effects in the type signature, but you cannot ask the compiler for a structured summary of all effect usage across the whole program and diff it between versions.

Verification languages like F* and Dafny can prove deep properties. But they do not produce structured reports about systems-level concerns like allocation, FFI boundaries, or capability sets.

The thing that seems unique to Concrete is the combination: capabilities, trust, and allocation as compiler-tracked properties, plus structured reports that expose those properties as machine-readable facts, plus a proof-eligible subset that grows as you extract pure logic, all from the same compiler that type-checks the code. Each piece exists somewhere. I have not found all four in one system.

## What I think this means

I did not design the report system for AI agents. I designed it for human auditors who need to understand what a program does without reading every line. I wanted a security reviewer to be able to ask "what authority does this module have?" and get an answer from the compiler, not from documentation that might be stale.

But it turns out that "structured, deterministic facts about program properties" is exactly what automated agents need. A human auditor and an AI agent want the same thing: a reliable answer to "what is true about this program?" The difference is that the agent can run the loop thousands of times.

This changes what I think about the research directions we have been working on for Concrete. Authority budgets (enforceable capability constraints at module scope), allocation budgets (NoAlloc/Bounded/Unbounded classification), execution cost tracking (bounded vs unbounded loops), semantic diff (diffing trust properties across versions) were all designed for human consumption. Every single one of them also produces a fitness function an agent can optimize against.

Authority budgets plus an agent: automatically restructure code until a module's capability set fits its budget. Allocation budgets plus an agent: automatically push functions from Unbounded to Bounded to NoAlloc. Semantic diff plus an agent: automatically flag and fix regressions in trust properties before they reach code review.

The compiler stops being a gatekeeper that says pass/fail and starts being an oracle that says here is what is true about your program. That is the primitive everything else builds on.
