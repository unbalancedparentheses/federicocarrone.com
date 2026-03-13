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

The seL4 microkernel took roughly 20 person-years to verify. About 200,000 lines of Isabelle proof for roughly 10,000 lines of C. That is the current economics of verified systems code: the proof costs an order of magnitude more than the implementation, requires a separate team of specialists, and produces an artifact tightly coupled to one codebase.

<!-- more -->

Proof technology itself is not the bottleneck. The Fiat Cryptography project generates verified, high-performance cryptographic primitives that ship in real browsers. Lean's Mathlib has formalized an enormous amount of mathematics and keeps growing. The bottleneck is on the systems side: the languages were never designed to be proof targets. The gap between C and Isabelle, between Rust and Coq, is so wide that bridging it requires heroic effort every single time.

That is the problem [Concrete](https://github.com/unbalancedparentheses/concrete) is trying to solve. Not by making proofs automatic, but by making the language a more natural proof target from the start.

## Why verification is hard for existing languages

Consider what it takes to verify a C function using VST (Verified Software Toolchain). You write C. A separate tool parses it into Coq's representation. You write a specification in Coq. You write the proof in Coq. The connection between the C source and the Coq representation is maintained by the tool, and if the tool's model of C diverges from what your compiler actually does, the proof means less than you think.

Rust is in a better position because ownership and borrowing are already in the type system. Verus, the most prominent Rust verification project, lets you add pre/postconditions and loop invariants directly in Rust syntax, then verifies them with an SMT solver. It is impressive work. But there is a fundamental tension: Rust was not designed for verification, so Verus has to work around language features that resist formal modeling. Unsafe code, trait objects, complex lifetime interactions, implicit Drop, Deref coercions. Each requires the verifier to either model faithfully (expensive) or assume away (gap in trust).

F* and Dafny take a different approach: build a language where verification is first-class. Both succeed at this. Neither is a conventional systems language. F* compiles to C or WebAssembly through extraction, but the programming model is that of a proof assistant with systems features, not a systems language with proof features. Dafny has multiple backends (C#, Java, Go, Python, Rust) but none give you manual memory control.

The pattern is stable: either you start with a systems language and bolt verification on top, or you start with a verification language and try to extract systems code. ATS (Applied Type System) is the closest precedent for trying to be both: dependent types, theorem proving, and manual memory management in one package. But ATS never achieved wide adoption, partly because the language is genuinely difficult, and partly because its proof obligations live inside the same language rather than connecting to a broader theorem prover ecosystem with its own libraries and community. The core problem remains open.

## A compiler written in a theorem prover

Concrete's compiler is written in Lean 4. That does not mean the compiler proves things about your programs today. What it means is structural: the compiler's internal representations are native Lean data, which makes them plausible targets for Lean proofs.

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

This is native Lean data, not a foreign object imported through FFI or serialization. The same types that the compiler manipulates during elaboration, type checking, and lowering are the types you would write proofs about. There is no translation step and no separate tool that could silently diverge from the compiler's representation.

A gap remains: once formal evaluation semantics are defined for Core, those semantics could in principle diverge from what the compiler's lowering passes actually do. That gap is real but much narrower than the one between C and Coq. It is a single artifact boundary within a single codebase, not a chasm between two unrelated tools. And closing it (proving that lowering preserves the formal semantics) is itself a well-defined proof target.

The economic claim here is specific: the win is not that proofs become easy, but that the representation gap shrinks from two ecosystems and two semantics to one compiler, one IR, and one formalization target. That is the overhead that makes verified systems code so expensive today, and it is the overhead this architecture is designed to reduce.

All surface sugar is gone by the time code reaches Core. Method calls become plain function calls. `?` becomes explicit match-and-return. `->` becomes dereference-then-field-access. Borrows, moves, and destroys are explicit operations. What remains is small enough to formalize and explicit enough to reason about.

The compiler pipeline has hard boundaries:

```
Parse → Resolve → Check → Elaborate → CoreCheck → Mono → Lower → SSA → Emit
```

Core is the semantic authority. Everything before it is surface convenience. Everything after it is lowering toward machine code. That makes Core the natural candidate for a proof boundary.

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

Second, a connection between Core code and ordinary Lean mathematics. In plain terms: you need to show that "this Core term, when evaluated" means the same thing as "this Lean function over Lean lists." That is the hardest part of the bridge. It is where you connect executable Concrete code to the mathematical specification you actually want to prove.

Third, the proof itself. Once the first two pieces exist for a given function, you can state and prove:

```lean
theorem reverse_length (xs : List α) :
    length (concreteFn_reverse xs) = length xs := by
  -- proof using Lean's standard list lemmas
  -- concreteFn_reverse is the Lean-level interpretation
  -- of the Concrete function's Core representation
```

The payoff is access to Lean's existing ecosystem. You do not rebuild list theory from scratch. Lean already has thousands of lemmas about lists, natural numbers, ordering, and algebraic structures. The bridge would let you reuse all of that on code that compiles down to native machine instructions with explicit ownership, no GC, and no runtime. The cost is building and maintaining the connection layer between Core terms and mathematical objects. That cost is real, but it amortizes across every function you verify.

## Why Concrete's design helps

Writing the compiler in Lean is necessary but not sufficient. If Concrete had the same feature surface as Rust or C++, the Core IR would be enormous and the formalization would be just as painful. What makes the approach plausible is that Concrete is deliberately small and unusually explicit.

In Rust, reasoning about ownership requires modeling Drop: implicit destructors that run at scope exit, invisible control flow the programmer never wrote. In Concrete, owned values must be consumed exactly once and cleanup is explicit with `destroy` and `defer`. When you formalize Core, what you see is what executes.

Capabilities make effects visible in the type system, not as a convention. A function with no capability annotations is pure, enforced by the compiler. A function annotated `with(File)` can do file I/O. For proofs, this means you can identify the pure fragment of any codebase mechanically and prove properties about it without modeling the operating system.

The trust boundaries also serve as proof boundaries. Safe code is what the compiler guarantees. `trusted` code contains pointer-level implementation behind a safe API. `Unsafe` covers foreign calls and raw system access. You prove the safe layer. You state axioms about the trusted layer. You treat Unsafe as opaque. The language already tells you where each boundary is, so the proof framework does not have to discover them.

And there is no operator overloading, no implicit conversions, no closures, no exceptions, no trait objects, no Deref coercions. Each of these would be something the formal semantics has to model. By not having them, Core stays small and formalization stays tractable. The bet is that a language can be useful without these features and provable because it lacks them.

## What this would make possible

None of this exists yet. The claim is not that everything becomes provable, but that some production systems code becomes provable without heroic translation overhead.

Today, if you want a verified sorting function, you usually choose between two bad tradeoffs: write it in Coq and extract to OCaml, giving up low-level control, or write it in C and spend months proving it in VST. The Concrete thesis is that there may be a third option: write a sorting function with explicit ownership that compiles to native code, then prove it correct in Lean against standard ordering lemmas. The same pattern could apply to parser/formatter round-trip proofs, capability-boundary enforcement, and resource management invariants.

In each case, the code being proved is the kind of code you would actually ship, not a high-level model that gets translated into something else for production. And the proofs connect to Lean's existing theorem library rather than requiring a bespoke verification ecosystem.

## What exists today and what does not

I want to be honest about where this stands.

What exists: the compiler (~15,500 lines of Lean 4), Core IR as Lean inductive types, explicit pipeline boundaries, CoreCheck validating semantic invariants, 488 passing tests, real compiled programs, and audit reports for capabilities, unsafe boundaries, allocation, and layout.

What does not exist: formal evaluation semantics for Core, a typing judgment as a Lean proposition, or any actual proof about any Concrete program. The bridge is structurally promising, but the formal layer has not been built.

The path forward is staged.

**Stage 1: formalize a pure Core fragment.** Integer and boolean literals, binary operations, let bindings, function calls, pattern matching. The Core IR for this subset has maybe 15 constructors. This is small enough to formalize in weeks, not months.

**Stage 2: one proof of one function.** Something trivial, like summing a list or checking if a number is even. The proof itself is not the point. The point is exercising the full pipeline: Concrete source to Core to Lean proof. One real proof would be the first evidence that the approach is worth taking seriously.

**Stage 3: grow the provable fragment.** Structs, enums, borrows, loops. Each extension makes more Concrete code provable.

**Stage 4: connect compiler proofs to program proofs.** Prove that CoreCheck establishes the invariants the proof framework assumes. Prove that elaboration preserves meaning. Prove that lowering to SSA preserves semantics. This is where the language trust and the program trust meet.

## Where it gets harder

Pure functions over algebraic data types are the easiest proof target. Arithmetic, structural transformations, parsers over bounded inputs. The first proofs should live here.

FFI is opaque. Foreign functions are black boxes to the proof system. You can model their contracts as axioms, but you cannot verify them. This is honest: the proof tells you exactly where the trust boundary is.

`Unsafe` and `trusted` code require trusted assumptions. By definition, this code does things the type system cannot fully track. But Concrete already marks where these boundaries are, so the proof framework knows exactly what it is and is not verifying.

Mutable heap code is provable but harder. Separation logic or similar frameworks can model heap operations, but the formalization cost goes up. This is a later-stage problem, not a blocker.

Concurrency is the hardest case and the last thing to formalize. Real concurrency proofs require explicit models of scheduling, memory ordering, and synchronization. Concrete defers concurrency to later phases of the language for exactly this reason.

## The bet

Every project in this space picks a tradeoff. Verus picks Rust's ecosystem and accepts its complexity. Fiat Cryptography picks specification-first generation and accepts that humans do not write the output code. CertiKOS picks full kernel verification and accepts heroic one-off effort. RefinedC picks real C and accepts an enormous semantic model.

Concrete picks a different point: make the systems language small and explicit enough that formalization is not heroic. Do not verify programs written in a language that resists formal modeling. Build a language where formal modeling is a natural consequence of the design.

This is a bet, not a result. The architecture is in place. The formalization is not. One real proof of one real function will tell us whether the bridge actually works or whether the gap between "structurally ready" and "practically useful" is larger than it looks. That proof is the next thing that matters.
