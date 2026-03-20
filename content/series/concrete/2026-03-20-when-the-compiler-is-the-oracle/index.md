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

I have been building [Concrete](https://github.com/unbalancedparentheses/concrete2) for a while now. Something happened this week that I did not plan for, and it may end up mattering more than the things I set out to build explicitly.

I let an AI agent improve a Concrete program using only the compiler's reports as feedback. No profiler. No benchmarks. The agent read what the compiler knew about the program, tried refactorings, checked if the compiler's answers improved, and kept or reverted. It worked better than I expected. What surprised me was not that it found one cleanup. It was that the compiler had made the search space clean enough that the agent did not need to grope around. To explain why, I need to start with what Concrete is and what makes it different.

<!-- more -->

## What Concrete is

Concrete is a systems language — it compiles to native code through LLVM, has explicit memory layout, manual ownership, FFI to C, and no garbage collector. It sits in the same space as Rust, Zig, and C. But it makes a set of design bets that those languages do not make, and those bets are what made this week's experiment possible.

**The grammar is LL(1).** The entire language parses with one token of lookahead. No ambiguous constructs, no context-dependent parsing. This is a deliberate constraint. It means every program has exactly one parse, every tool sees the same structure, and the syntactic surface is genuinely small. You can fit the grammar in your head.

**Ownership is linear, not affine.** In Rust, ownership is affine: values can be used at most once, but you can also forget about them and the compiler will silently insert a Drop call. In Concrete, owned values must be consumed exactly once. If you forget to clean up a resource, the program does not compile. Cleanup is explicit with `destroy` and `defer`. This is stricter than Rust and more annoying to write, but it means the compiler can reason about resource lifetimes completely — there is no invisible cleanup code executing behind your back.

**Capabilities replace the ambient authority model.** This is the big one. In every mainstream systems language, any function can do anything the process is allowed to do. A function with no special annotations can open files, make network connections, allocate unbounded memory, and call into C. You find out what a function actually does by reading its implementation, or by trusting its documentation.

In Concrete, every function declares what it is allowed to do:

```
fn sha256(data: &Bytes) with(Alloc) -> String { ... }
fn serve(port: u16) with(Network, Alloc, Console) -> Int { ... }
fn allow_command(cmd: Command, policy: Policy) -> Decision { ... }
```

`sha256` can allocate but provably cannot touch the filesystem or network. `serve` can use the network, allocate, and write to the console, but cannot read files. `allow_command` has no capability annotation at all — it is pure. The compiler enforces this: a function can only call functions whose capabilities are a subset of its own. No exceptions.

There are nine capabilities: `File`, `Network`, `Clock`, `Env`, `Random`, `Process`, `Console`, `Alloc`, and `Unsafe`. If a function does not declare one, it cannot transitively reach any function that uses it. This is not a convention — it is the type system.

**Trust is split three ways.** Rust has one keyword for everything the compiler cannot check: `unsafe`. In Concrete, that splits into three distinct mechanisms:

- **Capabilities** (`with(File, Network)`) — semantic effects visible to callers. "This function does I/O." In the function signature.
- **`trusted`** — containment of pointer-level tricks behind a safe API. Permits pointer arithmetic, raw dereference, raw assignment. Does NOT permit FFI, does NOT suppress capabilities, does NOT relax linearity.
- **`with(Unsafe)`** — authority to cross foreign boundaries. FFI, transmute. Required even inside `trusted` code.

When you see `trusted fn load_policy(path: &String) with(File, Alloc)`, you know: it does pointer work internally, it reads files and allocates, it cannot touch the network. In Rust you would see `unsafe` and have to read the body to learn any of that.

**The compiler is written in Lean 4.** Not because I wanted a proof assistant but because Lean is a good language. But it created a structural opportunity: every Concrete program becomes a Lean data structure (Core IR) during compilation. That same data structure is what Lean's theorem prover can reason about. This means the path from "systems code that runs on hardware" to "theorem about that code's behavior" goes through one codebase, not two separate tools. We have 17 proven theorems over a pure Core fragment today. Narrow, but the architecture is designed to grow.

**No hidden behavior.** No implicit destructors at scope exit. No exception unwinding. No operator overloading. No closures. No trait objects. No Deref coercions. No macro system. What you read is what executes. This makes the language less convenient than Rust in many ways, and I think that is the right trade for the domain Concrete targets: firmware, security boundaries, cryptographic policy, safety-critical components, and anything that needs to be small, explicit, and auditable.

That is the real difference from Rust in this article. Rust is excellent at enforcing safety properties. Concrete, at least in this narrow area, is better at making the compiler's knowledge explicit enough that a human or an agent can optimize against it.

## The compiler as an oracle

All of these design choices produce the same structural consequence: the compiler knows a great deal about what every function in your program does, and it knows it from the type system, not from heuristics.

Most compilers throw this knowledge away after producing a binary. Concrete keeps it and exposes it. The compiler has eight report modes:

- `--report proof` — which functions are pure enough to formally prove (no capabilities, not trusted, no extern calls)
- `--report authority` — for each capability, which functions require it and through which transitive call chain
- `--report alloc` — where allocation, cleanup, and defer happen
- `--report unsafe` — trust boundaries, extern functions, unsafe crossings
- `--report caps` — per-function capability sets
- `--report layout` — struct sizes, alignment, field offsets
- `--report interface` — public API surface
- `--report mono` — what monomorphized generic code exists

These are not lints or warnings. They are structured facts derived from the same semantic analysis that type-checks the code. Same code, same report, every time. Deterministic.

Here is what the proof report actually looks like on our JSON parser:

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

Every function, a verdict, and a reason. And here is the authority report showing the transitive call chains:

```
capability Alloc (13 functions):
  pub store  <- store -> vec_push
      parse_string  <- parse_string -> store
  pub parse_value  <- parse_value -> parse_string
      parse_array  <- parse_array -> vec_push
      parse_object  <- parse_object -> vec_push
      parse_kv  <- parse_kv -> parse_string
```

`parse_value` needs Alloc because it calls `parse_string`, which calls `store`, which calls `vec_push`. The compiler does not just say "this function allocates." It tells you the full path. A human reviewer reads this and knows exactly which dependency to cut. An agent reads this and has a target.

## The experiment

I pointed an AI agent at Concrete's JSON parser — 719 lines, recursive-descent, handles the full JSON spec minus floats and unicode escapes. Real code that has been pressure-tested. The agent's only tools were the compiler's reports and the ability to edit code and run the program.

Starting point: **14/27 functions proof-eligible (51.9%)**.

The question: can the agent, guided only by structured compiler reports, systematically improve this program?

### Round 1: extracting pure logic

The agent read the proof report and noticed that several excluded functions had pure decision logic buried inside them.

`parse_string` handles escape sequences. The mapping from `\n` to character code 10, `\"` to 34, `\\` to 92, and so on is pure decision logic. It does not allocate. It does not do I/O. But it was inlined inside an allocating function, so the compiler could not see it as a separate proof target.

The agent extracted it into its own function:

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

Same pattern for character classification in `parse_value` ("is this character the start of a string, number, array, or object?"), value comparison in the test harness, and trailing-content validation in `parse_json`.

The loop after each extraction was simple:

1. Run `--report proof`. Did the count go up?
2. Run the program. Does it still pass?
3. Yes to both? Keep the change.

After this round: **19/32 proof-eligible (59.4%)**. Five new pure functions, all extracted from effectful code without changing behavior.

Here is what matters: the agent did not need to understand what the JSON parser does. It did not need to know what JSON is. It read a structured report, identified functions excluded for a specific reason, found pure logic mixed with effectful logic inside those functions, and separated them. The report was the guide. The compiler confirmed the result.

### Round 2: eliminating unnecessary allocation

Then the agent looked at `--report alloc` and found something interesting.

`parse_value` is the recursive core of the parser. Every JSON value passes through it. And every call was heap-allocating three strings just to check keywords:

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

Three malloc/free pairs per call to `parse_value`, just to compare a handful of characters. On deeply nested JSON, `parse_value` is recursive. An object like `{"a": {"b": {"c": true}}}` calls it four times — twelve unnecessary heap allocations for one small document. On a large JSON file with thousands of values, this is thousands of wasted malloc/free cycles.

The fix was obvious once the report pointed it out: match keywords by comparing characters directly, no heap allocation needed:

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

After this change, `parse_value` disappeared from the alloc report entirely.

Final result: **22/35 proof-eligible (62.9%)**, and `parse_value` no longer allocates just to check keywords.

That was the point where this stopped feeling like a cute demo to me.

## The surprise: doing less is doing more

Here is the part I did not expect. Both improvements came from the same refactoring. Extracting pure logic and eliminating unnecessary allocation were not two separate optimization passes. They were the same move.

The allocation-free keyword matchers are also pure functions. They show up in both reports — gone from the alloc report, added to the proof report. Better architecture and better performance, confirmed by two different compiler reports, from one structural change.

I think this points at something real. In most codebases, performance optimization and code quality feel like separate concerns. You optimize for speed in one pass, refactor for clarity in another, and sometimes they conflict — the faster version is harder to read, the cleaner version is slower. Here, the compiler made visible something that was always true but hard to see: the simplest version of a function — the one that does only what it needs to do, with no incidental allocation, no mixed concerns — is simultaneously the fastest, the most auditable, and the most provable.

This is not just an observation about one JSON parser. It is a consequence of how Concrete's reports work. When a function does less, it needs fewer capabilities. When it needs fewer capabilities, it is more likely to be pure. When it is pure, it is proof-eligible. When it does not allocate incidentally, it is faster. These are not separate properties being optimized in different directions. They are the same property — simplicity — measured from different angles. The reports just make it visible.

An agent optimizing for any one of these axes tends to improve the others as a side effect. That is a powerful property for an automated loop to have. It means the search space is not adversarial — you are not trading off proof eligibility against performance or auditability against speed. You are pushing in one direction and getting improvements across the board.

## Why this does not work in other languages

In Rust, finding unnecessary allocations means profiling. You run benchmarks, fire up a heap profiler, look at flamegraphs, try to figure out which allocations are incidental versus essential, refactor, re-profile, and hope the numbers improved. The compiler itself tells you nothing about allocation patterns. It says pass or fail, and that is it.

An AI agent doing this in Rust would have to generate benchmark code, run benchmarks (noisy, depends on system load), parse profiler output (tool-specific, often visual), guess which allocations are unnecessary, refactor, re-benchmark, and hope the noise did not mask the signal.

In Concrete, the agent read `--report alloc`, saw three cleanup sites in `parse_value`, read `--report authority` to understand the call chain, replaced the allocations with direct character comparisons, and confirmed with `--report alloc` that `parse_value` disappeared from the report. Done. No profiler. No benchmark noise. Deterministic signal.

But the deeper point is not that Concrete happens to have nicer tooling for this task. Rust's compiler does not model these properties in the same way. Rust does not track allocation as a first-class semantic property. It has no capability system. It does not distinguish between "this function allocates because it needs to" and "this function allocates incidentally because of a convenience pattern." The information mostly is not there for the compiler to report.

This is a language design question, not a tooling question. You cannot bolt this onto an existing language after the fact. The tracking has to be in the type system and the function signatures. If `with(Alloc)` is not in the language, the compiler cannot compute the transitive authority chain for allocation. If capabilities are not in function signatures, the compiler cannot determine which functions are pure. The reports exist because the language was designed to make them possible.

## The feedback signal problem

Andrej Karpathy has been talking about "autoresearch": automated loops where an agent tries changes and uses some signal to decide whether to keep them. The bottleneck is always the fitness function.

Benchmark numbers are noisy. A 2% improvement might be measurement error. A 5% regression might be system load. Test suites are binary — pass or fail, no gradient. Static analysis tools produce warnings that may or may not matter. None of these give an agent a clean signal to optimize against.

Compiler reports are deterministic. "Is `parse_value` in the alloc report?" has exactly one answer. "How many functions are proof-eligible?" is a number that does not change between runs. "What is the transitive authority chain for this capability?" is a structured fact the agent can parse and reason about. These are not approximations. They are exact properties of the program's semantic structure.

This turns program optimization into a search problem with a reliable fitness function. That is what makes it tractable for automated agents.

## The research directions, and why they all become fitness functions

The experiment used three reports. But we have been developing research directions for Concrete that each add new axes:

**Authority budgets.** Capabilities today are per-function. Authority budgets extend them to modules and packages. Imagine you depend on a JSON parsing library. You declare:

```
#[authority(Alloc)]
import json_parser;
```

That is a contract: `json_parser` may only use `Alloc`. If the maintainer's next release adds a logging call — even buried three layers deep in a helper function — your build breaks. Not because of a type error but because the dependency violated its authority budget. You did not need to read the changelog or audit the source. The compiler checked the transitive capability set, which it already computes, and found it exceeded the budget.

This is supply-chain security enforced by the compiler. Today, in Rust or Go, any dependency can silently add network access, file system reads, or environment variable lookups, and you will not know unless you audit every line or happen to notice in code review. In Concrete, the authority budget makes this a compile error. For an agent: automatically restructure code until a module's capability set fits its declared budget.

**Allocation budgets.** `with(Alloc)` is currently binary. The proposal classifies functions as NoAlloc, Bounded (allocates but provably bounded), or Unbounded. The compiler walks the call graph to classify. In safety-critical code — medical devices, avionics, industrial control — you often need to prove that a function cannot allocate unboundedly. Today that is a manual audit. With allocation budgets, the compiler classifies it. For an agent: systematically push functions from Unbounded to Bounded to NoAlloc, with the compiler confirming each step.

**Execution cost tracking.** Structural classification of functions: does it loop? Is the loop bounded? Is it recursive? What is the max static call depth? Concrete is unusually tractable for this because there is no dynamic dispatch, no closures, no hidden allocation, and the SSA CFG is clean. For bounded functions, you can compute abstract instruction counts. Combined with allocation budgets: "this function runs in bounded time with bounded allocation" is a statement you can make to a safety certifier. For an agent: identify unbounded loops and try to make them bounded, with the compiler verifying the classification changed.

**Semantic diff and trust drift.** Today, code review means reading source diffs. You see that someone changed 200 lines across four files. You try to figure out if anything important changed about the program's behavior. You might miss that a helper function now transitively reaches the network, or that a previously pure function started allocating.

Semantic diff replaces this with structured comparison of the compiler's reports between two versions. The output would look something like:

```
authority changes:
  + process_request now requires Network (via log_to_server)
  - validate_input no longer requires File

proof surface:
  - parse_header dropped from ProofCore (now requires Alloc)

trust boundaries:
  + new trusted function: fast_copy
```

Not "here are the lines that changed." Instead: "here is what changed about your program's trust properties." A reviewer reads this and immediately knows what to scrutinize. A CI gate reads this and blocks a PR that adds `Network` authority to a module that had none before — not because a test failed, but because a semantic policy was violated. For an agent: flag trust regressions and try to fix them before they reach code review.

**Proof addon architecture.** The compiler produces stable artifacts (`ValidatedCore`, `ProofCore`). Proof tooling — SMT solvers, symbolic execution, Lean export — is a separate consumer, not fused into compilation. Proof failure is not compile failure. You can ship code that compiles and incrementally expand proof coverage. `ProofCore` is the pure subset: functions with no capabilities, not trusted, no extern calls. The autoresearch experiment (extracting pure logic to grow ProofCore) is exactly the workflow this architecture enables.

Each of these was designed for human consumption. Every single one also produces a fitness function an agent can optimize against. That is not a coincidence. If the compiler can state a fact clearly enough for a human to act on, it is usually clear enough for an agent to act on too.

## Auditability and optimizability are the same thing

I did not design the report system for AI agents. I designed it for human auditors who need to understand what a program does without reading every line. I wanted a security reviewer to be able to ask "what authority does this module have?" and get an answer from the compiler, not from documentation that might be stale. I built the reports for auditing. I did not expect them to become an interface for optimization.

But it turns out that auditability and machine optimization are the same property viewed from two angles. The properties that make a program auditable — explicit capabilities, visible trust boundaries, trackable allocation — are the same properties that give an agent a reliable fitness function. Making the language honest about what code does, for the benefit of human reviewers, accidentally made it optimizable by machines.

An auditable program is one where the compiler can state facts about behavior without running the code. An optimizable program, in this sense, is one where the compiler can confirm that a change improved some property without running benchmarks. Those are very close to the same requirement. If the compiler can say "this function needs Network because of this call chain," a human can audit it and an agent can try to eliminate it.

I did not think about AI agents when I designed the capability system. I did not think about autoresearch loops when I built the report modes. I was thinking about a human reviewing a firmware update tool and wanting to know "can this function access the network?" The fact that the same answer is useful to an automated optimizer points at something deeper about what compilers should do.

## The bet

The JSON parser was one program. Concrete's MAL interpreter has 60 functions with 24 excluded from ProofCore. The same loop should work there, and on every program the compiler can report on. The technique generalizes because the reports generalize.

The vision is a compiler that participates in the development loop as something more than a gatekeeper. Today most compilers say pass or fail. With structured reports, the compiler says here is what is true about your program. With authority budgets, it says here is what you promised would be true, and here is where reality diverges. With semantic diff, it says here is what changed about your program's trust properties since the last version. Each layer gives both humans and agents more to work with, and each layer compounds with the others.

I think we are at the beginning of a different relationship between programmers, compilers, and automated agents. The compiler becomes an oracle: not just a checker, but a source of structured knowledge about program behavior. The agent becomes a tireless optimizer that tries thousands of refactorings and keeps only the ones that move those answers in the right direction. The programmer sets the goals — which properties matter, what budgets to enforce, what the proof targets are — and reviews the results.

That is the bet behind Concrete. Not just a safer language. A language the compiler can explain, and that machines can improve, because it was designed to be honest about what code does.
