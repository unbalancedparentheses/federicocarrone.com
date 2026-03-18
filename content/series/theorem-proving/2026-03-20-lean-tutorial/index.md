+++
title = "Writing Your First Proofs in Lean"
slug = "writing-your-first-proofs-in-lean"
date = "2026-03-20"
draft = true
description = "A hands-on introduction to proving things in Lean 4. We start from zero, prove basic facts about natural numbers, and build up to understanding tactics, induction, and what makes Lean different from ordinary programming."
[taxonomies]
keywords=["lean", "theorem proving", "formal verification", "tactics", "induction", "lean 4"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/the-astronomer.webp"
header_image_caption = "<em>The Astronomer</em>, Johannes Vermeer, 1668"
header_image_alt = "A scholar in a dark room reaches toward a celestial globe, bathed in soft light from a window"
+++

The [first article](/series/theorem-proving/propositions-are-types-proofs-are-programs/) in this series explained the Curry-Howard correspondence. The [second](/series/theorem-proving/building-a-tiny-theorem-prover-in-python/) and [third](/series/theorem-proving/programming-a-mini-lean-in-julias-type-system/) built tiny theorem provers from scratch to show the architecture. Now we use the real tool.

This article is a hands-on introduction to Lean 4. By the end, you'll have written proofs about natural numbers, used tactics to automate the boring parts, and understood why Lean feels different from ordinary programming.

<!-- more -->

## What Lean Feels Like at First

The first time you open Lean, it feels like programming with one important thing missing: nothing runs.

You write something that looks like code, but Lean treats it as a proof term. Instead of asking "what does this compute?", it asks "does this inhabit the proposition I claimed?" If the answer is yes, the theorem is proved. If the answer is no, Lean stops and shows you the mismatch.

That is the right mindset for everything that follows. Lean is not a weird calculator. It is a language for building evidence.

## The Smallest Possible Term

Start with something completely familiar:

```lean
#check (fun n : Nat => n)
```

Lean tells you this term has type:

```lean
Nat -> Nat
```

That is just the identity function on natural numbers. Nothing deep yet. But it shows the basic mechanism: Lean is always checking whether a term inhabits a type.

## The First Real Theorem

Now switch from data to propositions, where the Curry-Howard picture becomes visible:

```lean
theorem keep_first (A B : Prop) : A -> B -> A :=
  fun hA hB => hA
```

Read it slowly:

- `A` and `B` are propositions
- we assume `A`
- we assume `B`
- we return the evidence for `A`

So the theorem says: if `A` is true and `B` is true, then `A` is true.

This is a good first proof because it does not need any tactics. It makes the term-level nature of proof completely explicit.

That one example already shows the whole Curry-Howard picture in miniature:

- the theorem statement is a type
- the proof is a term of that type
- checking the proof is type-checking the term

## Terms First, Tactics Second

Lean supports two broad proof styles:

- **term proofs**, where you write the proof object directly
- **tactic proofs**, where you manipulate a proof state interactively

The previous theorem as a tactic proof looks like this:

```lean
theorem keep_first_tac (A B : Prop) : A -> B -> A := by
  intro hA
  intro hB
  exact hA
```

This is the same proof. The difference is only the interface.

- `intro` moves assumptions from the goal into the local context
- `exact` closes the goal with a term already in scope

Tactics feel less elegant at first, but they scale better once proofs become longer. They let you work with the current goal step by step instead of writing the whole term in one shot.

## Equality and `rfl`

The first genuinely Lean-specific thing most people learn is `rfl`.

```lean
theorem one_plus_one : 1 + 1 = 2 := by
  rfl
```

`rfl` means reflexivity: both sides reduce to the same normal form, so equality holds by computation.

This is one of the most important ideas in Lean. A lot of proving is not "deep reasoning." It is getting both sides of a statement into forms that Lean's reduction machinery can already recognize as equal.

That is why theorem proving in practice is always a mix of:

- writing down the right theorem
- simplifying the goal
- letting computation do as much work as possible

## Rewriting

The next move is rewriting one equality into another.

```lean
theorem add_zero_twice (n : Nat) : (n + 0) + 0 = n := by
  rw [Nat.add_zero]
  rw [Nat.add_zero]
```

`rw` means: use an equality as a rewrite rule.

The first rewrite changes `(n + 0) + 0` into `n + 0`.
The second changes `n + 0` into `n`.

This is where Lean starts to feel less like programming and more like symbolic transformation. You are not executing a function. You are changing the goal by applying proven equalities.

## Simplification

Repeated rewriting gets old quickly. That is what `simp` is for.

```lean
theorem add_zero_twice_simp (n : Nat) : (n + 0) + 0 = n := by
  simp
```

`simp` is Lean's general-purpose simplifier. It applies a large collection of known simplification lemmas automatically.

This is the first point where the difference between a toy prover and Lean becomes obvious. In a tiny kernel you do everything by hand. In Lean, the kernel is still small, but layers of automation sit on top of it and save enormous amounts of work.

## Induction

Eventually computation and rewriting are not enough. Then you need induction.

Here is the shape:

```lean
theorem add_zero (n : Nat) : n + 0 = n := by
  induction n with
  | zero =>
      rfl
  | succ n ih =>
      simp [Nat.add, ih]
```

Do not worry yet about the exact names in the simplifier. Focus on the structure.

`induction n with` splits the proof into:

- the `zero` case
- the `succ` case, where you get an induction hypothesis `ih`

That is mathematical induction in executable form:

- prove the base case
- assume the theorem for `n`
- prove it for `n + 1`

This is the moment where the earlier articles should click together:

- in the Python article, induction looked like recursion in a checker
- in the Julia article, universal proofs recursed over `Nat`
- in Lean, you get induction directly as a proof tool because the language is built for it

## What Makes Lean Feel Different from Programming

Three things:

1. **The goal is always visible.**
   You are not just writing code. You are trying to inhabit one specific type.

2. **Context matters more than control flow.**
   The local hypotheses in scope often matter more than the sequence of commands you typed.

3. **Automation is layered on top of a tiny core.**
   `rfl`, `rw`, `simp`, and `induction` feel high-level, but underneath Lean is still checking a proof term against a small kernel.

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

- I probably need `intro`
- after two `intro`s, I should have `A` in the context
- then `exact` that hypothesis

The tactics are not the logic. They are the interface.

## Where to Go Next

After these first proofs, the next things worth learning are:

- `cases` for splitting on inductive data
- `constructor` for building structured proofs
- `have` for introducing intermediate lemmas
- `apply` for working backwards from the goal
- `simp` and `rw` well enough that arithmetic proofs stop feeling manual

At that point Lean starts to become genuinely pleasant instead of merely impressive.

The real shift is this: once you stop seeing proofs as ceremonial and start seeing them as typed constructions, Lean becomes much easier to reason about.

It is still hard. But it is hard in the same way programming is hard: because the details matter, not because the activity is mysterious.
