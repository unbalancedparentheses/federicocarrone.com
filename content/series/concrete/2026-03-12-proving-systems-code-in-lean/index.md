+++
title = "Proving systems code in Lean"
slug = "proving-systems-code-in-lean"
date = "2026-03-12"
description = "Verified systems code has always required heroic effort because languages were never designed as proof targets. Concrete is built to change that."
[taxonomies]
keywords=["concrete", "lean", "formal verification", "systems programming", "proofs"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/newton-blake.webp"
header_image_caption = "<em>Newton</em>, William Blake, 1795"
header_image_alt = "A nude figure crouched on a rocky surface at the bottom of the sea, measuring with a compass on a scroll of geometric diagrams"
+++

The seL4 microkernel took roughly 20 person-years to verify. The proof was about 200,000 lines of Isabelle for roughly 10,000 lines of C. That is the current economics of verified systems code: the proof costs an order of magnitude more than the implementation, requires a separate team of specialists, and produces an artifact that is tightly coupled to one specific codebase and hard to maintain as the code evolves.

<!-- more -->

This is not because proofs are inherently impractical. Lean's math library has over a million lines of formalized mathematics maintained by a growing community. The Fiat Cryptography project generates verified, high-performance cryptographic code. Proof technology works. The problem is on the other side: systems languages were never designed to be proof targets. The gap between C and Isabelle, between Rust and Coq, is so wide that bridging it requires heroic effort every single time.

That is the problem [Concrete](https://github.com/unbalancedparentheses/concrete) is designed to solve. Not by making proofs automatic, but by making the language a natural proof target from the start.

## Why verification is hard for existing languages

Consider what it takes to verify a C function in a tool like VST (Verified Software Toolchain). You write C. A separate tool parses it into Coq's representation. You write a specification in Coq. You write the proof in Coq. The connection between the C source and the Coq representation is maintained by the tool, and if the tool's model of C diverges from what your compiler actually does, the proof means less than you think.

Rust is in a better position because it already encodes ownership and borrowing in the type system. Verus, the most mature Rust verification project, lets you add pre/postconditions and loop invariants directly in Rust syntax, then verifies them with an SMT solver. It is impressive work and has produced real verified systems code. But there is a fundamental tension: Rust was not designed for verification, so Verus has to work around language features that resist formal modeling. Unsafe code, trait objects, complex lifetime interactions, implicit Drop, Deref coercions. Each of these requires the verifier to either model faithfully (expensive) or assume away (gap in trust).

F* and Dafny take a different approach: build a language where verification is first-class. Both succeed at this. Neither is a conventional systems language. F* compiles to C or WebAssembly through extraction, but the programming model is fundamentally that of a proof assistant with systems features, not a systems language with proof features. Dafny targets .NET and does not give you manual memory control.

The pattern across all of these: either you start with a systems language and bolt verification on top (hard, leaky), or you start with a verification language and try to extract systems code (loses low-level control). Nobody starts with a systems language that is also a native proof target.

## A compiler that is already a theorem prover

Concrete's compiler is written in Lean 4. This is the structural decision that makes everything else possible.

After parsing and elaboration, every Concrete program is represented as Core IR, a small, explicit, fully typed intermediate representation. Core is defined as Lean inductive types:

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

This is not a foreign object imported into Lean through FFI or serialization. It is native Lean data. The same data that the compiler manipulates during elaboration, type checking, and lowering is the data you would write proofs about. There is no translation step, no model gap, no separate tool that might diverge from the real compiler.

All surface sugar is gone by the time code reaches Core. Method calls become plain function calls. `?` becomes explicit match-and-return. `->` becomes dereference-then-field-access. Borrows, moves, and destroys are explicit operations. What remains is small enough to formalize and explicit enough to reason about.

The compiler pipeline has hard boundaries:

```
Parse → Resolve → Check → Elaborate → CoreCheck → Mono → Lower → SSA → Emit
```

Core is the semantic authority. Everything before it is surface convenience. Everything after it is lowering toward machine code. That makes Core the natural proof boundary.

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

After elaboration, this becomes a Core term: a `CExpr` value in Lean. The compiler already produces this. To prove something about it, you need two things that do not exist yet: formal evaluation semantics for Core, and the proof itself.

The evaluation semantics would be a Lean definition that says what Core expressions mean:

```lean
-- Sketch, not real code yet
inductive Eval : Env → CExpr → Value → Prop where
  | intLit : Eval env (.intLit n ty) (.int n)
  | binOp : Eval env lhs (Value.int a) →
            Eval env rhs (Value.int b) →
            Eval env (.binOp .add lhs rhs ty) (.int (a + b))
  -- ...
```

Once that exists, you could state and prove:

```lean
theorem reverse_length (xs : List α) :
    length (reverse xs) = length xs := by
  -- proof using Lean's standard list lemmas
```

The key insight: this proof uses Lean's existing math library. You do not need to rebuild list theory from scratch. Lean already has thousands of lemmas about lists, natural numbers, ordering, and algebraic structures. The proof bridge lets you apply all of that to code that compiles down to real machine instructions with explicit ownership, no GC, and no runtime.

## Why Concrete's design helps

This approach is not just "write the compiler in Lean and hope." Several design decisions make verification structurally easier in Concrete than in other systems languages.

**Linear types simplify reasoning about state.** In Rust, reasoning about ownership requires modeling Drop, implicit destructors that run at scope exit. In Concrete, owned values must be consumed exactly once, and cleanup is explicit with `destroy` and `defer`. There is no invisible control flow at scope boundaries. When you formalize Core, what you see is what executes.

**Capabilities make effects visible.** A function with no capability annotations is pure. A function annotated `with(File)` can do file I/O. This is not a convention; it is enforced by the type system. For proofs, this means you can identify the pure fragment of any codebase mechanically and prove properties about it without modeling the entire operating system.

**Trust boundaries mark proof boundaries.** Concrete has three levels: safe code (the compiler guarantees everything), `trusted` code (pointer-level implementation behind a safe API), and `Unsafe` (foreign calls and raw system access). These are exactly the boundaries a proof system needs. You prove the safe layer. You state axioms about the trusted layer. You treat Unsafe as opaque. The language already tells you where each boundary is.

**No hidden complexity.** No operator overloading, no implicit conversions, no closures, no exceptions, no trait objects, no Deref coercions. Each of these would be something the formal semantics has to model. By not having them, Core stays small and the formalization stays tractable.

## What this makes possible

The important thing is not that proofs exist. Proofs have existed for decades. The important thing is that the code being proved is the same kind of code you would actually want to run in production. That changes what is practical.

A sorting function in Concrete has explicit ownership, compiles to native code, and can be proved correct against Lean's ordering lemmas. A parser and formatter can be proved to round-trip correctly, not on an abstract model, but on the actual library code that ships. A capability-boundary enforcer can be proved to never grant authority it was not given. A resource manager can be proved to always close what it opens.

These are not hypothetical. They are the specific proof targets that Concrete's architecture is designed to support. The proofs would use Lean's existing theorem library, which is large, actively maintained, and growing. You do not need to build a verification ecosystem from scratch. You connect systems code to one that already exists.

## What exists today and what does not

I want to be honest about where this stands.

What exists: the compiler is written in Lean 4 (~15,500 lines). Core IR is defined as Lean inductive types. The pipeline has explicit boundaries. CoreCheck validates semantic invariants. 488 tests pass. The language compiles real programs. Audit reports for capabilities, unsafe boundaries, allocation, and layout are implemented.

What does not exist: formal evaluation semantics for Core. A typing judgment as a Lean proposition. Any actual proof about any Concrete program. The bridge is structurally sound but the formal layer has not been built.

The path forward is staged:

**Stage 1: formalize a pure Core fragment.** Integer and boolean literals, binary operations, let bindings, function calls, pattern matching. This is a small target. The Core IR for this subset has maybe 15 constructors.

**Stage 2: one proof of one function.** Something trivial. A function that sums a list or checks if a number is even. The proof itself is not the point. The point is exercising the full pipeline: Concrete source to Core to Lean proof. One real proof validates the entire approach.

**Stage 3: grow the provable fragment.** Structs, enums, borrows, loops. Each extension makes more Concrete code provable.

**Stage 4: connect compiler proofs to program proofs.** Prove that CoreCheck establishes the invariants the proof framework assumes. Prove that elaboration preserves meaning. Prove that lowering to SSA preserves semantics. This is where the language trust and the program trust meet.

## Where it gets harder

Pure functions over algebraic data types are the easiest proof target. Arithmetic, structural transformations, parsers over bounded inputs. The first proofs should live here.

FFI is opaque. Foreign functions are black boxes to the proof system. You can model their contracts as axioms, but you cannot verify them. This is honest: the proof tells you exactly where the trust boundary is.

`Unsafe` and `trusted` code require trusted assumptions. By definition, this code does things the type system cannot fully track. But Concrete already marks where these boundaries are, so the proof framework knows exactly what it is and is not verifying.

Mutable heap code is provable but harder. Separation logic or similar frameworks can model heap operations, but the formalization cost goes up. This is a later-stage problem, not a blocker.

Concurrency is the hardest case and the last thing to formalize. Real concurrency proofs require explicit models of scheduling, memory ordering, and synchronization. Concrete defers concurrency to later phases of the language for exactly this reason.

## The landscape

I do not want to overstate how novel this is. Other projects are working on related problems.

Verus is the closest comparison in the Rust world: verified systems programming with SMT-based automation. It works within Rust's existing ecosystem, which is a huge practical advantage. The tradeoff is that it inherits Rust's complexity and its SMT solver is a black box whose behavior is hard to predict. Concrete's approach trades ecosystem maturity for a simpler language and a transparent proof system.

Fiat Cryptography generates verified C code from Coq specifications. It solves a real problem (verified crypto primitives) and is deployed in production. But it generates code rather than verifying code that humans write and maintain. The workflow is specification-first, not implementation-first.

CertiKOS proved a concurrent OS kernel in Coq. Heroic effort, important result. Not a reusable approach for general systems programming.

RefinedC verifies C code against separation-logic specifications in Coq. It handles real C including pointers and structs. The limitation is C itself: the semantic model is enormous because C is enormous.

Concrete's bet is different from all of these: make the systems language small and explicit enough that formalization is not heroic. Do not verify programs written in a language that resists formal modeling. Build a language where formal modeling is a natural consequence of the design.

That bet has not been validated yet. The first proof will be the real test.
