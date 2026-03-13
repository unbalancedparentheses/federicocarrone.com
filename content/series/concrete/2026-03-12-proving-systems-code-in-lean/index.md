+++
title = "Toward proving systems code in Lean with Concrete"
slug = "proving-systems-code-in-lean"
date = "2026-03-12"
description = "Verified systems code still requires heroic effort because languages were rarely designed as proof targets. Concrete is an attempt to change that."
[taxonomies]
keywords=["concrete", "lean", "formal verification", "systems programming", "proofs"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/newton-blake.webp"
header_image_caption = "<em>Newton</em>, William Blake, 1795"
header_image_alt = "A nude figure crouched on a rocky surface at the bottom of the sea, measuring with a compass on a scroll of geometric diagrams"
+++

The seL4 microkernel took roughly 20 person-years to verify. About 200,000 lines of Isabelle proof for roughly 10,000 lines of C. The proof cost an order of magnitude more than the implementation, required a separate team of specialists, and produced an artifact tightly coupled to one codebase. Those are the current economics of verified systems code.

<!-- more -->

Proof technology is not the bottleneck. Fiat Cryptography generates verified primitives that ship in real browsers. Mathlib has formalized an enormous amount of mathematics in Lean. The bottleneck is on the systems side: the languages were never designed to be proof targets, and the gap between C and Isabelle, between Rust and Coq, requires heroic effort to bridge every single time.

[Concrete](https://github.com/unbalancedparentheses/concrete) is my attempt to close that gap. My claim is that if the compiler lives inside a theorem prover and the language stays small, the cost of verification should come down because you are no longer dragging code across two representations and two toolchains.

## Why verification is hard for existing languages

To verify a C function using VST (Verified Software Toolchain), you write C, then a separate tool parses it into Coq's representation, then you write a specification and a proof in Coq. The connection between the C source and Coq is maintained by the tool. If the tool's model of C diverges from what your compiler actually does, the proof means less than you think.

Rust is in a better position because ownership and borrowing are already in the type system. Verus, the most prominent Rust verification project, lets you add pre/postconditions and loop invariants directly in Rust syntax, then verifies them with an SMT solver. Impressive work. But Rust was not designed for verification, so Verus has to work around language features that resist formal modeling: unsafe code, trait objects, complex lifetime interactions, implicit Drop, Deref coercions. The verifier either models each of these faithfully (expensive) or assumes them away (gap in trust).

F* and Dafny went the other direction: build a language where verification is first-class. Both succeed at this. Neither gives you manual memory control or compiles to native code the way a systems programmer would expect. F* extracts to C or WebAssembly, but you are programming in a proof assistant. Dafny targets C#, Java, Go, Python, and Rust, but the abstraction level is wrong for systems work.

So those are still the two usual choices: bolt verification onto a systems language, or extract systems code from a verification language. ATS came closest to being both, with dependent types, theorem proving, and manual memory in one place, but it never really caught on. The problem is still sitting there.

## A compiler written in a theorem prover

Concrete's compiler is written in Lean 4. This does not mean the compiler proves things about your programs today. What it means is structural: the compiler's internal representations are native Lean data, which makes them plausible targets for Lean proofs.

After parsing and elaboration, every Concrete program becomes Core IR, a small, explicit, fully typed intermediate representation defined as Lean inductive types:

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
  -- ... ~40 constructors total
```

This is native Lean data, not a foreign object imported through FFI or serialization. The same types the compiler manipulates during elaboration, type checking, and lowering are the types you would write proofs about. No translation step, no separate tool that could silently diverge from the compiler's actual representation.

A gap remains. Once formal evaluation semantics are defined for Core, those semantics could in principle diverge from what the compiler's lowering passes actually do. But this gap is much narrower than the one between C and Coq. It is a single artifact boundary within a single codebase, not a chasm between two unrelated tools. Closing it (proving that lowering preserves the formal semantics) is itself a well-defined proof target.

This does not make proofs easy. It just changes where the hard part is. Instead of spanning two ecosystems and two semantics, you are working inside one compiler, one IR, one formalization target.

All surface sugar is gone by the time code reaches Core. Method calls become plain function calls. `?` becomes explicit match-and-return. `->` becomes dereference-then-field-access. Borrows, moves, and destroys are explicit operations. What remains is small enough to formalize and explicit enough to reason about.

The compiler pipeline has hard boundaries:

```
Parse → Resolve → Check → Elaborate → CoreCheck → Mono → Lower → SSA → Emit
```

Core is the semantic authority. Everything before it is surface convenience; everything after it is lowering toward machine code.

## What a proof would look like

Say you write a function in Concrete that reverses a list:

```
fn reverse<T>(xs: List<T>) -> List<T> {
    let mut acc: List<T> = List::Nil
    for x in xs {
        acc = List::Cons(x, acc)
    }
    return acc
}
```

After elaboration, this becomes a `CExpr` value in Lean. The compiler already produces this. To prove something about it, you still need three missing pieces.

First, formal evaluation semantics for Core. A Lean definition that says what Core expressions mean:

```lean
-- Sketch, not real code yet
inductive Eval : Env → CExpr → Value → Prop where
  | intLit : Eval env (.intLit n ty) (.int n)
  | binOp : Eval env lhs (Value.int a) →
            Eval env rhs (Value.int b) →
            Eval env (.binOp .add lhs rhs ty) (.int (a + b))
  -- ...
```

Second, a connection between Core code and ordinary Lean mathematics. You need to show that "this Core term, when evaluated" means the same thing as "this Lean function over Lean lists." This is the hardest part of the bridge, the place where executable Concrete code meets the mathematical specification you actually want to prove about it.

Third, the proof itself. Once the first two pieces exist for a given function, you can state and prove:

```lean
theorem reverse_length (xs : List α) :
    length (concreteFn_reverse xs) = length xs := by
  -- proof using Lean's standard list lemmas
  -- concreteFn_reverse is the Lean-level interpretation
  -- of the Concrete function's Core representation
```

The payoff is that you get to lean on Lean. Lists, natural numbers, ordering, algebraic structures: that machinery already exists. You are not rebuilding it just to verify one parser or one container. You are reusing it on code that compiles down to native machine instructions with explicit ownership, no GC, no runtime. Building the connection layer is real work, but at least it is work you only want to pay for once.

## Why Concrete's design helps

Writing the compiler in Lean is necessary but not sufficient. If Concrete had the same feature surface as Rust or C++, the Core IR would be enormous and the formalization would be just as painful. What makes the approach plausible is that Concrete is deliberately small.

In Rust, reasoning about ownership requires modeling Drop: implicit destructors that run at scope exit, invisible control flow the programmer never wrote. In Concrete, owned values must be consumed exactly once and cleanup is explicit with `destroy` and `defer`. When you formalize Core, what you see is what executes.

Capabilities make effects visible in the type system. If a function has no capability annotations, it is pure; the compiler enforces that. `with(File)` means file I/O. That matters because I can mechanically carve out the pure fragment of a codebase and reason about it without dragging the operating system into the proof.

The trust boundaries also give me proof boundaries for free. Safe code is what the compiler guarantees. `trusted` code hides pointer-level implementation behind a safe API. `Unsafe` covers foreign calls and raw system access. I do not have to infer where trust enters the picture because the language already marks it.

No operator overloading, no implicit conversions, no closures, no exceptions, no trait objects, no Deref coercions. Every one of those would be something the formal semantics has to model. Concrete does not have them. I think a language can be useful without these features and provable because it lacks them.

## What this would make possible

None of this exists yet. I am not claiming everything becomes provable. I am claiming that some production systems code could become provable without the heroic translation overhead that makes it impractical today.

If you want a verified sorting function right now, the choices are not great. You can write it in Coq and extract to OCaml, which gives up low-level control. Or you can write it in C and spend months proving it in VST. What I want to test with Concrete is whether there is a third path: write a sorting function with explicit ownership that compiles to native code, then prove it correct in Lean against standard ordering lemmas. If that works, the same pattern should extend to parser/formatter round-trip proofs, capability-boundary enforcement, and resource management invariants.

What matters in each of these cases is that the code being proved is the kind of code you would actually ship, not a high-level model that gets translated into something else for production. And the proofs connect to Lean's existing theorem library rather than requiring a bespoke verification ecosystem.

## What exists today and what does not

I want to be honest about where this stands.

What exists: the compiler (~15,500 lines of Lean 4), Core IR as Lean inductive types, explicit pipeline boundaries, CoreCheck validating semantic invariants, 488 passing tests, real compiled programs, and audit reports for capabilities, unsafe boundaries, allocation, and layout.

What does not exist: formal evaluation semantics for Core, a typing judgment as a Lean proposition, or any actual proof about any Concrete program. The bridge is structurally promising. The formal layer has not been built.

The path forward is staged.

**Stage 1: formalize a pure Core fragment.** Integer and boolean literals, binary operations, let bindings, function calls, pattern matching. The Core IR for this subset has maybe 15 constructors. Small enough to formalize in weeks, not months.

**Stage 2: one proof of one function.** I want to take something trivial, like summing a list, and push it through the full pipeline: Concrete source to Core to Lean proof. The proof itself does not matter. What matters is whether the pipeline actually works end to end.

**Stage 3: grow the provable fragment.** Structs, enums, borrows, loops. Each extension makes more Concrete code provable.

**Stage 4: connect compiler proofs to program proofs.** Prove that CoreCheck establishes the invariants the proof framework assumes. Prove that elaboration preserves meaning. Prove that lowering to SSA preserves semantics. This is where language trust meets program trust.

## Where it gets harder

Pure functions over algebraic data types are the easiest proof target: arithmetic, structural transformations, parsers over bounded inputs. The first proofs should live here.

FFI, `Unsafe`, and `trusted` code all sit outside the proof boundary. Foreign functions are black boxes. `trusted` and `Unsafe` code do things the type system cannot fully track. You model their contracts as axioms and you do not pretend otherwise. I actually think this is a feature, not a limitation: the proof tells you exactly where you are trusting something you have not verified.

Mutable heap code is where things start getting expensive again. Separation logic can model it. I would rather earn the right to worry about that later.

Concurrency is last. Real concurrency proofs need explicit models of scheduling, memory ordering, and synchronization, and I do not want to formalize any of that before the simpler cases work well. Concrete defers concurrency to later phases of the language for this reason.

## The bet

Everybody in this area is paying somewhere. Verus inherits all of Rust. Fiat Cryptography gives you generated code rather than code a human wrote directly. CertiKOS put years into one verified kernel. RefinedC models all of C, which sounds exhausting because it is.

Concrete picks a different point. Do not verify programs in a language that resists formal modeling. Build the language so that formal modeling follows from the design. Keep it small enough that formalization is work, not heroism.

This is a bet, not a result. The architecture is in place but the formalization is not. One real proof of one real function will tell me whether the bridge actually works or whether the gap between "structurally ready" and "practically useful" is larger than it looks. That proof is the next thing that matters.
