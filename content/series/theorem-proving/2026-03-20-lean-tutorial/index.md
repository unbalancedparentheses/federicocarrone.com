+++
title = "Writing Your First Proofs in Lean"
slug = "writing-your-first-proofs-in-lean"
date = "2026-03-20"
draft = true
description = "The same three theorems you proved by hand in Python and Julia, now in Lean 4. This is where the series pays off: real proofs, real automation, same ideas."
[taxonomies]
keywords=["lean", "theorem proving", "formal verification", "tactics", "induction", "lean 4"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/the-astronomer.webp"
header_image_caption = "<em>The Astronomer</em>, Johannes Vermeer, 1668"
header_image_alt = "A scholar in a dark room reaches toward a celestial globe, bathed in soft light from a window"
+++

The [first article](/series/theorem-proving/propositions-are-types-proofs-are-programs/) in this series explained the Curry-Howard correspondence: propositions are types, proofs are programs. The [second](/series/theorem-proving/building-a-tiny-theorem-prover-in-python/) built a tiny theorem prover from scratch in Python. The [third](/series/theorem-proving/programming-a-mini-lean-in-julias-type-system/) embedded the same ideas inside Julia's type system.

Now we use the real tool. This article takes the exact same theorems you proved by hand in Python and shows them in Lean 4. You will see what changes (syntax, tactics, automation) and what stays the same (the underlying logic, the types-as-propositions picture, the kernel architecture).

<!-- more -->

## The Same Three Theorems

In the Python article, we proved three things:

1. `A -> A` (if A then A)
2. `A -> B -> A` (if A and B, then A)
3. `(A -> B) -> (B -> C) -> A -> C` (composition of implications)

We built each proof as a lambda term and fed it to a 30-line type checker. If the checker accepted the term, the proof was valid.

Lean works the same way. The difference is that Lean's kernel is much more powerful, and there are layers of automation on top. But underneath, it is still: construct a term, check its type.

Let's prove all three.

## Proof 1: A -> A

In Python, the proof was:

```python
identity = Lam("x", A, Var("x"))
# inferred type: Arrow(Atom("A"), Atom("A"))
```

In Lean:

```lean
theorem identity (A : Prop) : A -> A :=
  fun hA => hA
```

Same structure. `fun hA => hA` is a lambda that takes evidence of `A` and returns it. The type `A -> A` is both the function signature and the logical claim. The term is both the program and the proof.

In the Python prover, we had to call `infer({}, identity)` to check the proof. In Lean, writing `theorem` triggers the type checker automatically. If the term does not inhabit the claimed type, the file does not compile.

## Proof 2: A -> B -> A

In Python:

```python
proof = Lam("x", A, Lam("y", B, Var("x")))
# inferred type: Arrow(A, Arrow(B, A))
```

In Lean:

```lean
theorem keep_first (A B : Prop) : A -> B -> A :=
  fun hA _hB => hA
```

Ignore the second assumption, return the first. The proof term is identical in structure to the Python version. The only difference is syntax: `fun` instead of `Lam`, `=>` instead of a comma, underscores for unused bindings.

Now here is where Lean starts to diverge. The same proof as a **tactic proof**:

```lean
theorem keep_first_tac (A B : Prop) : A -> B -> A := by
  intro hA
  intro _hB
  exact hA
```

This is the same proof, but written as a sequence of commands instead of a direct term:

- `intro hA` moves the first assumption from the goal into the local context
- `intro _hB` moves the second
- `exact hA` closes the goal with a term already in scope

The Python prover has no tactic system. You write the proof term or you write nothing. Lean gives you both options: write the term directly, or use tactics to construct it step by step. Tactics feel less elegant at first, but they scale better once proofs get longer.

## Proof 3: (A -> B) -> (B -> C) -> A -> C

This was the most complex proof in the Python article:

```python
compose = Lam(
    "f", Arrow(A, B),
    Lam(
        "g", Arrow(B, C),
        Lam(
            "x", A,
            App(Var("g"), App(Var("f"), Var("x")))
        )
    )
)
```

In Lean:

```lean
theorem compose (A B C : Prop) : (A -> B) -> (B -> C) -> A -> C :=
  fun hAB hBC hA => hBC (hAB hA)
```

Function application in Lean is just juxtaposition: `hAB hA` applies `hAB` to `hA`. No `App(Var("f"), Var("x"))` wrapper needed. The proof is a one-liner instead of a nested tree.

The tactic version:

```lean
theorem compose_tac (A B C : Prop) : (A -> B) -> (B -> C) -> A -> C := by
  intro hAB hBC hA
  apply hBC
  apply hAB
  exact hA
```

Here `apply` works backwards from the goal. The goal is `C`. `apply hBC` says "I have `B -> C`, so if I can prove `B`, I'm done." Now the goal becomes `B`. `apply hAB` says "I have `A -> B`, so if I can prove `A`, I'm done." Now the goal becomes `A`. `exact hA` closes it.

Working backwards from the goal is a tactic idiom that has no analog in the Python prover. It is one of the things that makes Lean proofs more natural than raw term construction.

## What You Just Saw

Three theorems, three proofs, in two systems. The logic is the same. The checker is the same kind of machine. But Lean gives you:

- **Cleaner syntax.** `fun hA => hA` instead of `Lam("x", A, Var("x"))`.
- **Tactics.** `intro`, `exact`, `apply` let you construct proofs step by step instead of writing the whole term at once.
- **Backwards reasoning.** `apply` lets you work from the goal toward the hypotheses, which is often more natural than forward construction.

Everything from this point on is what the Python prover *cannot* do.

## Beyond Implication: Equality and Computation

The Python prover handles only implication. It cannot talk about equality, numbers, or computation inside types. Lean can.

```lean
theorem one_plus_one : 1 + 1 = 2 := by
  rfl
```

`rfl` means reflexivity: both sides reduce to the same normal form, so equality holds by computation. Lean evaluates `1 + 1` to `2`, sees that both sides are identical, and closes the goal.

This is one of the most important ideas in Lean. A lot of proving is not deep reasoning. It is getting both sides of a statement into forms that Lean's reduction machinery can recognize as equal. In the Julia article, proving 1 + 1 = 2 took four steps of manual axiom chaining. In Lean, the kernel does the reduction automatically.

## Rewriting

When `rfl` is not enough, you can rewrite one equality into another.

```lean
theorem add_zero_twice (n : Nat) : (n + 0) + 0 = n := by
  rw [Nat.add_zero]
```

`rw` means: use an equality as a rewrite rule. `Nat.add_zero` is the lemma that `n + 0 = n`. Lean applies it to all matching subterms in the goal, closing it in one step.

This is where Lean starts to feel less like programming and more like symbolic transformation. You are not executing a function. You are changing the goal by applying proven equalities.

## Simplification

Repeated rewriting gets old quickly. That is what `simp` is for.

```lean
theorem add_zero_twice_simp (n : Nat) : (n + 0) + 0 = n := by
  simp
```

`simp` is Lean's general-purpose simplifier. It applies a large collection of known simplification lemmas automatically. This is the first point where the gap between a toy prover and Lean becomes unmistakable. In the Python prover, you do everything by hand. In the Julia article, every step is a manual axiom chain. In Lean, `simp` handles the routine work.

## Induction

Eventually computation and rewriting are not enough. Then you need induction.

```lean
theorem add_zero (n : Nat) : n + 0 = n := by
  induction n with
  | zero =>
      rfl
  | succ n ih =>
      simp
```

`induction n with` splits the proof into:

- the `zero` case
- the `succ` case, where you get an induction hypothesis `ih`

That is mathematical induction in executable form: prove the base case, assume the theorem for `n`, prove it for `n + 1`.

This is the moment where the earlier articles should click together:

- In the Python article, we could not do induction at all. The prover only handled propositional logic.
- In the Julia article, induction looked like recursion over `Nat` types, and every step was a manual axiom chain.
- In Lean, `induction` is a built-in tactic, and `simp` handles the routine cases. The same idea, but with the mechanical drudgery removed.

## What Makes Lean Feel Different from Programming

Three things:

1. **The goal is always visible.** You are not just writing code. You are trying to inhabit one specific type. At every step, Lean shows you what remains to be proved.

2. **Context matters more than control flow.** The local hypotheses in scope often matter more than the sequence of commands you typed.

3. **Automation is layered on top of a tiny core.** `rfl`, `rw`, `simp`, and `induction` feel high-level, but underneath Lean is still checking a proof term against a small kernel. The same architecture as the Python and Julia provers, just with much better tooling.

That is why Lean can feel alien at first. Ordinary programming trains you to think in terms of execution. Lean trains you to think in terms of evidence.

## A Good Way to Learn

The wrong way to learn Lean is to memorize tactics as magic commands.

The better way is:

1. Look at the goal.
2. Ask what shape of term would inhabit it.
3. Use tactics only to help construct that term.

So when you see:

```lean
⊢ A -> B -> A
```

you should think:

- This is an implication, so I probably need `intro`
- After two `intro`s, I should have `A` in the context
- Then `exact` that hypothesis

You already know this from the Python article. The proof term is `fun hA _hB => hA`. The tactics are just an interface for building that same term incrementally.

## Where to Go Next

After these first proofs, the next things worth learning are:

- `cases` for splitting on inductive data
- `constructor` for building structured proofs
- `have` for introducing intermediate lemmas
- `apply` for working backwards from the goal
- `omega` for automatically solving linear arithmetic
- `simp` and `rw` well enough that arithmetic proofs stop feeling manual

At that point Lean starts to become genuinely pleasant instead of merely impressive.

The real shift is this: once you stop seeing proofs as ceremonial and start seeing them as typed constructions, Lean becomes much easier to reason about. And if you have followed this series from the beginning, you already have that mental model. The Python prover gave you the architecture. The Julia prover gave you the trust boundary. Lean gives you the automation to work at scale.

It is still hard. But it is hard in the same way programming is hard: because the details matter, not because the activity is mysterious.
