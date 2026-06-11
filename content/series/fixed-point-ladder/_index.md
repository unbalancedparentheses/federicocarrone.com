+++
title = "When Rules Repeat: The Fixed Point Ladder"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 6
draft = true
insert_anchor_links = "left"
description = "A seven-part series on repeated rules, fixed points, attractors, chaos, fractals, power laws, non-ergodicity, number theory, self-reference, life, and markets."
[extra]
complete = false
+++

Start with a rule and apply it again. Sometimes the rule settles. Sometimes it cycles. Sometimes it folds the state space until chaos appears. Sometimes the invariant object is no longer a point but a set, a probability law, a type, a program, a proof, a lineage, or a market regime.

This series follows that one structure through several mathematical worlds. The aim is not to say that everything is secretly the same object. It is to show that two engines keep reappearing: repeated dynamics, where a rule is applied again and again, and representational closure, where a system becomes rich enough to act on descriptions of itself.

Read the essays in order. The word "fixed point" changes level as the series moves. At first it means a number unchanged by a function. Then it becomes a point, cycle, or basin in a state space. Then it becomes a fractal set, a probability distribution, a scaling law, a torus, a sentence, a program, a type, a lineage, and finally a market regime. The point is not to flatten those objects into one thing. The point is to watch the same question recur:

> what transformation acts here, and what object does it leave invariant?

The series also separates two engines. Engine A is iteration: apply a rule repeatedly and study the invariant objects it creates. Engine B is self-reference: let a system represent its own rules and act on those representations. Most confusion disappears if you keep those engines separate until the last two essays, where biology and markets show how they can operate together.

The intended reader knows basic university mathematics: functions, limits, derivatives, linear algebra, and elementary probability. Nothing in the series assumes prior knowledge of dynamical systems, category theory, mathematical logic, KAM theory, or financial criticality. New objects are introduced before they are used.

## Short Glossary

**Fixed point.** An object unchanged by a transformation: $T(x)=x$.

**Attractor.** A state, cycle, set, or distribution that nearby trajectories approach over time.

**Invariant measure.** A probability distribution left unchanged by the dynamics.

**Bifurcation.** A qualitative change in attractor structure as a parameter changes.

**Renormalization.** A transformation that coarse-grains a system and rescales it, often revealing fixed points in function or distribution space.

**Power law.** A scale-invariant relation such as $P(X>x)\sim x^{-\alpha}$.

**Ergodicity.** The condition under which time averages and ensemble averages agree.

**Resonance.** A near-integer relation among frequencies that can amplify perturbations.

**Diagonalization.** A self-application move: construct an object by feeding its own code or index into a rule.

**Representational closure.** The moment a system can represent enough of its own expressions, rules, or maps for self-reference to become possible.

## What This Is Not Saying

Not every fixed point is stable. Some fixed points exist algebraically but repel nearby trajectories.

Not every attractor is a point. Cycles, strange attractors, invariant measures, and regimes can be the invariant object.

Not every fractal produces a power law, and not every power law comes from a fractal.

Not every power law proves criticality. Scaling can come from several mechanisms.

Not every self-reference is paradox. Some self-reference produces recursion, quines, and useful fixed points.

Markets are not literally Lawvere categories, and organisms are not static mathematical points. The series uses fixed-point language to identify transformations and invariants, not to erase domain-specific mechanisms.

It runs in seven essays:

1. **Fixed Points and Attractors.** Repeated rules, Banach contractions, fixed-point families, Newton iteration, attractors, basins, bifurcations, cobweb diagrams, and the logistic map.
2. **Chaos, Fractals, and Renormalization.** Period-doubling, Feigenbaum universality, strange attractors, fractal geometry, iterated function systems, and renormalization fixed points.
3. **Power Laws, Extremistan, and Non-Ergodicity.** Scale invariance, fat tails, unstable averages, CLT and Lévy-stable fixed points, self-organized criticality, Kelly, and time averages.
4. **Number Theory and the Arithmetic of Recurrence.** Recurrence, resonance, continued fractions, the Gauss map, KAM theory, Diophantine approximation, and invariant tori. Arithmetic as the hinge between the two engines.
5. **Logic, Self-Reference, and Category Theory.** Gödel numbering, the diagonal lemma, Turing, quines, the Y combinator, recursive types, coalgebras, and Lawvere's fixed-point theorem.
6. **Life as a Double Fixed Point.** Homeostasis, development, evolution, DNA, self-reproduction, and why biology sits where dynamical attractors meet self-description.
7. **Markets as Reflexive Fixed Points.** Reflexivity, strategy ecosystems, scale-free return statistics, non-ergodicity, hysteresis, and crises as regime changes.

Here is the spine before the details:

| Essay | Space | Transformation | Invariant object | Failure mode |
| --- | --- | --- | --- | --- |
| Fixed points and attractors | State space | Repeated map $x_{n+1}=f(x_n)$ | Fixed point, cycle, basin, attractor | Instability, bifurcation, wrong basin |
| Chaos and fractals | Space of states or maps | Stretch-fold dynamics, renormalization | Strange attractor, fractal set, universal scaling function | Sensitive dependence, prediction horizon |
| Power laws and non-ergodicity | Distributions and wealth paths | Rescaling, multiplication through time | Tail exponent, time-average growth rate | Extremes, ruin, ensemble/time mismatch |
| Number theory and self-reference | Frequencies, syntax, programs, types | Recurrence, encoding, diagonalization | Surviving torus, self-referential sentence, quine, recursive type | Resonance, undecidability, paradox |
| Life | Organism state plus genome | Dissipative feedback plus self-reproduction | Double fixed point: attractor plus self-description | Death, loss of canalization, runaway instability |
| Markets | Prices plus strategy ecosystem | Beliefs becoming trades becoming prices | Reflexive fixed point of models, flows, and prices | Crashes, hysteresis, forced liquidation, ruin |

The payoff is practical but not simple: systems that act on themselves rarely behave like independent averages. They organize around invariant structures, and those structures determine what can be predicted, what can survive, and what can break.
