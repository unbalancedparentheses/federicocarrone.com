+++
title = "Proving systems code in Lean"
slug = "proving-systems-code-in-lean"
date = "2026-03-12"
description = "What if you could write low-level systems code and prove it correct using Lean's theorem library? That is the goal behind Concrete's proof bridge."
[taxonomies]
keywords=["concrete", "lean", "formal verification", "systems programming", "proofs"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/the-geographer.webp"
header_image_caption = "<em>The Geographer</em>, Johannes Vermeer, 1669"
header_image_alt = "A scholar in a blue robe leaning over a table covered with maps and instruments, gazing toward a window"
+++

There have always been two separate worlds in programming. One world gives you low-level control: manual memory, explicit layout, FFI, no garbage collector. The other gives you mathematical reasoning: proofs, lemmas, theorems, machine-checked correctness. You mostly had to pick one.

<!-- more -->

If you wanted verified code, you wrote it in a proof assistant like Lean, Coq, or Agda. The result was correct, but it was not the kind of code you would choose for a network protocol handler, a database engine, or an OS component. If you wanted real systems code, you wrote it in C, Rust, or Zig, and correctness was a matter of testing, review, and hope.

Some projects have tried to bridge this gap. seL4 proved a microkernel correct, but the effort was enormous and tightly coupled to a specific codebase. CompCert proved a C compiler correct, but it verifies the compiler, not the programs users write. Dafny and F* blur the line between implementation and verification, but they are not conventional systems languages.

The gap remains: writing low-level code you can actually deploy and proving properties about that code are still mostly separate activities done in separate languages by separate people.

## The bridge

[Concrete](https://github.com/unbalancedparentheses/concrete) is a systems programming language I am building. Its compiler is written in Lean 4. That is not a cosmetic choice. It means the compiler's intermediate representation, the Core IR, is already defined as Lean inductive types. The data structures that represent your program after elaboration are native Lean values.

The idea is straightforward. If you can:

1. write a function in Concrete
2. elaborate it into Core IR (which is already Lean data)
3. define formal evaluation semantics for Core in Lean
4. prove properties about that Core representation using Lean's theorem library

then you have a proof bridge between systems code and mathematical reasoning.

The implementation language is Concrete. The proof language is Lean. The shared bridge is the formalized Core semantics.

## Why not just write everything in Lean?

Lean is excellent for proofs and increasingly capable as a general-purpose language. But it is not the language you would choose for most systems programming.

Concrete is designed for a different set of constraints:

- explicit ownership and linear types, values consumed exactly once
- no garbage collector
- explicit memory layout and FFI boundaries
- capability-based effects: `with(File)`, `with(Network)`, not ambient authority
- explicit trust boundaries: `trusted fn` for contained unsafety, `Unsafe` for foreign calls
- no hidden control flow, no implicit allocation, no exceptions

These properties matter for the kind of code that needs verification most: security-sensitive components, protocol implementations, resource managers, parsers, serializers. Writing all of that directly in Lean would mean giving up the low-level control that makes systems code what it is.

The point is not to replace Lean. It is to let Lean do what it does best (proofs) while Concrete does what it does best (low-level executable code).

## What this enables

Before this kind of bridge, you had to choose. Practical systems code or proof-friendly formal code. Not both for the same function.

With the bridge, several things become possible that are much harder to do cleanly today:

**Verified low-level libraries.** Write a sorting function, a hash table, or a ring buffer in Concrete with explicit ownership and no GC. Then prove its correctness in Lean using the same theorems and lemmas you would use for a pure mathematical proof.

**Verified parsers and serializers.** Prove that a parser and formatter round-trip correctly. Not on an abstract model, but on the actual library code that ships in production.

**Verified security-sensitive code.** Prove that a cryptographic routine, an authentication check, or a capability-boundary enforcer satisfies its specification. The code being proved is the same code that runs.

**Verified protocol and state machine code.** Prove that a state machine only transitions through valid states, or that a protocol handler respects ordering constraints. Again, on real executable code.

**Verified resource management.** Prove that a resource manager always closes what it opens, never double-frees, never leaks. Concrete's linear types already enforce some of this at the language level; proofs can go further and verify application-specific invariants.

The important thing is not that proofs exist. It is that the code being proved is the same kind of code you would actually want to run. That is the gap this is meant to close.

## Why Concrete's architecture makes this realistic

Most compilers are not built for this. Their internal representations are implementation details, not proof targets. Concrete's architecture was designed with formalization in mind from the start.

The Core IR is small and explicit. All surface sugar is elaborated away before Core. Method calls become plain function calls. `?` becomes explicit match-and-return. `->` becomes explicit dereference-then-access. Borrows, moves, and destroys are explicit operations in Core, not implicit compiler behavior.

The compiler pipeline has explicit boundaries:

```
Parse → Resolve → Check → Elaborate → CoreCheck → Mono → Lower → SSA → Emit
```

Core is the semantic authority. Everything before it is surface convenience. Everything after it is lowering toward machine code. That makes Core the natural proof boundary: small enough to formalize, explicit enough to reason about, authoritative enough that proving things about Core means proving things about the program.

Core is defined as Lean inductive types:

```lean
inductive CExpr where
  | intLit (val : Int) (ty : Ty)
  | boolLit (val : Bool)
  | binOp (op : BinOp) (lhs rhs : CExpr) (ty : Ty)
  | call (fn : String) (typeArgs : List Ty) (args : List CExpr) (ty : Ty)
  | match_ (scrutinee : CExpr) (arms : List CMatchArm) (ty : Ty)
  | borrow (inner : CExpr) (ty : Ty)
  | borrowMut (inner : CExpr) (ty : Ty)
  | deref (inner : CExpr) (ty : Ty)
  -- ... and more
```

This is not a foreign object imported into Lean. It is native Lean data. Writing evaluation rules, typing judgments, and proofs over this is ordinary Lean programming.

## What needs to happen first

The architecture is ready. The formalization is not.

Core IR exists as Lean types, but there are no formal evaluation semantics yet. No step relation, no `eval` function, no typing judgment defined as a Lean proposition. The bridge is structurally sound but the formal layer has not been built.

The path forward is staged:

**First: formalize a pure Core fragment.** Take the subset of Core that covers integer literals, boolean literals, binary operations, function calls, pattern matching, and let bindings. Define evaluation rules in Lean. This is a small formalization target.

**Second: pick one trivial function and prove one property.** A function that sums a list. A function that checks whether a number is even. Something where the proof is obvious but the infrastructure is exercised end to end. One real proof is worth more than any amount of architecture planning.

**Third: extend toward richer fragments.** Add struct construction, enum matching, borrows. Each extension grows the provable subset of Concrete.

**Fourth: connect compiler proofs and program proofs.** Prove that CoreCheck actually establishes the invariants the proof framework assumes. Prove that elaboration preserves meaning. Eventually, prove that lowering from Core to SSA preserves semantics.

## What gets harder

Not all Concrete code is equally easy to prove.

Pure functions with simple recursion and algebraic data types are the sweet spot. Arithmetic helpers, structural transformations, parser combinators over bounded inputs. These are where the first proofs should live.

Things get harder with:

- **FFI**: foreign functions are opaque to the proof system. You can model their contracts, but you cannot verify them.
- **Unsafe and trusted code**: by definition, this code does things the type system cannot fully track. Proofs need trusted assumptions at these boundaries.
- **Mutable heap and stateful code**: provable, but requires richer models (separation logic or similar).
- **Concurrency**: the hardest case. Requires explicit concurrency models in the proof framework.

This does not make those cases impossible. It means the proof boundary needs to be explicit about what it assumes and what it verifies. Concrete's existing trust boundaries (`trusted`, `Unsafe`, capability requirements) already mark these transitions in the code. The proof system can use the same boundaries.

## What makes this different

Program verification is not new. But the combination here is unusual.

Most verified systems code lives in either a proof assistant that is not a natural systems language, or in a systems language with bolted-on verification that does not go deep. Concrete is trying to be a real low-level language whose compiler is a theorem prover, whose IR is native proof-assistant data, and whose architecture was designed from the start to make proofs realistic rather than heroic.

The claim is not "Concrete programs are automatically verified." The claim is: if you care about correctness for a specific function or module, you can prove it in Lean without leaving the Concrete ecosystem, and the thing you prove about is the thing that actually runs.

That is a practical middle ground between "no verification" and "rewrite everything in a proof assistant." Most code does not need proofs. But for the code that does, having a real bridge changes what is possible.
